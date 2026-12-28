# McpGatewayClients

## Overview

### Available Operations

* [list](#list) - List MCP gateway clients
* [revoke](#revoke) - Revoke an MCP gateway client

## list

Returns the MCP clients holding OAuth access to a gateway, newest first. Members who cannot manage the gateway only get their own connections.

### Example Usage

<!-- UsageSnippet language="python" operationID="McpGatewayClientList" method="get" path="/v2/mcp-gateways/{mcp_gateway_id}/clients" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.mcp_gateway_clients.list(mcp_gateway_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                 | Type                                                                                      | Required                                                                                  | Description                                                                               |
| ----------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| `mcp_gateway_id`                                                                          | *str*                                                                                     | :heavy_check_mark:                                                                        | Unique identifier of the MCP gateway.                                                     |
| `limit`                                                                                   | *Optional[int]*                                                                           | :heavy_minus_sign:                                                                        | Page size between 1 and 200. Defaults to 25.                                              |
| `starting_after`                                                                          | *Optional[str]*                                                                           | :heavy_minus_sign:                                                                        | Cursor for the page after the given client ID.                                            |
| `ending_before`                                                                           | *Optional[str]*                                                                           | :heavy_minus_sign:                                                                        | Cursor for the page before the given client ID.                                           |
| `search`                                                                                  | *Optional[str]*                                                                           | :heavy_minus_sign:                                                                        | Case-insensitive match against the client name and the email of the user who approved it. |
| `retries`                                                                                 | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                          | :heavy_minus_sign:                                                                        | Configuration to override the default retry behavior of the client.                       |

### Response

**[models.ListMcpGatewayClientsResponse](../../models/listmcpgatewayclientsresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 400, 401, 404          | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## revoke

Revokes an MCP client's OAuth access to a gateway. The client cannot refresh, and its current access token stops working once it expires.

### Example Usage

<!-- UsageSnippet language="python" operationID="McpGatewayClientRevoke" method="delete" path="/v2/mcp-gateways/{mcp_gateway_id}/clients/{id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.mcp_gateway_clients.revoke(mcp_gateway_id="<id>", id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                    | Type                                                                         | Required                                                                     | Description                                                                  |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| `mcp_gateway_id`                                                             | *str*                                                                        | :heavy_check_mark:                                                           | Unique identifier of the MCP gateway.                                        |
| `id`                                                                         | *str*                                                                        | :heavy_check_mark:                                                           | Unique identifier of the client to revoke, as returned when listing clients. |
| `retries`                                                                    | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)             | :heavy_minus_sign:                                                           | Configuration to override the default retry behavior of the client.          |

### Response

**[models.RevokeMcpGatewayClientResponse](../../models/revokemcpgatewayclientresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401, 403, 404          | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |