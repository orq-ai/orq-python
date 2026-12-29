# AnnotationDefinitionSelectOption


## Fields

| Field                                       | Type                                        | Required                                    | Description                                 |
| ------------------------------------------- | ------------------------------------------- | ------------------------------------------- | ------------------------------------------- |
| `id`                                        | *str*                                       | :heavy_check_mark:                          | Option identifier.                          |
| `value`                                     | *str*                                       | :heavy_check_mark:                          | N/A                                         |
| `sentiment`                                 | [models.Sentiment](../models/sentiment.md)  | :heavy_check_mark:                          | One of `neutral`, `positive` or `negative`. |
| `description`                               | *str*                                       | :heavy_check_mark:                          | N/A                                         |
| `icon`                                      | [models.Icon](../models/icon.md)            | :heavy_check_mark:                          | Icon derived from `sentiment`.              |