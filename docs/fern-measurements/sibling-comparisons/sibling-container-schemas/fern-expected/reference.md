# Reference
## Readings
<details><summary><code>client.readings.<a href="src/fern/readings/client.py#L30-L55">latest_reading</a>(...) -> Reading</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.readings.latest_reading(
    meter_id="8d0cee08-23ad-4813-a779-ad8118ea0b91",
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

**meter_id:** `Guid` — The meter the readings belong to.
    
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

<details><summary><code>client.readings.<a href="src/fern/readings/client.py#L57-L95">submit_readings</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Reading, Unit
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.readings.submit_readings(
    meter_id="8d0cee08-23ad-4813-a779-ad8118ea0b91",
    readings=[
        Reading(
            value=1.1,
            unit=Unit.KWH,
        )
    ],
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

**meter_id:** `Guid` — The meter the readings belong to.
    
</dd>
</dl>

<dl>
<dd>

**readings:** `typing.List[Reading]` 
    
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

