# State

After worker loss, resume can recover a failed sandbox with a verified durable workspace. Other failed sandboxes retain history and usage until deletion or expiry.

## Example Usage

```python
from orq_ai_sdk.models import State
value: State = "created"
```


## Values

- `"created"`
- `"starting"`
- `"running"`
- `"stopping"`
- `"suspended"`
- `"failed"`
- `"deleting"`
