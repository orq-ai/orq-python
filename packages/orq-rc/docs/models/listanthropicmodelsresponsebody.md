# ListAnthropicModelsResponseBody

Models listed.


## Fields

| Field                                                                  | Type                                                                   | Required                                                               | Description                                                            |
| ---------------------------------------------------------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| `data`                                                                 | List[[models.PublicAnthropicModel](../models/publicanthropicmodel.md)] | :heavy_check_mark:                                                     | Models in this page.                                                   |
| `first_id`                                                             | *Nullable[str]*                                                        | :heavy_check_mark:                                                     | ID of the first model in the page.                                     |
| `has_more`                                                             | *bool*                                                                 | :heavy_check_mark:                                                     | Whether more models follow this page.                                  |
| `last_id`                                                              | *Nullable[str]*                                                        | :heavy_check_mark:                                                     | ID of the last model in the page.                                      |