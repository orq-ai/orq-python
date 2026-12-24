# Upstream

Values before the gateway's `tool_overrides`; set only when the gateway overrides the tool.


## Fields

| Field                                                                  | Type                                                                   | Required                                                               | Description                                                            |
| ---------------------------------------------------------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| `title`                                                                | *Optional[str]*                                                        | :heavy_minus_sign:                                                     | Human-readable label, when the source sends one.                       |
| `description`                                                          | *Optional[str]*                                                        | :heavy_minus_sign:                                                     | Tool description.                                                      |
| `annotations`                                                          | [Optional[models.McpToolAnnotations]](../models/mcptoolannotations.md) | :heavy_minus_sign:                                                     | Behaviour hints.                                                       |