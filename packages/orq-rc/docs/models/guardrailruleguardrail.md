# GuardrailRuleGuardrail


## Fields

| Field                                                  | Type                                                   | Required                                               | Description                                            |
| ------------------------------------------------------ | ------------------------------------------------------ | ------------------------------------------------------ | ------------------------------------------------------ |
| `id`                                                   | *str*                                                  | :heavy_check_mark:                                     | N/A                                                    |
| `execute_on`                                           | [models.ExecuteOn](../models/executeon.md)             | :heavy_check_mark:                                     | When the guardrail runs: `input`, `output`, or `both`. |
| `sample_rate`                                          | *Optional[float]*                                      | :heavy_minus_sign:                                     | N/A                                                    |
| `is_guardrail`                                         | *Optional[bool]*                                       | :heavy_minus_sign:                                     | N/A                                                    |
| `options`                                              | [Optional[models.Options]](../models/options.md)       | :heavy_minus_sign:                                     | N/A                                                    |