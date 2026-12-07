# TraceFilter


## Fields

| Field                                                                       | Type                                                                        | Required                                                                    | Description                                                                 |
| --------------------------------------------------------------------------- | --------------------------------------------------------------------------- | --------------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| `field`                                                                     | *Optional[str]*                                                             | :heavy_minus_sign:                                                          | Field name, up to 128 characters of letters, digits, and _ . : - .          |
| `op`                                                                        | *Optional[str]*                                                             | :heavy_minus_sign:                                                          | N/A                                                                         |
| `values`                                                                    | List[*str*]                                                                 | :heavy_minus_sign:                                                          | Values to compare against. Up to 100 entries of up to 4096 characters each. |