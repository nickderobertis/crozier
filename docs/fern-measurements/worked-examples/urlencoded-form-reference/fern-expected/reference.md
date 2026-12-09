# Reference
## Forms
<details><summary><code>client.forms.<a href="src/fern/forms/client.py#L29-L69">submit_form</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Pet

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.forms.submit_form(
    data=Pet(
        name="name",
    ),
    slice=[
        "slice"
    ],
    string="string",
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

**request:** `RequestForm` 
    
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

