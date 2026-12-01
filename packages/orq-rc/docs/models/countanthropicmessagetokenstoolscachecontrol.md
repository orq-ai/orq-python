# CountAnthropicMessageTokensToolsCacheControl

Prompt-cache marker. Placed on the last block whose prefix should be cached.


## Fields

| Field                                                                                                    | Type                                                                                                     | Required                                                                                                 | Description                                                                                              |
| -------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| `ttl`                                                                                                    | [Optional[models.CountAnthropicMessageTokensToolsTTL]](../models/countanthropicmessagetokenstoolsttl.md) | :heavy_minus_sign:                                                                                       | Cache lifetime. Defaults to 5m.                                                                          |
| `type`                                                                                                   | [models.CountAnthropicMessageTokensToolsType](../models/countanthropicmessagetokenstoolstype.md)         | :heavy_check_mark:                                                                                       | Cache control type.                                                                                      |