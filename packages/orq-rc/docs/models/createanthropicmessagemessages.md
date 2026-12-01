# CreateAnthropicMessageMessages


## Fields

| Field                                                                              | Type                                                                               | Required                                                                           | Description                                                                        |
| ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| `content`                                                                          | [models.CreateAnthropicMessageContent](../models/createanthropicmessagecontent.md) | :heavy_check_mark:                                                                 | Message content: a string, or an array of content blocks.                          |
| `role`                                                                             | [models.CreateAnthropicMessageRole](../models/createanthropicmessagerole.md)       | :heavy_check_mark:                                                                 | Author of the message. Consecutive turns with the same role are combined.          |