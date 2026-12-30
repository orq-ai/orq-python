# WriteSandboxCommandInputRequest


## Fields

| Field                                                            | Type                                                             | Required                                                         | Description                                                      |
| ---------------------------------------------------------------- | ---------------------------------------------------------------- | ---------------------------------------------------------------- | ---------------------------------------------------------------- |
| `sequence`                                                       | *int*                                                            | :heavy_check_mark:                                               | Start at zero and use next_sequence after each accepted write.   |
| `data`                                                           | *Optional[str]*                                                  | :heavy_minus_sign:                                               | Base64 input, up to 16 KiB decoded. Required unless eof is true. |
| `eof`                                                            | *Optional[bool]*                                                 | :heavy_minus_sign:                                               | Close stdin after the final bytes.                               |