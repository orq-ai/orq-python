# ContentText

Text the model produced.


## Fields

| Field                                                                                      | Type                                                                                       | Required                                                                                   | Description                                                                                |
| ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| `citations`                                                                                | Dict[str, *Any*]                                                                           | :heavy_minus_sign:                                                                         | Source citations, when the model cited documents.                                          |
| `text`                                                                                     | *str*                                                                                      | :heavy_check_mark:                                                                         | Generated text.                                                                            |
| `type`                                                                                     | [models.CreateAnthropicMessageContentType](../models/createanthropicmessagecontenttype.md) | :heavy_check_mark:                                                                         | Block type.                                                                                |