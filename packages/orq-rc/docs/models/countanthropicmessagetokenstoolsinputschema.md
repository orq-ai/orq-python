# CountAnthropicMessageTokensToolsInputSchema

JSON Schema describing the tool arguments.


## Fields

| Field                         | Type                          | Required                      | Description                   |
| ----------------------------- | ----------------------------- | ----------------------------- | ----------------------------- |
| `properties`                  | Dict[str, *Any*]              | :heavy_minus_sign:            | Argument schema by name.      |
| `required`                    | List[*str*]                   | :heavy_minus_sign:            | N/A                           |
| `type`                        | *Optional[str]*               | :heavy_minus_sign:            | Schema type, normally object. |
| `__pydantic_extra__`          | Dict[str, *Any*]              | :heavy_minus_sign:            | N/A                           |