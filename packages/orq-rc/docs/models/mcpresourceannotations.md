# McpResourceAnnotations

Upstream annotations shared by resource and resource template descriptors.


## Fields

| Field                                                                            | Type                                                                             | Required                                                                         | Description                                                                      |
| -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| `audience`                                                                       | List[*str*]                                                                      | :heavy_minus_sign:                                                               | Who the resource is for: `user`, `assistant` or both.                            |
| `last_modified`                                                                  | *Optional[str]*                                                                  | :heavy_minus_sign:                                                               | Time of the last change to the resource, in ISO 8601 format.                     |
| `priority`                                                                       | *Optional[float]*                                                                | :heavy_minus_sign:                                                               | Importance of the resource, from 0 to 1. Omitted when the server sent none or 0. |