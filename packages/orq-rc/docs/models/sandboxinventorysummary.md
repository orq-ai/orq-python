# SandboxInventorySummary


## Fields

| Field                                                                      | Type                                                                       | Required                                                                   | Description                                                                |
| -------------------------------------------------------------------------- | -------------------------------------------------------------------------- | -------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| `bucket_hours`                                                             | *int*                                                                      | :heavy_check_mark:                                                         | Width of each UTC creation time bucket in hours.                           |
| `buckets`                                                                  | List[[models.SandboxInventoryBucket](../models/sandboxinventorybucket.md)] | :heavy_check_mark:                                                         | Nonempty buckets of retained sandboxes by creation time and current state. |