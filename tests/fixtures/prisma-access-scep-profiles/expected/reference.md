# Reference
## SCEPProfiles
<details><summary><code>client.scep_profiles.<a href="src/fern/scep_profiles/client.py#L35-L85">get_sse_config_v1scep_profiles</a>(...) -> GetSseConfigV1ScepProfilesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all SCEP profiles.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.scep_profiles import GetSseConfigV1ScepProfilesRequestFolder

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.scep_profiles.get_sse_config_v1scep_profiles(
    folder=GetSseConfigV1ScepProfilesRequestFolder.SHARED,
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

**folder:** `GetSseConfigV1ScepProfilesRequestFolder` — The folder on which you want to perform this operation.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` — The maximum number of result objects to return per page.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[float]` — The offset of the result entry.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The name of the entry.
    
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

<details><summary><code>client.scep_profiles.<a href="src/fern/scep_profiles/client.py#L87-L187">post_sse_config_v1scep_profiles</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create an SCEP profile.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.scep_profiles import PostSseConfigV1ScepProfilesRequestType

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.scep_profiles.post_sse_config_v1scep_profiles(
    type=PostSseConfigV1ScepProfilesRequestType.CLOUD,
    ca_identity_name="ca_identity_name",
    digest="digest",
    name="name",
    scep_url="scep_url",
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

**type:** `PostSseConfigV1ScepProfilesRequestType` — The type of the schema node
    
</dd>
</dl>

<dl>
<dd>

**request:** `ScepProfiles` 
    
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

<details><summary><code>client.scep_profiles.<a href="src/fern/scep_profiles/client.py#L189-L220">get_sse_config_v1scep_profiles_id</a>(...) -> typing.List[ScepProfiles]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get an SCEP profile.
</dd>
</dl>
</dd>
</dl>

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

client.scep_profiles.get_sse_config_v1scep_profiles_id(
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

**id:** `str` — The resource's unique identifier.
    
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

<details><summary><code>client.scep_profiles.<a href="src/fern/scep_profiles/client.py#L222-L320">put_sse_config_v1scep_profiles_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Modify a SCEP profile.
</dd>
</dl>
</dd>
</dl>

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

client.scep_profiles.put_sse_config_v1scep_profiles_id(
    id_="id",
    ca_identity_name="ca_identity_name",
    digest="digest",
    name="name",
    scep_url="scep_url",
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

**id:** `str` — The resource's unique identifier.
    
</dd>
</dl>

<dl>
<dd>

**request:** `ScepProfiles` 
    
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

<details><summary><code>client.scep_profiles.<a href="src/fern/scep_profiles/client.py#L322-L352">delete_sse_config_v1scep_profiles_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a SCEP profile.
</dd>
</dl>
</dd>
</dl>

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

client.scep_profiles.delete_sse_config_v1scep_profiles_id(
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

**id:** `str` — The resource's unique identifier.
    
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

