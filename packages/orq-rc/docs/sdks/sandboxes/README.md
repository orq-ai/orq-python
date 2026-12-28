# Sandboxes

## Overview

### Available Operations

* [list](#list) - List sandboxes
* [create](#create) - Create sandbox
* [list_images](#list_images) - List sandbox images
* [get_limits](#get_limits) - Get sandbox limits
* [get](#get) - Get sandbox
* [delete](#delete) - Delete sandbox
* [update](#update) - Update sandbox
* [list_commands](#list_commands) - List command history
* [run_command](#run_command) - Run a command
* [get_command](#get_command) - Get command status and output
* [cancel_command](#cancel_command) - Cancel a command
* [read_file](#read_file) - Read a file
* [write_file_json](#write_file_json) - Write a file
* [write_file_raw](#write_file_raw) - Write a file
* [delete_file](#delete_file) - Delete a file or empty directory
* [list_files](#list_files) - List a directory
* [create_directory](#create_directory) - Create a directory
* [get_file_info](#get_file_info) - Get file details
* [resume](#resume) - Resume sandbox
* [stop](#stop) - Stop sandbox
* [get_usage](#get_usage) - Get sandbox usage

## list

List retained sandboxes in a project, newest ID first. Filters apply before pagination. Set include_summary to true to also count all retained sandboxes in the project by creation time and current state. The summary ignores row filters and pagination.

### Example Usage

<!-- UsageSnippet language="python" operationID="ListSandboxes" method="get" path="/v3/sandboxes" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.list(project_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `project_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `limit`                                                             | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `starting_after`                                                    | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `state`                                                             | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `id_prefix`                                                         | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `include_summary`                                                   | *Optional[bool]*                                                    | :heavy_minus_sign:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ListSandboxesResponse](../../models/listsandboxesresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## create

Create a sandbox with a project-approved image. Omit image_id for the project default. The image stays fixed across stops and resumes. Reuse the same API key, idempotency key and settings to return the same retained sandbox. Creation does not allocate compute.

### Example Usage

<!-- UsageSnippet language="python" operationID="CreateSandbox" method="post" path="/v3/sandboxes" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.create(project_id="<id>", idempotency_key="<value>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                               | Type                                                                                                                    | Required                                                                                                                | Description                                                                                                             |
| ----------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| `project_id`                                                                                                            | *str*                                                                                                                   | :heavy_check_mark:                                                                                                      | N/A                                                                                                                     |
| `idempotency_key`                                                                                                       | *str*                                                                                                                   | :heavy_check_mark:                                                                                                      | N/A                                                                                                                     |
| `idle_timeout_seconds`                                                                                                  | *Optional[int]*                                                                                                         | :heavy_minus_sign:                                                                                                      | Defaults to 300. Retention is set separately by the operator.                                                           |
| `image_id`                                                                                                              | *Optional[str]*                                                                                                         | :heavy_minus_sign:                                                                                                      | An ID from GET /v3/sandboxes/images for this project. Omit to use its default. Registry URLs and tags are not accepted. |
| `retries`                                                                                                               | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                        | :heavy_minus_sign:                                                                                                      | Configuration to override the default retry behavior of the client.                                                     |

### Response

**[models.Sandbox](../../models/sandbox.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## list_images

List the approved image IDs and resource limits for this project. Exactly one is the default. Listing images does not allocate compute.

### Example Usage

<!-- UsageSnippet language="python" operationID="ListSandboxImages" method="get" path="/v3/sandboxes/images" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.list_images(project_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `project_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ListSandboxImagesResponse](../../models/listsandboximagesresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## get_limits

Read the quotas and retention policy that apply to a project. This call does not allocate compute. List images for runtime capabilities.

### Example Usage

<!-- UsageSnippet language="python" operationID="GetSandboxLimits" method="get" path="/v3/sandboxes/limits" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.get_limits(project_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `project_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetSandboxLimitsResponse](../../models/getsandboxlimitsresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## get

Read sandbox state without waking it.

### Example Usage

<!-- UsageSnippet language="python" operationID="GetSandbox" method="get" path="/v3/sandboxes/{sandbox_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.get(sandbox_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `sandbox_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.Sandbox](../../models/sandbox.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## delete

Delete the sandbox and its checkpoints. A busy sandbox must finish or cancel its command first.

### Example Usage

<!-- UsageSnippet language="python" operationID="DeleteSandbox" method="delete" path="/v3/sandboxes/{sandbox_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.delete(sandbox_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `sandbox_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.DeleteSandboxResponse](../../models/deletesandboxresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## update

Change the idle timeout using the current sandbox revision.

### Example Usage

<!-- UsageSnippet language="python" operationID="UpdateSandbox" method="patch" path="/v3/sandboxes/{sandbox_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.update(sandbox_id="<id>", idle_timeout_seconds=586043, revision="<value>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `sandbox_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `idle_timeout_seconds`                                              | *int*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `revision`                                                          | *str*                                                               | :heavy_check_mark:                                                  | Use the revision from the latest sandbox response.                  |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.Sandbox](../../models/sandbox.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## list_commands

List recent commands without arguments or output, newest ID first.

### Example Usage

<!-- UsageSnippet language="python" operationID="ListSandboxCommands" method="get" path="/v3/sandboxes/{sandbox_id}/commands" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.list_commands(sandbox_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `sandbox_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `limit`                                                             | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `starting_after`                                                    | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ListSandboxCommandsResponse](../../models/listsandboxcommandsresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## run_command

Run one program with arguments in the workspace. A detached command continues after the request returns. Reuse the same API key, idempotency key and arguments for up to 24 hours to retrieve the result while the sandbox exists. If capacity was refused before dispatch, retry with the same key.

### Example Usage

<!-- UsageSnippet language="python" operationID="RunSandboxCommand" method="post" path="/v3/sandboxes/{sandbox_id}/commands" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.run_command(sandbox_id="<id>", idempotency_key="<value>", argv=[
        "<value 1>",
        "<value 2>",
        "<value 3>",
    ])

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                          | Type                                                                                                               | Required                                                                                                           | Description                                                                                                        |
| ------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------ |
| `sandbox_id`                                                                                                       | *str*                                                                                                              | :heavy_check_mark:                                                                                                 | N/A                                                                                                                |
| `idempotency_key`                                                                                                  | *str*                                                                                                              | :heavy_check_mark:                                                                                                 | N/A                                                                                                                |
| `argv`                                                                                                             | List[*str*]                                                                                                        | :heavy_check_mark:                                                                                                 | Program and arguments, up to 8 KiB per argument and 32 KiB total. No implicit shell.                               |
| `timeout_seconds`                                                                                                  | *Optional[int]*                                                                                                    | :heavy_minus_sign:                                                                                                 | Defaults to 30 seconds. Check max_command_seconds on the selected image. Use detached execution for long commands. |
| `detached`                                                                                                         | *Optional[bool]*                                                                                                   | :heavy_minus_sign:                                                                                                 | N/A                                                                                                                |
| `suspend_after`                                                                                                    | *Optional[bool]*                                                                                                   | :heavy_minus_sign:                                                                                                 | Start suspension as soon as the command finishes.                                                                  |
| `retries`                                                                                                          | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                   | :heavy_minus_sign:                                                                                                 | Configuration to override the default retry behavior of the client.                                                |

### Response

**[models.SandboxCommand](../../models/sandboxcommand.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## get_command

Read the status and bounded final output of a command for 24 hours.

### Example Usage

<!-- UsageSnippet language="python" operationID="GetSandboxCommand" method="get" path="/v3/sandboxes/{sandbox_id}/commands/{command_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.get_command(sandbox_id="<id>", command_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `sandbox_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `command_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.SandboxCommand](../../models/sandboxcommand.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## cancel_command

Request cancellation of a running command. Poll for the final outcome.

### Example Usage

<!-- UsageSnippet language="python" operationID="CancelSandboxCommand" method="delete" path="/v3/sandboxes/{sandbox_id}/commands/{command_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.cancel_command(sandbox_id="<id>", command_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `sandbox_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `command_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.SandboxCommand](../../models/sandboxcommand.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## read_file

Read a regular workspace file. JSON returns up to 1 MiB of Base64-encoded data after decoding. On compatible images, send Accept: application/octet-stream to receive up to 25 MiB as raw bytes.

### Example Usage

<!-- UsageSnippet language="python" operationID="ReadSandboxFile" method="get" path="/v3/sandboxes/{sandbox_id}/files" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.read_file(sandbox_id="<id>", path="/dev")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `sandbox_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `path`                                                              | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ReadSandboxFileResponse1](../../models/readsandboxfileresponse1.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## write_file_json

Atomically replace a workspace file. Send path and Base64 data in JSON up to 1 MiB decoded. On compatible images, put path in the query and send up to 25 MiB as application/octet-stream.

### Example Usage

<!-- UsageSnippet language="python" operationID="WriteSandboxFile_json" method="put" path="/v3/sandboxes/{sandbox_id}/files" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.write_file_json(sandbox_id="<id>", path="/Users", data="<value>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                               | Type                                                                                    | Required                                                                                | Description                                                                             |
| --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| `sandbox_id`                                                                            | *str*                                                                                   | :heavy_check_mark:                                                                      | N/A                                                                                     |
| `path`                                                                                  | *str*                                                                                   | :heavy_check_mark:                                                                      | Relative workspace path without parent segments.                                        |
| `data`                                                                                  | *str*                                                                                   | :heavy_check_mark:                                                                      | Base64-encoded contents, up to 1 MiB decoded. Use an empty string for a zero-byte file. |
| `path_param`                                                                            | *Optional[str]*                                                                         | :heavy_minus_sign:                                                                      | Required for binary transfers. For JSON, set path in the request body.                  |
| `retries`                                                                               | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                        | :heavy_minus_sign:                                                                      | Configuration to override the default retry behavior of the client.                     |

### Response

**[models.WriteSandboxFileJSONResponse](../../models/writesandboxfilejsonresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## write_file_raw

Atomically replace a workspace file. Send path and Base64 data in JSON up to 1 MiB decoded. On compatible images, put path in the query and send up to 25 MiB as application/octet-stream.

### Example Usage

<!-- UsageSnippet language="python" operationID="WriteSandboxFile_raw" method="put" path="/v3/sandboxes/{sandbox_id}/files" -->
```python
import io
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.write_file_raw(sandbox_id="<id>", request_body=io.BytesIO("{\"path\":\"/Users\",\"data\":\"<value>\"}".encode()))

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                              | Type                                                                   | Required                                                               | Description                                                            |
| ---------------------------------------------------------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| `sandbox_id`                                                           | *str*                                                                  | :heavy_check_mark:                                                     | N/A                                                                    |
| `request_body`                                                         | *Union[bytes, IO[bytes], io.IOBase]*                                   | :heavy_check_mark:                                                     | N/A                                                                    |
| `path`                                                                 | *Optional[str]*                                                        | :heavy_minus_sign:                                                     | Required for binary transfers. For JSON, set path in the request body. |
| `retries`                                                              | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)       | :heavy_minus_sign:                                                     | Configuration to override the default retry behavior of the client.    |

### Response

**[models.WriteSandboxFileRawResponse](../../models/writesandboxfilerawresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## delete_file

Delete a regular file or empty directory. Missing paths are accepted.

### Example Usage

<!-- UsageSnippet language="python" operationID="DeleteSandboxFile" method="delete" path="/v3/sandboxes/{sandbox_id}/files" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.delete_file(sandbox_id="<id>", path="/usr/libexec")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `sandbox_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `path`                                                              | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.DeleteSandboxFileResponse](../../models/deletesandboxfileresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## list_files

List a directory of up to 1000 entries in name order. Omit the path to list the workspace root.

### Example Usage

<!-- UsageSnippet language="python" operationID="ListSandboxFiles" method="get" path="/v3/sandboxes/{sandbox_id}/files/list" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.list_files(sandbox_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `sandbox_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `path`                                                              | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ListSandboxFilesResponse](../../models/listsandboxfilesresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## create_directory

Create a workspace directory and its parents.

### Example Usage

<!-- UsageSnippet language="python" operationID="CreateSandboxDirectory" method="post" path="/v3/sandboxes/{sandbox_id}/files/mkdir" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.create_directory(sandbox_id="<id>", path="/var/mail")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `sandbox_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `path`                                                              | *str*                                                               | :heavy_check_mark:                                                  | Relative workspace path without parent segments.                    |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.SandboxFileInfo](../../models/sandboxfileinfo.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## get_file_info

Inspect a regular file or directory inside the workspace.

### Example Usage

<!-- UsageSnippet language="python" operationID="GetSandboxFileInfo" method="get" path="/v3/sandboxes/{sandbox_id}/files/stat" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.get_file_info(sandbox_id="<id>", path="/usr/bin")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `sandbox_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `path`                                                              | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.SandboxFileInfo](../../models/sandboxfileinfo.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## resume

Activate the sandbox, restoring files if previously suspended. Commands and file operations also activate on demand.

### Example Usage

<!-- UsageSnippet language="python" operationID="ResumeSandbox" method="post" path="/v3/sandboxes/{sandbox_id}/resume" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.resume(sandbox_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `sandbox_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.Sandbox](../../models/sandbox.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## stop

Suspend after confirming a durable workspace checkpoint. Running processes end.

### Example Usage

<!-- UsageSnippet language="python" operationID="StopSandbox" method="post" path="/v3/sandboxes/{sandbox_id}/stops" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.stop(sandbox_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `sandbox_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.Sandbox](../../models/sandbox.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## get_usage

Read cumulative reserved time and measured command usage.

### Example Usage

<!-- UsageSnippet language="python" operationID="GetSandboxUsage" method="get" path="/v3/sandboxes/{sandbox_id}/usage" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.sandboxes.get_usage(sandbox_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `sandbox_id`                                                        | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetSandboxUsageResponse](../../models/getsandboxusageresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |