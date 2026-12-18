# McpGatewayPolicies

## Overview

### Available Operations

* [list](#list) - List MCP gateway policies
* [create](#create) - Create an MCP gateway policy
* [delete](#delete) - Delete an MCP gateway policy
* [update](#update) - Update an MCP gateway policy

## list

Returns the policies that block or monitor what callers use inside a gateway.

### Example Usage

<!-- UsageSnippet language="python" operationID="McpGatewayPolicyList" method="get" path="/v2/mcp-gateways/{gateway_id}/policies" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.mcp_gateway_policies.list(gateway_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `gateway_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | Unique identifier of the MCP gateway.                               |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ListMcpGatewayPoliciesResponse](../../models/listmcpgatewaypoliciesresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## create

Creates a policy that blocks or monitors calls to a gateway when its condition matches. The change applies to the next call.

### Example Usage

<!-- UsageSnippet language="python" operationID="McpGatewayPolicyCreate" method="post" path="/v2/mcp-gateways/{gateway_id}/policies" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.mcp_gateway_policies.create(gateway_id="<id>", display_name="Tatum.Hammes52", action="MCP_GATEWAY_POLICY_ACTION_MONITOR", condition="<value>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                     | Type                                                                                                                          | Required                                                                                                                      | Description                                                                                                                   |
| ----------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `gateway_id`                                                                                                                  | *str*                                                                                                                         | :heavy_check_mark:                                                                                                            | Unique identifier of the MCP gateway.                                                                                         |
| `display_name`                                                                                                                | *str*                                                                                                                         | :heavy_check_mark:                                                                                                            | N/A                                                                                                                           |
| `action`                                                                                                                      | [models.McpGatewayPolicyAction](../../models/mcpgatewaypolicyaction.md)                                                       | :heavy_check_mark:                                                                                                            | N/A                                                                                                                           |
| `condition`                                                                                                                   | *str*                                                                                                                         | :heavy_check_mark:                                                                                                            | CEL expression that decides when the policy matches. It must compile and return a boolean.                                    |
| `description`                                                                                                                 | *Optional[str]*                                                                                                               | :heavy_minus_sign:                                                                                                            | N/A                                                                                                                           |
| `condition_config`                                                                                                            | [Optional[models.CreateMcpGatewayPolicyRequestConditionConfig]](../../models/createmcpgatewaypolicyrequestconditionconfig.md) | :heavy_minus_sign:                                                                                                            | Policy builder state that produced `condition`.                                                                               |
| `retries`                                                                                                                     | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                              | :heavy_minus_sign:                                                                                                            | Configuration to override the default retry behavior of the client.                                                           |

### Response

**[models.CreateMcpGatewayPolicyResponse](../../models/createmcpgatewaypolicyresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## delete

Deletes a policy. The response body is empty when the delete succeeds.

### Example Usage

<!-- UsageSnippet language="python" operationID="McpGatewayPolicyDelete" method="delete" path="/v2/mcp-gateways/{gateway_id}/policies/{id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.mcp_gateway_policies.delete(gateway_id="<id>", id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `gateway_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | Unique identifier of the MCP gateway.                               |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Unique identifier of the policy.                                    |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.DeleteMcpGatewayPolicyResponse](../../models/deletemcpgatewaypolicyresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## update

Updates a policy. Omitted fields keep their current values.

### Example Usage

<!-- UsageSnippet language="python" operationID="McpGatewayPolicyUpdate" method="patch" path="/v2/mcp-gateways/{gateway_id}/policies/{id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.mcp_gateway_policies.update(gateway_id="<id>", id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                     | Type                                                                                                                          | Required                                                                                                                      | Description                                                                                                                   |
| ----------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `gateway_id`                                                                                                                  | *str*                                                                                                                         | :heavy_check_mark:                                                                                                            | Unique identifier of the MCP gateway.                                                                                         |
| `id`                                                                                                                          | *str*                                                                                                                         | :heavy_check_mark:                                                                                                            | Unique identifier of the policy.                                                                                              |
| `display_name`                                                                                                                | *Optional[str]*                                                                                                               | :heavy_minus_sign:                                                                                                            | N/A                                                                                                                           |
| `description`                                                                                                                 | *Optional[str]*                                                                                                               | :heavy_minus_sign:                                                                                                            | N/A                                                                                                                           |
| `action`                                                                                                                      | [Optional[models.McpGatewayPolicyAction]](../../models/mcpgatewaypolicyaction.md)                                             | :heavy_minus_sign:                                                                                                            | N/A                                                                                                                           |
| `condition`                                                                                                                   | *Optional[str]*                                                                                                               | :heavy_minus_sign:                                                                                                            | Replaces the condition. It must compile and return a boolean.                                                                 |
| `condition_config`                                                                                                            | [Optional[models.UpdateMcpGatewayPolicyRequestConditionConfig]](../../models/updatemcpgatewaypolicyrequestconditionconfig.md) | :heavy_minus_sign:                                                                                                            | Replaces the policy builder state; sent together with `condition`.                                                            |
| `retries`                                                                                                                     | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                              | :heavy_minus_sign:                                                                                                            | Configuration to override the default retry behavior of the client.                                                           |

### Response

**[models.UpdateMcpGatewayPolicyResponse](../../models/updatemcpgatewaypolicyresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |