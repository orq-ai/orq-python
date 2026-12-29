# AnnotationDefinitions

## Overview

### Available Operations

* [list](#list) - List annotation definitions
* [create](#create) - Create an annotation definition
* [get](#get) - Retrieve an annotation definition
* [delete](#delete) - Delete an annotation definition
* [update](#update) - Update an annotation definition

## list

List annotation definitions in the workspace, ordered by display name.

### Example Usage

<!-- UsageSnippet language="python" operationID="AnnotationsList" method="get" path="/v2/annotations" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.annotation_definitions.list()

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                | Type                                                                                     | Required                                                                                 | Description                                                                              |
| ---------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| `project_id`                                                                             | *Optional[str]*                                                                          | :heavy_minus_sign:                                                                       | Return only definitions assigned to this project (excludes workspace-level definitions). |
| `retries`                                                                                | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                         | :heavy_minus_sign:                                                                       | Configuration to override the default retry behavior of the client.                      |

### Response

**[List[models.AnnotationDefinition]](../../models/.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401, 403               | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## create

Create an annotation definition in the workspace.

### Example Usage

<!-- UsageSnippet language="python" operationID="AnnotationsCreate" method="post" path="/v2/annotations" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.annotation_definitions.create(id="<id>", type_="range", display_name="Valentin56", description="than swat what profuse outside searchingly huzzah")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                                                                               | Type                                                                                                                                                                                                                                                                    | Required                                                                                                                                                                                                                                                                | Description                                                                                                                                                                                                                                                             |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `id`                                                                                                                                                                                                                                                                    | *str*                                                                                                                                                                                                                                                                   | :heavy_check_mark:                                                                                                                                                                                                                                                      | A ULID you generate for the definition.                                                                                                                                                                                                                                 |
| `type_`                                                                                                                                                                                                                                                                 | [models.CreateAnnotationDefinitionRequestType](../../models/createannotationdefinitionrequesttype.md)                                                                                                                                                                   | :heavy_check_mark:                                                                                                                                                                                                                                                      | One of `range`, `single_select`, `multi_select`, `correction`, `boolean` or `text`.                                                                                                                                                                                     |
| `display_name`                                                                                                                                                                                                                                                          | *str*                                                                                                                                                                                                                                                                   | :heavy_check_mark:                                                                                                                                                                                                                                                      | N/A                                                                                                                                                                                                                                                                     |
| `description`                                                                                                                                                                                                                                                           | *str*                                                                                                                                                                                                                                                                   | :heavy_check_mark:                                                                                                                                                                                                                                                      | N/A                                                                                                                                                                                                                                                                     |
| `key`                                                                                                                                                                                                                                                                   | *Optional[str]*                                                                                                                                                                                                                                                         | :heavy_minus_sign:                                                                                                                                                                                                                                                      | Unique within the project, ignoring case. A definition without a project shares its key with every project. Generated as orq_ followed by 10 lowercase ULID characters when omitted. Any ASCII letters, numbers and symbols are allowed, except spaces and slashes (/). |
| `project_id`                                                                                                                                                                                                                                                            | *Optional[str]*                                                                                                                                                                                                                                                         | :heavy_minus_sign:                                                                                                                                                                                                                                                      | Defaults to the project of the API key when the key is limited to one project. Required when the caller is restricted to multiple projects.                                                                                                                             |
| `config`                                                                                                                                                                                                                                                                | [Optional[models.AnnotationDefinitionRangeConfig]](../../models/annotationdefinitionrangeconfig.md)                                                                                                                                                                     | :heavy_minus_sign:                                                                                                                                                                                                                                                      | N/A                                                                                                                                                                                                                                                                     |
| `options`                                                                                                                                                                                                                                                               | List[[models.AnnotationDefinitionSelectOptionInput](../../models/annotationdefinitionselectoptioninput.md)]                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                                                                                                      | N/A                                                                                                                                                                                                                                                                     |
| `retries`                                                                                                                                                                                                                                                               | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                                                        | :heavy_minus_sign:                                                                                                                                                                                                                                                      | Configuration to override the default retry behavior of the client.                                                                                                                                                                                                     |

### Response

**[models.AnnotationDefinition](../../models/annotationdefinition.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 400, 401, 403, 409     | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## get

Retrieve one annotation definition by id.

### Example Usage

<!-- UsageSnippet language="python" operationID="AnnotationsGet" method="get" path="/v2/annotations/{id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.annotation_definitions.get(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.AnnotationDefinition](../../models/annotationdefinition.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 400, 401, 403, 404     | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## delete

Delete an annotation definition by id. Answers 200 with deletedCount 0 when nothing matched.

### Example Usage

<!-- UsageSnippet language="python" operationID="AnnotationsDelete" method="delete" path="/v2/annotations/{id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.annotation_definitions.delete(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | N/A                                                                 |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.DeleteAnnotationDefinitionResponse](../../models/deleteannotationdefinitionresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 400, 401, 403          | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## update

Update an annotation definition. Send `type`, `display_name` and `description` on every call, `config` when `type` is `range`, and `options` when `type` is `single_select` or `multi_select`. Omitting `key` or `project_id` keeps its stored value.

### Example Usage

<!-- UsageSnippet language="python" operationID="AnnotationsUpdate" method="patch" path="/v2/annotations/{id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.annotation_definitions.update(id="<id>", type_="range", display_name="Delia.Stoltenberg", description="inasmuch instead glow uh-huh beyond schlep fashion lest")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                        | Type                                                                                                                             | Required                                                                                                                         | Description                                                                                                                      |
| -------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `id`                                                                                                                             | *str*                                                                                                                            | :heavy_check_mark:                                                                                                               | N/A                                                                                                                              |
| `type_`                                                                                                                          | [models.UpdateAnnotationDefinitionRequestType](../../models/updateannotationdefinitionrequesttype.md)                            | :heavy_check_mark:                                                                                                               | One of `range`, `single_select`, `multi_select`, `correction`, `boolean` or `text`.                                              |
| `display_name`                                                                                                                   | *str*                                                                                                                            | :heavy_check_mark:                                                                                                               | N/A                                                                                                                              |
| `description`                                                                                                                    | *str*                                                                                                                            | :heavy_check_mark:                                                                                                               | N/A                                                                                                                              |
| `key`                                                                                                                            | *Optional[str]*                                                                                                                  | :heavy_minus_sign:                                                                                                               | A changed key follows the same rules as on create. A key saved before those rules keeps working as long as you do not change it. |
| `project_id`                                                                                                                     | *Optional[str]*                                                                                                                  | :heavy_minus_sign:                                                                                                               | N/A                                                                                                                              |
| `config`                                                                                                                         | [Optional[models.AnnotationDefinitionRangeConfig]](../../models/annotationdefinitionrangeconfig.md)                              | :heavy_minus_sign:                                                                                                               | N/A                                                                                                                              |
| `options`                                                                                                                        | List[[models.AnnotationDefinitionSelectOptionInput](../../models/annotationdefinitionselectoptioninput.md)]                      | :heavy_minus_sign:                                                                                                               | N/A                                                                                                                              |
| `retries`                                                                                                                        | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                 | :heavy_minus_sign:                                                                                                               | Configuration to override the default retry behavior of the client.                                                              |

### Response

**[models.AnnotationDefinition](../../models/annotationdefinition.md)**

### Errors

| Error Type              | Status Code             | Content Type            |
| ----------------------- | ----------------------- | ----------------------- |
| models.ErrorResponse    | 400, 401, 403, 404, 409 | application/json        |
| models.APIDefaultError  | 4XX, 5XX                | \*/\*                   |