# McpWorkspaceTool

An agent or deployment a gateway serves as an MCP tool. Anyone who can use the gateway can run it.


## Fields

| Field                                                            | Type                                                             | Required                                                         | Description                                                      |
| ---------------------------------------------------------------- | ---------------------------------------------------------------- | ---------------------------------------------------------------- | ---------------------------------------------------------------- |
| `type`                                                           | [models.McpWorkspaceToolType](../models/mcpworkspacetooltype.md) | :heavy_check_mark:                                               | N/A                                                              |
| `id`                                                             | *str*                                                            | :heavy_check_mark:                                               | ID of the agent or deployment. Its latest version always runs.   |
| `key`                                                            | *Optional[str]*                                                  | :heavy_minus_sign:                                               | Key of the agent or deployment when it was added.                |