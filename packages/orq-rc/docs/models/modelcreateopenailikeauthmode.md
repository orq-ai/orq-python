# ModelCreateOpenAILikeAuthMode

How orq authenticates to the endpoint. api_key, the default, sends api_key as a bearer token. workload_federation sends a token from the outbound connection named by outbound_connection_id, which is required with it, and stores no secret.

## Example Usage

```python
from orq_ai_sdk.models import ModelCreateOpenAILikeAuthMode
value: ModelCreateOpenAILikeAuthMode = "api_key"
```


## Values

- `"api_key"`
- `"workload_federation"`
