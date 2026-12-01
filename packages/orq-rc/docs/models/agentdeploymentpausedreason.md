# AgentDeploymentPausedReason


## Fields

| Field                                                                              | Type                                                                               | Required                                                                           | Description                                                                        |
| ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| `type`                                                                             | [Optional[models.AgentDeploymentPauseType]](../models/agentdeploymentpausetype.md) | :heavy_minus_sign:                                                                 | N/A                                                                                |
| `error`                                                                            | [OptionalNullable[models.AgentDeploymentError]](../models/agentdeploymenterror.md) | :heavy_minus_sign:                                                                 | Null unless the deployment was paused by a failure.                                |
| `at`                                                                               | [date](https://docs.python.org/3/library/datetime.html#date-objects)               | :heavy_minus_sign:                                                                 | N/A                                                                                |