# McpGatewayPolicies

## Overview

### Available Operations

* [list](#list) - List MCP gateway policies
* [create](#create) - Create an MCP gateway policy
* [delete](#delete) - Delete an MCP gateway policy
* [update](#update) - Update an MCP gateway policy
* [test](#test) - Test MCP gateway policies

## list

Returns all the policies of an MCP gateway, oldest first. The list is not paginated.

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
| `gateway_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | Unique identifier or key of the MCP gateway.                        |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ListMcpGatewayPoliciesResponse](../../models/listmcpgatewaypoliciesresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401, 403, 404          | application/json       |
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

| Parameter                                                                                  | Type                                                                                       | Required                                                                                   | Description                                                                                |
| ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| `gateway_id`                                                                               | *str*                                                                                      | :heavy_check_mark:                                                                         | Unique identifier or key of the MCP gateway.                                               |
| `display_name`                                                                             | *str*                                                                                      | :heavy_check_mark:                                                                         | Name of the policy.                                                                        |
| `action`                                                                                   | [models.McpGatewayPolicyAction](../../models/mcpgatewaypolicyaction.md)                    | :heavy_check_mark:                                                                         | N/A                                                                                        |
| `condition`                                                                                | *str*                                                                                      | :heavy_check_mark:                                                                         | CEL expression that decides when the policy matches. It must compile and return a boolean. |
| `description`                                                                              | *Optional[str]*                                                                            | :heavy_minus_sign:                                                                         | Note about what the policy is for.                                                         |
| `retries`                                                                                  | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                           | :heavy_minus_sign:                                                                         | Configuration to override the default retry behavior of the client.                        |

### Response

**[models.CreateMcpGatewayPolicyResponse](../../models/createmcpgatewaypolicyresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 400, 401, 403, 404     | application/json       |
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
| `gateway_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | Unique identifier or key of the MCP gateway.                        |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Unique identifier of the policy.                                    |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.DeleteMcpGatewayPolicyResponse](../../models/deletemcpgatewaypolicyresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401, 403, 404          | application/json       |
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

| Parameter                                                                         | Type                                                                              | Required                                                                          | Description                                                                       |
| --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| `gateway_id`                                                                      | *str*                                                                             | :heavy_check_mark:                                                                | Unique identifier or key of the MCP gateway.                                      |
| `id`                                                                              | *str*                                                                             | :heavy_check_mark:                                                                | Unique identifier of the policy.                                                  |
| `display_name`                                                                    | *Optional[str]*                                                                   | :heavy_minus_sign:                                                                | Name of the policy.                                                               |
| `description`                                                                     | *Optional[str]*                                                                   | :heavy_minus_sign:                                                                | Note about what the policy is for.                                                |
| `action`                                                                          | [Optional[models.McpGatewayPolicyAction]](../../models/mcpgatewaypolicyaction.md) | :heavy_minus_sign:                                                                | N/A                                                                               |
| `condition`                                                                       | *Optional[str]*                                                                   | :heavy_minus_sign:                                                                | Replaces the condition. It must compile and return a boolean.                     |
| `retries`                                                                         | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                  | :heavy_minus_sign:                                                                | Configuration to override the default retry behavior of the client.               |

### Response

**[models.UpdateMcpGatewayPolicyResponse](../../models/updatemcpgatewaypolicyresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 400, 401, 403, 404     | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## test

Evaluates the saved policies of an MCP gateway for one caller and returns the decision for each item. The items are not called.

### Example Usage

<!-- UsageSnippet language="python" operationID="McpGatewayPolicyTest" method="post" path="/v2/mcp-gateways/{gateway_id}/policies:test" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.mcp_gateway_policies.test(gateway_id="<id>", caller={
        "kind": "MCP_ACCESS_CALLER_KIND_GATEWAY_USER",
        "id": "<id>",
    })

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                             | Type                                                                                                                                                                  | Required                                                                                                                                                              | Description                                                                                                                                                           |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `gateway_id`                                                                                                                                                          | *str*                                                                                                                                                                 | :heavy_check_mark:                                                                                                                                                    | Unique identifier or key of the MCP gateway.                                                                                                                          |
| `caller`                                                                                                                                                              | [models.McpAccessCaller](../../models/mcpaccesscaller.md)                                                                                                             | :heavy_check_mark:                                                                                                                                                    | Caller to test; API keys cannot be tested. The test does not check that an IdP group, agent or identity exists.                                                       |
| `item`                                                                                                                                                                | [Optional[models.McpGatewayPolicyTestItem]](../../models/mcpgatewaypolicytestitem.md)                                                                                 | :heavy_minus_sign:                                                                                                                                                    | Tool, prompt, resource or skill to test, even if the gateway does not expose it. Omit it to test every exposed tool, prompt and resource, and the skills in `skills`. |
| `skills`                                                                                                                                                              | List[[models.McpAccessSkillRef](../../models/mcpaccessskillref.md)]                                                                                                   | :heavy_minus_sign:                                                                                                                                                    | Skills to test when `item` is omitted. A skill that is not listed here is not tested.                                                                                 |
| `retries`                                                                                                                                                             | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                      | :heavy_minus_sign:                                                                                                                                                    | Configuration to override the default retry behavior of the client.                                                                                                   |

### Response

**[models.TestMcpGatewayPoliciesResponse](../../models/testmcpgatewaypoliciesresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 400, 401, 403, 404     | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |