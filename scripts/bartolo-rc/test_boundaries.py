"""Exercise the application-owned hooks against an installed SDK, without credentials."""

import json

import httpx
import pytest
from orq_ai_sdk import Orq, models
from orq_ai_sdk.types import UNSET, UNSET_SENTINEL
from orq_ai_sdk.utils import get_discriminator

TOKEN = "loopback-key"
URL = "http://127.0.0.1:1"
OPTIONS = dict(
    key="demo",
    context={"custom": "kept"},
    http_headers={"contactid": "test", "environment": "staging"},
)
RESPONSE = {
    "id": "local",
    "created": "2025-01-01T00:00:00Z",
    "object": "chat",
    "model": "sample",
    "provider": "openai",
    "is_final": True,
    "telemetry": {"trace_id": "a", "span_id": "b"},
    "choices": [],
}


def deployment_response(request):
    assert request.method == "POST"
    assert request.headers["authorization"] == f"Bearer {TOKEN}"
    assert request.headers["x-orq-contact-id"] == "test"
    assert "contactid" not in request.headers
    assert "environment" not in request.headers
    assert int(request.headers["content-length"]) == len(request.content)
    assert request.url.path in ("/v2/deployments/invoke", "/v2/deployments/stream")
    stream = request.url.path.endswith("/stream")
    data = json.loads(request.content)
    assert data["context"] == {"custom": "kept", "environments": "staging"}
    assert data["stream"] is stream
    if stream:
        return httpx.Response(
            200,
            headers={"content-type": "text/event-stream"},
            text="data: " + json.dumps(RESPONSE) + "\n\ndata: [DONE]\n\ndata: {}\n\n",
        )
    return httpx.Response(200, json=RESPONSE)


def test_registered_hook_and_sse():
    with httpx.Client(transport=httpx.MockTransport(deployment_response)) as http:
        with Orq(api_key=TOKEN, server_url=URL, client=http) as sdk:
            assert sdk.deployments.invoke(**OPTIONS).id == "local"
            with sdk.deployments.stream(**OPTIONS) as stream:
                assert [event.data.id for event in stream] == ["local"]
            assert stream.response.is_closed


@pytest.mark.asyncio
async def test_registered_hook_and_sse_async():
    async with httpx.AsyncClient(transport=httpx.MockTransport(deployment_response)) as http:
        async with Orq(api_key=TOKEN, server_url=URL, async_client=http) as sdk:
            assert (await sdk.deployments.invoke_async(**OPTIONS)).id == "local"
            stream = await sdk.deployments.stream_async(**OPTIONS)
            try:
                assert [event.data.id async for event in stream] == ["local"]
            finally:
                await stream.close()
            assert stream.response.is_closed


def test_tagged_union_omission_needs_no_postprocessing():
    for value in (None, UNSET, UNSET_SENTINEL):
        assert get_discriminator(value, "type", "type") is None
    wire = []

    def capture(request):
        wire.append(json.loads(request.content))
        return httpx.Response(418, json={"message": "offline"})

    with httpx.Client(transport=httpx.MockTransport(capture)) as http:
        with Orq(api_key=TOKEN, server_url=URL, client=http) as sdk:
            for opts in ({}, {"thinking": None}):
                with pytest.raises(models.APIDefaultError):
                    sdk.router.completions.create(model="sample", prompt="Hello", **opts)
    assert "thinking" not in wire[0]
    assert wire[1]["thinking"] is None


def test_tracing_reuses_sdk_security_and_server(monkeypatch):
    from orq_ai_sdk.traced import client

    monkeypatch.setattr(client, "_client", None)
    with Orq(api_key=lambda: TOKEN, server_url=URL, timeout_ms=7000) as sdk:
        client.init_from_orq(sdk)
        instance = client.get_client()
        try:
            assert instance.config.api_key == TOKEN
            assert instance.config.api_url == URL
            assert instance.config.timeout == 7
            client.init_from_orq(sdk)
            assert client.get_client() is instance
        finally:
            instance.shutdown()


def test_openai_agents_exports_linked_spans():
    from agents import agent_span, function_span, trace
    from opentelemetry.sdk.trace import TracerProvider
    from opentelemetry.sdk.trace.export import SimpleSpanProcessor
    from opentelemetry.sdk.trace.export.in_memory_span_exporter import (
        InMemorySpanExporter,
    )
    from orq_ai_sdk.openai_agents_instrumentation import OpenAIAgentsInstrumentor

    exporter = InMemorySpanExporter()
    provider = TracerProvider()
    provider.add_span_processor(SimpleSpanProcessor(exporter))
    instrumentor = OpenAIAgentsInstrumentor()
    instrumentor.instrument(tracer_provider=provider)
    try:
        with trace("local-workflow"):
            with agent_span("local-agent"):
                with function_span("local-tool", input='{"x":1}', output="done"):
                    pass
        spans = exporter.get_finished_spans()
        assert len(spans) == 3
        tool, agent, workflow = spans
        assert tool.parent.span_id == agent.context.span_id
        assert agent.parent.span_id == workflow.context.span_id
        assert len({span.context.trace_id for span in spans}) == 1
        assert "local-workflow" in workflow.name
        assert "local-tool" in tool.name
    finally:
        instrumentor.uninstrument()
        provider.shutdown()


@pytest.mark.asyncio
async def test_real_transport_keeps_headers_bodies_and_streams():
    """MockTransport can read cached content even if the actual HTTPX stream is closed."""
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    from threading import Thread

    calls = []

    class LocalEndpoint(BaseHTTPRequestHandler):
        def do_GET(self):
            assert self.path.startswith("/v2/agents?")
            assert self.headers["authorization"] == f"Bearer {TOKEN}"
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"object":"list","data":[],"has_more":false}')

        def do_POST(self):
            payload = self.rfile.read(int(self.headers["Content-Length"]))
            calls.append((self.path, self.headers, json.loads(payload)))
            stream = self.path.endswith("/stream")
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream" if stream else "application/json")
            self.end_headers()
            body = json.dumps(RESPONSE)
            if stream:
                body = f"data: {body}\r\n\r\ndata: [DONE]\r\n\r\ndata: {{}}\r\n\r\n"
            self.wfile.write(body.encode())

    with ThreadingHTTPServer(("127.0.0.1", 0), LocalEndpoint) as endpoint:
        worker = Thread(target=endpoint.serve_forever, daemon=True)
        worker.start()
        url = f"http://127.0.0.1:{endpoint.server_port}"
        try:
            with Orq(api_key=lambda: TOKEN, server_url=url) as sdk:
                assert sdk.agents.list(limit=1).data == []
                assert sdk.deployments.invoke(**OPTIONS).id == "local"
                with sdk.deployments.stream(**OPTIONS) as stream:
                    assert [event.data.id for event in stream] == ["local"]
            async with Orq(api_key=lambda: TOKEN, server_url=url) as sdk:
                assert (await sdk.agents.list_async(limit=1)).data == []
                assert (await sdk.deployments.invoke_async(**OPTIONS)).id == "local"
                async with await sdk.deployments.stream_async(**OPTIONS) as stream:
                    assert [event.data.id async for event in stream] == ["local"]
        finally:
            endpoint.shutdown()
            worker.join(timeout=3)
    assert len(calls) == 4
    for path, headers, body in calls:
        assert headers.get("Authorization") == f"Bearer {TOKEN}"
        assert headers.get("x-orq-contact-id") == "test"
        assert headers.get("contactid") is None
        assert headers.get("environment") is None
        assert body["stream"] is path.endswith("/stream")
        assert body["context"] == {"custom": "kept", "environments": "staging"}


@pytest.mark.asyncio
async def test_event_decoders_and_lifecycle():
    from orq_ai_sdk.utils.eventstreaming import EventStream, EventStreamAsync

    chunks = '\ufeff: hello\r\nid: 42\r\nevent: update\r\ndata: {"text":\r\ndata: "café"}\r\n\r\n'
    chunks += "data: plain text\n\ndata: [DONE]\n\ndata: {}\n\n"
    expected = [
        {"id": "42", "event": "update", "data": {"text": "café"}},
        {"id": "42", "data": "plain text"},
    ]
    with EventStream(httpx.Response(200, text=chunks), json.loads, "[DONE]") as items:
        assert list(items) == expected
    assert items.response.is_closed
    events = EventStreamAsync(httpx.Response(200, text=chunks), json.loads, "[DONE]")
    assert [event async for event in events] == expected
    await events.close()
    assert events.response.is_closed


def test_public_multipart_and_discriminators():
    from orq_ai_sdk.utils.forms import serialize_multipart_form

    upload = models.CreateTranscriptionRequestBody(
        model="whisper-1",
        file={"file_name": "sample.wav", "content": b"data", "content_type": "audio/wav"},
        timestamp_granularities=["word", "segment"],
    )
    media, data, files = serialize_multipart_form("multipart/form-data", upload)
    assert media == "multipart/form-data"
    assert files == [("file", ("sample.wav", b"data", "audio/wav"))]
    assert data["timestamp_granularities[]"] == ["word", "segment"]
    assert get_discriminator([{"outer": {"kind": "tool"}}], "kind", "kind") == "tool"
    with pytest.raises(ValueError):
        get_discriminator({}, "kind", "kind")


@pytest.mark.asyncio
async def test_public_retry_callbacks():
    from orq_ai_sdk.utils import run_sync_in_thread
    from orq_ai_sdk.utils.retries import (
        PermanentError,
        TemporaryError,
        retry_with_backoff,
        retry_with_backoff_async,
    )

    assert await run_sync_in_thread(str.strip, " hello ") == "hello"
    calls = []

    def step():
        calls.append("called")
        if len(calls) == 1:
            raise TemporaryError(httpx.Response(503, headers={"Retry-After": "0"}))
        return 42

    async def async_step():
        return step()

    assert retry_with_backoff(step, initial_interval=1, max_elapsed_time=2000) == 42
    assert len(calls) == 2
    calls.clear()
    assert await retry_with_backoff_async(async_step, initial_interval=1, max_elapsed_time=2000) == 42
    assert len(calls) == 2

    def stop():
        raise PermanentError(ValueError("do not retry"))

    with pytest.raises(ValueError, match="do not retry"):
        retry_with_backoff(stop, initial_interval=1, max_elapsed_time=2000)
