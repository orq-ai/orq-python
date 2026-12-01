# CreateAnthropicMessage2CacheControl

Prompt-cache marker. Placed on the last block whose prefix should be cached.


## Fields

| Field                                                                                  | Type                                                                                   | Required                                                                               | Description                                                                            |
| -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| `ttl`                                                                                  | [Optional[models.CreateAnthropicMessage2TTL]](../models/createanthropicmessage2ttl.md) | :heavy_minus_sign:                                                                     | Cache lifetime. Defaults to 5m.                                                        |
| `type`                                                                                 | [models.CreateAnthropicMessage2Type](../models/createanthropicmessage2type.md)         | :heavy_check_mark:                                                                     | Cache control type.                                                                    |