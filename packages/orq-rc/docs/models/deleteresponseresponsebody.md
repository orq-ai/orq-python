# DeleteResponseResponseBody

Response deleted successfully.


## Fields

| Field                                                            | Type                                                             | Required                                                         | Description                                                      |
| ---------------------------------------------------------------- | ---------------------------------------------------------------- | ---------------------------------------------------------------- | ---------------------------------------------------------------- |
| `deleted`                                                        | *bool*                                                           | :heavy_check_mark:                                               | Always true when the response was deleted.                       |
| `id`                                                             | *str*                                                            | :heavy_check_mark:                                               | The ID of the deleted response.                                  |
| `object`                                                         | [models.DeleteResponseObject](../models/deleteresponseobject.md) | :heavy_check_mark:                                               | Always "response.deleted".                                       |