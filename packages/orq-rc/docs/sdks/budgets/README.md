# Budgets

## Overview

### Available Operations

* [list](#list) - List budgets
* [create](#create) - Create a new budget
* [get](#get) - Retrieve a budget
* [delete](#delete) - Delete a budget
* [update](#update) - Update a budget
* [reset_consumption](#reset_consumption) - Reset budget consumption

## list

Returns budgets visible to the current workspace, ordered by most recently updated with the newest first. Supports filtering by scope kind, scope target id, period, and active state, plus an optional free-text query that matches scope target names and ids. Requires a Management Key with the Budgets permission; project-scoped API keys cannot manage budgets.

### Example Usage

<!-- UsageSnippet language="python" operationID="BudgetList" method="get" path="/v2/budgets" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.budgets.list()

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                  | Type                                                                                                                       | Required                                                                                                                   | Description                                                                                                                |
| -------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| `limit`                                                                                                                    | *Optional[int]*                                                                                                            | :heavy_minus_sign:                                                                                                         | Page size, 1–200. Unset uses the server default (25).                                                                      |
| `starting_after`                                                                                                           | *Optional[str]*                                                                                                            | :heavy_minus_sign:                                                                                                         | Cursor for forward pagination. Set to the `budget_id` of the last<br/> item from the previous page.                        |
| `ending_before`                                                                                                            | *Optional[str]*                                                                                                            | :heavy_minus_sign:                                                                                                         | Cursor for backward pagination. Set to the `budget_id` of the<br/> first item from the previous page.                      |
| `scope_kind`                                                                                                               | List[[models.BudgetScopeKind](../../models/budgetscopekind.md)]                                                            | :heavy_minus_sign:                                                                                                         | Optional filter: only return budgets whose scope kind matches one<br/> of the listed values. Empty means no scope-kind filter. |
| `scope_target_id`                                                                                                          | *Optional[str]*                                                                                                            | :heavy_minus_sign:                                                                                                         | Optional filter: only return budgets whose scope target id matches.                                                        |
| `is_active`                                                                                                                | *Optional[bool]*                                                                                                           | :heavy_minus_sign:                                                                                                         | Optional filter: only return budgets with this active state.                                                               |
| `period`                                                                                                                   | List[[models.BudgetPeriod](../../models/budgetperiod.md)]                                                                  | :heavy_minus_sign:                                                                                                         | Optional filter: only return budgets whose limits.period matches<br/> one of the listed values. Empty means no period filter. |
| `query`                                                                                                                    | *Optional[str]*                                                                                                            | :heavy_minus_sign:                                                                                                         | Optional free-text query matched against a budget's scope target<br/> name and id.                                         |
| `sort_by`                                                                                                                  | [Optional[models.BudgetSortField]](../../models/budgetsortfield.md)                                                        | :heavy_minus_sign:                                                                                                         | Field used to order the list. Unset orders by most-recently-updated.                                                       |
| `is_profile`                                                                                                               | *Optional[bool]*                                                                                                           | :heavy_minus_sign:                                                                                                         | True lists budget profiles, false lists individual/workspace/custom budgets.                                               |
| `retries`                                                                                                                  | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                           | :heavy_minus_sign:                                                                                                         | Configuration to override the default retry behavior of the client.                                                        |

### Response

**[models.ListBudgetsResponse](../../models/listbudgetsresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## create

Creates a new budget in the workspace. Set either one scope variant (workspace / project / identity / api_key / provider / model / factory_scope / category), or `match` for a dynamic budget, but not both. A category default applies independently to every entity of that category, including future entities; active individual budgets override the default. Category defaults do not support the one-time period. At least one of `limits.amount`, `limits.token_limit`, or `rate_limit.requests_per_minute` MUST be provided. Uniqueness is enforced across (workspace_id, scope_kind, scope_target_id). Requires a Management Key with the Budgets permission; project-scoped API keys cannot manage budgets.

### Example Usage

<!-- UsageSnippet language="python" operationID="BudgetCreate" method="post" path="/v2/budgets" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.budgets.create()

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                         | Type                                                                                                                                                                                                              | Required                                                                                                                                                                                                          | Description                                                                                                                                                                                                       |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `scope`                                                                                                                                                                                                           | [Optional[models.BudgetScope]](../../models/budgetscope.md)                                                                                                                                                       | :heavy_minus_sign:                                                                                                                                                                                                | Structured scope. Mutually exclusive with `match`: provide a scope<br/> for the canonical kinds (the server derives the matching CEL),<br/> or provide `match` for a dynamic budget. Exactly one of the two<br/> must be set. |
| `match`                                                                                                                                                                                                           | [Optional[models.BudgetMatch]](../../models/budgetmatch.md)                                                                                                                                                       | :heavy_minus_sign:                                                                                                                                                                                                | Raw CEL matching expression for dynamic budgets (e.g.<br/> `metadata.team == "ml" && provider == "openai"`). Validated via<br/> CEL parse at write time. Mutually exclusive with `scope`.                         |
| `limits`                                                                                                                                                                                                          | [Optional[models.BudgetLimits]](../../models/budgetlimits.md)                                                                                                                                                     | :heavy_minus_sign:                                                                                                                                                                                                | At least one of amount / token_limit / rate_limit.requests_per_minute<br/> must be provided on the budget.                                                                                                        |
| `rate_limit`                                                                                                                                                                                                      | [Optional[models.RateLimit]](../../models/ratelimit.md)                                                                                                                                                           | :heavy_minus_sign:                                                                                                                                                                                                | Optional rate limit.                                                                                                                                                                                              |
| `is_active`                                                                                                                                                                                                       | *Optional[bool]*                                                                                                                                                                                                  | :heavy_minus_sign:                                                                                                                                                                                                | Whether the budget should be active immediately. Defaults to true<br/> when omitted.                                                                                                                              |
| `expires_at`                                                                                                                                                                                                      | [date](https://docs.python.org/3/library/datetime.html#date-objects)                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                                                | Optional expiration. When set in combination with is_active=true,<br/> the value MUST be in the future; the API rejects a past value.                                                                             |
| `alerts`                                                                                                                                                                                                          | List[[models.BudgetAlert](../../models/budgetalert.md)]                                                                                                                                                           | :heavy_minus_sign:                                                                                                                                                                                                | Optional threshold notifications. Ids are assigned by the server, so<br/> `alerts[].id` must be omitted here; supplying one is rejected.                                                                          |
| `retries`                                                                                                                                                                                                         | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                  | :heavy_minus_sign:                                                                                                                                                                                                | Configuration to override the default retry behavior of the client.                                                                                                                                               |

### Response

**[models.CreateBudgetResponse](../../models/createbudgetresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401, 409               | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## get

Retrieves the metadata for an existing budget by its unique identifier. Returns `NotFound` when the budget does not exist in the caller's workspace. Requires a Management Key with the Budgets permission; project-scoped API keys cannot manage budgets.

### Example Usage

<!-- UsageSnippet language="python" operationID="BudgetGet" method="get" path="/v2/budgets/{budget_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.budgets.get(budget_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `budget_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | Budget id to retrieve.                                              |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetBudgetResponse](../../models/getbudgetresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401, 403               | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## delete

Permanently deletes a budget. Its consumption counters are cleared immediately. The response body is empty on success. Requires a Management Key with the Budgets permission; project-scoped API keys cannot manage budgets.

### Example Usage

<!-- UsageSnippet language="python" operationID="BudgetDelete" method="delete" path="/v2/budgets/{budget_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.budgets.delete(budget_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `budget_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | Budget id to delete.                                                |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.DeleteBudgetResponse](../../models/deletebudgetresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## update

Updates mutable fields of a budget: limits, rate limit, activation, and expiration. The scope is immutable — to change a budget's target, delete and recreate it. Omitted fields keep their current values. Requires a Management Key with the Budgets permission; project-scoped API keys cannot manage budgets.

### Example Usage

<!-- UsageSnippet language="python" operationID="BudgetUpdate" method="patch" path="/v2/budgets/{budget_id}" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.budgets.update(budget_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                               | Type                                                                                                                                                                                    | Required                                                                                                                                                                                | Description                                                                                                                                                                             |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `budget_id`                                                                                                                                                                             | *str*                                                                                                                                                                                   | :heavy_check_mark:                                                                                                                                                                      | Budget id to update.                                                                                                                                                                    |
| `limits`                                                                                                                                                                                | [Optional[models.BudgetLimits]](../../models/budgetlimits.md)                                                                                                                           | :heavy_minus_sign:                                                                                                                                                                      | New limits. Omit to keep current.                                                                                                                                                       |
| `rate_limit`                                                                                                                                                                            | [Optional[models.RateLimit]](../../models/ratelimit.md)                                                                                                                                 | :heavy_minus_sign:                                                                                                                                                                      | New rate limit. Omit to keep current.                                                                                                                                                   |
| `is_active`                                                                                                                                                                             | *Optional[bool]*                                                                                                                                                                        | :heavy_minus_sign:                                                                                                                                                                      | New active state. Omit to keep current.                                                                                                                                                 |
| `expires_at`                                                                                                                                                                            | [date](https://docs.python.org/3/library/datetime.html#date-objects)                                                                                                                    | :heavy_minus_sign:                                                                                                                                                                      | New expiration. Omit to keep current. Set `clear_expires_at = true`<br/> to remove an existing expiration.                                                                              |
| `clear_expires_at`                                                                                                                                                                      | *Optional[bool]*                                                                                                                                                                        | :heavy_minus_sign:                                                                                                                                                                      | Force-clear the expiration. Mutually exclusive with `expires_at`.                                                                                                                       |
| `match`                                                                                                                                                                                 | [Optional[models.BudgetMatch]](../../models/budgetmatch.md)                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                      | New matching expression. Only valid for dynamic budgets (no<br/> structured scope) — the scope of a scoped budget is immutable, so<br/> its derived expression is too. Validated via CEL parse. |
| `alerts`                                                                                                                                                                                | List[[models.BudgetAlert](../../models/budgetalert.md)]                                                                                                                                 | :heavy_minus_sign:                                                                                                                                                                      | Replaces the alert list wholesale. Omit to keep the current alerts.<br/> An entry with a known `id` is edited in place; one with no id is minted.                                       |
| `clear_alerts`                                                                                                                                                                          | *Optional[bool]*                                                                                                                                                                        | :heavy_minus_sign:                                                                                                                                                                      | Force-clear every alert. Mutually exclusive with a non-empty `alerts`.                                                                                                                  |
| `retries`                                                                                                                                                                               | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                        | :heavy_minus_sign:                                                                                                                                                                      | Configuration to override the default retry behavior of the client.                                                                                                                     |

### Response

**[models.UpdateBudgetResponse](../../models/updatebudgetresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 400, 401, 404          | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |

## reset_consumption

Clears the current-period cost, token, and request counters for the budget. For a category default, omit scope_target_id to reset every entity, or supply it to reset only that entity. The budget configuration is preserved. Requires a Management Key with the Budgets permission; project-scoped API keys cannot manage budgets.

### Example Usage

<!-- UsageSnippet language="python" operationID="BudgetResetConsumption" method="post" path="/v2/budgets/{budget_id}/reset-consumption" -->
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.budgets.reset_consumption(budget_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `budget_id`                                                         | *str*                                                               | :heavy_check_mark:                                                  | Budget id whose current-period counters should be cleared.          |
| `scope_target_id`                                                   | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Category entity target; omit on reset to reset every entity.        |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ResetBudgetConsumptionResponse](../../models/resetbudgetconsumptionresponse.md)**

### Errors

| Error Type             | Status Code            | Content Type           |
| ---------------------- | ---------------------- | ---------------------- |
| models.ErrorResponse   | 401                    | application/json       |
| models.APIDefaultError | 4XX, 5XX               | \*/\*                  |