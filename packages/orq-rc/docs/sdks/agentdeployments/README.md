# AgentDeployments

## Overview

### Available Operations

* [list](#list) - ListAgentDeployments
* [create](#create) - CreateAgentDeployment
* [retrieve](#retrieve) - GetAgentDeployment
* [delete](#delete) - DeleteAgentDeployment
* [update](#update) - UpdateAgentDeployment
* [list_runs](#list_runs) - ListAgentDeploymentRuns
* [retrieve_run](#retrieve_run) - GetAgentDeploymentRun
* [run](#run) - RunAgentDeployment

## list

ListAgentDeployments

### Example Usage

<!-- UsageSnippet language="python" operationID="ListAgentDeployments" method="get" path="/v3/deployments/{agent_key}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.agent_deployments.list(agent_key="<value>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                       | Type                                                                            | Required                                                                        | Description                                                                     |
| ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| `agent_key`                                                                     | *str*                                                                           | :heavy_check_mark:                                                              | N/A                                                                             |
| `limit`                                                                         | *Optional[int]*                                                                 | :heavy_minus_sign:                                                              | N/A                                                                             |
| `starting_after`                                                                | *Optional[str]*                                                                 | :heavy_minus_sign:                                                              | N/A                                                                             |
| `status`                                                                        | [Optional[models.AgentDeploymentStatus]](../../models/agentdeploymentstatus.md) | :heavy_minus_sign:                                                              | N/A                                                                             |
| `search`                                                                        | *Optional[str]*                                                                 | :heavy_minus_sign:                                                              | N/A                                                                             |
| `retries`                                                                       | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                | :heavy_minus_sign:                                                              | Configuration to override the default retry behavior of the client.             |

### Response

**[models.ListAgentDeploymentsResponse](../../models/listagentdeploymentsresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## create

CreateAgentDeployment

### Example Usage

<!-- UsageSnippet language="python" operationID="CreateAgentDeployment" method="post" path="/v3/deployments/{agent_key}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.agent_deployments.create(agent_key="<value>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                     | Type                                                                                                          | Required                                                                                                      | Description                                                                                                   |
| ------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| `agent_key`                                                                                                   | *str*                                                                                                         | :heavy_check_mark:                                                                                            | N/A                                                                                                           |
| `agent_version`                                                                                               | *Optional[str]*                                                                                               | :heavy_minus_sign:                                                                                            | N/A                                                                                                           |
| `display_name`                                                                                                | *Optional[str]*                                                                                               | :heavy_minus_sign:                                                                                            | N/A                                                                                                           |
| `description`                                                                                                 | *Optional[str]*                                                                                               | :heavy_minus_sign:                                                                                            | N/A                                                                                                           |
| `trigger`                                                                                                     | [Optional[models.AgentDeploymentTrigger]](../../models/agentdeploymenttrigger.md)                             | :heavy_minus_sign:                                                                                            | N/A                                                                                                           |
| `payload`                                                                                                     | [Optional[models.AgentDeploymentPayload]](../../models/agentdeploymentpayload.md)                             | :heavy_minus_sign:                                                                                            | N/A                                                                                                           |
| `budget`                                                                                                      | [Optional[models.AgentDeploymentBudget]](../../models/agentdeploymentbudget.md)                               | :heavy_minus_sign:                                                                                            | N/A                                                                                                           |
| `limits`                                                                                                      | [Optional[models.AgentDeploymentLimits]](../../models/agentdeploymentlimits.md)                               | :heavy_minus_sign:                                                                                            | N/A                                                                                                           |
| `metadata`                                                                                                    | [Optional[models.CreateAgentDeploymentRequestMetadata]](../../models/createagentdeploymentrequestmetadata.md) | :heavy_minus_sign:                                                                                            | N/A                                                                                                           |
| `status`                                                                                                      | [Optional[models.AgentDeploymentStatus]](../../models/agentdeploymentstatus.md)                               | :heavy_minus_sign:                                                                                            | N/A                                                                                                           |
| `key`                                                                                                         | *Optional[str]*                                                                                               | :heavy_minus_sign:                                                                                            | Defaults to one derived from display_name.                                                                    |
| `retries`                                                                                                     | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                              | :heavy_minus_sign:                                                                                            | Configuration to override the default retry behavior of the client.                                           |

### Response

**[models.CreateAgentDeploymentResponse](../../models/createagentdeploymentresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## retrieve

GetAgentDeployment

### Example Usage

<!-- UsageSnippet language="python" operationID="GetAgentDeployment" method="get" path="/v3/deployments/{agent_key}/{deployment_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.agent_deployments.retrieve(agent_key="<value>", deployment_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `agent_key`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `deployment_id`                                                     | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetAgentDeploymentResponse](../../models/getagentdeploymentresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## delete

DeleteAgentDeployment

### Example Usage

<!-- UsageSnippet language="python" operationID="DeleteAgentDeployment" method="delete" path="/v3/deployments/{agent_key}/{deployment_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.agent_deployments.delete(agent_key="<value>", deployment_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `agent_key`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `deployment_id`                                                     | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.DeleteAgentDeploymentResponse](../../models/deleteagentdeploymentresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## update

UpdateAgentDeployment

### Example Usage

<!-- UsageSnippet language="python" operationID="UpdateAgentDeployment" method="patch" path="/v3/deployments/{agent_key}/{deployment_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.agent_deployments.update(agent_key="<value>", deployment_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                     | Type                                                                                                          | Required                                                                                                      | Description                                                                                                   |
| ------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| `agent_key`                                                                                                   | *str*                                                                                                         | :heavy_check_mark:                                                                                            | N/A                                                                                                           |
| `deployment_id`                                                                                               | *str*                                                                                                         | :heavy_check_mark:                                                                                            | N/A                                                                                                           |
| `display_name`                                                                                                | *Optional[str]*                                                                                               | :heavy_minus_sign:                                                                                            | N/A                                                                                                           |
| `description`                                                                                                 | *Optional[str]*                                                                                               | :heavy_minus_sign:                                                                                            | N/A                                                                                                           |
| `agent_version`                                                                                               | *Optional[str]*                                                                                               | :heavy_minus_sign:                                                                                            | N/A                                                                                                           |
| `status`                                                                                                      | [Optional[models.AgentDeploymentStatus]](../../models/agentdeploymentstatus.md)                               | :heavy_minus_sign:                                                                                            | N/A                                                                                                           |
| `trigger`                                                                                                     | [Optional[models.AgentDeploymentTrigger]](../../models/agentdeploymenttrigger.md)                             | :heavy_minus_sign:                                                                                            | N/A                                                                                                           |
| `payload`                                                                                                     | [Optional[models.AgentDeploymentPayload]](../../models/agentdeploymentpayload.md)                             | :heavy_minus_sign:                                                                                            | N/A                                                                                                           |
| `budget`                                                                                                      | [Optional[models.AgentDeploymentBudget]](../../models/agentdeploymentbudget.md)                               | :heavy_minus_sign:                                                                                            | N/A                                                                                                           |
| `limits`                                                                                                      | [Optional[models.AgentDeploymentLimits]](../../models/agentdeploymentlimits.md)                               | :heavy_minus_sign:                                                                                            | N/A                                                                                                           |
| `metadata`                                                                                                    | [Optional[models.UpdateAgentDeploymentRequestMetadata]](../../models/updateagentdeploymentrequestmetadata.md) | :heavy_minus_sign:                                                                                            | N/A                                                                                                           |
| `retries`                                                                                                     | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                              | :heavy_minus_sign:                                                                                            | Configuration to override the default retry behavior of the client.                                           |

### Response

**[models.UpdateAgentDeploymentResponse](../../models/updateagentdeploymentresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## list_runs

ListAgentDeploymentRuns

### Example Usage

<!-- UsageSnippet language="python" operationID="ListAgentDeploymentRuns" method="get" path="/v3/deployments/{agent_key}/{deployment_id}/runs" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.agent_deployments.list_runs(agent_key="<value>", deployment_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                             | Type                                                                                  | Required                                                                              | Description                                                                           |
| ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| `agent_key`                                                                           | *str*                                                                                 | :heavy_check_mark:                                                                    | N/A                                                                                   |
| `deployment_id`                                                                       | *str*                                                                                 | :heavy_check_mark:                                                                    | N/A                                                                                   |
| `limit`                                                                               | *Optional[int]*                                                                       | :heavy_minus_sign:                                                                    | N/A                                                                                   |
| `starting_after`                                                                      | *Optional[str]*                                                                       | :heavy_minus_sign:                                                                    | N/A                                                                                   |
| `status`                                                                              | [Optional[models.AgentDeploymentRunStatus]](../../models/agentdeploymentrunstatus.md) | :heavy_minus_sign:                                                                    | N/A                                                                                   |
| `retries`                                                                             | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                      | :heavy_minus_sign:                                                                    | Configuration to override the default retry behavior of the client.                   |

### Response

**[models.ListAgentDeploymentRunsResponse](../../models/listagentdeploymentrunsresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## retrieve_run

GetAgentDeploymentRun

### Example Usage

<!-- UsageSnippet language="python" operationID="GetAgentDeploymentRun" method="get" path="/v3/deployments/{agent_key}/{deployment_id}/runs/{run_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.agent_deployments.retrieve_run(agent_key="<value>", deployment_id="<id>", run_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `agent_key`                                                         | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `deployment_id`                                                     | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `run_id`                                                            | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetAgentDeploymentRunResponse](../../models/getagentdeploymentrunresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## run

RunAgentDeployment

### Example Usage

<!-- UsageSnippet language="python" operationID="RunAgentDeployment" method="post" path="/v3/deployments/{agent_key}/{deployment_id}:run" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.agent_deployments.run(agent_key="<value>", deployment_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                    | Type                                                                                                                                         | Required                                                                                                                                     | Description                                                                                                                                  |
| -------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `agent_key`                                                                                                                                  | *str*                                                                                                                                        | :heavy_check_mark:                                                                                                                           | N/A                                                                                                                                          |
| `deployment_id`                                                                                                                              | *str*                                                                                                                                        | :heavy_check_mark:                                                                                                                           | N/A                                                                                                                                          |
| `input`                                                                                                                                      | *Optional[Any]*                                                                                                                              | :heavy_minus_sign:                                                                                                                           | Represents a dynamically typed value which can be either null, a number, a string, a boolean, a recursive struct value, or a list of values. |
| `event`                                                                                                                                      | *Optional[Any]*                                                                                                                              | :heavy_minus_sign:                                                                                                                           | Represents a dynamically typed value which can be either null, a number, a string, a boolean, a recursive struct value, or a list of values. |
| `retries`                                                                                                                                    | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                             | :heavy_minus_sign:                                                                                                                           | Configuration to override the default retry behavior of the client.                                                                          |

### Response

**[models.RunAgentDeploymentResponse](../../models/runagentdeploymentresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |