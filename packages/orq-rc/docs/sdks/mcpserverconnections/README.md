# McpServerConnections

## Overview

### Available Operations

* [list](#list) - List MCP server connections
* [revoke](#revoke) - Revoke an MCP server connection

## list

Returns the connections of individual users to an MCP server, including revoked ones.

### Example Usage

<!-- UsageSnippet language="python" operationID="McpServerConnectionList" method="get" path="/v2/mcp-servers/{mcp_server_id}/connections" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.mcp_server_connections.list(mcp_server_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `mcp_server_id`                                                     | *str*                                                               | :heavy_check_mark:                                                  | Unique identifier of the MCP server.                                |
| `limit`                                                             | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | Page size between 1 and 200. Defaults to 25.                        |
| `starting_after`                                                    | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Cursor for the page after the given connection ID.                  |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ListMcpServerConnectionsResponse](../../models/listmcpserverconnectionsresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 400, 401, 403, 404     | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## revoke

Revokes a user's connection to an MCP server and deletes its stored credentials. The user has to connect again, except on servers with enterprise-managed auth, which reconnect on the user's next call.

### Example Usage

<!-- UsageSnippet language="python" operationID="McpServerConnectionRevoke" method="delete" path="/v2/mcp-servers/{mcp_server_id}/connections/{id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.mcp_server_connections.revoke(mcp_server_id="<id>", id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                            | Type                                                                                 | Required                                                                             | Description                                                                          |
| ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| `mcp_server_id`                                                                      | *str*                                                                                | :heavy_check_mark:                                                                   | Unique identifier of the MCP server.                                                 |
| `id`                                                                                 | *str*                                                                                | :heavy_check_mark:                                                                   | Unique identifier of the connection to revoke, as returned when listing connections. |
| `retries`                                                                            | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                     | :heavy_minus_sign:                                                                   | Configuration to override the default retry behavior of the client.                  |

### Response

**[models.RevokeMcpServerConnectionResponse](../../models/revokemcpserverconnectionresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401, 403, 404          | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |