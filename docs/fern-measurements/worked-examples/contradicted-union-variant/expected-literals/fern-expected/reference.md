# Reference
## Routes
<details><summary><code>client.routes.<a href="src/fern/routes/client.py#L29-L68">create_route</a>(...) -> bool</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, StreamRouteState, Ingress, Backend
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.routes.create_route(
    name="lanes",
    desired_state=StreamRouteState(
        route_type="STREAM",
        ingress=Ingress(
            path="/api/lanes/",
        ),
        backend=Backend(
            pool="first",
        ),
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**desired_state:** `RouteState` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

