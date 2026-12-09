# Reference
<details><summary><code>client.<a href="src/fern/client.py#L98-L154">list_visits</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
import datetime

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.list_visits(
    until=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
    at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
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

**until:** `datetime.datetime` 
    
</dd>
</dl>

<dl>
<dd>

**at:** `datetime.datetime` 
    
</dd>
</dl>

<dl>
<dd>

**since:** `typing.Optional[datetime.datetime]` 
    
</dd>
</dl>

<dl>
<dd>

**seen:** `typing.Optional[datetime.datetime]` 
    
</dd>
</dl>

<dl>
<dd>

**last_seen_by_any_registered_visitor:** `typing.Optional[Instant]` 
    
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

