# UpdateMcpGatewayPolicyRequest


## Fields

| Field                                                                          | Type                                                                           | Required                                                                       | Description                                                                    |
| ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ |
| `display_name`                                                                 | *Optional[str]*                                                                | :heavy_minus_sign:                                                             | Name of the policy.                                                            |
| `description`                                                                  | *Optional[str]*                                                                | :heavy_minus_sign:                                                             | Note about what the policy is for.                                             |
| `action`                                                                       | [Optional[models.McpGatewayPolicyAction]](../models/mcpgatewaypolicyaction.md) | :heavy_minus_sign:                                                             | N/A                                                                            |
| `condition`                                                                    | *Optional[str]*                                                                | :heavy_minus_sign:                                                             | Replaces the condition. It must compile and return a boolean.                  |