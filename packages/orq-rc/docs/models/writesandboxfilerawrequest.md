# WriteSandboxFileRawRequest


## Fields

| Field                                                                  | Type                                                                   | Required                                                               | Description                                                            |
| ---------------------------------------------------------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| `sandbox_id`                                                           | *str*                                                                  | :heavy_check_mark:                                                     | N/A                                                                    |
| `path`                                                                 | *Optional[str]*                                                        | :heavy_minus_sign:                                                     | Required for binary transfers. For JSON, set path in the request body. |
| `request_body`                                                         | *Union[bytes, IO[bytes], io.IOBase]*                                   | :heavy_check_mark:                                                     | N/A                                                                    |