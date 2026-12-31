# McpServers

## Overview

### Available Operations

* [list](#list) - List MCP servers
* [create](#create) - Create an MCP server
* [retrieve](#retrieve) - Retrieve an MCP server
* [delete](#delete) - Delete an MCP server
* [update](#update) - Update an MCP server
* [sync](#sync) - Sync an MCP server

## list

Returns a paginated list of MCP servers in the workspace.

### Example Usage

<!-- UsageSnippet language="python" operationID="McpServerList" method="get" path="/v2/mcp-servers" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.mcp_servers.list()

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                               | Type                                                                                    | Required                                                                                | Description                                                                             |
| --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| `limit`                                                                                 | *Optional[int]*                                                                         | :heavy_minus_sign:                                                                      | Page size between 1 and 200. Defaults to 25.                                            |
| `starting_after`                                                                        | *Optional[str]*                                                                         | :heavy_minus_sign:                                                                      | Cursor for the page after the given item id. Mutually exclusive with `ending_before`.   |
| `ending_before`                                                                         | *Optional[str]*                                                                         | :heavy_minus_sign:                                                                      | Cursor for the page before the given item id. Mutually exclusive with `starting_after`. |
| `search`                                                                                | *Optional[str]*                                                                         | :heavy_minus_sign:                                                                      | Case-insensitive match against the server key and display name.                         |
| `retries`                                                                               | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                        | :heavy_minus_sign:                                                                      | Configuration to override the default retry behavior of the client.                     |

### Response

**[models.ListMcpServersResponse](../../models/listmcpserversresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 400, 401               | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## create

Adds an MCP server to the workspace without connecting to it. Its tools are available after the first sync, or immediately for an OPENAPI server.

### Example Usage

<!-- UsageSnippet language="python" operationID="McpServerCreate" method="post" path="/v2/mcp-servers" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.mcp_servers.create(key="<key>", display_name="Felton.Daugherty-Reynolds", connection={
        "type": "MCP_CONNECTION_TYPE_HTTP",
        "url": "https://thin-event.net/",
    }, auth={
        "type": "MCP_AUTH_TYPE_OAUTH_CLIENT_CREDENTIALS",
    })

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                           | Type                                                                                                                                                | Required                                                                                                                                            | Description                                                                                                                                         |
| --------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `key`                                                                                                                                               | *str*                                                                                                                                               | :heavy_check_mark:                                                                                                                                  | Lowercase slug of letters, digits, hyphens and underscores, max 64 characters, unique per workspace; prefixes this server's tool names in gateways. |
| `display_name`                                                                                                                                      | *str*                                                                                                                                               | :heavy_check_mark:                                                                                                                                  | Human readable name shown in the workspace.                                                                                                         |
| `connection`                                                                                                                                        | [models.McpConnection](../../models/mcpconnection.md)                                                                                               | :heavy_check_mark:                                                                                                                                  | How the gateway connects to the server.                                                                                                             |
| `auth`                                                                                                                                              | [models.McpAuthConfigInput](../../models/mcpauthconfiginput.md)                                                                                     | :heavy_check_mark:                                                                                                                                  | Credentials the gateway sends upstream; send `type: MCP_AUTH_TYPE_NONE` explicitly for public servers.                                              |
| `description`                                                                                                                                       | *Optional[str]*                                                                                                                                     | :heavy_minus_sign:                                                                                                                                  | Free-form note about what this server is for.                                                                                                       |
| `default_tool_exposure`                                                                                                                             | [Optional[models.McpToolExposure]](../../models/mcptoolexposure.md)                                                                                 | :heavy_minus_sign:                                                                                                                                  | Tools a gateway exposes when its link to this server has no `tool_exposure`. Defaults to every tool. New links must set `tool_exposure`.            |
| `sharing`                                                                                                                                           | [Optional[models.Sharing]](../../models/sharing.md)                                                                                                 | :heavy_minus_sign:                                                                                                                                  | Which projects in the workspace may use this server. Defaults to every project.                                                                     |
| `openapi`                                                                                                                                           | [Optional[models.McpOpenAPIConfigInput]](../../models/mcpopenapiconfiginput.md)                                                                     | :heavy_minus_sign:                                                                                                                                  | Required when `connection.type` is `MCP_CONNECTION_TYPE_OPENAPI`; set `document` or `document_url`.                                                 |
| `health_check`                                                                                                                                      | [Optional[models.McpHealthCheckConfig]](../../models/mcphealthcheckconfig.md)                                                                       | :heavy_minus_sign:                                                                                                                                  | Scheduled health checks of the server. Omit it to leave them off.                                                                                   |
| `retries`                                                                                                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                    | :heavy_minus_sign:                                                                                                                                  | Configuration to override the default retry behavior of the client.                                                                                 |

### Response

**[models.CreateMcpServerResponse](../../models/createmcpserverresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 400, 401, 403, 409     | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## retrieve

Retrieves the details of an existing MCP server by its unique ID.

### Example Usage

<!-- UsageSnippet language="python" operationID="McpServerGet" method="get" path="/v2/mcp-servers/{id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.mcp_servers.retrieve(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Unique identifier of the MCP server.                                |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetMcpServerResponse](../../models/getmcpserverresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401, 404               | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## delete

Deletes an MCP server and its user connections from the workspace. The response body is empty when the delete succeeds.

### Example Usage

<!-- UsageSnippet language="python" operationID="McpServerDelete" method="delete" path="/v2/mcp-servers/{id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.mcp_servers.delete(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Unique identifier of the MCP server.                                |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.DeleteMcpServerResponse](../../models/deletemcpserverresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 400, 401, 404          | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## update

Updates mutable fields of an existing MCP server. Omitted optional fields keep their current values.

### Example Usage

<!-- UsageSnippet language="python" operationID="McpServerUpdate" method="patch" path="/v2/mcp-servers/{id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.mcp_servers.update(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                        | Type                                                                                                             | Required                                                                                                         | Description                                                                                                      |
| ---------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| `id`                                                                                                             | *str*                                                                                                            | :heavy_check_mark:                                                                                               | Unique identifier of the MCP server.                                                                             |
| `display_name`                                                                                                   | *Optional[str]*                                                                                                  | :heavy_minus_sign:                                                                                               | Human readable name shown in the workspace.                                                                      |
| `description`                                                                                                    | *Optional[str]*                                                                                                  | :heavy_minus_sign:                                                                                               | Free-form note about what this server is for.                                                                    |
| `connection`                                                                                                     | [Optional[models.McpConnection]](../../models/mcpconnection.md)                                                  | :heavy_minus_sign:                                                                                               | How the gateway connects to the server.                                                                          |
| `auth`                                                                                                           | [Optional[models.McpAuthConfigInput]](../../models/mcpauthconfiginput.md)                                        | :heavy_minus_sign:                                                                                               | Credentials the gateway sends upstream; send `type: MCP_AUTH_TYPE_NONE` explicitly for public servers.           |
| `default_tool_exposure`                                                                                          | [Optional[models.McpToolExposure]](../../models/mcptoolexposure.md)                                              | :heavy_minus_sign:                                                                                               | Tools a gateway exposes when its link to this server has no `tool_exposure`. New links must set `tool_exposure`. |
| `sharing`                                                                                                        | [Optional[models.Sharing]](../../models/sharing.md)                                                              | :heavy_minus_sign:                                                                                               | Which projects in the workspace may use this server. Omit to keep the current setting.                           |
| `openapi`                                                                                                        | [Optional[models.McpOpenAPIConfigInput]](../../models/mcpopenapiconfiginput.md)                                  | :heavy_minus_sign:                                                                                               | Recompiles the tools of an OpenAPI server; without `document` the stored `document_url` is fetched again.        |
| `health_check`                                                                                                   | [Optional[models.McpHealthCheckConfig]](../../models/mcphealthcheckconfig.md)                                    | :heavy_minus_sign:                                                                                               | Replaces the stored health check configuration; fields left unset take their defaults.                           |
| `retries`                                                                                                        | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                 | :heavy_minus_sign:                                                                                               | Configuration to override the default retry behavior of the client.                                              |

### Response

**[models.UpdateMcpServerResponse](../../models/updatemcpserverresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 400, 401, 404, 409     | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## sync

Reads the tools, skills, prompts, resources and capabilities of an MCP server and stores them. If the server cannot be reached or rejects the credentials, the call returns 200 with SYNC_STATUS_FAILED in `sync_state.status`, and gateways leave out its tools and skills until a sync succeeds.

### Example Usage

<!-- UsageSnippet language="python" operationID="McpServerSync" method="post" path="/v2/mcp-servers/{id}:sync" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.mcp_servers.sync(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                             | Type                                                                                  | Required                                                                              | Description                                                                           |
| ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| `id`                                                                                  | *str*                                                                                 | :heavy_check_mark:                                                                    | Unique identifier of the MCP server.                                                  |
| `discovery_variables`                                                                 | Dict[str, *str*]                                                                      | :heavy_minus_sign:                                                                    | Values for the server's `template_variables`; treated as sensitive and not persisted. |
| `retries`                                                                             | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                      | :heavy_minus_sign:                                                                    | Configuration to override the default retry behavior of the client.                   |

### Response

**[models.SyncMcpServerResponse](../../models/syncmcpserverresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 400, 401, 404, 409     | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |