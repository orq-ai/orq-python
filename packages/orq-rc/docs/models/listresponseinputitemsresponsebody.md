# ListResponseInputItemsResponseBody

Input items retrieved successfully.


## Fields

| Field                                                          | Type                                                           | Required                                                       | Description                                                    |
| -------------------------------------------------------------- | -------------------------------------------------------------- | -------------------------------------------------------------- | -------------------------------------------------------------- |
| `data`                                                         | List[*Any*]                                                    | :heavy_check_mark:                                             | Input items on the current page.                               |
| `first_id`                                                     | *Nullable[str]*                                                | :heavy_check_mark:                                             | ID of the first item on the page. Null when the page is empty. |
| `has_more`                                                     | *bool*                                                         | :heavy_check_mark:                                             | Whether further items exist beyond this page.                  |
| `last_id`                                                      | *Nullable[str]*                                                | :heavy_check_mark:                                             | ID of the last item on the page. Null when the page is empty.  |
| `object`                                                       | *str*                                                          | :heavy_check_mark:                                             | Object type, always list.                                      |