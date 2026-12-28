# Insights

## Overview

### Available Operations

* [list](#list) - List insights
* [create](#create) - Create an insight
* [get](#get) - Retrieve an insight
* [delete](#delete) - Delete an insight
* [update](#update) - Update an insight
* [list_runs](#list_runs) - List insight runs
* [run_analysis](#run_analysis) - Start an insight run
* [get_run](#get_run) - Retrieve an insight run
* [delete_run](#delete_run) - Delete an insight run
* [get_run_artifacts](#get_run_artifacts) - Retrieve insight run artifacts
* [list_clusters](#list_clusters) - List insight run clusters
* [get_cluster](#get_cluster) - Retrieve an insight run cluster
* [list_cluster_conversations](#list_cluster_conversations) - List conversations in a cluster
* [cancel_run](#cancel_run) - Cancel an insight run
* [re_evaluate_run](#re_evaluate_run) - Re-evaluate an insight run
* [preview_candidates](#preview_candidates) - Preview insight candidate traces

## list

List insights

### Example Usage

<!-- UsageSnippet language="python" operationID="InsightList" method="get" path="/v2/traces/insights" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.insights.list()

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                        | Type                                                                                                                             | Required                                                                                                                         | Description                                                                                                                      |
| -------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `limit`                                                                                                                          | *Optional[int]*                                                                                                                  | :heavy_minus_sign:                                                                                                               | N/A                                                                                                                              |
| `starting_after`                                                                                                                 | *Optional[str]*                                                                                                                  | :heavy_minus_sign:                                                                                                               | Cursor for forward pagination. Set to the id of the last item from the<br/> previous page. Cannot be combined with ending_before. |
| `ending_before`                                                                                                                  | *Optional[str]*                                                                                                                  | :heavy_minus_sign:                                                                                                               | Cursor for backward pagination. Set to the id of the first item from the<br/> previous page. Cannot be combined with starting_after. |
| `query`                                                                                                                          | *Optional[str]*                                                                                                                  | :heavy_minus_sign:                                                                                                               | N/A                                                                                                                              |
| `all_accessible_projects`                                                                                                        | *Optional[bool]*                                                                                                                 | :heavy_minus_sign:                                                                                                               | N/A                                                                                                                              |
| `retries`                                                                                                                        | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                 | :heavy_minus_sign:                                                                                                               | Configuration to override the default retry behavior of the client.                                                              |

### Response

**[models.ListInsightsResponse](../../models/listinsightsresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## create

Create an insight

### Example Usage

<!-- UsageSnippet language="python" operationID="InsightCreate" method="post" path="/v2/traces/insights" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.insights.create()

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                    | Type                                                                                                                                                                                         | Required                                                                                                                                                                                     | Description                                                                                                                                                                                  |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `display_name`                                                                                                                                                                               | *Optional[str]*                                                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `enabled`                                                                                                                                                                                    | *Optional[bool]*                                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                           | Defaults to true on create when omitted.                                                                                                                                                     |
| `schedule`                                                                                                                                                                                   | [Optional[models.InsightSchedule]](../../models/insightschedule.md)                                                                                                                          | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `window`                                                                                                                                                                                     | *Optional[str]*                                                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `sampling_percentage`                                                                                                                                                                        | *Optional[float]*                                                                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `filters`                                                                                                                                                                                    | List[[models.TraceFilter](../../models/tracefilter.md)]                                                                                                                                      | :heavy_minus_sign:                                                                                                                                                                           | Uses the same canonical field/op/values filter dialect as traces, logs,<br/> and unified telemetry queries.                                                                                  |
| `models`                                                                                                                                                                                     | [Optional[models.InsightModels]](../../models/insightmodels.md)                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                           | When omitted on create, copied from the most recently updated insight that has a valid model set (the 5 most recently updated insights are considered). The request fails if none qualifies. |
| `profile`                                                                                                                                                                                    | [Optional[models.InsightProfile]](../../models/insightprofile.md)                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `max_traces`                                                                                                                                                                                 | *Optional[int]*                                                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `conversation_pass_mode`                                                                                                                                                                     | [Optional[models.InsightConversationPassMode]](../../models/insightconversationpassmode.md)                                                                                                  | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `first_pass_method`                                                                                                                                                                          | [Optional[models.InsightClusteringMethod]](../../models/insightclusteringmethod.md)                                                                                                          | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `max_cost_per_run`                                                                                                                                                                           | *Optional[float]*                                                                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `filter_operator`                                                                                                                                                                            | *Optional[str]*                                                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `labels`                                                                                                                                                                                     | List[[models.InsightLabel](../../models/insightlabel.md)]                                                                                                                                    | :heavy_minus_sign:                                                                                                                                                                           | Custom decision questions answered for every analyzed conversation.                                                                                                                          |
| `retries`                                                                                                                                                                                    | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                           | Configuration to override the default retry behavior of the client.                                                                                                                          |

### Response

**[models.CreateInsightResponse](../../models/createinsightresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## get

Retrieve an insight

### Example Usage

<!-- UsageSnippet language="python" operationID="InsightGet" method="get" path="/v2/traces/insights/{insight_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.insights.get(insight_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `insight_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetInsightResponse](../../models/getinsightresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## delete

Permanently deletes the insight with its schedule, runs, clusters, quality measurements and artifacts. Fails while a run is active; cancel it first. Derived analytics rows expire by retention.

### Example Usage

<!-- UsageSnippet language="python" operationID="InsightDelete" method="delete" path="/v2/traces/insights/{insight_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.insights.delete(insight_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `insight_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.DeleteInsightResponse](../../models/deleteinsightresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## update

Update an insight

### Example Usage

<!-- UsageSnippet language="python" operationID="InsightUpdate" method="patch" path="/v2/traces/insights/{insight_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.insights.update(insight_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                    | Type                                                                                                                                                                                         | Required                                                                                                                                                                                     | Description                                                                                                                                                                                  |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `insight_id`                                                                                                                                                                                 | *str*                                                                                                                                                                                        | :heavy_check_mark:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `update_mask`                                                                                                                                                                                | *Optional[str]*                                                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `display_name`                                                                                                                                                                               | *Optional[str]*                                                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `enabled`                                                                                                                                                                                    | *Optional[bool]*                                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                           | Defaults to true on create when omitted.                                                                                                                                                     |
| `schedule`                                                                                                                                                                                   | [Optional[models.InsightSchedule]](../../models/insightschedule.md)                                                                                                                          | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `window`                                                                                                                                                                                     | *Optional[str]*                                                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `sampling_percentage`                                                                                                                                                                        | *Optional[float]*                                                                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `filters`                                                                                                                                                                                    | List[[models.TraceFilter](../../models/tracefilter.md)]                                                                                                                                      | :heavy_minus_sign:                                                                                                                                                                           | Uses the same canonical field/op/values filter dialect as traces, logs,<br/> and unified telemetry queries.                                                                                  |
| `models`                                                                                                                                                                                     | [Optional[models.InsightModels]](../../models/insightmodels.md)                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                           | When omitted on create, copied from the most recently updated insight that has a valid model set (the 5 most recently updated insights are considered). The request fails if none qualifies. |
| `profile`                                                                                                                                                                                    | [Optional[models.InsightProfile]](../../models/insightprofile.md)                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `max_traces`                                                                                                                                                                                 | *Optional[int]*                                                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `conversation_pass_mode`                                                                                                                                                                     | [Optional[models.InsightConversationPassMode]](../../models/insightconversationpassmode.md)                                                                                                  | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `first_pass_method`                                                                                                                                                                          | [Optional[models.InsightClusteringMethod]](../../models/insightclusteringmethod.md)                                                                                                          | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `max_cost_per_run`                                                                                                                                                                           | *Optional[float]*                                                                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `filter_operator`                                                                                                                                                                            | *Optional[str]*                                                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                           | N/A                                                                                                                                                                                          |
| `labels`                                                                                                                                                                                     | List[[models.InsightLabel](../../models/insightlabel.md)]                                                                                                                                    | :heavy_minus_sign:                                                                                                                                                                           | Custom decision questions answered for every analyzed conversation.                                                                                                                          |
| `retries`                                                                                                                                                                                    | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                           | Configuration to override the default retry behavior of the client.                                                                                                                          |

### Response

**[models.UpdateInsightResponse](../../models/updateinsightresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## list_runs

List insight runs

### Example Usage

<!-- UsageSnippet language="python" operationID="InsightRunList" method="get" path="/v2/traces/insights/{insight_id}/runs" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.insights.list_runs(insight_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                             | Type                                                                  | Required                                                              | Description                                                           |
| --------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------- |
| `insight_id`                                                          | *str*                                                                 | :heavy_check_mark:                                                    | N/A                                                                   |
| `status`                                                              | [Optional[models.InsightRunStatus]](../../models/insightrunstatus.md) | :heavy_minus_sign:                                                    | N/A                                                                   |
| `limit`                                                               | *Optional[int]*                                                       | :heavy_minus_sign:                                                    | N/A                                                                   |
| `starting_after`                                                      | *Optional[str]*                                                       | :heavy_minus_sign:                                                    | N/A                                                                   |
| `ending_before`                                                       | *Optional[str]*                                                       | :heavy_minus_sign:                                                    | N/A                                                                   |
| `query`                                                               | *Optional[str]*                                                       | :heavy_minus_sign:                                                    | N/A                                                                   |
| `retries`                                                             | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)      | :heavy_minus_sign:                                                    | Configuration to override the default retry behavior of the client.   |

### Response

**[models.ListRunsResponse](../../models/listrunsresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## run_analysis

Start an insight run

### Example Usage

<!-- UsageSnippet language="python" operationID="InsightRunCreate" method="post" path="/v2/traces/insights/{insight_id}/runs" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.insights.run_analysis(insight_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                             | Type                                                                  | Required                                                              | Description                                                           |
| --------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------- |
| `insight_id`                                                          | *str*                                                                 | :heavy_check_mark:                                                    | N/A                                                                   |
| `time_range`                                                          | [Optional[models.InsightTimeRange]](../../models/insighttimerange.md) | :heavy_minus_sign:                                                    | When omitted, the configured rolling window is used.                  |
| `retries`                                                             | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)      | :heavy_minus_sign:                                                    | Configuration to override the default retry behavior of the client.   |

### Response

**[models.RunAnalysisResponse](../../models/runanalysisresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## get_run

Retrieve an insight run

### Example Usage

<!-- UsageSnippet language="python" operationID="InsightRunGet" method="get" path="/v2/traces/insights/{insight_id}/runs/{run_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.insights.get_run(insight_id="<id>", run_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `insight_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `run_id`                                                            | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetRunResponse](../../models/getrunresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## delete_run

Delete an insight run

### Example Usage

<!-- UsageSnippet language="python" operationID="InsightRunDelete" method="delete" path="/v2/traces/insights/{insight_id}/runs/{run_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.insights.delete_run(insight_id="<id>", run_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `insight_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `run_id`                                                            | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.DeleteRunResponse](../../models/deleterunresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## get_run_artifacts

Retrieve insight run artifacts

### Example Usage

<!-- UsageSnippet language="python" operationID="InsightRunArtifactsGet" method="get" path="/v2/traces/insights/{insight_id}/runs/{run_id}/artifacts" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.insights.get_run_artifacts(insight_id="<id>", run_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `insight_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `run_id`                                                            | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetRunArtifactsResponse](../../models/getrunartifactsresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## list_clusters

List insight run clusters

### Example Usage

<!-- UsageSnippet language="python" operationID="InsightClusterList" method="get" path="/v2/traces/insights/{insight_id}/runs/{run_id}/clusters" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.insights.list_clusters(insight_id="<id>", run_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                   | Type                                                                        | Required                                                                    | Description                                                                 |
| --------------------------------------------------------------------------- | --------------------------------------------------------------------------- | --------------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| `insight_id`                                                                | *str*                                                                       | :heavy_check_mark:                                                          | N/A                                                                         |
| `run_id`                                                                    | *str*                                                                       | :heavy_check_mark:                                                          | N/A                                                                         |
| `dimension`                                                                 | [Optional[models.InsightDimension]](../../models/insightdimension.md)       | :heavy_minus_sign:                                                          | UNSPECIFIED returns all dimensions.                                         |
| `level`                                                                     | [Optional[models.InsightClusterLevel]](../../models/insightclusterlevel.md) | :heavy_minus_sign:                                                          | UNSPECIFIED returns both base and meta clusters.                            |
| `limit`                                                                     | *Optional[int]*                                                             | :heavy_minus_sign:                                                          | N/A                                                                         |
| `starting_after`                                                            | *Optional[str]*                                                             | :heavy_minus_sign:                                                          | N/A                                                                         |
| `ending_before`                                                             | *Optional[str]*                                                             | :heavy_minus_sign:                                                          | N/A                                                                         |
| `retries`                                                                   | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)            | :heavy_minus_sign:                                                          | Configuration to override the default retry behavior of the client.         |

### Response

**[models.ListClustersResponse](../../models/listclustersresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## get_cluster

Retrieve an insight run cluster

### Example Usage

<!-- UsageSnippet language="python" operationID="InsightClusterGet" method="get" path="/v2/traces/insights/{insight_id}/runs/{run_id}/clusters/{cluster_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.insights.get_cluster(insight_id="<id>", run_id="<id>", cluster_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `insight_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `run_id`                                                            | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `cluster_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetClusterResponse](../../models/getclusterresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## list_cluster_conversations

List conversations in a cluster

### Example Usage

<!-- UsageSnippet language="python" operationID="InsightClusterConversationList" method="get" path="/v2/traces/insights/{insight_id}/runs/{run_id}/clusters/{cluster_id}/conversations" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.insights.list_cluster_conversations(insight_id="<id>", run_id="<id>", cluster_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `insight_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `run_id`                                                            | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `cluster_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `limit`                                                             | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `starting_after`                                                    | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `ending_before`                                                     | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ListClusterConversationsResponse](../../models/listclusterconversationsresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## cancel_run

Cancel an insight run

### Example Usage

<!-- UsageSnippet language="python" operationID="InsightRunCancel" method="post" path="/v2/traces/insights/{insight_id}/runs/{run_id}:cancel" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.insights.cancel_run(insight_id="<id>", run_id="<id>", cancel_run_request={})

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `insight_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `run_id`                                                            | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `cancel_run_request`                                                | [models.CancelRunRequest](../../models/cancelrunrequest.md)         | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.CancelRunResponse](../../models/cancelrunresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## re_evaluate_run

Re-evaluate an insight run

### Example Usage

<!-- UsageSnippet language="python" operationID="InsightRunReEvaluate" method="post" path="/v2/traces/insights/{insight_id}/runs/{run_id}:reEvaluate" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.insights.re_evaluate_run(insight_id="<id>", run_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                             | Type                                                                  | Required                                                              | Description                                                           |
| --------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------- |
| `insight_id`                                                          | *str*                                                                 | :heavy_check_mark:                                                    | N/A                                                                   |
| `run_id`                                                              | *str*                                                                 | :heavy_check_mark:                                                    | N/A                                                                   |
| `dimension`                                                           | [Optional[models.InsightDimension]](../../models/insightdimension.md) | :heavy_minus_sign:                                                    | N/A                                                                   |
| `judge_model`                                                         | *Optional[str]*                                                       | :heavy_minus_sign:                                                    | N/A                                                                   |
| `judge_version`                                                       | *Optional[str]*                                                       | :heavy_minus_sign:                                                    | N/A                                                                   |
| `retries`                                                             | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)      | :heavy_minus_sign:                                                    | Configuration to override the default retry behavior of the client.   |

### Response

**[models.ReEvaluateRunResponse](../../models/reevaluaterunresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## preview_candidates

Preview insight candidate traces

### Example Usage

<!-- UsageSnippet language="python" operationID="InsightCandidatesPreview" method="post" path="/v2/traces/insights:previewCandidates" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.insights.preview_candidates()

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                              | Type                                                                                                   | Required                                                                                               | Description                                                                                            |
| ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------ |
| `window`                                                                                               | *Optional[str]*                                                                                        | :heavy_minus_sign:                                                                                     | N/A                                                                                                    |
| `filters`                                                                                              | List[[models.TraceFilter](../../models/tracefilter.md)]                                                | :heavy_minus_sign:                                                                                     | N/A                                                                                                    |
| `filter_operator`                                                                                      | *Optional[str]*                                                                                        | :heavy_minus_sign:                                                                                     | N/A                                                                                                    |
| `max_traces`                                                                                           | *Optional[int]*                                                                                        | :heavy_minus_sign:                                                                                     | N/A                                                                                                    |
| `models`                                                                                               | [Optional[models.InsightModels]](../../models/insightmodels.md)                                        | :heavy_minus_sign:                                                                                     | Prices the cost estimate and must set chat, embedding and decision models; omit it to get no estimate. |
| `labels`                                                                                               | List[[models.InsightLabel](../../models/insightlabel.md)]                                              | :heavy_minus_sign:                                                                                     | Prices the decision questions of these labels in the cost estimate.                                    |
| `insight_id`                                                                                           | *Optional[str]*                                                                                        | :heavy_minus_sign:                                                                                     | Optional existing insight ID whose owning project is previewed instead of the caller's active project. |
| `retries`                                                                                              | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                       | :heavy_minus_sign:                                                                                     | Configuration to override the default retry behavior of the client.                                    |

### Response

**[models.PreviewInsightCandidatesResponse](../../models/previewinsightcandidatesresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |