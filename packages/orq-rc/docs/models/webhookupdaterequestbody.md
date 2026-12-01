# WebhookUpdateRequestBody

Fields to update: `url`, `content_type`, `display_name`, `secret`, `enabled`, and `events`. Omitted fields are unchanged. `events` replaces the stored subscription list. Unknown fields are ignored.


## Fields

| Field              | Type               | Required           | Description        |
| ------------------ | ------------------ | ------------------ | ------------------ |
| `url`              | *Optional[str]*    | :heavy_minus_sign: | N/A                |
| `content_type`     | *Optional[str]*    | :heavy_minus_sign: | N/A                |
| `display_name`     | *Optional[str]*    | :heavy_minus_sign: | N/A                |
| `secret`           | *Optional[str]*    | :heavy_minus_sign: | N/A                |
| `enabled`          | *Optional[bool]*   | :heavy_minus_sign: | N/A                |
| `events`           | List[*str*]        | :heavy_minus_sign: | N/A                |