# ToolsServerTool

A tool Anthropic runs, such as a web search. Identified by its versioned type.


## Fields

| Field                                                        | Type                                                         | Required                                                     | Description                                                  |
| ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| `type`                                                       | *str*                                                        | :heavy_check_mark:                                           | Versioned server tool type, for example web_search_20250305. |
| `__pydantic_extra__`                                         | Dict[str, *Any*]                                             | :heavy_minus_sign:                                           | N/A                                                          |