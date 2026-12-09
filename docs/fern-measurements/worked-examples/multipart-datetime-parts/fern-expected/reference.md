# Reference
## Assets
<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L31-L81">upload_asset</a>(...) -> UploadAssetResponse</code></summary>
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

client.assets.upload_asset(
    asset_data="example_assetData",
    file_created_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
    file_modified_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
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

**asset_data:** `core.File` 
    
</dd>
</dl>

<dl>
<dd>

**file_created_at:** `datetime.datetime` 
    
</dd>
</dl>

<dl>
<dd>

**file_modified_at:** `datetime.datetime` 
    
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

