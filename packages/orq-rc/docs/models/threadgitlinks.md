# ThreadGitLinks


## Fields

| Field                                        | Type                                         | Required                                     | Description                                  |
| -------------------------------------------- | -------------------------------------------- | -------------------------------------------- | -------------------------------------------- |
| `commits`                                    | *int*                                        | :heavy_check_mark:                           | Distinct commits, merge commits included.    |
| `merges`                                     | *int*                                        | :heavy_check_mark:                           | Distinct merge commits.                      |
| `pushes`                                     | *int*                                        | :heavy_check_mark:                           | Distinct branches pushed.                    |
| `pull_requests`                              | *int*                                        | :heavy_check_mark:                           | Distinct pull requests opened or referenced. |
| `tickets`                                    | *int*                                        | :heavy_check_mark:                           | Distinct tickets referenced.                 |
| `pull_request_urls`                          | List[*str*]                                  | :heavy_minus_sign:                           | Up to five pull request URLs, newest first.  |