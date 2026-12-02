# RequestBodyAuth

How the request authenticates. The token is sent as the `Authorization: Bearer` header, so `headers` must not set `Authorization`.


## Fields

| Field                                                                                                        | Type                                                                                                         | Required                                                                                                     | Description                                                                                                  |
| ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------ |
| `type`                                                                                                       | [models.CreateToolRequestBodyToolsRequest3HTTPType](../models/createtoolrequestbodytoolsrequest3httptype.md) | :heavy_check_mark:                                                                                           | Authenticate with a token from an outbound workload federation connection.                                   |
| `outbound_connection_id`                                                                                     | *str*                                                                                                        | :heavy_check_mark:                                                                                           | The ID of the outbound federation connection that issues the bearer token.                                   |