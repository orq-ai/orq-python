# SandboxCommandState

Check exit_code when completed. An interrupted outcome is uncertain. Inspect the workspace before starting another command.

## Example Usage

```python
from orq_ai_sdk.models import SandboxCommandState
value: SandboxCommandState = "running"
```


## Values

- `"running"`
- `"completed"`
- `"timed_out"`
- `"canceled"`
- `"failed"`
- `"interrupted"`
