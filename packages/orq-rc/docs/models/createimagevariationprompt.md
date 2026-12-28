# ~~CreateImageVariationPrompt~~

Deprecated. Existing Prompts and the Prompt API continue to work. Use [Agents](https://docs.orq.ai/ai-studio/ai-engineering/build-agents.md) for new work.

> :warning: **DEPRECATED**: This will be removed in a future release, please migrate away from it as soon as possible.


## Fields

| Field                                                                          | Type                                                                           | Required                                                                       | Description                                                                    | Example                                                                        |
| ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ |
| `id`                                                                           | *str*                                                                          | :heavy_check_mark:                                                             | Unique identifier of the prompt to use                                         | prompt_01ARZ3NDEKTSV4RRFFQ69G5FAV                                              |
| `version`                                                                      | [models.CreateImageVariationVersion](../models/createimagevariationversion.md) | :heavy_check_mark:                                                             | Version of the prompt to use (currently only "latest" supported)               | latest                                                                         |