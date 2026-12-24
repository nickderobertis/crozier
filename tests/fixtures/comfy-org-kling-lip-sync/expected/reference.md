# Reference
<details><summary><code>client.<a href="src/fern/client.py#L105-L149">run_router_model</a>(...) -> KlingLipSyncResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, KlingLipSyncInputObjectThree, KlingLipSyncInputObjectThreeMode

client = FernApi(
    api_key="<value>",
    base_url="https://yourhost.com/path/to/api",
)

client.run_router_model(
    input=KlingLipSyncInputObjectThree(
        mode=KlingLipSyncInputObjectThreeMode.TEXT2VIDEO,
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

**input:** `KlingLipSyncInputObject` 
    
</dd>
</dl>

<dl>
<dd>

**callback_url:** `typing.Optional[str]` — The callback notification address. Server will notify when the task status changes. Ignored: comfy-api drops this field before forwarding; Comfy Router polls on your behalf.
    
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

