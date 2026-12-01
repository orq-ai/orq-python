# CreateAnthropicMessage2AnthropicCacheControl

Prompt-cache marker. Placed on the last block whose prefix should be cached.


## Fields

| Field                                                                                                          | Type                                                                                                           | Required                                                                                                       | Description                                                                                                    |
| -------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| `ttl`                                                                                                          | [Optional[models.CreateAnthropicMessage2AnthropicTTL]](../models/createanthropicmessage2anthropicttl.md)       | :heavy_minus_sign:                                                                                             | Cache lifetime. Defaults to 5m.                                                                                |
| `type`                                                                                                         | [models.CreateAnthropicMessage2AnthropicRequestType](../models/createanthropicmessage2anthropicrequesttype.md) | :heavy_check_mark:                                                                                             | Cache control type.                                                                                            |