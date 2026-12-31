# ListMcpServerConnectionsResponse


## Fields

| Field                                                                | Type                                                                 | Required                                                             | Description                                                          |
| -------------------------------------------------------------------- | -------------------------------------------------------------------- | -------------------------------------------------------------------- | -------------------------------------------------------------------- |
| `object`                                                             | *Optional[str]*                                                      | :heavy_minus_sign:                                                   | Always "list".                                                       |
| `data`                                                               | List[[models.McpServerConnection](../models/mcpserverconnection.md)] | :heavy_minus_sign:                                                   | Connections on the current page.                                     |
| `has_more`                                                           | *Optional[bool]*                                                     | :heavy_minus_sign:                                                   | Whether further items exist beyond this page.                        |