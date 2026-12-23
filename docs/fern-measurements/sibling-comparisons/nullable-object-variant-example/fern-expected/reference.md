# Reference
<details><summary><code>client.<a href="src/fern/client.py#L110-L148">put_feature</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, FeatureType, Geometry_Point
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.put_feature(
    feature_id="featureId",
    type=FeatureType.FEATURE,
    geometry=Geometry_Point(
        point=,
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

**feature_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `FeatureType` 
    
</dd>
</dl>

<dl>
<dd>

**geometry:** `Geometry` 
    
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

