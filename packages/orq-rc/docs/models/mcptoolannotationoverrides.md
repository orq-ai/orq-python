# McpToolAnnotationOverrides

Hints that replace the ones claimed by the upstream server; an omitted hint keeps the upstream value.


## Fields

| Field                                                        | Type                                                         | Required                                                     | Description                                                  |
| ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| `read_only`                                                  | *Optional[bool]*                                             | :heavy_minus_sign:                                           | The tool does not modify state.                              |
| `destructive`                                                | *Optional[bool]*                                             | :heavy_minus_sign:                                           | The tool can perform destructive updates.                    |
| `idempotent`                                                 | *Optional[bool]*                                             | :heavy_minus_sign:                                           | Repeated calls with the same arguments have no extra effect. |
| `open_world`                                                 | *Optional[bool]*                                             | :heavy_minus_sign:                                           | The tool reaches systems outside its own domain.             |