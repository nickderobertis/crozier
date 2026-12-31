# Reference
<details><summary><code>client.<a href="src/fern/client.py#L126-L180">list_capabilities</a>(...) -> ListCapabilitiesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

按能力、版本、状态、协议等条件过滤契约。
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

client.list_capabilities(
    version="1.2.0",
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

**capability_key:** `typing.Optional[str]` — 能力命名（点分）
    
</dd>
</dl>

<dl>
<dd>

**tenant_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**lifecycle_state:** `typing.Optional[LifecycleState]` 
    
</dd>
</dl>

<dl>
<dd>

**transport:** `typing.Optional[TransportKind]` — 过滤包含指定传输协议的契约。
    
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

<details><summary><code>client.<a href="src/fern/client.py#L182-L292">create_capability_contract</a>(...) -> CapabilityContractView</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

创建新的契约版本，默认状态为 draft。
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
from fern import FernApi, IoSchemaDescriptor, IoSchemaDescriptorDirection, IoSchemaDescriptorFormat, TransportProfile, TransportKind, TransportProfileMode, TransportProfileRetry
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.create_capability_contract(
    capability_key="capability_key",
    version="1.0.0",
    provider_id="provider_id",
    display_name="display_name",
    security_scope="security_scope",
    io_schemas=[
        IoSchemaDescriptor(
            direction=IoSchemaDescriptorDirection.INPUT,
            format=IoSchemaDescriptorFormat.JSON_SCHEMA,
            schema_uri="schema_uri",
        )
    ],
    transport_profiles=[
        TransportProfile(
            transport=TransportKind.HTTP,
            mode=TransportProfileMode.PREFER,
            timeout_ms=1,
            retry=TransportProfileRetry(
                max_attempts=1,
            ),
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

**request:** `CreateCapabilityContractRequest` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L294-L334">get_capability_contract</a>(...) -> CapabilityContractView</code></summary>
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

client.get_capability_contract(
    capability_key="capabilityKey",
    version="1.2.0",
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

**capability_key:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**version:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**tenant_id:** `typing.Optional[str]` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L336-L456">update_capability_contract</a>(...) -> CapabilityContractView</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

仅允许在 draft 状态更新；若需回滚，需使用回滚接口。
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
from fern import FernApi, IoSchemaDescriptor, IoSchemaDescriptorDirection, IoSchemaDescriptorFormat, TransportProfile, TransportKind, TransportProfileMode, TransportProfileRetry
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.update_capability_contract(
    capability_key_="capabilityKey",
    version_="1.2.0",
    capability_key="capability_key",
    version="1.0.0",
    provider_id="provider_id",
    display_name="display_name",
    security_scope="security_scope",
    io_schemas=[
        IoSchemaDescriptor(
            direction=IoSchemaDescriptorDirection.INPUT,
            format=IoSchemaDescriptorFormat.JSON_SCHEMA,
            schema_uri="schema_uri",
        )
    ],
    transport_profiles=[
        TransportProfile(
            transport=TransportKind.HTTP,
            mode=TransportProfileMode.PREFER,
            timeout_ms=1,
            retry=TransportProfileRetry(
                max_attempts=1,
            ),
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

**capability_key:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**version:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `UpdateCapabilityContractRequest` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L458-L507">publish_capability_contract</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

触发 Schema 校验、Scope/Tool Grant 校验、兼容性检查。成功后状态转为 published。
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
import datetime

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.publish_capability_contract(
    capability_key="capabilityKey",
    version="1.2.0",
    effective_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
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

**capability_key:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**version:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**effective_at:** `datetime.datetime` 
    
</dd>
</dl>

<dl>
<dd>

**notes:** `typing.Optional[str]` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L509-L566">deprecate_capability_contract</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

设置契约为 deprecated 并触发 EventBus 告警。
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
import datetime

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.deprecate_capability_contract(
    capability_key="capabilityKey",
    version="1.2.0",
    deprecated_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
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

**capability_key:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**version:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**deprecated_at:** `datetime.datetime` 
    
</dd>
</dl>

<dl>
<dd>

**replacement_capability:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**advisory_message:** `typing.Optional[str]` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L568-L599">list_transport_profiles</a>(...) -> ListTransportProfilesResponse</code></summary>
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

client.list_transport_profiles(
    capability_key="capabilityKey",
    version="1.2.0",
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

**capability_key:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**version:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L601-L629">get_version_policy</a>(...) -> CapabilityVersionPolicy</code></summary>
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

client.get_version_policy(
    capability_key="capabilityKey",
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

**capability_key:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L631-L686">upsert_version_policy</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CapabilityVersionPolicyDefaultStrategy
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.upsert_version_policy(
    capability_key_="capabilityKey",
    capability_key="capability_key",
    default_strategy=CapabilityVersionPolicyDefaultStrategy.LATEST_MINOR,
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

**capability_key:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `CapabilityVersionPolicy` 
    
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

