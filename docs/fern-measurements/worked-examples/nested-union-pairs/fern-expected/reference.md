# Reference
## Wallet
<details><summary><code>client.wallet.<a href="src/fern/wallet/client.py#L29-L66">collect_boxes</a>(...) -> typing.List[str]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.wallet.collect_boxes(
    target_assets=[
        [
            "targetAssets"
        ]
    ],
    target_balance=1,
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

**target_assets:** `typing.List[typing.List[BoxesRequestTargetAssetsItemItem]]` 
    
</dd>
</dl>

<dl>
<dd>

**target_balance:** `int` 
    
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

