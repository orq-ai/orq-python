# CountAnthropicMessageTokens2CacheControl

Prompt-cache marker. Placed on the last block whose prefix should be cached.


## Fields

| Field                                                                                            | Type                                                                                             | Required                                                                                         | Description                                                                                      |
| ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------ |
| `ttl`                                                                                            | [Optional[models.CountAnthropicMessageTokens2TTL]](../models/countanthropicmessagetokens2ttl.md) | :heavy_minus_sign:                                                                               | Cache lifetime. Defaults to 5m.                                                                  |
| `type`                                                                                           | [models.CountAnthropicMessageTokens2Type](../models/countanthropicmessagetokens2type.md)         | :heavy_check_mark:                                                                               | Cache control type.                                                                              |