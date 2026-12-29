# Reference
## Things
<details><summary><code>client.things.<a href="src/fern/things/client.py#L45-L115">query_things</a>(...) -> GetThingsResponse</code></summary>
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
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.things.query_things()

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

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**subtype:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**tags:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**refdevice:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**export:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**op:** `typing.Optional[GetThingsRequestOp]` — Operator used for numeric field filters such as `v[level]=50`.
    
</dd>
</dl>

<dl>
<dd>

**v_field:** `typing.Optional[float]` — Numeric field filter. Replace `field` with the value field name to filter on.
    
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

<details><summary><code>client.things.<a href="src/fern/things/client.py#L117-L204">create_thing_or_seed_things_from_file</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Location
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.things.create_thing_or_seed_things_from_file(
    id="id",
    type="type",
    location=Location(
        latitude=1.1,
        longitude=1.1,
    ),
    tenant="tenant",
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

**request:** `Thing` 
    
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

<details><summary><code>client.things.<a href="src/fern/things/client.py#L206-L310">get_thing_by_id</a>(...) -> ThingResponse</code></summary>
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
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.things.get_thing_by_id(
    id_path_param="id",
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

**id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**urn:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**refdevice:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**n:** `typing.Optional[str]` — Value name filter.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**timerel:** `typing.Optional[GetThingsIdRequestTimerel]` 
    
</dd>
</dl>

<dl>
<dd>

**timeat:** `typing.Optional[datetime.datetime]` 
    
</dd>
</dl>

<dl>
<dd>

**endtimeat:** `typing.Optional[datetime.datetime]` 
    
</dd>
</dl>

<dl>
<dd>

**value:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**v:** `typing.Optional[float]` — Alias for `value`.
    
</dd>
</dl>

<dl>
<dd>

**op:** `typing.Optional[GetThingsIdRequestOp]` 
    
</dd>
</dl>

<dl>
<dd>

**vb:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**timeunit:** `typing.Optional[GetThingsIdRequestTimeunit]` 
    
</dd>
</dl>

<dl>
<dd>

**distinct:** `typing.Optional[GetThingsIdRequestDistinct]` 
    
</dd>
</dl>

<dl>
<dd>

**latest:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**options:** `typing.Optional[GetThingsIdRequestOptions]` 
    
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

<details><summary><code>client.things.<a href="src/fern/things/client.py#L312-L404">update_thing</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Location
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.things.update_thing(
    id_="id",
    id="id",
    type="type",
    location=Location(
        latitude=1.1,
        longitude=1.1,
    ),
    tenant="tenant",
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `Thing` 
    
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

<details><summary><code>client.things.<a href="src/fern/things/client.py#L406-L431">delete_thing</a>(...)</code></summary>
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
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.things.delete_thing(
    id="id",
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

**id:** `str` 
    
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

<details><summary><code>client.things.<a href="src/fern/things/client.py#L433-L463">patch_thing</a>(...)</code></summary>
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
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.things.patch_thing(
    id="id",
    request={
        "key": "value"
    },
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Dict[str, typing.Any]` 
    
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

<details><summary><code>client.things.<a href="src/fern/things/client.py#L465-L568">query_thing_values</a>(...) -> GetThingsValuesResponse</code></summary>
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
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.things.query_thing_values()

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

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**thingid:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**urn:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**refdevice:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**n:** `typing.Optional[str]` — Value name filter.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**timerel:** `typing.Optional[GetThingsValuesRequestTimerel]` 
    
</dd>
</dl>

<dl>
<dd>

**timeat:** `typing.Optional[datetime.datetime]` 
    
</dd>
</dl>

<dl>
<dd>

**endtimeat:** `typing.Optional[datetime.datetime]` 
    
</dd>
</dl>

<dl>
<dd>

**value:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**v:** `typing.Optional[float]` — Alias for `value`.
    
</dd>
</dl>

<dl>
<dd>

**op:** `typing.Optional[GetThingsValuesRequestOp]` 
    
</dd>
</dl>

<dl>
<dd>

**vb:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**timeunit:** `typing.Optional[GetThingsValuesRequestTimeunit]` 
    
</dd>
</dl>

<dl>
<dd>

**distinct:** `typing.Optional[GetThingsValuesRequestDistinct]` 
    
</dd>
</dl>

<dl>
<dd>

**latest:** `typing.Optional[bool]` — Requires `thingid`; cannot be combined with `distinct` or `timeunit`.
    
</dd>
</dl>

<dl>
<dd>

**options:** `typing.Optional[GetThingsValuesRequestOptions]` 
    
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

## Lookup
<details><summary><code>client.lookup.<a href="src/fern/lookup/client.py#L27-L49">get_tags</a>() -> StringCollectionResponse</code></summary>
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
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.lookup.get_tags()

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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.lookup.<a href="src/fern/lookup/client.py#L51-L75">get_thing_types</a>() -> ThingTypeCollectionResponse</code></summary>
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
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.lookup.get_thing_types()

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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

