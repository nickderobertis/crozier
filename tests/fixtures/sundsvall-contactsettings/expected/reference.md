# Reference
## ContactSettings
<details><summary><code>client.contact_settings.<a href="src/fern/contact_settings/client.py#L31-L73">find_by_party_id_and_query_filter</a>(...) -> typing.List[ContactSetting]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, MultiValueMapStringString
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.contact_settings.find_by_party_id_and_query_filter(
    municipality_id="municipalityId",
    party_id="partyId",
    query=MultiValueMapStringString(),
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**party_id:** `str` — Party-ID
    
</dd>
</dl>

<dl>
<dd>

**query:** `MultiValueMapStringString` — Filter query parameters. Only delegates that matches (i.e. has matching delegate filters) the specified query will be included in the result.
    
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

<details><summary><code>client.contact_settings.<a href="src/fern/contact_settings/client.py#L75-L127">create</a>(...)</code></summary>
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

client.contact_settings.create(
    municipality_id="municipalityId",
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**party_id:** `typing.Optional[str]` — ID of the person or organization to whom the contact setting applies. Set to null when creating a 'virtual' contact setting.
    
</dd>
</dl>

<dl>
<dd>

**created_by_id:** `typing.Optional[str]` — ID of the contact setting that created this instance. Mandatory for virtual contact settings.
    
</dd>
</dl>

<dl>
<dd>

**alias:** `typing.Optional[str]` — Alias for this contact setting
    
</dd>
</dl>

<dl>
<dd>

**contact_channels:** `typing.Optional[typing.List[ContactChannel]]` — List of contact channels connected to this contact setting
    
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

<details><summary><code>client.contact_settings.<a href="src/fern/contact_settings/client.py#L129-L160">read</a>(...) -> ContactSetting</code></summary>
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

client.contact_settings.read(
    municipality_id="municipalityId",
    id="81471222-5798-11e9-ae24-57fa13b361e1",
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — Contact setting ID
    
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

<details><summary><code>client.contact_settings.<a href="src/fern/contact_settings/client.py#L162-L190">delete</a>(...)</code></summary>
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

client.contact_settings.delete(
    municipality_id="municipalityId",
    id="81471222-5798-11e9-ae24-57fa13b361e1",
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — Contact setting ID
    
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

<details><summary><code>client.contact_settings.<a href="src/fern/contact_settings/client.py#L192-L237">update</a>(...) -> ContactSetting</code></summary>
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

client.contact_settings.update(
    municipality_id="municipalityId",
    id="81471222-5798-11e9-ae24-57fa13b361e1",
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — Contact setting ID
    
</dd>
</dl>

<dl>
<dd>

**alias:** `typing.Optional[str]` — Alias for this contact setting
    
</dd>
</dl>

<dl>
<dd>

**contact_channels:** `typing.Optional[typing.List[ContactChannel]]` — List of contact channels connected to this contact setting
    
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

<details><summary><code>client.contact_settings.<a href="src/fern/contact_settings/client.py#L239-L270">read_children</a>(...) -> typing.List[ContactSetting]</code></summary>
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

client.contact_settings.read_children(
    municipality_id="municipalityId",
    id="81471222-5798-11e9-ae24-57fa13b361e1",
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — Contact setting ID
    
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

<details><summary><code>client.contact_settings.<a href="src/fern/contact_settings/client.py#L272-L305">find_by_destination</a>(...) -> typing.List[ContactSetting]</code></summary>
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

client.contact_settings.find_by_destination(
    municipality_id="municipalityId",
    destination="0701740605",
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**destination:** `str` — destination of contact channel
    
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

## Delegates
<details><summary><code>client.delegates.<a href="src/fern/delegates/client.py#L33-L69">find_by_parameters</a>(...) -> typing.List[Delegate]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, FindDelegatesParameters
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.delegates.find_by_parameters(
    municipality_id="municipalityId",
    query_parameters=FindDelegatesParameters(),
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**query_parameters:** `FindDelegatesParameters` 
    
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

<details><summary><code>client.delegates.<a href="src/fern/delegates/client.py#L71-L131">create1</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Filter, Rule, Operator
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.delegates.create1(
    municipality_id="municipalityId",
    principal_id="0d64c132-3aea-11ec-8d3d-0242ac130003",
    agent_id="4a758ca4-6df5-43f4-a7ce-612f51f9da09",
    filters=[
        Filter(
            rules=[
                Rule(
                    attribute_name="facilityId",
                    operator=Operator.EQUALS,
                    attribute_value="12345678",
                )
            ],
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**principal_id:** `str` — Contact setting ID of the delegate principal (owner)
    
</dd>
</dl>

<dl>
<dd>

**agent_id:** `str` — Contact setting ID of the delegate agent
    
</dd>
</dl>

<dl>
<dd>

**filters:** `typing.List[Filter]` — Filters used by this delegate
    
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

<details><summary><code>client.delegates.<a href="src/fern/delegates/client.py#L133-L210">create2</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Rule, Operator
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.delegates.create2(
    municipality_id="municipalityId",
    id_="81471222-5798-11e9-ae24-57fa13b361e1",
    rules=[
        Rule(
            attribute_name="facilityId",
            operator=Operator.EQUALS,
            attribute_value="12345678",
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — Delegate ID
    
</dd>
</dl>

<dl>
<dd>

**request:** `Filter` 
    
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

<details><summary><code>client.delegates.<a href="src/fern/delegates/client.py#L212-L247">read1</a>(...) -> Filter</code></summary>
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

client.delegates.read1(
    municipality_id="municipalityId",
    id="81471222-5798-11e9-ae24-57fa13b361e1",
    filter_id="b95eb1ed-0561-49f2-a7dc-5b8bc0411778",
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — Delegate ID
    
</dd>
</dl>

<dl>
<dd>

**filter_id:** `str` — Delegate filter ID
    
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

<details><summary><code>client.delegates.<a href="src/fern/delegates/client.py#L249-L283">delete1</a>(...)</code></summary>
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

client.delegates.delete1(
    municipality_id="municipalityId",
    id="81471222-5798-11e9-ae24-57fa13b361e1",
    filter_id="b95eb1ed-0561-49f2-a7dc-5b8bc0411778",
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — Delegate ID
    
</dd>
</dl>

<dl>
<dd>

**filter_id:** `str` — Delegate filter ID
    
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

<details><summary><code>client.delegates.<a href="src/fern/delegates/client.py#L285-L369">update1</a>(...) -> Filter</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Rule, Operator
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.delegates.update1(
    municipality_id="municipalityId",
    id_="81471222-5798-11e9-ae24-57fa13b361e1",
    filter_id="b95eb1ed-0561-49f2-a7dc-5b8bc0411778",
    rules=[
        Rule(
            attribute_name="facilityId",
            operator=Operator.EQUALS,
            attribute_value="12345678",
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — Delegate ID
    
</dd>
</dl>

<dl>
<dd>

**filter_id:** `str` — Delegate filter ID
    
</dd>
</dl>

<dl>
<dd>

**request:** `Filter` 
    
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

<details><summary><code>client.delegates.<a href="src/fern/delegates/client.py#L371-L402">read2</a>(...) -> Delegate</code></summary>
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

client.delegates.read2(
    municipality_id="municipalityId",
    id="81471222-5798-11e9-ae24-57fa13b361e1",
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — Delegate ID
    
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

<details><summary><code>client.delegates.<a href="src/fern/delegates/client.py#L404-L434">delete2</a>(...)</code></summary>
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

client.delegates.delete2(
    municipality_id="municipalityId",
    id="81471222-5798-11e9-ae24-57fa13b361e1",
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — Delegate ID
    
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

## Api
<details><summary><code>client.api.<a href="src/fern/api/client.py#L25-L44">get_api_docs</a>()</code></summary>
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

client.api.get_api_docs()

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

