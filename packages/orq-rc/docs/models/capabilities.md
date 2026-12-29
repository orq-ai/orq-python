# Capabilities

Capabilities the server advertised in the last sync. When they depend on the caller's credentials or variables, only the sync response includes them.


## Fields

| Field                                                                          | Type                                                                           | Required                                                                       | Description                                                                    |
| ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ |
| `tools`                                                                        | *Optional[bool]*                                                               | :heavy_minus_sign:                                                             | Whether the server offers tools.                                               |
| `resources`                                                                    | *Optional[bool]*                                                               | :heavy_minus_sign:                                                             | Whether the server offers resources.                                           |
| `prompts`                                                                      | *Optional[bool]*                                                               | :heavy_minus_sign:                                                             | Whether the server offers prompts.                                             |
| `completions`                                                                  | *Optional[bool]*                                                               | :heavy_minus_sign:                                                             | Whether the server suggests values for prompt and resource template arguments. |