# Realtime.Models

## Overview

### Available Operations

* [list](#list) - List realtime models
* [retrieve](#retrieve) - Retrieve a realtime model

## list

Lists enabled public voice and streaming transcription models shared with the caller's **Project**. Requires `model.view`. Credential availability and remaining budget are checked when connecting.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-realtime-models" method="get" path="/v3/router/realtime/models" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.realtime.models.list()

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ListRealtimeModelsResponseBody](../../models/listrealtimemodelsresponsebody.md)**

### Errors

| Error Type                                                  | Status Code                                                 | Content Type                                                |
| ----------------------------------------------------------- | ----------------------------------------------------------- | ----------------------------------------------------------- |
| models.ListRealtimeModelsRealtimeModelsResponseBody         | 401                                                         | application/json                                            |
| models.ListRealtimeModelsRealtimeModelsResponseResponseBody | 403                                                         | application/json                                            |
| models.APIDefaultError                                      | 4XX, 5XX                                                    | \*/\*                                                       |

## retrieve

Get the default event protocol, supported query options, modalities, and credential requirements for a provider/model ID. Requires `model.view`.

### Example Usage

<!-- UsageSnippet language="python" operationID="retrieve-realtime-model" method="get" path="/v3/router/realtime/models/{model_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.realtime.models.retrieve(model_id="meta/muse-realtime-voice-1.0")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         | Example                                                             |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `model_id`                                                          | *str*                                                               | :heavy_check_mark:                                                  | Realtime model ID in provider/model format.                         | meta/muse-realtime-voice-1.0                                        |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |                                                                     |

### Response

**[models.RetrieveRealtimeModelResponseBody](../../models/retrieverealtimemodelresponsebody.md)**

### Errors

| Error Type                                                        | Status Code                                                       | Content Type                                                      |
| ----------------------------------------------------------------- | ----------------------------------------------------------------- | ----------------------------------------------------------------- |
| models.RetrieveRealtimeModelRealtimeModelsResponseBody            | 401                                                               | application/json                                                  |
| models.RetrieveRealtimeModelRealtimeModelsResponseResponseBody    | 403                                                               | application/json                                                  |
| models.RetrieveRealtimeModelRealtimeModelsResponse404ResponseBody | 404                                                               | application/json                                                  |
| models.APIDefaultError                                            | 4XX, 5XX                                                          | \*/\*                                                             |