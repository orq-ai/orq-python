# PublicAnthropicCacheControl


## Fields

| Field                                                                                  | Type                                                                                   | Required                                                                               | Description                                                                            |
| -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| `ttl`                                                                                  | [Optional[models.TTL]](../models/ttl.md)                                               | :heavy_minus_sign:                                                                     | Cache lifetime. Defaults to 5m.                                                        |
| `type`                                                                                 | [models.PublicAnthropicCacheControlType](../models/publicanthropiccachecontroltype.md) | :heavy_check_mark:                                                                     | Cache control type.                                                                    |