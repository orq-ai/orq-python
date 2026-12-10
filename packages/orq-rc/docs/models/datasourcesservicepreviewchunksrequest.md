# DatasourcesServicePreviewChunksRequest


## Fields

| Field                                                                                | Type                                                                                 | Required                                                                             | Description                                                                          |
| ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| `file_id`                                                                            | *str*                                                                                | :heavy_check_mark:                                                                   | The `file_id` of a file in the Files API (`/v2/files`).                              |
| `chunking_options`                                                                   | [Optional[models.DatasourceChunkingOptions]](../models/datasourcechunkingoptions.md) | :heavy_minus_sign:                                                                   | N/A                                                                                  |