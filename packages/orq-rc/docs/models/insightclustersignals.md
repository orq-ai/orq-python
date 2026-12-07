# InsightClusterSignals


## Fields

| Field                                                                     | Type                                                                      | Required                                                                  | Description                                                               |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| `cluster_id`                                                              | *Optional[str]*                                                           | :heavy_minus_sign:                                                        | N/A                                                                       |
| `dimension`                                                               | [Optional[models.InsightDimension]](../models/insightdimension.md)        | :heavy_minus_sign:                                                        | N/A                                                                       |
| `signals`                                                                 | [Optional[models.InsightSignalStats]](../models/insightsignalstats.md)    | :heavy_minus_sign:                                                        | Deterministic trace signals aggregated over conversations. Rates are 0-1. |