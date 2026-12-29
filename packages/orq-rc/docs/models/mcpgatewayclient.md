# McpGatewayClient

An MCP client that a user approved to reach one gateway through OAuth.


## Fields

| Field                                                       | Type                                                        | Required                                                    | Description                                                 |
| ----------------------------------------------------------- | ----------------------------------------------------------- | ----------------------------------------------------------- | ----------------------------------------------------------- |
| `id`                                                        | *Optional[str]*                                             | :heavy_minus_sign:                                          | Unique identifier of the client on the gateway.             |
| `mcp_gateway_id`                                            | *Optional[str]*                                             | :heavy_minus_sign:                                          | MCP gateway the client can reach.                           |
| `client_id`                                                 | *Optional[str]*                                             | :heavy_minus_sign:                                          | OAuth client ID the MCP client signed in with.              |
| `client_name`                                               | *Optional[str]*                                             | :heavy_minus_sign:                                          | Name the MCP client registered with, such as `Claude Code`. |
| `authorized_by`                                             | *Optional[str]*                                             | :heavy_minus_sign:                                          | Email of the user who approved the client.                  |
| `created_by_id`                                             | *Optional[str]*                                             | :heavy_minus_sign:                                          | User ID of the user who approved the client.                |
| `scope`                                                     | List[*str*]                                                 | :heavy_minus_sign:                                          | OAuth scopes granted to the client.                         |
| `authorized_at`                                             | *Optional[str]*                                             | :heavy_minus_sign:                                          | Time when the user approved the client, in RFC 3339 format. |
| `project_id`                                                | *Optional[str]*                                             | :heavy_minus_sign:                                          | Project that the client's usage is attributed to.           |