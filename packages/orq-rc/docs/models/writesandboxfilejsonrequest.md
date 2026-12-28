# WriteSandboxFileJSONRequest


## Fields

| Field                                                                  | Type                                                                   | Required                                                               | Description                                                            |
| ---------------------------------------------------------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| `sandbox_id`                                                           | *str*                                                                  | :heavy_check_mark:                                                     | N/A                                                                    |
| `path_param`                                                           | *Optional[str]*                                                        | :heavy_minus_sign:                                                     | Required for binary transfers. For JSON, set path in the request body. |
| `write_sandbox_file_request`                                           | [models.WriteSandboxFileRequest](../models/writesandboxfilerequest.md) | :heavy_check_mark:                                                     | N/A                                                                    |