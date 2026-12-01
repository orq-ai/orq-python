# CountAnthropicMessageTokensMessages


## Fields

| Field                                                                                        | Type                                                                                         | Required                                                                                     | Description                                                                                  |
| -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| `content`                                                                                    | [models.CountAnthropicMessageTokensContent](../models/countanthropicmessagetokenscontent.md) | :heavy_check_mark:                                                                           | Message content: a string, or an array of content blocks.                                    |
| `role`                                                                                       | [models.CountAnthropicMessageTokensRole](../models/countanthropicmessagetokensrole.md)       | :heavy_check_mark:                                                                           | Author of the message. Consecutive turns with the same role are combined.                    |