# McpPrompt


## Fields

| Field                                                            | Type                                                             | Required                                                         | Description                                                      |
| ---------------------------------------------------------------- | ---------------------------------------------------------------- | ---------------------------------------------------------------- | ---------------------------------------------------------------- |
| `name`                                                           | *Optional[str]*                                                  | :heavy_minus_sign:                                               | Name of the prompt on its server.                                |
| `title`                                                          | *Optional[str]*                                                  | :heavy_minus_sign:                                               | Human-readable name of the prompt.                               |
| `description`                                                    | *Optional[str]*                                                  | :heavy_minus_sign:                                               | What the prompt does.                                            |
| `arguments`                                                      | List[[models.McpPromptArgument](../models/mcppromptargument.md)] | :heavy_minus_sign:                                               | Arguments that the prompt accepts.                               |
| `icons`                                                          | List[[models.McpIcon](../models/mcpicon.md)]                     | :heavy_minus_sign:                                               | Icons of the prompt.                                             |
| `meta`                                                           | [Optional[models.McpPromptMeta]](../models/mcppromptmeta.md)     | :heavy_minus_sign:                                               | Prompt `_meta` sent by the server.                               |
| `selection_id`                                                   | *Optional[str]*                                                  | :heavy_minus_sign:                                               | ID that selects this prompt in `prompt_ids` of a gateway link.   |