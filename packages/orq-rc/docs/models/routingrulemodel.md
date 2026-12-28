# RoutingRuleModel


## Fields

| Field                                                        | Type                                                         | Required                                                     | Description                                                  |
| ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| `model`                                                      | *Optional[str]*                                              | :heavy_minus_sign:                                           | Model to route to, in `provider/model` format.               |
| `display_name`                                               | *Optional[str]*                                              | :heavy_minus_sign:                                           | Optional display name for the model entry.                   |
| `weight`                                                     | *Optional[float]*                                            | :heavy_minus_sign:                                           | Optional weight for weighted routing. Defaults to 0.5.       |
| `integration_id`                                             | *Optional[str]*                                              | :heavy_minus_sign:                                           | Optional provider integration ID to route the model through. |