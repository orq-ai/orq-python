# ListAnthropicModelsRequest


## Fields

| Field                                                               | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `limit`                                                             | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | Number of models to return.                                         |
| `after_id`                                                          | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Return models after this ID.                                        |
| `before_id`                                                         | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Return models before this ID. Send after_id or before_id, not both. |