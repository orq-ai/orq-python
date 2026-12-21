# WriteSandboxFileRequest


## Fields

| Field                                                                                   | Type                                                                                    | Required                                                                                | Description                                                                             |
| --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| `path`                                                                                  | *str*                                                                                   | :heavy_check_mark:                                                                      | Relative workspace path without parent segments.                                        |
| `data`                                                                                  | *str*                                                                                   | :heavy_check_mark:                                                                      | Base64-encoded contents, up to 1 MiB decoded. Use an empty string for a zero-byte file. |