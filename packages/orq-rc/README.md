# orq-ai-sdk

Developer-friendly & type-safe Python SDK specifically catered to leverage *orq-ai-sdk* API.

<div align="left">
    <a href="https://www.speakeasy.com/?utm_source=orq-ai-sdk&utm_campaign=python"><img src="https://custom-icon-badges.demolab.com/badge/-Built%20By%20Speakeasy-212015?style=for-the-badge&logoColor=FBE331&logo=speakeasy&labelColor=545454" /></a>
    <a href="https://opensource.org/licenses/MIT">
        <img src="https://img.shields.io/badge/License-MIT-blue.svg" style="width: 100px; height: 28px;" />
    </a>
</div>

<!-- Start Summary [summary] -->
## Summary

orq.ai API: orq.ai API documentation

For more information about the API: [orq.ai Documentation](https://docs.orq.ai)
<!-- End Summary [summary] -->

<!-- Start Table of Contents [toc] -->
## Table of Contents
<!-- $toc-max-depth=2 -->
* [orq-ai-sdk](#orq-ai-sdk)
  * [SDK Installation](#sdk-installation)
  * [IDE Support](#ide-support)
  * [SDK Example Usage](#sdk-example-usage)
  * [Authentication](#authentication)
  * [Available Resources and Operations](#available-resources-and-operations)
  * [Server-sent event streaming](#server-sent-event-streaming)
  * [File uploads](#file-uploads)
  * [Retries](#retries)
  * [Error Handling](#error-handling)
  * [Server Selection](#server-selection)
  * [Custom HTTP Client](#custom-http-client)
  * [Resource Management](#resource-management)
  * [Debugging](#debugging)
* [Development](#development)
  * [Maturity](#maturity)
  * [Contributions](#contributions)

<!-- End Table of Contents [toc] -->

<!-- Start SDK Installation [installation] -->
## SDK Installation

> [!NOTE]
> **Python version upgrade policy**
>
> Once a Python version reaches its [official end of life date](https://devguide.python.org/versions/), a 3-month grace period is provided for users to upgrade. Following this grace period, the minimum python version supported in the SDK will be updated.

The SDK can be installed with *uv*, *pip*, or *poetry* package managers.

### uv

*uv* is a fast Python package installer and resolver, designed as a drop-in replacement for pip and pip-tools. It's recommended for its speed and modern Python tooling capabilities.

```bash
uv add orq-ai-sdk
```

### PIP

*PIP* is the default package installer for Python, enabling easy installation and management of packages from PyPI via the command line.

```bash
pip install orq-ai-sdk
```

### Poetry

*Poetry* is a modern tool that simplifies dependency management and package publishing by using a single `pyproject.toml` file to handle project metadata and dependencies.

```bash
poetry add orq-ai-sdk
```

### Shell and script usage with `uv`

You can use this SDK in a Python shell with [uv](https://docs.astral.sh/uv/) and the `uvx` command that comes with it like so:

```shell
uvx --from orq-ai-sdk python
```

It's also possible to write a standalone Python script without needing to set up a whole project like so:

```python
#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "orq-ai-sdk",
# ]
# ///

from orq_ai_sdk import Orq

sdk = Orq(
  # SDK arguments
)

# Rest of script here...
```

Once that is saved to a file, you can run it with `uv run script.py` where
`script.py` can be replaced with the actual file name.
<!-- End SDK Installation [installation] -->

<!-- Start IDE Support [idesupport] -->
## IDE Support

### PyCharm

Generally, the SDK will work well with most IDEs out of the box. However, when using PyCharm, you can enjoy much better integration with Pydantic by installing an additional plugin.

- [PyCharm Pydantic Plugin](https://docs.pydantic.dev/latest/integrations/pycharm/)
<!-- End IDE Support [idesupport] -->

<!-- Start SDK Example Usage [usage] -->
## SDK Example Usage

### Example

```python
# Synchronous Example
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.deployments.invoke(key="<key>", stream=False, identity={
        "id": "contact_01ARZ3NDEKTSV4RRFFQ69G5FAV",
        "display_name": "Jane Doe",
        "email": "jane.doe@example.com",
        "metadata": [
            {
                "department": "Engineering",
                "role": "Senior Developer",
            },
        ],
        "logo_url": "https://example.com/avatars/jane-doe.jpg",
        "tags": [
            "hr",
            "engineering",
        ],
    }, documents=[
        {
            "text": "The refund policy allows customers to return items within 30 days of purchase for a full refund.",
            "metadata": {
                "file_name": "refund_policy.pdf",
                "file_type": "application/pdf",
                "page_number": 1.0,
            },
        },
        {
            "text": "Premium members receive free shipping on all orders over $50.",
            "metadata": {
                "file_name": "membership_benefits.md",
                "file_type": "text/markdown",
            },
        },
    ])

    assert res is not None

    # Handle response
    print(res)
```

</br>

The same SDK client can also be used to make asynchronous requests by importing asyncio.

```python
# Asynchronous Example
import asyncio
from orq_ai_sdk import Orq
import os

async def main():

    async with Orq(
        api_key=os.getenv("ORQ_API_KEY"),
    ) as orq:

        res = await orq.deployments.invoke_async(key="<key>", stream=False, identity={
            "id": "contact_01ARZ3NDEKTSV4RRFFQ69G5FAV",
            "display_name": "Jane Doe",
            "email": "jane.doe@example.com",
            "metadata": [
                {
                    "department": "Engineering",
                    "role": "Senior Developer",
                },
            ],
            "logo_url": "https://example.com/avatars/jane-doe.jpg",
            "tags": [
                "hr",
                "engineering",
            ],
        }, documents=[
            {
                "text": "The refund policy allows customers to return items within 30 days of purchase for a full refund.",
                "metadata": {
                    "file_name": "refund_policy.pdf",
                    "file_type": "application/pdf",
                    "page_number": 1.0,
                },
            },
            {
                "text": "Premium members receive free shipping on all orders over $50.",
                "metadata": {
                    "file_name": "membership_benefits.md",
                    "file_type": "text/markdown",
                },
            },
        ])

        assert res is not None

        # Handle response
        print(res)

asyncio.run(main())
```
<!-- End SDK Example Usage [usage] -->

<!-- Start Authentication [security] -->
## Authentication

### Per-Client Security Schemes

This SDK supports the following security scheme globally:

| Name      | Type | Scheme      | Environment Variable |
| --------- | ---- | ----------- | -------------------- |
| `api_key` | http | HTTP Bearer | `ORQ_API_KEY`        |

To authenticate with the API the `api_key` parameter must be set when initializing the SDK client instance. For example:
```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.deployments.invoke(key="<key>", stream=False, identity={
        "id": "contact_01ARZ3NDEKTSV4RRFFQ69G5FAV",
        "display_name": "Jane Doe",
        "email": "jane.doe@example.com",
        "metadata": [
            {
                "department": "Engineering",
                "role": "Senior Developer",
            },
        ],
        "logo_url": "https://example.com/avatars/jane-doe.jpg",
        "tags": [
            "hr",
            "engineering",
        ],
    }, documents=[
        {
            "text": "The refund policy allows customers to return items within 30 days of purchase for a full refund.",
            "metadata": {
                "file_name": "refund_policy.pdf",
                "file_type": "application/pdf",
                "page_number": 1.0,
            },
        },
        {
            "text": "Premium members receive free shipping on all orders over $50.",
            "metadata": {
                "file_name": "membership_benefits.md",
                "file_type": "text/markdown",
            },
        },
    ])

    assert res is not None

    # Handle response
    print(res)

```
<!-- End Authentication [security] -->

<!-- Start Available Resources and Operations [operations] -->
## Available Resources and Operations

<details open>
<summary>Available methods</summary>

### [AgentDeployments](docs/sdks/agentdeployments/README.md)

* [list](docs/sdks/agentdeployments/README.md#list) - ListAgentDeployments
* [create](docs/sdks/agentdeployments/README.md#create) - CreateAgentDeployment
* [retrieve](docs/sdks/agentdeployments/README.md#retrieve) - GetAgentDeployment
* [delete](docs/sdks/agentdeployments/README.md#delete) - DeleteAgentDeployment
* [update](docs/sdks/agentdeployments/README.md#update) - UpdateAgentDeployment
* [list_runs](docs/sdks/agentdeployments/README.md#list_runs) - ListAgentDeploymentRuns
* [retrieve_run](docs/sdks/agentdeployments/README.md#retrieve_run) - GetAgentDeploymentRun
* [run](docs/sdks/agentdeployments/README.md#run) - RunAgentDeployment

### [Agents](docs/sdks/agents/README.md)

* [create](docs/sdks/agents/README.md#create) - Create agent
* [list](docs/sdks/agents/README.md#list) - List agents
* [delete](docs/sdks/agents/README.md#delete) - Delete agent
* [retrieve](docs/sdks/agents/README.md#retrieve) - Retrieve agent
* [update](docs/sdks/agents/README.md#update) - Update agent
* [~~invoke~~](docs/sdks/agents/README.md#invoke) - Execute an agent task :warning: **Deprecated**
* [~~run~~](docs/sdks/agents/README.md#run) - Run an agent with configuration :warning: **Deprecated**
* [~~stream_run~~](docs/sdks/agents/README.md#stream_run) - Run agent with streaming response :warning: **Deprecated**
* [~~stream~~](docs/sdks/agents/README.md#stream) - Stream agent execution in real-time :warning: **Deprecated**

#### [Agents.External](docs/sdks/external/README.md)

* [list](docs/sdks/external/README.md#list) - List external agents
* [create](docs/sdks/external/README.md#create) - Create external agent
* [retrieve](docs/sdks/external/README.md#retrieve) - Retrieve external agent
* [delete](docs/sdks/external/README.md#delete) - Delete external agent
* [update](docs/sdks/external/README.md#update) - Update external agent
* [refresh_card](docs/sdks/external/README.md#refresh_card) - Refresh external agent card
* [test_connection](docs/sdks/external/README.md#test_connection) - Test external agent connection

#### [~~Agents.Responses~~](docs/sdks/orqresponses/README.md)

* [~~create~~](docs/sdks/orqresponses/README.md#create) - Create response :warning: **Deprecated**
* [~~get~~](docs/sdks/orqresponses/README.md#get) - Get response :warning: **Deprecated**

### [Alerts](docs/sdks/alerts/README.md)

* [list](docs/sdks/alerts/README.md#list) - List alerts
* [create](docs/sdks/alerts/README.md#create) - Create an alert
* [get](docs/sdks/alerts/README.md#get) - Retrieve an alert
* [delete](docs/sdks/alerts/README.md#delete) - Delete an alert
* [update](docs/sdks/alerts/README.md#update) - Update an alert
* [list_triggers](docs/sdks/alerts/README.md#list_triggers) - List alert triggers
* [list_trigger_events](docs/sdks/alerts/README.md#list_trigger_events) - List alert trigger events

### [AnnotationDefinitions](docs/sdks/annotationdefinitions/README.md)

* [list](docs/sdks/annotationdefinitions/README.md#list) - List annotation definitions
* [create](docs/sdks/annotationdefinitions/README.md#create) - Create an annotation definition
* [get](docs/sdks/annotationdefinitions/README.md#get) - Retrieve an annotation definition
* [delete](docs/sdks/annotationdefinitions/README.md#delete) - Delete an annotation definition
* [update](docs/sdks/annotationdefinitions/README.md#update) - Update an annotation definition

### [AnnotationQueues](docs/sdks/annotationqueues/README.md)

* [list](docs/sdks/annotationqueues/README.md#list) - List annotation queues
* [create](docs/sdks/annotationqueues/README.md#create) - Create an annotation queue
* [retrieve](docs/sdks/annotationqueues/README.md#retrieve) - Retrieve an annotation queue
* [delete](docs/sdks/annotationqueues/README.md#delete) - Delete an annotation queue
* [update](docs/sdks/annotationqueues/README.md#update) - Update an annotation queue
* [clear](docs/sdks/annotationqueues/README.md#clear) - Clear an annotation queue
* [list_items](docs/sdks/annotationqueues/README.md#list_items) - Query items from an annotation queue
* [add_items](docs/sdks/annotationqueues/README.md#add_items) - Add items to an annotation queue
* [remove_items](docs/sdks/annotationqueues/README.md#remove_items) - Remove items from an annotation queue
* [retrieve_item](docs/sdks/annotationqueues/README.md#retrieve_item) - Retrieve an annotation queue item

### [Annotations](docs/sdks/annotations/README.md)

* [create](docs/sdks/annotations/README.md#create) - Annotate a span
* [delete](docs/sdks/annotations/README.md#delete) - Remove an annotation from a span

### [Anthropic](docs/sdks/anthropic/README.md)

* [create](docs/sdks/anthropic/README.md#create) - Create a message
* [count_tokens](docs/sdks/anthropic/README.md#count_tokens) - Count message tokens
* [list](docs/sdks/anthropic/README.md#list) - List models
* [retrieve](docs/sdks/anthropic/README.md#retrieve) - Retrieve a model

### [ApiKeys](docs/sdks/apikeys/README.md)

* [list](docs/sdks/apikeys/README.md#list) - List API keys
* [create](docs/sdks/apikeys/README.md#create) - Create a new API key
* [list_capabilities](docs/sdks/apikeys/README.md#list_capabilities) - List capability catalog
* [delete](docs/sdks/apikeys/README.md#delete) - Delete an API key
* [get](docs/sdks/apikeys/README.md#get) - Retrieve an API key
* [update](docs/sdks/apikeys/README.md#update) - Update an API key

### [AuditLogDestinations](docs/sdks/auditlogdestinations/README.md)

* [list](docs/sdks/auditlogdestinations/README.md#list) - List audit log destinations
* [create](docs/sdks/auditlogdestinations/README.md#create) - Create an audit log destination
* [get](docs/sdks/auditlogdestinations/README.md#get) - Retrieve an audit log destination
* [delete](docs/sdks/auditlogdestinations/README.md#delete) - Delete an audit log destination
* [update](docs/sdks/auditlogdestinations/README.md#update) - Update an audit log destination
* [list_deliveries](docs/sdks/auditlogdestinations/README.md#list_deliveries) - List deliveries
* [replay](docs/sdks/auditlogdestinations/README.md#replay) - Replay audit events
* [rotate_secret](docs/sdks/auditlogdestinations/README.md#rotate_secret) - Rotate the signing secret
* [test](docs/sdks/auditlogdestinations/README.md#test) - Send a test event

### [Batches](docs/sdks/batches/README.md)

* [list](docs/sdks/batches/README.md#list) - List batches
* [create](docs/sdks/batches/README.md#create) - Create batch
* [retrieve](docs/sdks/batches/README.md#retrieve) - Retrieve batch
* [cancel](docs/sdks/batches/README.md#cancel) - Cancel batch
* [download_results](docs/sdks/batches/README.md#download_results) - Download batch results

### [Budgets](docs/sdks/budgets/README.md)

* [list](docs/sdks/budgets/README.md#list) - List budgets
* [create](docs/sdks/budgets/README.md#create) - Create a new budget
* [get](docs/sdks/budgets/README.md#get) - Retrieve a budget
* [delete](docs/sdks/budgets/README.md#delete) - Delete a budget
* [update](docs/sdks/budgets/README.md#update) - Update a budget
* [reset_consumption](docs/sdks/budgets/README.md#reset_consumption) - Reset budget consumption

### [Chunking](docs/sdks/chunking/README.md)

* [parse](docs/sdks/chunking/README.md#parse) - Parse text

### [Datasets](docs/sdks/datasets/README.md)

* [list](docs/sdks/datasets/README.md#list) - List datasets
* [create](docs/sdks/datasets/README.md#create) - Create a dataset
* [retrieve](docs/sdks/datasets/README.md#retrieve) - Retrieve a dataset
* [delete](docs/sdks/datasets/README.md#delete) - Delete a dataset
* [update](docs/sdks/datasets/README.md#update) - Update a dataset
* [clear](docs/sdks/datasets/README.md#clear) - Delete all datapoints
* [list_datapoints](docs/sdks/datasets/README.md#list_datapoints) - List datapoints
* [create_datapoint](docs/sdks/datasets/README.md#create_datapoint) - Create datapoints
* [delete_datapoints](docs/sdks/datasets/README.md#delete_datapoints) - Delete specific datapoints
* [create_datapoints](docs/sdks/datasets/README.md#create_datapoints) - Create multiple datapoints
* [retrieve_datapoint](docs/sdks/datasets/README.md#retrieve_datapoint) - Retrieve a datapoint
* [delete_datapoint](docs/sdks/datasets/README.md#delete_datapoint) - Delete a datapoint
* [update_datapoint](docs/sdks/datasets/README.md#update_datapoint) - Update a datapoint

### [Deployments](docs/sdks/deployments/README.md)

* [invoke](docs/sdks/deployments/README.md#invoke) - Invoke
* [stream](docs/sdks/deployments/README.md#stream) - Stream
* [list](docs/sdks/deployments/README.md#list) - List all deployments
* [list_versions](docs/sdks/deployments/README.md#list_versions) - List deployment versions
* [get_config](docs/sdks/deployments/README.md#get_config) - Get config

### [Evals](docs/sdks/evals/README.md)

* [all](docs/sdks/evals/README.md#all) - Get all Evaluators
* [create](docs/sdks/evals/README.md#create) - Create an Evaluator
* [get](docs/sdks/evals/README.md#get) - Retrieve an Evaluator
* [delete](docs/sdks/evals/README.md#delete) - Delete an Evaluator
* [update](docs/sdks/evals/README.md#update) - Update an Evaluator
* [list_versions](docs/sdks/evals/README.md#list_versions) - List evaluator versions
* [get_version](docs/sdks/evals/README.md#get_version) - Get evaluator version
* [invoke](docs/sdks/evals/README.md#invoke) - Invoke a Custom Evaluator

### [Experiments](docs/sdks/experiments/README.md)

* [list](docs/sdks/experiments/README.md#list) - List experiments
* [create](docs/sdks/experiments/README.md#create) - Create an experiment
* [get](docs/sdks/experiments/README.md#get) - Get an experiment
* [delete](docs/sdks/experiments/README.md#delete) - Delete an experiment
* [update](docs/sdks/experiments/README.md#update) - Update an experiment
* [list_runs](docs/sdks/experiments/README.md#list_runs) - List runs
* [create_run](docs/sdks/experiments/README.md#create_run) - Create a run
* [get_run](docs/sdks/experiments/README.md#get_run) - Get a run
* [delete_run](docs/sdks/experiments/README.md#delete_run) - Delete a run
* [update_run](docs/sdks/experiments/README.md#update_run) - Update a run
* [list_annotations](docs/sdks/experiments/README.md#list_annotations) - List annotation columns
* [create_annotation](docs/sdks/experiments/README.md#create_annotation) - Add an annotation column
* [delete_annotation](docs/sdks/experiments/README.md#delete_annotation) - Remove an annotation column
* [update_annotation](docs/sdks/experiments/README.md#update_annotation) - Update annotation column metadata
* [patch_annotation_cell](docs/sdks/experiments/README.md#patch_annotation_cell) - Set an annotation cell
* [cancel_run](docs/sdks/experiments/README.md#cancel_run) - Cancel a run
* [update_run_column_layout](docs/sdks/experiments/README.md#update_run_column_layout) - Update column layout
* [list_evals](docs/sdks/experiments/README.md#list_evals) - List eval columns
* [create_eval](docs/sdks/experiments/README.md#create_eval) - Add an eval column
* [delete_eval](docs/sdks/experiments/README.md#delete_eval) - Remove an eval column
* [execute_run](docs/sdks/experiments/README.md#execute_run) - Execute a run
* [get_run_metrics](docs/sdks/experiments/README.md#get_run_metrics) - Get run metrics
* [query_run](docs/sdks/experiments/README.md#query_run) - Query run cells
* [delete_rows](docs/sdks/experiments/README.md#delete_rows) - Delete rows
* [duplicate_row](docs/sdks/experiments/README.md#duplicate_row) - Duplicate a row
* [list_tasks](docs/sdks/experiments/README.md#list_tasks) - List task columns
* [create_task](docs/sdks/experiments/README.md#create_task) - Add a task column
* [delete_task](docs/sdks/experiments/README.md#delete_task) - Delete a task column
* [update_task](docs/sdks/experiments/README.md#update_task) - Update a task column
* [export_run](docs/sdks/experiments/README.md#export_run) - Export a run

### [Feedback](docs/sdks/feedback/README.md)

* [~~create~~](docs/sdks/feedback/README.md#create) - Submit feedback :warning: **Deprecated**
* [remove](docs/sdks/feedback/README.md#remove) - Remove feedback
* [submit](docs/sdks/feedback/README.md#submit) - Submit feedback

### [Files](docs/sdks/files/README.md)

* [list](docs/sdks/files/README.md#list) - List all files
* [create](docs/sdks/files/README.md#create) - Upload a file
* [get_content](docs/sdks/files/README.md#get_content) - Download file content
* [get](docs/sdks/files/README.md#get) - Retrieve a file
* [delete](docs/sdks/files/README.md#delete) - Delete a file
* [update](docs/sdks/files/README.md#update) - Update a file

### [FileSystems](docs/sdks/filesystems/README.md)

* [list](docs/sdks/filesystems/README.md#list) - List file systems
* [create](docs/sdks/filesystems/README.md#create) - Create file system
* [retrieve](docs/sdks/filesystems/README.md#retrieve) - Retrieve file system
* [delete](docs/sdks/filesystems/README.md#delete) - Delete file system
* [update](docs/sdks/filesystems/README.md#update) - Update file system
* [list_files](docs/sdks/filesystems/README.md#list_files) - List files
* [delete_file](docs/sdks/filesystems/README.md#delete_file) - Delete file
* [move_file](docs/sdks/filesystems/README.md#move_file) - Move file
* [stat_file](docs/sdks/filesystems/README.md#stat_file) - Stat file
* [create_folder](docs/sdks/filesystems/README.md#create_folder) - Create folder

### [GuardrailRules](docs/sdks/guardrailrules/README.md)

* [list](docs/sdks/guardrailrules/README.md#list) - List guardrail rules
* [create](docs/sdks/guardrailrules/README.md#create) - Create a guardrail rule
* [list_used_guardrails](docs/sdks/guardrailrules/README.md#list_used_guardrails) - List guardrails used by guardrail rules
* [retrieve](docs/sdks/guardrailrules/README.md#retrieve) - Retrieve a guardrail rule
* [delete](docs/sdks/guardrailrules/README.md#delete) - Delete a guardrail rule
* [update](docs/sdks/guardrailrules/README.md#update) - Update a guardrail rule

### [Hub](docs/sdks/hub/README.md)

* [search](docs/sdks/hub/README.md#search) - Search hub items
* [get](docs/sdks/hub/README.md#get) - Get a hub item

### [Identities](docs/sdks/identities/README.md)

* [list](docs/sdks/identities/README.md#list) - List identities
* [create](docs/sdks/identities/README.md#create) - Create an identity
* [retrieve](docs/sdks/identities/README.md#retrieve) - Retrieve an identity
* [delete](docs/sdks/identities/README.md#delete) - Delete an identity
* [update](docs/sdks/identities/README.md#update) - Update an identity

### [Insights](docs/sdks/insights/README.md)

* [list](docs/sdks/insights/README.md#list) - List insights
* [create](docs/sdks/insights/README.md#create) - Create an insight
* [get](docs/sdks/insights/README.md#get) - Retrieve an insight
* [delete](docs/sdks/insights/README.md#delete) - Delete an insight
* [update](docs/sdks/insights/README.md#update) - Update an insight
* [list_runs](docs/sdks/insights/README.md#list_runs) - List insight runs
* [run_analysis](docs/sdks/insights/README.md#run_analysis) - Start an insight run
* [get_run](docs/sdks/insights/README.md#get_run) - Retrieve an insight run
* [delete_run](docs/sdks/insights/README.md#delete_run) - Delete an insight run
* [get_run_artifacts](docs/sdks/insights/README.md#get_run_artifacts) - Retrieve insight run artifacts
* [list_clusters](docs/sdks/insights/README.md#list_clusters) - List insight run clusters
* [get_cluster](docs/sdks/insights/README.md#get_cluster) - Retrieve an insight run cluster
* [list_cluster_conversations](docs/sdks/insights/README.md#list_cluster_conversations) - List conversations in a cluster
* [cancel_run](docs/sdks/insights/README.md#cancel_run) - Cancel an insight run
* [re_evaluate_run](docs/sdks/insights/README.md#re_evaluate_run) - Re-evaluate an insight run
* [preview_candidates](docs/sdks/insights/README.md#preview_candidates) - Preview insight candidate traces

### [Knowledge](docs/sdks/knowledgesdk/README.md)

* [list](docs/sdks/knowledgesdk/README.md#list) - List all knowledge bases
* [create](docs/sdks/knowledgesdk/README.md#create) - Create a knowledge base
* [retrieve](docs/sdks/knowledgesdk/README.md#retrieve) - Retrieve a knowledge base
* [delete](docs/sdks/knowledgesdk/README.md#delete) - Delete a knowledge base
* [update](docs/sdks/knowledgesdk/README.md#update) - Update a knowledge base
* [list_datasources](docs/sdks/knowledgesdk/README.md#list_datasources) - List all datasources
* [create_datasource](docs/sdks/knowledgesdk/README.md#create_datasource) - Create a new datasource
* [preview_chunks](docs/sdks/knowledgesdk/README.md#preview_chunks) - Preview datasource chunks
* [retrieve_datasource](docs/sdks/knowledgesdk/README.md#retrieve_datasource) - Retrieve a datasource
* [delete_datasource](docs/sdks/knowledgesdk/README.md#delete_datasource) - Delete a datasource
* [update_datasource](docs/sdks/knowledgesdk/README.md#update_datasource) - Update a datasource
* [list_chunks](docs/sdks/knowledgesdk/README.md#list_chunks) - List all chunks for a datasource
* [create_chunks](docs/sdks/knowledgesdk/README.md#create_chunks) - Create chunks for a datasource
* [delete_chunks](docs/sdks/knowledgesdk/README.md#delete_chunks) - Delete multiple chunks
* [get_chunks_count](docs/sdks/knowledgesdk/README.md#get_chunks_count) - Get chunks total count
* [list_chunks_paginated](docs/sdks/knowledgesdk/README.md#list_chunks_paginated) - List chunks with offset-based pagination
* [retrieve_chunk](docs/sdks/knowledgesdk/README.md#retrieve_chunk) - Retrieve a chunk
* [delete_chunk](docs/sdks/knowledgesdk/README.md#delete_chunk) - Delete a chunk
* [update_chunk](docs/sdks/knowledgesdk/README.md#update_chunk) - Update a chunk
* [toggle_chunk](docs/sdks/knowledgesdk/README.md#toggle_chunk) - Set a chunk's enabled status
* [retrieve_processing_status](docs/sdks/knowledgesdk/README.md#retrieve_processing_status) - Retrieve datasource processing status
* [search](docs/sdks/knowledgesdk/README.md#search) - Search knowledge base
* [retrieve_file_url](docs/sdks/knowledgesdk/README.md#retrieve_file_url) - Retrieve a file upload URL

### [Live](docs/sdks/live/README.md)

* [create_session](docs/sdks/live/README.md#create_session) - Create a Live WebRTC session

### [Logs](docs/sdks/logs/README.md)

* [aggregate](docs/sdks/logs/README.md#aggregate) - Aggregate logs
* [list_facets](docs/sdks/logs/README.md#list_facets) - List log facets
* [list_facet_values](docs/sdks/logs/README.md#list_facet_values) - List facet values
* [list_fields](docs/sdks/logs/README.md#list_fields) - List log fields
* [find_patterns](docs/sdks/logs/README.md#find_patterns) - Find log patterns
* [query](docs/sdks/logs/README.md#query) - Query logs with OQL
* [search](docs/sdks/logs/README.md#search) - Search logs
* [get](docs/sdks/logs/README.md#get) - Get a single log
* [context](docs/sdks/logs/README.md#context) - Get surrounding log context
* [list_trace_logs](docs/sdks/logs/README.md#list_trace_logs) - List logs for a trace

### [ManagementKeys](docs/sdks/managementkeys/README.md)

* [list](docs/sdks/managementkeys/README.md#list) - List management keys
* [create](docs/sdks/managementkeys/README.md#create) - Create a new management key
* [list_capabilities](docs/sdks/managementkeys/README.md#list_capabilities) - List management capability catalog
* [get](docs/sdks/managementkeys/README.md#get) - Retrieve a management key
* [delete](docs/sdks/managementkeys/README.md#delete) - Delete a management key
* [update](docs/sdks/managementkeys/README.md#update) - Update a management key

### [McpGatewayClients](docs/sdks/mcpgatewayclients/README.md)

* [list](docs/sdks/mcpgatewayclients/README.md#list) - List MCP gateway clients
* [revoke](docs/sdks/mcpgatewayclients/README.md#revoke) - Revoke an MCP gateway client

### [McpGatewayPolicies](docs/sdks/mcpgatewaypolicies/README.md)

* [list](docs/sdks/mcpgatewaypolicies/README.md#list) - List MCP gateway policies
* [create](docs/sdks/mcpgatewaypolicies/README.md#create) - Create an MCP gateway policy
* [delete](docs/sdks/mcpgatewaypolicies/README.md#delete) - Delete an MCP gateway policy
* [update](docs/sdks/mcpgatewaypolicies/README.md#update) - Update an MCP gateway policy
* [test](docs/sdks/mcpgatewaypolicies/README.md#test) - Test MCP gateway policies

### [McpGateways](docs/sdks/mcpgateways/README.md)

* [list](docs/sdks/mcpgateways/README.md#list) - List MCP gateways
* [create](docs/sdks/mcpgateways/README.md#create) - Create an MCP gateway
* [list_tools](docs/sdks/mcpgateways/README.md#list_tools) - List exposed tools for a gateway
* [retrieve](docs/sdks/mcpgateways/README.md#retrieve) - Retrieve an MCP gateway
* [delete](docs/sdks/mcpgateways/README.md#delete) - Delete an MCP gateway
* [update](docs/sdks/mcpgateways/README.md#update) - Update an MCP gateway

### [McpServerConnections](docs/sdks/mcpserverconnections/README.md)

* [list](docs/sdks/mcpserverconnections/README.md#list) - List MCP server connections
* [revoke](docs/sdks/mcpserverconnections/README.md#revoke) - Revoke an MCP server connection

### [McpServers](docs/sdks/mcpservers/README.md)

* [list](docs/sdks/mcpservers/README.md#list) - List MCP servers
* [create](docs/sdks/mcpservers/README.md#create) - Create an MCP server
* [retrieve](docs/sdks/mcpservers/README.md#retrieve) - Retrieve an MCP server
* [delete](docs/sdks/mcpservers/README.md#delete) - Delete an MCP server
* [update](docs/sdks/mcpservers/README.md#update) - Update an MCP server
* [sync](docs/sdks/mcpservers/README.md#sync) - Sync an MCP server

### [MemoryStores](docs/sdks/memorystores/README.md)

* [list](docs/sdks/memorystores/README.md#list) - List memory stores
* [create](docs/sdks/memorystores/README.md#create) - Create memory store
* [retrieve](docs/sdks/memorystores/README.md#retrieve) - Retrieve memory store
* [delete](docs/sdks/memorystores/README.md#delete) - Delete memory store
* [update](docs/sdks/memorystores/README.md#update) - Update memory store
* [list_memories](docs/sdks/memorystores/README.md#list_memories) - List all memories
* [create_memory](docs/sdks/memorystores/README.md#create_memory) - Create a new memory
* [retrieve_memory](docs/sdks/memorystores/README.md#retrieve_memory) - Retrieve a specific memory
* [delete_memory](docs/sdks/memorystores/README.md#delete_memory) - Delete a specific memory
* [update_memory](docs/sdks/memorystores/README.md#update_memory) - Update a specific memory
* [list_documents](docs/sdks/memorystores/README.md#list_documents) - List all documents for a memory
* [create_document](docs/sdks/memorystores/README.md#create_document) - Create a new memory document
* [retrieve_document](docs/sdks/memorystores/README.md#retrieve_document) - Retrieve a specific memory document
* [delete_document](docs/sdks/memorystores/README.md#delete_document) - Delete a specific memory document
* [update_document](docs/sdks/memorystores/README.md#update_document) - Update a specific memory document

### [ModelCatalog](docs/sdks/modelcatalog/README.md)

* [list](docs/sdks/modelcatalog/README.md#list) - List the model catalog
* [list_offerings](docs/sdks/modelcatalog/README.md#list_offerings) - List model catalog offerings
* [get](docs/sdks/modelcatalog/README.md#get) - Retrieve a model catalog entry

### [ModelFusions](docs/sdks/modelfusions/README.md)

* [list](docs/sdks/modelfusions/README.md#list) - List Model Fusions
* [create](docs/sdks/modelfusions/README.md#create) - Create a Model Fusion
* [get](docs/sdks/modelfusions/README.md#get) - Retrieve a Model Fusion
* [update](docs/sdks/modelfusions/README.md#update) - Replace a Model Fusion configuration
* [delete](docs/sdks/modelfusions/README.md#delete) - Delete a Model Fusion
* [set_enabled](docs/sdks/modelfusions/README.md#set_enabled) - Enable or disable a Model Fusion

### [Models](docs/sdks/models/README.md)

* [create](docs/sdks/models/README.md#create) - Create custom model
* [create_aws_bedrock](docs/sdks/models/README.md#create_aws_bedrock) - Create AWS Bedrock custom model
* [validate_aws_bedrock](docs/sdks/models/README.md#validate_aws_bedrock) - Validate AWS Bedrock inference profile
* [update_aws_bedrock](docs/sdks/models/README.md#update_aws_bedrock) - Update AWS Bedrock custom model
* [azure_foundry_deployments](docs/sdks/models/README.md#azure_foundry_deployments) - List Azure Foundry deployments under a resource
* [import_litellm](docs/sdks/models/README.md#import_litellm) - Import models from LiteLLM
* [list_litellm](docs/sdks/models/README.md#list_litellm) - List models from configured LiteLLM instance
* [create_openai_like](docs/sdks/models/README.md#create_openai_like) - Create OpenAI-compatible custom model
* [update_openai_like](docs/sdks/models/README.md#update_openai_like) - Update OpenAI-compatible custom model
* [validate](docs/sdks/models/README.md#validate) - Validate model endpoint
* [create_vertex](docs/sdks/models/README.md#create_vertex) - Create Vertex AI custom model
* [delete](docs/sdks/models/README.md#delete) - Delete custom model
* [update](docs/sdks/models/README.md#update) - Update custom model
* [enable](docs/sdks/models/README.md#enable) - Enable model for workspace
* [disable](docs/sdks/models/README.md#disable) - Disable model for workspace
* [list](docs/sdks/models/README.md#list) - List models
* [retrieve](docs/sdks/models/README.md#retrieve) - Retrieve model

### [Monitors](docs/sdks/monitors/README.md)

* [list](docs/sdks/monitors/README.md#list) - List monitors
* [create](docs/sdks/monitors/README.md#create) - Create a monitor
* [list_presets](docs/sdks/monitors/README.md#list_presets) - List monitor presets
* [get](docs/sdks/monitors/README.md#get) - Retrieve a monitor
* [delete](docs/sdks/monitors/README.md#delete) - Delete a monitor
* [update](docs/sdks/monitors/README.md#update) - Update a monitor

### [Notifiers](docs/sdks/notifiers/README.md)

* [list](docs/sdks/notifiers/README.md#list) - List notifiers
* [create](docs/sdks/notifiers/README.md#create) - Create a notifier
* [get](docs/sdks/notifiers/README.md#get) - Retrieve a notifier
* [delete](docs/sdks/notifiers/README.md#delete) - Delete a notifier
* [update](docs/sdks/notifiers/README.md#update) - Update a notifier

### [Pii](docs/sdks/pii/README.md)

* [capabilities](docs/sdks/pii/README.md#capabilities) - Get PII capabilities
* [detect](docs/sdks/pii/README.md#detect) - Detect PII
* [redact](docs/sdks/pii/README.md#redact) - Redact PII
* [restore](docs/sdks/pii/README.md#restore) - Restore redacted text

### [Projects](docs/sdks/projects/README.md)

* [list](docs/sdks/projects/README.md#list) - List all projects
* [create](docs/sdks/projects/README.md#create) - Create a new project
* [get](docs/sdks/projects/README.md#get) - Retrieve a project
* [delete](docs/sdks/projects/README.md#delete) - Delete a project
* [update](docs/sdks/projects/README.md#update) - Update a project

### [Prompts](docs/sdks/prompts/README.md)

* [list](docs/sdks/prompts/README.md#list) - List all prompts
* [create](docs/sdks/prompts/README.md#create) - Create a prompt
* [retrieve](docs/sdks/prompts/README.md#retrieve) - Retrieve a prompt
* [update](docs/sdks/prompts/README.md#update) - Update a prompt
* [delete](docs/sdks/prompts/README.md#delete) - Delete a prompt
* [list_versions](docs/sdks/prompts/README.md#list_versions) - List all prompt versions
* [get_version](docs/sdks/prompts/README.md#get_version) - Retrieve a prompt version

### [Realtime.Models](docs/sdks/orqmodels/README.md)

* [list](docs/sdks/orqmodels/README.md#list) - List realtime models
* [retrieve](docs/sdks/orqmodels/README.md#retrieve) - Retrieve a realtime model

### [Reporting](docs/sdks/reporting/README.md)

* [query](docs/sdks/reporting/README.md#query) - Query reporting metrics

### [Responses](docs/sdks/responses/README.md)

* [compact](docs/sdks/responses/README.md#compact) - Compact response
* [create](docs/sdks/responses/README.md#create) - Create response
* [delete](docs/sdks/responses/README.md#delete) - Delete response
* [get](docs/sdks/responses/README.md#get) - Retrieve response
* [list_input_items](docs/sdks/responses/README.md#list_input_items) - List response input items

### [Router](docs/sdks/router/README.md)

* [ocr](docs/sdks/router/README.md#ocr) - **Legacy.** Use `POST /v3/router/ocr` instead. Extracts text content while maintaining document structure and hierarchy.

#### [Router.Audio.Speech](docs/sdks/speech/README.md)

* [create](docs/sdks/speech/README.md#create) - Create speech

#### [Router.Audio.Transcriptions](docs/sdks/transcriptions/README.md)

* [create](docs/sdks/transcriptions/README.md#create) - Create transcription

#### [Router.Audio.Translations](docs/sdks/translations/README.md)

* [create](docs/sdks/translations/README.md#create) - Create translation

#### [Router.Chat.Completions](docs/sdks/orqcompletions/README.md)

* [create](docs/sdks/orqcompletions/README.md#create) - Create chat completion

#### [~~Router.Classify~~](docs/sdks/classify/README.md)

* [~~create~~](docs/sdks/classify/README.md#create) - Classify :warning: **Deprecated**

#### [Router.Completions](docs/sdks/completions/README.md)

* [create](docs/sdks/completions/README.md#create) - Create completion

#### [Router.Decisions](docs/sdks/decisions/README.md)

* [create](docs/sdks/decisions/README.md#create) - Decisions

#### [Router.Embeddings](docs/sdks/embeddings/README.md)

* [create](docs/sdks/embeddings/README.md#create) - Create embeddings

#### [Router.Images.Edits](docs/sdks/edits/README.md)

* [create](docs/sdks/edits/README.md#create) - Create image edit

#### [Router.Images.Generations](docs/sdks/generations/README.md)

* [create](docs/sdks/generations/README.md#create) - Create image

#### [Router.Images.Variations](docs/sdks/variations/README.md)

* [create](docs/sdks/variations/README.md#create) - Create image variation

#### [Router.Moderations](docs/sdks/moderations/README.md)

* [create](docs/sdks/moderations/README.md#create) - Create moderation

#### [Router.Rerank](docs/sdks/rerank/README.md)

* [create](docs/sdks/rerank/README.md#create) - Create rerank

### [RoutingRules](docs/sdks/routingrules/README.md)

* [list](docs/sdks/routingrules/README.md#list) - List routing rules
* [create](docs/sdks/routingrules/README.md#create) - Create a routing rule
* [list_used_models](docs/sdks/routingrules/README.md#list_used_models) - List models used by routing rules
* [retrieve](docs/sdks/routingrules/README.md#retrieve) - Retrieve a routing rule
* [delete](docs/sdks/routingrules/README.md#delete) - Delete a routing rule
* [update](docs/sdks/routingrules/README.md#update) - Update a routing rule

### [Sandboxes](docs/sdks/sandboxes/README.md)

* [list](docs/sdks/sandboxes/README.md#list) - List sandboxes
* [create](docs/sdks/sandboxes/README.md#create) - Create sandbox
* [list_images](docs/sdks/sandboxes/README.md#list_images) - List sandbox images
* [get_limits](docs/sdks/sandboxes/README.md#get_limits) - Get sandbox limits
* [get](docs/sdks/sandboxes/README.md#get) - Get sandbox
* [delete](docs/sdks/sandboxes/README.md#delete) - Delete sandbox
* [update](docs/sdks/sandboxes/README.md#update) - Update sandbox
* [list_commands](docs/sdks/sandboxes/README.md#list_commands) - List command history
* [run_command](docs/sdks/sandboxes/README.md#run_command) - Run a command
* [get_command](docs/sdks/sandboxes/README.md#get_command) - Get command status and output
* [cancel_command](docs/sdks/sandboxes/README.md#cancel_command) - Cancel a command
* [write_command_input](docs/sdks/sandboxes/README.md#write_command_input) - Write command input
* [read_file](docs/sdks/sandboxes/README.md#read_file) - Read a file
* [write_file_json](docs/sdks/sandboxes/README.md#write_file_json) - Write a file
* [write_file_raw](docs/sdks/sandboxes/README.md#write_file_raw) - Write a file
* [delete_file](docs/sdks/sandboxes/README.md#delete_file) - Delete a file or empty directory
* [list_files](docs/sdks/sandboxes/README.md#list_files) - List a directory
* [create_directory](docs/sdks/sandboxes/README.md#create_directory) - Create a directory
* [get_file_info](docs/sdks/sandboxes/README.md#get_file_info) - Get file details
* [resume](docs/sdks/sandboxes/README.md#resume) - Resume sandbox
* [stop](docs/sdks/sandboxes/README.md#stop) - Stop sandbox
* [get_usage](docs/sdks/sandboxes/README.md#get_usage) - Get sandbox usage

### [~~Schedules~~](docs/sdks/schedules/README.md)

* [~~list~~](docs/sdks/schedules/README.md#list) - List schedules :warning: **Deprecated**
* [~~create~~](docs/sdks/schedules/README.md#create) - Create schedule :warning: **Deprecated**
* [~~delete~~](docs/sdks/schedules/README.md#delete) - Delete schedule :warning: **Deprecated**
* [~~retrieve~~](docs/sdks/schedules/README.md#retrieve) - Retrieve schedule :warning: **Deprecated**
* [~~update~~](docs/sdks/schedules/README.md#update) - Update schedule :warning: **Deprecated**
* [~~trigger~~](docs/sdks/schedules/README.md#trigger) - Trigger schedule execution :warning: **Deprecated**

### [Sessions](docs/sdks/sessions/README.md)

* [create](docs/sdks/sessions/README.md#create) - Create trace thread
* [get_count](docs/sdks/sessions/README.md#get_count) - Get thread count
* [list](docs/sdks/sessions/README.md#list) - List trace threads
* [list_tags](docs/sdks/sessions/README.md#list_tags) - List thread tags
* [get](docs/sdks/sessions/README.md#get) - Get trace thread
* [delete](docs/sdks/sessions/README.md#delete) - Delete trace thread
* [update](docs/sdks/sessions/README.md#update) - Update trace thread

### [Skills](docs/sdks/skills/README.md)

* [list](docs/sdks/skills/README.md#list) - List all skills
* [create](docs/sdks/skills/README.md#create) - Create a new skill
* [import_bundle](docs/sdks/skills/README.md#import_bundle) - Import a skill bundle
* [import_from_repository](docs/sdks/skills/README.md#import_from_repository) - Import a skill from a repository
* [get](docs/sdks/skills/README.md#get) - Retrieve a skill
* [delete](docs/sdks/skills/README.md#delete) - Delete a skill
* [update](docs/sdks/skills/README.md#update) - Update a skill
* [replace_bundle](docs/sdks/skills/README.md#replace_bundle) - Replace a skill bundle
* [put_file](docs/sdks/skills/README.md#put_file) - Add or replace a skill file
* [rename_file](docs/sdks/skills/README.md#rename_file) - Rename a skill file
* [save_files](docs/sdks/skills/README.md#save_files) - Save skill files atomically
* [list_versions](docs/sdks/skills/README.md#list_versions) - List skill versions
* [export_bundle](docs/sdks/skills/README.md#export_bundle) - Export a skill bundle
* [restore_version](docs/sdks/skills/README.md#restore_version) - Restore a skill version
* [delete_file](docs/sdks/skills/README.md#delete_file) - Delete a skill file
* [get_file_content](docs/sdks/skills/README.md#get_file_content) - Get a presigned URL for a skill file

### [SmartRouters](docs/sdks/smartrouters/README.md)

* [list](docs/sdks/smartrouters/README.md#list) - List Smart Routers
* [create](docs/sdks/smartrouters/README.md#create) - Create a Smart Router
* [get](docs/sdks/smartrouters/README.md#get) - Retrieve a Smart Router
* [delete](docs/sdks/smartrouters/README.md#delete) - Delete a Smart Router
* [update](docs/sdks/smartrouters/README.md#update) - Update a Smart Router

### [Telemetry](docs/sdks/telemetrysdk/README.md)

* [list_capabilities](docs/sdks/telemetrysdk/README.md#list_capabilities) - List telemetry capabilities
* [list_facet_values](docs/sdks/telemetrysdk/README.md#list_facet_values) - List telemetry facet values
* [query](docs/sdks/telemetrysdk/README.md#query) - Query telemetry

### [TelemetryDestinations](docs/sdks/telemetrydestinations/README.md)

* [list](docs/sdks/telemetrydestinations/README.md#list) - List OpenTelemetry destinations
* [create](docs/sdks/telemetrydestinations/README.md#create) - Create an OpenTelemetry destination
* [get](docs/sdks/telemetrydestinations/README.md#get) - Retrieve an OpenTelemetry destination
* [update](docs/sdks/telemetrydestinations/README.md#update) - Update an OpenTelemetry destination
* [delete](docs/sdks/telemetrydestinations/README.md#delete) - Delete an OpenTelemetry destination

### [Tools](docs/sdks/tools/README.md)

* [list](docs/sdks/tools/README.md#list) - List tools
* [create](docs/sdks/tools/README.md#create) - Create tool
* [update](docs/sdks/tools/README.md#update) - Update tool
* [delete](docs/sdks/tools/README.md#delete) - Delete tool
* [retrieve](docs/sdks/tools/README.md#retrieve) - Retrieve tool
* [list_versions](docs/sdks/tools/README.md#list_versions) - List tool versions
* [get_version](docs/sdks/tools/README.md#get_version) - Get tool version

### [Traces](docs/sdks/traces/README.md)

* [aggregate](docs/sdks/traces/README.md#aggregate) - Aggregate traces
* [list_facets](docs/sdks/traces/README.md#list_facets) - List trace facets
* [list_facet_values](docs/sdks/traces/README.md#list_facet_values) - List trace facet values
* [list_fields](docs/sdks/traces/README.md#list_fields) - List trace fields
* [list_filters](docs/sdks/traces/README.md#list_filters) - List trace filters
* [query](docs/sdks/traces/README.md#query) - Query traces with OQL
* [search](docs/sdks/traces/README.md#search) - Search traces
* [get](docs/sdks/traces/README.md#get) - Get trace
* [get_conversation](docs/sdks/traces/README.md#get_conversation) - Get trace conversation
* [list_spans](docs/sdks/traces/README.md#list_spans) - List trace spans
* [get_span](docs/sdks/traces/README.md#get_span) - Get trace span
* [evaluate_span](docs/sdks/traces/README.md#evaluate_span) - Evaluate a trace span

### [Users](docs/sdks/users/README.md)

* [list](docs/sdks/users/README.md#list) - List workspace users
* [get](docs/sdks/users/README.md#get) - Retrieve a workspace user
* [delete](docs/sdks/users/README.md#delete) - Delete a workspace user
* [update](docs/sdks/users/README.md#update) - Update a workspace user
* [create](docs/sdks/users/README.md#create) - Create or add workspace users

### [Views](docs/sdks/views/README.md)

* [list](docs/sdks/views/README.md#list) - List visible saved views
* [create](docs/sdks/views/README.md#create) - Create a saved view
* [get](docs/sdks/views/README.md#get) - Retrieve a saved view
* [delete](docs/sdks/views/README.md#delete) - Delete a saved view
* [update](docs/sdks/views/README.md#update) - Update a saved view

### [VirtualModels](docs/sdks/virtualmodels/README.md)

* [list](docs/sdks/virtualmodels/README.md#list) - List virtual models
* [create](docs/sdks/virtualmodels/README.md#create) - Create a virtual model
* [get](docs/sdks/virtualmodels/README.md#get) - Get a virtual model
* [delete](docs/sdks/virtualmodels/README.md#delete) - Delete a virtual model
* [update](docs/sdks/virtualmodels/README.md#update) - Update a virtual model

### [Webhooks](docs/sdks/webhooks/README.md)

* [list](docs/sdks/webhooks/README.md#list) - List webhooks
* [create](docs/sdks/webhooks/README.md#create) - Create a webhook
* [count](docs/sdks/webhooks/README.md#count) - Count webhooks
* [~~query~~](docs/sdks/webhooks/README.md#query) - Query webhooks :warning: **Deprecated**
* [generate_secret](docs/sdks/webhooks/README.md#generate_secret) - Generate a webhook secret
* [get](docs/sdks/webhooks/README.md#get) - Retrieve a webhook
* [delete](docs/sdks/webhooks/README.md#delete) - Delete a webhook
* [update](docs/sdks/webhooks/README.md#update) - Update a webhook

### [Websearch](docs/sdks/websearch/README.md)

* [search](docs/sdks/websearch/README.md#search) - Search the web with a selected provider

### [Workspaces](docs/sdks/workspaces/README.md)

* [list](docs/sdks/workspaces/README.md#list) - List workspaces
* [get](docs/sdks/workspaces/README.md#get) - Retrieve a workspace
* [update](docs/sdks/workspaces/README.md#update) - Update a workspace

### [WorkspaceSecurity](docs/sdks/workspacesecurity/README.md)

* [list_domains](docs/sdks/workspacesecurity/README.md#list_domains) - List verified domains
* [create_domain](docs/sdks/workspacesecurity/README.md#create_domain) - Add a domain
* [delete_domain](docs/sdks/workspacesecurity/README.md#delete_domain) - Delete a domain
* [verify_domain](docs/sdks/workspacesecurity/README.md#verify_domain) - Verify a domain
* [get_ip_allowlist](docs/sdks/workspacesecurity/README.md#get_ip_allowlist) - Retrieve the IP allowlist
* [update_ip_allowlist](docs/sdks/workspacesecurity/README.md#update_ip_allowlist) - Enable or disable the IP allowlist
* [add_ip_range](docs/sdks/workspacesecurity/README.md#add_ip_range) - Add an IP range
* [delete_ip_range](docs/sdks/workspacesecurity/README.md#delete_ip_range) - Delete an IP range

### [WorkspaceSettings](docs/sdks/workspacesettingssdk/README.md)

* [get](docs/sdks/workspacesettingssdk/README.md#get) - Retrieve workspace settings
* [update](docs/sdks/workspacesettingssdk/README.md#update) - Update workspace settings

</details>
<!-- End Available Resources and Operations [operations] -->

<!-- Start Server-sent event streaming [eventstream] -->
## Server-sent event streaming

[Server-sent events][mdn-sse] are used to stream content from certain
operations. These operations will expose the stream as [Generator][generator] that
can be consumed using a simple `for` loop. The loop will
terminate when the server no longer has any events to send and closes the
underlying connection.  

The stream is also a [Context Manager][context-manager] and can be used with the `with` statement and will close the
underlying connection when the context is exited.

```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.deployments.stream(key="<key>", identity={
        "id": "contact_01ARZ3NDEKTSV4RRFFQ69G5FAV",
        "display_name": "Jane Doe",
        "email": "jane.doe@example.com",
        "metadata": [
            {
                "department": "Engineering",
                "role": "Senior Developer",
            },
        ],
        "logo_url": "https://example.com/avatars/jane-doe.jpg",
        "tags": [
            "hr",
            "engineering",
        ],
    }, documents=[
        {
            "text": "The refund policy allows customers to return items within 30 days of purchase for a full refund.",
            "metadata": {
                "file_name": "refund_policy.pdf",
                "file_type": "application/pdf",
                "page_number": 1.0,
            },
        },
        {
            "text": "Premium members receive free shipping on all orders over $50.",
            "metadata": {
                "file_name": "membership_benefits.md",
                "file_type": "text/markdown",
            },
        },
    ])

    with res as event_stream:
        for event in event_stream:
            # handle event
            print(event, flush=True)

```

[mdn-sse]: https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events
[generator]: https://book.pythontips.com/en/latest/generators.html
[context-manager]: https://book.pythontips.com/en/latest/context_managers.html
<!-- End Server-sent event streaming [eventstream] -->

<!-- Start File uploads [file-upload] -->
## File uploads

Certain SDK methods accept file objects as part of a request body or multi-part request. It is possible and typically recommended to upload files as a stream rather than reading the entire contents into memory. This avoids excessive memory consumption and potentially crashing with out-of-memory errors when working with very large files. The following example demonstrates how to attach a file stream to a request.

> [!TIP]
>
> For endpoints that handle file uploads bytes arrays can also be used. However, using streams is recommended for large files.
>

```python
from orq_ai_sdk import Orq
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.router.audio.transcriptions.create(model="Malibu", enable_logging=True, diarize=False, tag_audio_events=True, timestamps_granularity="word", temperature=0.5, timestamp_granularities=[
        "word",
        "segment",
    ], retry={
        "count": 3.0,
        "on_codes": [
            429.0,
            500.0,
            502.0,
            503.0,
            504.0,
        ],
    }, load_balancer={
        "type": "weight_based",
        "models": [
            {
                "model": "openai/gpt-4o",
                "weight": 0.7,
            },
        ],
    }, timeout={
        "call_timeout": 30000.0,
    }, orq={
        "fallbacks": [
            {
                "model": "openai/gpt-4o-mini",
            },
        ],
        "retry": {
            "count": 3.0,
            "on_codes": [
                429.0,
                500.0,
                502.0,
                503.0,
                504.0,
            ],
        },
        "identity": {
            "id": "contact_01ARZ3NDEKTSV4RRFFQ69G5FAV",
            "display_name": "Jane Doe",
            "email": "jane.doe@example.com",
            "metadata": [
                {
                    "department": "Engineering",
                    "role": "Senior Developer",
                },
            ],
            "logo_url": "https://example.com/avatars/jane-doe.jpg",
            "tags": [
                "hr",
                "engineering",
            ],
        },
        "load_balancer": {
            "type": "weight_based",
            "models": [
                {
                    "model": "openai/gpt-4o",
                    "weight": 0.7,
                },
                {
                    "model": "anthropic/claude-3-5-sonnet",
                    "weight": 0.3,
                },
            ],
        },
        "timeout": {
            "call_timeout": 30000.0,
        },
    })

    # Handle response
    print(res)

```
<!-- End File uploads [file-upload] -->

<!-- Start Retries [retries] -->
## Retries

Some of the endpoints in this SDK support retries. If you use the SDK without any configuration, it will fall back to the default retry strategy provided by the API. However, the default retry strategy can be overridden on a per-operation basis, or across the entire SDK.

To change the default retry strategy for a single API call, simply provide a `RetryConfig` object to the call:
```python
from orq_ai_sdk import Orq
from orq_ai_sdk.utils import BackoffStrategy, RetryConfig
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.deployments.invoke(key="<key>", stream=False, identity={
        "id": "contact_01ARZ3NDEKTSV4RRFFQ69G5FAV",
        "display_name": "Jane Doe",
        "email": "jane.doe@example.com",
        "metadata": [
            {
                "department": "Engineering",
                "role": "Senior Developer",
            },
        ],
        "logo_url": "https://example.com/avatars/jane-doe.jpg",
        "tags": [
            "hr",
            "engineering",
        ],
    }, documents=[
        {
            "text": "The refund policy allows customers to return items within 30 days of purchase for a full refund.",
            "metadata": {
                "file_name": "refund_policy.pdf",
                "file_type": "application/pdf",
                "page_number": 1.0,
            },
        },
        {
            "text": "Premium members receive free shipping on all orders over $50.",
            "metadata": {
                "file_name": "membership_benefits.md",
                "file_type": "text/markdown",
            },
        },
    ],
        RetryConfig("backoff", BackoffStrategy(1, 50, 1.1, 100), False))

    assert res is not None

    # Handle response
    print(res)

```

If you'd like to override the default retry strategy for all operations that support retries, you can use the `retry_config` optional parameter when initializing the SDK:
```python
from orq_ai_sdk import Orq
from orq_ai_sdk.utils import BackoffStrategy, RetryConfig
import os


with Orq(
    retry_config=RetryConfig("backoff", BackoffStrategy(1, 50, 1.1, 100), False),
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.deployments.invoke(key="<key>", stream=False, identity={
        "id": "contact_01ARZ3NDEKTSV4RRFFQ69G5FAV",
        "display_name": "Jane Doe",
        "email": "jane.doe@example.com",
        "metadata": [
            {
                "department": "Engineering",
                "role": "Senior Developer",
            },
        ],
        "logo_url": "https://example.com/avatars/jane-doe.jpg",
        "tags": [
            "hr",
            "engineering",
        ],
    }, documents=[
        {
            "text": "The refund policy allows customers to return items within 30 days of purchase for a full refund.",
            "metadata": {
                "file_name": "refund_policy.pdf",
                "file_type": "application/pdf",
                "page_number": 1.0,
            },
        },
        {
            "text": "Premium members receive free shipping on all orders over $50.",
            "metadata": {
                "file_name": "membership_benefits.md",
                "file_type": "text/markdown",
            },
        },
    ])

    assert res is not None

    # Handle response
    print(res)

```
<!-- End Retries [retries] -->

<!-- Start Error Handling [errors] -->
## Error Handling

[`OrqError`](./src/orq_ai_sdk/models/orqerror.py) is the base class for all HTTP error responses. It has the following properties:

| Property           | Type             | Description                                                                             |
| ------------------ | ---------------- | --------------------------------------------------------------------------------------- |
| `err.message`      | `str`            | Error message                                                                           |
| `err.status_code`  | `int`            | HTTP response status code eg `404`                                                      |
| `err.headers`      | `httpx.Headers`  | HTTP response headers                                                                   |
| `err.body`         | `str`            | HTTP body. Can be empty string if no body is returned.                                  |
| `err.raw_response` | `httpx.Response` | Raw HTTP response                                                                       |
| `err.data`         |                  | Optional. Some errors may contain structured data. [See Error Classes](#error-classes). |

### Example
```python
from orq_ai_sdk import Orq, models
import os


with Orq(
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:
    res = None
    try:

        res = orq.deployments.invoke(key="<key>", stream=False, identity={
            "id": "contact_01ARZ3NDEKTSV4RRFFQ69G5FAV",
            "display_name": "Jane Doe",
            "email": "jane.doe@example.com",
            "metadata": [
                {
                    "department": "Engineering",
                    "role": "Senior Developer",
                },
            ],
            "logo_url": "https://example.com/avatars/jane-doe.jpg",
            "tags": [
                "hr",
                "engineering",
            ],
        }, documents=[
            {
                "text": "The refund policy allows customers to return items within 30 days of purchase for a full refund.",
                "metadata": {
                    "file_name": "refund_policy.pdf",
                    "file_type": "application/pdf",
                    "page_number": 1.0,
                },
            },
            {
                "text": "Premium members receive free shipping on all orders over $50.",
                "metadata": {
                    "file_name": "membership_benefits.md",
                    "file_type": "text/markdown",
                },
            },
        ])

        assert res is not None

        # Handle response
        print(res)


    except models.OrqError as e:
        # The base class for HTTP error responses
        print(e.message)
        print(e.status_code)
        print(e.body)
        print(e.headers)
        print(e.raw_response)

        # Depending on the method different errors may be thrown
        if isinstance(e, models.ErrorResponse):
            print(e.data.message)  # str
            print(e.data.code)  # Optional[int]
            print(e.data.details)  # Optional[List[Any]]
```

### Error Classes
**Primary error:**
* [`OrqError`](./src/orq_ai_sdk/models/orqerror.py): The base class for HTTP error responses.

<details><summary>Less common errors (137)</summary>

<br />

**Network errors:**
* [`httpx.RequestError`](https://www.python-httpx.org/exceptions/#httpx.RequestError): Base class for request errors.
    * [`httpx.ConnectError`](https://www.python-httpx.org/exceptions/#httpx.ConnectError): HTTP client was unable to make a request to a server.
    * [`httpx.TimeoutException`](https://www.python-httpx.org/exceptions/#httpx.TimeoutException): HTTP request timed out.


**Inherit from [`OrqError`](./src/orq_ai_sdk/models/orqerror.py)**:
* [`ErrorResponse`](./src/orq_ai_sdk/models/errorresponse.py): Applicable to 347 of 462 methods.*
* [`APIErrorResponse`](./src/orq_ai_sdk/models/apierrorresponse.py): Applicable to 10 of 462 methods.*
* [`HonoAPIError`](./src/orq_ai_sdk/models/honoapierror.py): Applicable to 5 of 462 methods.*
* [`PostV2FeedbackFeedbackResponseBody`](./src/orq_ai_sdk/models/postv2feedbackfeedbackresponsebody.py): Bad Request. Status code `400`. Applicable to 1 of 462 methods.*
* [`CompactResponseResponsesResponseBody`](./src/orq_ai_sdk/models/compactresponseresponsesresponsebody.py): Model is required or request is invalid. Status code `400`. Applicable to 1 of 462 methods.*
* [`CreateRouterResponseResponsesResponseResponseBody`](./src/orq_ai_sdk/models/createrouterresponseresponsesresponseresponsebody.py): The request is invalid or previous_response_id does not identify a stored response. See https://docs.orq.ai/reference/errors for the error codes. Status code `400`. Applicable to 1 of 462 methods.*
* [`RetrieveResponseResponsesResponseBody`](./src/orq_ai_sdk/models/retrieveresponseresponsesresponsebody.py): Invalid include value. Status code `400`. Applicable to 1 of 462 methods.*
* [`ListResponseInputItemsResponsesResponseBody`](./src/orq_ai_sdk/models/listresponseinputitemsresponsesresponsebody.py): Invalid limit, order, after or include value. Status code `400`. Applicable to 1 of 462 methods.*
* [`CreateAgentScheduleSchedulesResponseBody`](./src/orq_ai_sdk/models/createagentscheduleschedulesresponsebody.py): Invalid schedule type, expression, or sub-hour cadence. Status code `400`. Applicable to 1 of 462 methods.*
* [`UpdateAgentScheduleSchedulesResponseBody`](./src/orq_ai_sdk/models/updateagentscheduleschedulesresponsebody.py): Invalid type, expression, or sub-hour cadence. Status code `400`. Applicable to 1 of 462 methods.*
* [`TriggerAgentScheduleSchedulesResponseBody`](./src/orq_ai_sdk/models/triggeragentscheduleschedulesresponsebody.py): Schedule is inactive. Status code `400`. Applicable to 1 of 462 methods.*
* [`CreateAnthropicMessageAnthropicResponseBody`](./src/orq_ai_sdk/models/createanthropicmessageanthropicresponsebody.py): The request is malformed or uses a field the model rejects. Status code `400`. Applicable to 1 of 462 methods.*
* [`CountAnthropicMessageTokensAnthropicResponseBody`](./src/orq_ai_sdk/models/countanthropicmessagetokensanthropicresponsebody.py): The request is malformed or uses a field the model rejects. Status code `400`. Applicable to 1 of 462 methods.*
* [`ListAnthropicModelsAnthropicResponseBody`](./src/orq_ai_sdk/models/listanthropicmodelsanthropicresponsebody.py): The request is malformed or uses a field the model rejects. Status code `400`. Applicable to 1 of 462 methods.*
* [`RetrieveAnthropicModelAnthropicResponseBody`](./src/orq_ai_sdk/models/retrieveanthropicmodelanthropicresponsebody.py): The request is malformed or uses a field the model rejects. Status code `400`. Applicable to 1 of 462 methods.*
* [`ListBatchesBatchesResponseBody`](./src/orq_ai_sdk/models/listbatchesbatchesresponsebody.py): Invalid limit, conflicting cursors, or an unknown status or endpoint filter. Status code `400`. Applicable to 1 of 462 methods.*
* [`CreateBatchBatchesResponseBody`](./src/orq_ai_sdk/models/createbatchbatchesresponsebody.py): Invalid body, unsupported endpoint, completion window other than 24h, or an input file that is missing the batch purpose. Status code `400`. Applicable to 1 of 462 methods.*
* [`RetrieveBatchBatchesResponseBody`](./src/orq_ai_sdk/models/retrievebatchbatchesresponsebody.py): The batch id is missing from the path. Status code `400`. Applicable to 1 of 462 methods.*
* [`CancelBatchBatchesResponseBody`](./src/orq_ai_sdk/models/cancelbatchbatchesresponsebody.py): The batch id is missing from the path. Status code `400`. Applicable to 1 of 462 methods.*
* [`DownloadBatchResultsResponseBody`](./src/orq_ai_sdk/models/downloadbatchresultsresponsebody.py): The batch id is missing, or `file` is neither output nor errors. Status code `400`. Applicable to 1 of 462 methods.*
* [`CreateLiveSessionLiveResponseBody`](./src/orq_ai_sdk/models/createlivesessionliveresponsebody.py): Invalid session configuration, SDP offer, transport, or model. Status code `400`. Applicable to 1 of 462 methods.*
* [`SearchWebWebsearchResponseBody`](./src/orq_ai_sdk/models/searchwebwebsearchresponsebody.py): Invalid request, unusable workspace integration, or a blocking guardrail. Check the request fields and workspace integration settings. Status code `400`. Applicable to 1 of 462 methods.*
* [`CreateModerationRouterModerationsResponseBody`](./src/orq_ai_sdk/models/createmoderationroutermoderationsresponsebody.py): Returns validation error. Status code `400`. Applicable to 1 of 462 methods.*
* [`CreateClassifyRouterClassifyResponseBody`](./src/orq_ai_sdk/models/createclassifyrouterclassifyresponsebody.py): Malformed JSON, missing or unsupported model, or invalid retry, timeout, or fallback fields. Status code `400`. Applicable to 1 of 462 methods.*
* [`CreateDecisionsRouterDecisionsResponseBody`](./src/orq_ai_sdk/models/createdecisionsrouterdecisionsresponsebody.py): Malformed JSON, missing or unsupported model, or invalid retry, timeout, or fallback fields. Status code `400`. Applicable to 1 of 462 methods.*
* [`CompactResponseResponsesResponseResponseBody`](./src/orq_ai_sdk/models/compactresponseresponsesresponseresponsebody.py): Unauthorized. Status code `401`. Applicable to 1 of 462 methods.*
* [`CreateRouterResponseResponsesResponse401ResponseBody`](./src/orq_ai_sdk/models/createrouterresponseresponsesresponse401responsebody.py): Authentication required. See https://docs.orq.ai/reference/errors for the error codes. Status code `401`. Applicable to 1 of 462 methods.*
* [`DeleteResponseResponsesResponseBody`](./src/orq_ai_sdk/models/deleteresponseresponsesresponsebody.py): Missing, invalid, expired or revoked API key. Status code `401`. Applicable to 1 of 462 methods.*
* [`RetrieveResponseResponsesResponseResponseBody`](./src/orq_ai_sdk/models/retrieveresponseresponsesresponseresponsebody.py): Missing, invalid, expired or revoked API key. Status code `401`. Applicable to 1 of 462 methods.*
* [`ListResponseInputItemsResponsesResponseResponseBody`](./src/orq_ai_sdk/models/listresponseinputitemsresponsesresponseresponsebody.py): Missing, invalid, expired or revoked API key. Status code `401`. Applicable to 1 of 462 methods.*
* [`CreateAnthropicMessageAnthropicResponseResponseBody`](./src/orq_ai_sdk/models/createanthropicmessageanthropicresponseresponsebody.py): Missing or invalid API key. Status code `401`. Applicable to 1 of 462 methods.*
* [`CountAnthropicMessageTokensAnthropicResponseResponseBody`](./src/orq_ai_sdk/models/countanthropicmessagetokensanthropicresponseresponsebody.py): Missing or invalid API key. Status code `401`. Applicable to 1 of 462 methods.*
* [`ListAnthropicModelsAnthropicResponseResponseBody`](./src/orq_ai_sdk/models/listanthropicmodelsanthropicresponseresponsebody.py): Missing or invalid API key. Status code `401`. Applicable to 1 of 462 methods.*
* [`RetrieveAnthropicModelAnthropicResponseResponseBody`](./src/orq_ai_sdk/models/retrieveanthropicmodelanthropicresponseresponsebody.py): Missing or invalid API key. Status code `401`. Applicable to 1 of 462 methods.*
* [`ListBatchesBatchesResponseResponseBody`](./src/orq_ai_sdk/models/listbatchesbatchesresponseresponsebody.py): Missing, invalid, expired or revoked API key. Status code `401`. Applicable to 1 of 462 methods.*
* [`CreateBatchBatchesResponseResponseBody`](./src/orq_ai_sdk/models/createbatchbatchesresponseresponsebody.py): Missing, invalid, expired or revoked API key. Status code `401`. Applicable to 1 of 462 methods.*
* [`RetrieveBatchBatchesResponseResponseBody`](./src/orq_ai_sdk/models/retrievebatchbatchesresponseresponsebody.py): Missing, invalid, expired or revoked API key. Status code `401`. Applicable to 1 of 462 methods.*
* [`CancelBatchBatchesResponseResponseBody`](./src/orq_ai_sdk/models/cancelbatchbatchesresponseresponsebody.py): Missing, invalid, expired or revoked API key. Status code `401`. Applicable to 1 of 462 methods.*
* [`DownloadBatchResultsBatchesResponseBody`](./src/orq_ai_sdk/models/downloadbatchresultsbatchesresponsebody.py): Missing, invalid, expired or revoked API key. Status code `401`. Applicable to 1 of 462 methods.*
* [`CreateLiveSessionLiveResponseResponseBody`](./src/orq_ai_sdk/models/createlivesessionliveresponseresponsebody.py): Missing or invalid API key. Status code `401`. Applicable to 1 of 462 methods.*
* [`SearchWebWebsearchResponseResponseBody`](./src/orq_ai_sdk/models/searchwebwebsearchresponseresponsebody.py): Missing or invalid API key. Send a valid API key in the Authorization header. Status code `401`. Applicable to 1 of 462 methods.*
* [`CreateEmbeddingRouterEmbeddingsResponseBody`](./src/orq_ai_sdk/models/createembeddingrouterembeddingsresponsebody.py): Authentication required. Status code `401`. Applicable to 1 of 462 methods.*
* [`CreateClassifyRouterClassifyResponseResponseBody`](./src/orq_ai_sdk/models/createclassifyrouterclassifyresponseresponsebody.py): Missing, invalid, expired or revoked API key. Status code `401`. Applicable to 1 of 462 methods.*
* [`CreateDecisionsRouterDecisionsResponseResponseBody`](./src/orq_ai_sdk/models/createdecisionsrouterdecisionsresponseresponsebody.py): Missing, invalid, expired or revoked API key. Status code `401`. Applicable to 1 of 462 methods.*
* [`ListRealtimeModelsRealtimeModelsResponseBody`](./src/orq_ai_sdk/models/listrealtimemodelsrealtimemodelsresponsebody.py): Missing or invalid API key. Status code `401`. Applicable to 1 of 462 methods.*
* [`RetrieveRealtimeModelRealtimeModelsResponseBody`](./src/orq_ai_sdk/models/retrieverealtimemodelrealtimemodelsresponsebody.py): Missing or invalid API key. Status code `401`. Applicable to 1 of 462 methods.*
* [`CreateLiveSessionLiveResponse402ResponseBody`](./src/orq_ai_sdk/models/createlivesessionliveresponse402responsebody.py): Credits or a matching spending limit cannot cover the session. Status code `402`. Applicable to 1 of 462 methods.*
* [`SearchWebWebsearchResponse402ResponseBody`](./src/orq_ai_sdk/models/searchwebwebsearchresponse402responsebody.py): Managed search requires a positive platform credit balance. Add credits before retrying. BYOK does not require platform credits. Status code `402`. Applicable to 1 of 462 methods.*
* [`DeleteResponseResponsesResponseResponseBody`](./src/orq_ai_sdk/models/deleteresponseresponsesresponseresponsebody.py): The API key lacks permission to delete responses. Status code `403`. Applicable to 1 of 462 methods.*
* [`RetrieveResponseResponsesResponse403ResponseBody`](./src/orq_ai_sdk/models/retrieveresponseresponsesresponse403responsebody.py): The API key lacks permission to view responses. Status code `403`. Applicable to 1 of 462 methods.*
* [`ListResponseInputItemsResponsesResponse403ResponseBody`](./src/orq_ai_sdk/models/listresponseinputitemsresponsesresponse403responsebody.py): The API key lacks permission to view responses. Status code `403`. Applicable to 1 of 462 methods.*
* [`ListBatchesBatchesResponse403ResponseBody`](./src/orq_ai_sdk/models/listbatchesbatchesresponse403responsebody.py): The API key lacks the `batches` permission. Returns `permission_denied`. Status code `403`. Applicable to 1 of 462 methods.*
* [`CreateBatchBatchesResponse403ResponseBody`](./src/orq_ai_sdk/models/createbatchbatchesresponse403responsebody.py): The API key lacks the `batches` permission, or `classify` for Decisions batches. Returns `permission_denied`. Status code `403`. Applicable to 1 of 462 methods.*
* [`RetrieveBatchBatchesResponse403ResponseBody`](./src/orq_ai_sdk/models/retrievebatchbatchesresponse403responsebody.py): The API key lacks the `batches` permission. Returns `permission_denied`. Status code `403`. Applicable to 1 of 462 methods.*
* [`CancelBatchBatchesResponse403ResponseBody`](./src/orq_ai_sdk/models/cancelbatchbatchesresponse403responsebody.py): The API key lacks the `batches` permission. Returns `permission_denied`. Status code `403`. Applicable to 1 of 462 methods.*
* [`DownloadBatchResultsBatchesResponseResponseBody`](./src/orq_ai_sdk/models/downloadbatchresultsbatchesresponseresponsebody.py): The API key lacks the `batches` permission. Returns `permission_denied`. Status code `403`. Applicable to 1 of 462 methods.*
* [`CreateLiveSessionLiveResponse403ResponseBody`](./src/orq_ai_sdk/models/createlivesessionliveresponse403responsebody.py): The API key lacks realtime.execute or cannot access the model. Status code `403`. Applicable to 1 of 462 methods.*
* [`SearchWebWebsearchResponse403ResponseBody`](./src/orq_ai_sdk/models/searchwebwebsearchresponse403responsebody.py): The API key lacks websearch.execute permission. Status code `403`. Applicable to 1 of 462 methods.*
* [`CreateClassifyRouterClassifyResponse403ResponseBody`](./src/orq_ai_sdk/models/createclassifyrouterclassifyresponse403responsebody.py): The API key lacks classify permission, or the workspace or project cannot access the model. Status code `403`. Applicable to 1 of 462 methods.*
* [`CreateDecisionsRouterDecisionsResponse403ResponseBody`](./src/orq_ai_sdk/models/createdecisionsrouterdecisionsresponse403responsebody.py): The API key lacks classify permission, or the workspace or project cannot access the model. Status code `403`. Applicable to 1 of 462 methods.*
* [`ListRealtimeModelsRealtimeModelsResponseResponseBody`](./src/orq_ai_sdk/models/listrealtimemodelsrealtimemodelsresponseresponsebody.py): The key lacks model.view. Status code `403`. Applicable to 1 of 462 methods.*
* [`RetrieveRealtimeModelRealtimeModelsResponseResponseBody`](./src/orq_ai_sdk/models/retrieverealtimemodelrealtimemodelsresponseresponsebody.py): The key lacks model.view. Status code `403`. Applicable to 1 of 462 methods.*
* [`DeleteAgentResponseBody`](./src/orq_ai_sdk/models/deleteagentresponsebody.py): Agent not found. The specified agent key does not exist in the workspace or has already been deleted. Status code `404`. Applicable to 1 of 462 methods.*
* [`RetrieveAgentRequestAgentsResponseBody`](./src/orq_ai_sdk/models/retrieveagentrequestagentsresponsebody.py): Agent not found. The specified agent key does not exist in the workspace or you do not have permission to access it. Status code `404`. Applicable to 1 of 462 methods.*
* [`UpdateAgentAgentsResponseBody`](./src/orq_ai_sdk/models/updateagentagentsresponsebody.py): Agent not found. The specified agent key does not exist in the workspace or you do not have permission to modify it. Status code `404`. Applicable to 1 of 462 methods.*
* [`StreamRunAgentAgentsResponseBody`](./src/orq_ai_sdk/models/streamrunagentagentsresponsebody.py): Model not found. Status code `404`. Applicable to 1 of 462 methods.*
* [`StreamAgentAgentsResponseBody`](./src/orq_ai_sdk/models/streamagentagentsresponsebody.py): Agent not found. Status code `404`. Applicable to 1 of 462 methods.*
* [`UpdatePromptResponseBody`](./src/orq_ai_sdk/models/updatepromptresponsebody.py): Prompt not found. Status code `404`. Applicable to 1 of 462 methods.*
* [`DeletePromptResponseBody`](./src/orq_ai_sdk/models/deletepromptresponsebody.py): Prompt not found. Status code `404`. Applicable to 1 of 462 methods.*
* [`GetPromptVersionPromptsResponseBody`](./src/orq_ai_sdk/models/getpromptversionpromptsresponsebody.py): Not Found - The prompt or prompt version does not exist. Status code `404`. Applicable to 1 of 462 methods.*
* [`GetEvalsEvalsResponseBody`](./src/orq_ai_sdk/models/getevalsevalsresponsebody.py): Workspace ID is not found on the request. Status code `404`. Applicable to 1 of 462 methods.*
* [`CreateEvalEvalsResponseBody`](./src/orq_ai_sdk/models/createevalevalsresponsebody.py): Workspace ID is not found on the request. Status code `404`. Applicable to 1 of 462 methods.*
* [`GetEvalEvalsResponseBody`](./src/orq_ai_sdk/models/getevalevalsresponsebody.py): No evaluator with this id exists in the authenticated workspace, or the request carries no workspace. Status code `404`. Applicable to 1 of 462 methods.*
* [`DeleteEvalResponseBody`](./src/orq_ai_sdk/models/deleteevalresponsebody.py): Workspace ID is not found on the request. Status code `404`. Applicable to 1 of 462 methods.*
* [`UpdateEvalEvalsResponseBody`](./src/orq_ai_sdk/models/updateevalevalsresponsebody.py): Workspace ID is not found on the request. Status code `404`. Applicable to 1 of 462 methods.*
* [`PostV2FeedbackFeedbackResponseResponseBody`](./src/orq_ai_sdk/models/postv2feedbackfeedbackresponseresponsebody.py): Workspace, trace, or feedback property was not found. Status code `404`. Applicable to 1 of 462 methods.*
* [`PostV2FeedbackRemoveFeedbackResponseBody`](./src/orq_ai_sdk/models/postv2feedbackremovefeedbackresponsebody.py): Workspace ID is not found on the request. Status code `404`. Applicable to 1 of 462 methods.*
* [`RetrieveModelModelsResponseBody`](./src/orq_ai_sdk/models/retrievemodelmodelsresponsebody.py): Model not found. Status code `404`. Applicable to 1 of 462 methods.*
* [`UpdateToolToolsResponseBody`](./src/orq_ai_sdk/models/updatetooltoolsresponsebody.py): Tool not found. Status code `404`. Applicable to 1 of 462 methods.*
* [`GetV2ToolsToolIDVersionsToolsResponseBody`](./src/orq_ai_sdk/models/getv2toolstoolidversionstoolsresponsebody.py): Tool not found. Status code `404`. Applicable to 1 of 462 methods.*
* [`GetV2ToolsToolIDVersionsVersionIDToolsResponseBody`](./src/orq_ai_sdk/models/getv2toolstoolidversionsversionidtoolsresponsebody.py): Tool or version not found. Status code `404`. Applicable to 1 of 462 methods.*
* [`CreateRouterResponseResponsesResponse404ResponseBody`](./src/orq_ai_sdk/models/createrouterresponseresponsesresponse404responsebody.py): The requested model, integration, conversation, agent, agent version or tool was not found. See https://docs.orq.ai/reference/errors for the error codes. Status code `404`. Applicable to 1 of 462 methods.*
* [`DeleteResponseResponsesResponse404ResponseBody`](./src/orq_ai_sdk/models/deleteresponseresponsesresponse404responsebody.py): Response not found. Status code `404`. Applicable to 1 of 462 methods.*
* [`RetrieveResponseResponsesResponse404ResponseBody`](./src/orq_ai_sdk/models/retrieveresponseresponsesresponse404responsebody.py): Response not found. Status code `404`. Applicable to 1 of 462 methods.*
* [`ListResponseInputItemsResponsesResponse404ResponseBody`](./src/orq_ai_sdk/models/listresponseinputitemsresponsesresponse404responsebody.py): Response not found. Status code `404`. Applicable to 1 of 462 methods.*
* [`CreateAgentScheduleSchedulesResponseResponseBody`](./src/orq_ai_sdk/models/createagentscheduleschedulesresponseresponsebody.py): Agent (or agent version, when agent_tag is set) not found. Status code `404`. Applicable to 1 of 462 methods.*
* [`DeleteAgentScheduleResponseBody`](./src/orq_ai_sdk/models/deleteagentscheduleresponsebody.py): Schedule not found, or belongs to a different agent. Status code `404`. Applicable to 1 of 462 methods.*
* [`RetrieveAgentScheduleSchedulesResponseBody`](./src/orq_ai_sdk/models/retrieveagentscheduleschedulesresponsebody.py): Schedule not found, or belongs to a different agent. Status code `404`. Applicable to 1 of 462 methods.*
* [`UpdateAgentScheduleSchedulesResponseResponseBody`](./src/orq_ai_sdk/models/updateagentscheduleschedulesresponseresponsebody.py): Schedule or agent version not found. Status code `404`. Applicable to 1 of 462 methods.*
* [`TriggerAgentScheduleSchedulesResponseResponseBody`](./src/orq_ai_sdk/models/triggeragentscheduleschedulesresponseresponsebody.py): Schedule not found, or belongs to a different agent. Status code `404`. Applicable to 1 of 462 methods.*
* [`RetrieveAnthropicModelAnthropicResponse404ResponseBody`](./src/orq_ai_sdk/models/retrieveanthropicmodelanthropicresponse404responsebody.py): Model not found. Status code `404`. Applicable to 1 of 462 methods.*
* [`CreateBatchBatchesResponse404ResponseBody`](./src/orq_ai_sdk/models/createbatchbatchesresponse404responsebody.py): The input file does not exist in the caller's projects. Status code `404`. Applicable to 1 of 462 methods.*
* [`RetrieveBatchBatchesResponse404ResponseBody`](./src/orq_ai_sdk/models/retrievebatchbatchesresponse404responsebody.py): No batch with this id is visible to the API key's projects. Status code `404`. Applicable to 1 of 462 methods.*
* [`CancelBatchBatchesResponse404ResponseBody`](./src/orq_ai_sdk/models/cancelbatchbatchesresponse404responsebody.py): No batch with this id is visible to the API key's projects. Status code `404`. Applicable to 1 of 462 methods.*
* [`DownloadBatchResultsBatchesResponse404ResponseBody`](./src/orq_ai_sdk/models/downloadbatchresultsbatchesresponse404responsebody.py): No batch with this id is visible to the API key's projects. Status code `404`. Applicable to 1 of 462 methods.*
* [`CreateLiveSessionLiveResponse404ResponseBody`](./src/orq_ai_sdk/models/createlivesessionliveresponse404responsebody.py): The requested model does not exist. Status code `404`. Applicable to 1 of 462 methods.*
* [`RetrieveRealtimeModelRealtimeModelsResponse404ResponseBody`](./src/orq_ai_sdk/models/retrieverealtimemodelrealtimemodelsresponse404responsebody.py): Realtime model unavailable to this project. Status code `404`. Applicable to 1 of 462 methods.*
* [`CreateClassifyRouterClassifyResponse408ResponseBody`](./src/orq_ai_sdk/models/createclassifyrouterclassifyresponse408responsebody.py): The final model call exceeded its timeout after available retries and fallbacks were exhausted. Status code `408`. Applicable to 1 of 462 methods.*
* [`CreateDecisionsRouterDecisionsResponse408ResponseBody`](./src/orq_ai_sdk/models/createdecisionsrouterdecisionsresponse408responsebody.py): The final model call exceeded its timeout after available retries and fallbacks were exhausted. Status code `408`. Applicable to 1 of 462 methods.*
* [`DeleteAgentAgentsResponseBody`](./src/orq_ai_sdk/models/deleteagentagentsresponsebody.py): Agent has active deployments or runs in progress. Status code `409`. Applicable to 1 of 462 methods.*
* [`DeleteEvalEvalsResponseBody`](./src/orq_ai_sdk/models/deleteevalevalsresponsebody.py): The evaluator is still referenced as an evaluator or guardrail by one or more deployments. Status code `409`. Applicable to 1 of 462 methods.*
* [`DownloadBatchResultsBatchesResponse409ResponseBody`](./src/orq_ai_sdk/models/downloadbatchresultsbatchesresponse409responsebody.py): The batch has not reached a terminal status yet (`invalid_request`), or it has no result file (`output_unavailable` for a missing error or output file). Status code `409`. Applicable to 1 of 462 methods.*
* [`SearchWebWebsearchResponse415ResponseBody`](./src/orq_ai_sdk/models/searchwebwebsearchresponse415responsebody.py): Unsupported or missing Content-Type. Send application/json; an optional charset parameter is accepted. Status code `415`. Applicable to 1 of 462 methods.*
* [`SearchWebWebsearchResponse422ResponseBody`](./src/orq_ai_sdk/models/searchwebwebsearchresponse422responsebody.py): A configured guardrail evaluator could not complete its evaluation. Status code `422`. Applicable to 1 of 462 methods.*
* [`CreateClassifyRouterClassifyResponse422ResponseBody`](./src/orq_ai_sdk/models/createclassifyrouterclassifyresponse422responsebody.py): The state or a question violates the classification contract. Status code `422`. Applicable to 1 of 462 methods.*
* [`CreateDecisionsRouterDecisionsResponse422ResponseBody`](./src/orq_ai_sdk/models/createdecisionsrouterdecisionsresponse422responsebody.py): The state or a question violates the classification contract. Status code `422`. Applicable to 1 of 462 methods.*
* [`CreateTranscriptionRouterAudioTranscriptionsResponseBody`](./src/orq_ai_sdk/models/createtranscriptionrouteraudiotranscriptionsresponsebody.py): Returns validation error. Status code `422`. Applicable to 1 of 462 methods.*
* [`CreateTranslationRouterAudioTranslationsResponseBody`](./src/orq_ai_sdk/models/createtranslationrouteraudiotranslationsresponsebody.py): Returns validation error. Status code `422`. Applicable to 1 of 462 methods.*
* [`CreateRouterResponseResponsesResponse429ResponseBody`](./src/orq_ai_sdk/models/createrouterresponseresponsesresponse429responsebody.py): Rate limit or budget exceeded. See https://docs.orq.ai/ai-gateway/features/rate-limits for the error codes. Status code `429`. Applicable to 1 of 462 methods.*
* [`CreateAnthropicMessageAnthropicResponse429ResponseBody`](./src/orq_ai_sdk/models/createanthropicmessageanthropicresponse429responsebody.py): Rate limit reached. Status code `429`. Applicable to 1 of 462 methods.*
* [`CreateLiveSessionLiveResponse429ResponseBody`](./src/orq_ai_sdk/models/createlivesessionliveresponse429responsebody.py): A rate limit or budget was reached. Status code `429`. Applicable to 1 of 462 methods.*
* [`SearchWebWebsearchResponse429ResponseBody`](./src/orq_ai_sdk/models/searchwebwebsearchresponse429responsebody.py): A workspace or provider rate limit, or a matching budget, was reached. Wait before retrying or raise the budget. Status code `429`. Applicable to 1 of 462 methods.*
* [`CreateClassifyRouterClassifyResponse429ResponseBody`](./src/orq_ai_sdk/models/createclassifyrouterclassifyresponse429responsebody.py): A plan rate limit, budget or provider rate limit was exceeded. Status code `429`. Applicable to 1 of 462 methods.*
* [`CreateDecisionsRouterDecisionsResponse429ResponseBody`](./src/orq_ai_sdk/models/createdecisionsrouterdecisionsresponse429responsebody.py): A plan rate limit, budget or provider rate limit was exceeded. Status code `429`. Applicable to 1 of 462 methods.*
* [`KnowledgeAPIError`](./src/orq_ai_sdk/models/knowledgeapierror.py): An error has occured. Status code `500`. Applicable to 1 of 462 methods.*
* [`ListBatchesBatchesResponse500ResponseBody`](./src/orq_ai_sdk/models/listbatchesbatchesresponse500responsebody.py): An internal error occurred. Status code `500`. Applicable to 1 of 462 methods.*
* [`CreateBatchBatchesResponse500ResponseBody`](./src/orq_ai_sdk/models/createbatchbatchesresponse500responsebody.py): An internal error occurred. Status code `500`. Applicable to 1 of 462 methods.*
* [`RetrieveBatchBatchesResponse500ResponseBody`](./src/orq_ai_sdk/models/retrievebatchbatchesresponse500responsebody.py): An internal error occurred. Status code `500`. Applicable to 1 of 462 methods.*
* [`CancelBatchBatchesResponse500ResponseBody`](./src/orq_ai_sdk/models/cancelbatchbatchesresponse500responsebody.py): An internal error occurred. Status code `500`. Applicable to 1 of 462 methods.*
* [`DownloadBatchResultsBatchesResponse500ResponseBody`](./src/orq_ai_sdk/models/downloadbatchresultsbatchesresponse500responsebody.py): An internal error occurred. Status code `500`. Applicable to 1 of 462 methods.*
* [`SearchWebWebsearchResponse500ResponseBody`](./src/orq_ai_sdk/models/searchwebwebsearchresponse500responsebody.py): Unexpected gateway error. Include the trace ID, if available, when reporting the failure. Status code `500`. Applicable to 1 of 462 methods.*
* [`CreateClassifyRouterClassifyResponse500ResponseBody`](./src/orq_ai_sdk/models/createclassifyrouterclassifyresponse500responsebody.py): An internal model-resolution error occurred. Status code `500`. Applicable to 1 of 462 methods.*
* [`CreateDecisionsRouterDecisionsResponse500ResponseBody`](./src/orq_ai_sdk/models/createdecisionsrouterdecisionsresponse500responsebody.py): An internal model-resolution error occurred. Status code `500`. Applicable to 1 of 462 methods.*
* [`CompactResponseResponsesResponse502ResponseBody`](./src/orq_ai_sdk/models/compactresponseresponsesresponse502responsebody.py): Failed to compact conversation. Status code `502`. Applicable to 1 of 462 methods.*
* [`CreateLiveSessionLiveResponse502ResponseBody`](./src/orq_ai_sdk/models/createlivesessionliveresponse502responsebody.py): The upstream provider could not establish the session. Status code `502`. Applicable to 1 of 462 methods.*
* [`SearchWebWebsearchResponse502ResponseBody`](./src/orq_ai_sdk/models/searchwebwebsearchresponse502responsebody.py): The search provider, PII detector, or guardrail service failed. Invalid upstream credentials can also produce this response. Status code `502`. Applicable to 1 of 462 methods.*
* [`CreateClassifyRouterClassifyResponse502ResponseBody`](./src/orq_ai_sdk/models/createclassifyrouterclassifyresponse502responsebody.py): The upstream provider failed or returned an invalid classification response. Status code `502`. Applicable to 1 of 462 methods.*
* [`CreateDecisionsRouterDecisionsResponse502ResponseBody`](./src/orq_ai_sdk/models/createdecisionsrouterdecisionsresponse502responsebody.py): The upstream provider failed or returned an invalid classification response. Status code `502`. Applicable to 1 of 462 methods.*
* [`CreateAnthropicMessageAnthropicResponse503ResponseBody`](./src/orq_ai_sdk/models/createanthropicmessageanthropicresponse503responsebody.py): The upstream provider is overloaded. Status code `503`. Applicable to 1 of 462 methods.*
* [`CreateLiveSessionLiveResponse503ResponseBody`](./src/orq_ai_sdk/models/createlivesessionliveresponse503responsebody.py): Realtime usage accounting is unavailable. Status code `503`. Applicable to 1 of 462 methods.*
* [`SearchWebWebsearchResponse503ResponseBody`](./src/orq_ai_sdk/models/searchwebwebsearchresponse503responsebody.py): The gateway could not load workspace integrations. Retry when the credential store is available. Status code `503`. Applicable to 1 of 462 methods.*
* [`SearchWebWebsearchResponse504ResponseBody`](./src/orq_ai_sdk/models/searchwebwebsearchresponse504responsebody.py): The provider request timed out or was cancelled. Status code `504`. Applicable to 1 of 462 methods.*
* [`ResponseValidationError`](./src/orq_ai_sdk/models/responsevalidationerror.py): Type mismatch between the response data and the expected Pydantic model. Provides access to the Pydantic validation error via the `cause` attribute.

</details>

\* Check [the method documentation](#available-resources-and-operations) to see if the error is applicable.
<!-- End Error Handling [errors] -->

<!-- Start Server Selection [server] -->
## Server Selection

### Override Server URL Per-Client

The default server can be overridden globally by passing a URL to the `server_url: str` optional parameter when initializing the SDK client instance. For example:
```python
from orq_ai_sdk import Orq
import os


with Orq(
    server_url="https://my.orq.ai",
    api_key=os.getenv("ORQ_API_KEY"),
) as orq:

    res = orq.deployments.invoke(key="<key>", stream=False, identity={
        "id": "contact_01ARZ3NDEKTSV4RRFFQ69G5FAV",
        "display_name": "Jane Doe",
        "email": "jane.doe@example.com",
        "metadata": [
            {
                "department": "Engineering",
                "role": "Senior Developer",
            },
        ],
        "logo_url": "https://example.com/avatars/jane-doe.jpg",
        "tags": [
            "hr",
            "engineering",
        ],
    }, documents=[
        {
            "text": "The refund policy allows customers to return items within 30 days of purchase for a full refund.",
            "metadata": {
                "file_name": "refund_policy.pdf",
                "file_type": "application/pdf",
                "page_number": 1.0,
            },
        },
        {
            "text": "Premium members receive free shipping on all orders over $50.",
            "metadata": {
                "file_name": "membership_benefits.md",
                "file_type": "text/markdown",
            },
        },
    ])

    assert res is not None

    # Handle response
    print(res)

```
<!-- End Server Selection [server] -->

<!-- Start Custom HTTP Client [http-client] -->
## Custom HTTP Client

The Python SDK makes API calls using the [httpx](https://www.python-httpx.org/) HTTP library.  In order to provide a convenient way to configure timeouts, cookies, proxies, custom headers, and other low-level configuration, you can initialize the SDK client with your own HTTP client instance.
Depending on whether you are using the sync or async version of the SDK, you can pass an instance of `HttpClient` or `AsyncHttpClient` respectively, which are Protocol's ensuring that the client has the necessary methods to make API calls.
This allows you to wrap the client with your own custom logic, such as adding custom headers, logging, or error handling, or you can just pass an instance of `httpx.Client` or `httpx.AsyncClient` directly.

For example, you could specify a header for every request that this sdk makes as follows:
```python
from orq_ai_sdk import Orq
import httpx

http_client = httpx.Client(headers={"x-custom-header": "someValue"})
s = Orq(client=http_client)
```

or you could wrap the client with your own custom logic:
```python
from orq_ai_sdk import Orq
from orq_ai_sdk.httpclient import AsyncHttpClient
import httpx

class CustomClient(AsyncHttpClient):
    client: AsyncHttpClient

    def __init__(self, client: AsyncHttpClient):
        self.client = client

    async def send(
        self,
        request: httpx.Request,
        *,
        stream: bool = False,
        auth: Union[
            httpx._types.AuthTypes, httpx._client.UseClientDefault, None
        ] = httpx.USE_CLIENT_DEFAULT,
        follow_redirects: Union[
            bool, httpx._client.UseClientDefault
        ] = httpx.USE_CLIENT_DEFAULT,
    ) -> httpx.Response:
        request.headers["Client-Level-Header"] = "added by client"

        return await self.client.send(
            request, stream=stream, auth=auth, follow_redirects=follow_redirects
        )

    def build_request(
        self,
        method: str,
        url: httpx._types.URLTypes,
        *,
        content: Optional[httpx._types.RequestContent] = None,
        data: Optional[httpx._types.RequestData] = None,
        files: Optional[httpx._types.RequestFiles] = None,
        json: Optional[Any] = None,
        params: Optional[httpx._types.QueryParamTypes] = None,
        headers: Optional[httpx._types.HeaderTypes] = None,
        cookies: Optional[httpx._types.CookieTypes] = None,
        timeout: Union[
            httpx._types.TimeoutTypes, httpx._client.UseClientDefault
        ] = httpx.USE_CLIENT_DEFAULT,
        extensions: Optional[httpx._types.RequestExtensions] = None,
    ) -> httpx.Request:
        return self.client.build_request(
            method,
            url,
            content=content,
            data=data,
            files=files,
            json=json,
            params=params,
            headers=headers,
            cookies=cookies,
            timeout=timeout,
            extensions=extensions,
        )

s = Orq(async_client=CustomClient(httpx.AsyncClient()))
```
### httpx2 (Pydantic's httpx fork)

[httpx2](https://httpx2.pydantic.dev/) is Pydantic's maintained fork of `httpx`. To run this SDK on httpx2, call `alias_httpx()` at your program's entry point, before importing the SDK, so every `import httpx` — including the ones inside the SDK — resolves to `httpx2`:
```python
import httpx2

httpx2.alias_httpx()

from orq_ai_sdk import Orq

s = Orq()
```

An SDK can also be generated against httpx2 directly, so it depends on the fork instead of `httpx`, by setting `python.httpClientLibrary: httpx2` in `gen.yaml`.
<!-- End Custom HTTP Client [http-client] -->

<!-- Start Resource Management [resource-management] -->
## Resource Management

The `Orq` class implements the context manager protocol and registers a finalizer function to close the underlying sync and async HTTPX clients it uses under the hood. This will close HTTP connections, release memory and free up other resources held by the SDK. In short-lived Python programs and notebooks that make a few SDK method calls, resource management may not be a concern. However, in longer-lived programs, it is beneficial to create a single SDK instance via a [context manager][context-manager] and reuse it across the application.

[context-manager]: https://docs.python.org/3/reference/datamodel.html#context-managers

```python
from orq_ai_sdk import Orq
import os
def main():

    with Orq(
        api_key=os.getenv("ORQ_API_KEY"),
    ) as orq:
        # Rest of application here...
        pass


# Or when using async:
async def amain():

    async with Orq(
        api_key=os.getenv("ORQ_API_KEY"),
    ) as orq:
        # Rest of application here...
        pass
```
<!-- End Resource Management [resource-management] -->

<!-- Start Debugging [debug] -->
## Debugging

You can setup your SDK to emit debug logs for SDK requests and responses.

You can pass your own logger class directly into your SDK.
```python
from orq_ai_sdk import Orq
import logging

logging.basicConfig(level=logging.DEBUG)
s = Orq(debug_logger=logging.getLogger("orq_ai_sdk"))
```

You can also enable a default debug logger by setting an environment variable `ORQ_DEBUG` to `true`, `1`, `yes` or `on` (case-insensitive). Any other value leaves it off.
<!-- End Debugging [debug] -->

<!-- Placeholder for Future Speakeasy SDK Sections -->

# Development

## Maturity

This SDK is in beta, and there may be breaking changes between versions without a major version update. Therefore, we recommend pinning usage
to a specific package version. This way, you can install the same version each time without breaking changes unless you are intentionally
looking for the latest version.

## Contributions

While we value open-source contributions to this SDK, this library is generated programmatically. Any manual changes added to internal files will be overwritten on the next generation. 
We look forward to hearing your feedback. Feel free to open a PR or an issue with a proof of concept and we'll do our best to include it in a future release. 

### SDK Created by [Speakeasy](https://www.speakeasy.com/?utm_source=orq-ai-sdk&utm_campaign=python)
