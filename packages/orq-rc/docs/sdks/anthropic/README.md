# Anthropic

## Overview

### Available Operations

* [create](#create) - Create a message
* [count_tokens](#count_tokens) - Count message tokens
* [list](#list) - List models
* [retrieve](#retrieve) - Retrieve a model

## create

Creates a model response in the Anthropic Messages format. Returns a message object, or a stream of server-sent events when stream is true.

### Example Usage

<!-- UsageSnippet language="python" operationID="create-anthropic-message" method="post" path="/v3/anthropic/v1/messages" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.anthropic.create(max_tokens=429404, messages=[], model="Roadster")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                          | Type                                                                                                                                               | Required                                                                                                                                           | Description                                                                                                                                        |
| -------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| `max_tokens`                                                                                                                                       | *int*                                                                                                                                              | :heavy_check_mark:                                                                                                                                 | Maximum number of tokens to generate. Set to 0 to warm the prompt cache and return the message id.                                                 |
| `messages`                                                                                                                                         | List[[models.CreateAnthropicMessageMessages](../../models/createanthropicmessagemessages.md)]                                                      | :heavy_check_mark:                                                                                                                                 | Conversation so far, oldest turn first.                                                                                                            |
| `model`                                                                                                                                            | *str*                                                                                                                                              | :heavy_check_mark:                                                                                                                                 | Model to run, in provider/model format (for example anthropic/claude-sonnet-4-5). Anthropic model IDs alone resolve against the workspace catalog. |
| `cache_control`                                                                                                                                    | [Optional[models.PublicAnthropicCacheControl]](../../models/publicanthropiccachecontrol.md)                                                        | :heavy_minus_sign:                                                                                                                                 | N/A                                                                                                                                                |
| `context_management`                                                                                                                               | Dict[str, *Any*]                                                                                                                                   | :heavy_minus_sign:                                                                                                                                 | Anthropic context management edits.                                                                                                                |
| `metadata`                                                                                                                                         | [Optional[models.PublicAnthropicMetadata]](../../models/publicanthropicmetadata.md)                                                                | :heavy_minus_sign:                                                                                                                                 | N/A                                                                                                                                                |
| `output_config`                                                                                                                                    | Dict[str, *Any*]                                                                                                                                   | :heavy_minus_sign:                                                                                                                                 | Output shaping for the request: an effort level, a JSON schema format, or a task budget.                                                           |
| `plugins`                                                                                                                                          | List[[models.PublicPlugin](../../models/publicplugin.md)]                                                                                          | :heavy_minus_sign:                                                                                                                                 | Request-scoped transforms the gateway applies in addition to the Anthropic protocol, such as pii_redaction.                                        |
| `service_tier`                                                                                                                                     | [Optional[models.CreateAnthropicMessageServiceTier]](../../models/createanthropicmessageservicetier.md)                                            | :heavy_minus_sign:                                                                                                                                 | Anthropic service tier.                                                                                                                            |
| `stop_sequences`                                                                                                                                   | List[*str*]                                                                                                                                        | :heavy_minus_sign:                                                                                                                                 | Custom text sequences that stop generation.                                                                                                        |
| `stream`                                                                                                                                           | *Optional[bool]*                                                                                                                                   | :heavy_minus_sign:                                                                                                                                 | If true, returns a stream of server-sent events instead of one message object.                                                                     |
| `system`                                                                                                                                           | [Optional[models.System]](../../models/system.md)                                                                                                  | :heavy_minus_sign:                                                                                                                                 | System prompt: a string, or an array of text blocks that can each carry cache_control.                                                             |
| `temperature`                                                                                                                                      | *Optional[float]*                                                                                                                                  | :heavy_minus_sign:                                                                                                                                 | Sampling temperature between 0 and 1.                                                                                                              |
| `thinking`                                                                                                                                         | [Optional[models.CreateAnthropicMessageThinking]](../../models/createanthropicmessagethinking.md)                                                  | :heavy_minus_sign:                                                                                                                                 | Extended thinking configuration.                                                                                                                   |
| `tool_choice`                                                                                                                                      | [Optional[models.CreateAnthropicMessageToolChoice]](../../models/createanthropicmessagetoolchoice.md)                                              | :heavy_minus_sign:                                                                                                                                 | Tool selection policy.                                                                                                                             |
| `tools`                                                                                                                                            | List[[models.CreateAnthropicMessageTools](../../models/createanthropicmessagetools.md)]                                                            | :heavy_minus_sign:                                                                                                                                 | Tools the model may call: custom tools with an input_schema, or Anthropic server tools such as web_search.                                         |
| `top_k`                                                                                                                                            | *Optional[int]*                                                                                                                                    | :heavy_minus_sign:                                                                                                                                 | Sample from the top K options at each step. Anthropic models only.                                                                                 |
| `top_p`                                                                                                                                            | *Optional[float]*                                                                                                                                  | :heavy_minus_sign:                                                                                                                                 | Nucleus sampling cutoff.                                                                                                                           |
| `retries`                                                                                                                                          | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                   | :heavy_minus_sign:                                                                                                                                 | Configuration to override the default retry behavior of the client.                                                                                |

### Response

**[models.CreateAnthropicMessageResponseBody](../../models/createanthropicmessageresponsebody.md)**

### Errors

| Error Type                                                    | Status Code                                                   | Content Type                                                  |
| ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- |
| models.CreateAnthropicMessageAnthropicResponseBody            | 400                                                           | application/json                                              |
| models.CreateAnthropicMessageAnthropicResponseResponseBody    | 401                                                           | application/json                                              |
| models.CreateAnthropicMessageAnthropicResponse429ResponseBody | 429                                                           | application/json                                              |
| models.CreateAnthropicMessageAnthropicResponse503ResponseBody | 503                                                           | application/json                                              |
| models.APIDefaultError                                        | 4XX, 5XX                                                      | \*/\*                                                         |

## count_tokens

Counts the input tokens a Messages request consumes, so a caller can size a request before sending it. A model that cannot count tokens answers 400 invalid_request_error.

### Example Usage

<!-- UsageSnippet language="python" operationID="count-anthropic-message-tokens" method="post" path="/v3/anthropic/v1/messages/count_tokens" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.anthropic.count_tokens(messages=[
        {
            "content": [
                {
                    "id": "<id>",
                    "name": "<value>",
                    "type": "tool_use",
                },
            ],
            "role": "user",
        },
    ], model="Fiesta")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                       | Type                                                                                                            | Required                                                                                                        | Description                                                                                                     |
| --------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| `messages`                                                                                                      | List[[models.CountAnthropicMessageTokensMessages](../../models/countanthropicmessagetokensmessages.md)]         | :heavy_check_mark:                                                                                              | Conversation so far, oldest turn first.                                                                         |
| `model`                                                                                                         | *str*                                                                                                           | :heavy_check_mark:                                                                                              | Model whose tokenizer counts the request.                                                                       |
| `cache_control`                                                                                                 | [Optional[models.PublicAnthropicCacheControl]](../../models/publicanthropiccachecontrol.md)                     | :heavy_minus_sign:                                                                                              | N/A                                                                                                             |
| `output_config`                                                                                                 | Dict[str, *Any*]                                                                                                | :heavy_minus_sign:                                                                                              | Output shaping for the request.                                                                                 |
| `system`                                                                                                        | [Optional[models.CountAnthropicMessageTokensSystem]](../../models/countanthropicmessagetokenssystem.md)         | :heavy_minus_sign:                                                                                              | System prompt: a string, or an array of text blocks that can each carry cache_control.                          |
| `thinking`                                                                                                      | [Optional[models.CountAnthropicMessageTokensThinking]](../../models/countanthropicmessagetokensthinking.md)     | :heavy_minus_sign:                                                                                              | Extended thinking configuration.                                                                                |
| `tool_choice`                                                                                                   | [Optional[models.CountAnthropicMessageTokensToolChoice]](../../models/countanthropicmessagetokenstoolchoice.md) | :heavy_minus_sign:                                                                                              | Tool selection policy.                                                                                          |
| `tools`                                                                                                         | List[[models.CountAnthropicMessageTokensTools](../../models/countanthropicmessagetokenstools.md)]               | :heavy_minus_sign:                                                                                              | Tools the model may call: custom tools with an input_schema, or Anthropic server tools such as web_search.      |
| `retries`                                                                                                       | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                | :heavy_minus_sign:                                                                                              | Configuration to override the default retry behavior of the client.                                             |

### Response

**[models.CountAnthropicMessageTokensResponseBody](../../models/countanthropicmessagetokensresponsebody.md)**

### Errors

| Error Type                                                      | Status Code                                                     | Content Type                                                    |
| --------------------------------------------------------------- | --------------------------------------------------------------- | --------------------------------------------------------------- |
| models.CountAnthropicMessageTokensAnthropicResponseBody         | 400                                                             | application/json                                                |
| models.CountAnthropicMessageTokensAnthropicResponseResponseBody | 401                                                             | application/json                                                |
| models.APIDefaultError                                          | 4XX, 5XX                                                        | \*/\*                                                           |

## list

Lists the Anthropic-format models available to the workspace. Only models shared with the caller's **Project** are returned, in the Anthropic models list shape.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-anthropic-models" method="get" path="/v3/anthropic/v1/models" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.anthropic.list(limit=20)

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `limit`                                                             | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | Number of models to return.                                         |
| `after_id`                                                          | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Return models after this ID.                                        |
| `before_id`                                                         | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Return models before this ID. Send after_id or before_id, not both. |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ListAnthropicModelsResponseBody](../../models/listanthropicmodelsresponsebody.md)**

### Errors

| Error Type                                              | Status Code                                             | Content Type                                            |
| ------------------------------------------------------- | ------------------------------------------------------- | ------------------------------------------------------- |
| models.ListAnthropicModelsAnthropicResponseBody         | 400                                                     | application/json                                        |
| models.ListAnthropicModelsAnthropicResponseResponseBody | 401                                                     | application/json                                        |
| models.APIDefaultError                                  | 4XX, 5XX                                                | \*/\*                                                   |

## retrieve

Retrieves one Anthropic-format model by ID.

### Example Usage

<!-- UsageSnippet language="python" operationID="retrieve-anthropic-model" method="get" path="/v3/anthropic/v1/models/{model_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.anthropic.retrieve(model_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `model_id`                                                          | *str*                                                               | :heavy_check_mark:                                                  | Model ID in Anthropic format, for example claude-sonnet-4-5.        |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.RetrieveAnthropicModelResponseBody](../../models/retrieveanthropicmodelresponsebody.md)**

### Errors

| Error Type                                                    | Status Code                                                   | Content Type                                                  |
| ------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------- |
| models.RetrieveAnthropicModelAnthropicResponseBody            | 400                                                           | application/json                                              |
| models.RetrieveAnthropicModelAnthropicResponseResponseBody    | 401                                                           | application/json                                              |
| models.RetrieveAnthropicModelAnthropicResponse404ResponseBody | 404                                                           | application/json                                              |
| models.APIDefaultError                                        | 4XX, 5XX                                                      | \*/\*                                                         |