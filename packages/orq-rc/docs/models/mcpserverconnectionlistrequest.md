# McpServerConnectionListRequest


## Fields

| Field                                              | Type                                               | Required                                           | Description                                        |
| -------------------------------------------------- | -------------------------------------------------- | -------------------------------------------------- | -------------------------------------------------- |
| `mcp_server_id`                                    | *str*                                              | :heavy_check_mark:                                 | Unique identifier of the MCP server.               |
| `limit`                                            | *Optional[int]*                                    | :heavy_minus_sign:                                 | Page size between 1 and 200. Defaults to 25.       |
| `starting_after`                                   | *Optional[str]*                                    | :heavy_minus_sign:                                 | Cursor for the page after the given connection ID. |