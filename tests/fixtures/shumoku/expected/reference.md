# Reference
## Authentication
<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L30-L53">get_auth_status</a>() -> AuthStatus</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.get_auth_status()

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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L55-L82">post_auth_setup</a>(...) -> AuthSuccess</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.post_auth_setup(
    password="password",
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

**request:** `PasswordRequest` 
    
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L84-L111">post_auth_login</a>(...) -> AuthSuccess</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.post_auth_login(
    password="password",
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

**request:** `PasswordRequest` 
    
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L113-L147">post_auth_change_password</a>(...) -> AuthSuccess</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.post_auth_change_password(
    current_password="currentPassword",
    new_password="newPassword",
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

**current_password:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**new_password:** `str` 
    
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L149-L172">post_auth_logout</a>() -> AuthSuccess</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.post_auth_logout()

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

## System
<details><summary><code>client.system.<a href="src/fern/system/client.py#L28-L51">get_health</a>() -> Health</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.system.get_health()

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

<details><summary><code>client.system.<a href="src/fern/system/client.py#L53-L84">get_system</a>(...) -> SystemInfo</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.system.get_system()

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

**refresh:** `typing.Optional[GetSystemRequestRefresh]` — Refresh cached release information when true
    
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

## PublicShares
<details><summary><code>client.public_shares.<a href="src/fern/public_shares/client.py#L35-L64">get_share_topologies_by_token</a>(...) -> TopologyContext</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.public_shares.get_share_topologies_by_token(
    token="token",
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

**token:** `str` 
    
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

<details><summary><code>client.public_shares.<a href="src/fern/public_shares/client.py#L66-L95">get_share_topologies_by_token_graph</a>(...) -> TopologyGraph</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.public_shares.get_share_topologies_by_token_graph(
    token="token",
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

**token:** `str` 
    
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

<details><summary><code>client.public_shares.<a href="src/fern/public_shares/client.py#L97-L126">get_share_topologies_by_token_view</a>(...) -> TopologyView</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.public_shares.get_share_topologies_by_token_view(
    token="token",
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

**token:** `str` 
    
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

<details><summary><code>client.public_shares.<a href="src/fern/public_shares/client.py#L128-L157">get_share_topologies_by_token_render</a>(...) -> TopologyRender</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.public_shares.get_share_topologies_by_token_render(
    token="token",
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

**token:** `str` 
    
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

<details><summary><code>client.public_shares.<a href="src/fern/public_shares/client.py#L159-L190">get_share_topologies_by_token_metrics_stream</a>(...) -> typing.Iterator[bytes]</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.public_shares.get_share_topologies_by_token_metrics_stream(
    token="token",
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

**token:** `str` 
    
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

<details><summary><code>client.public_shares.<a href="src/fern/public_shares/client.py#L192-L221">get_share_dashboards_by_token</a>(...) -> PublicDashboard</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.public_shares.get_share_dashboards_by_token(
    token="token",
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

**token:** `str` 
    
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

<details><summary><code>client.public_shares.<a href="src/fern/public_shares/client.py#L223-L257">get_share_dashboards_by_token_topologies_by_id</a>(...) -> PublicTopologyMetadata</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.public_shares.get_share_dashboards_by_token_topologies_by_id(
    token="token",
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

**token:** `str` 
    
</dd>
</dl>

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

<details><summary><code>client.public_shares.<a href="src/fern/public_shares/client.py#L259-L293">get_share_dashboards_by_token_topologies_by_id_graph</a>(...) -> TopologyGraph</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.public_shares.get_share_dashboards_by_token_topologies_by_id_graph(
    token="token",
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

**token:** `str` 
    
</dd>
</dl>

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

<details><summary><code>client.public_shares.<a href="src/fern/public_shares/client.py#L295-L329">get_share_dashboards_by_token_topologies_by_id_context</a>(...) -> TopologyContext</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.public_shares.get_share_dashboards_by_token_topologies_by_id_context(
    token="token",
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

**token:** `str` 
    
</dd>
</dl>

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

<details><summary><code>client.public_shares.<a href="src/fern/public_shares/client.py#L331-L367">get_share_dashboards_by_token_topologies_by_id_metrics_stream</a>(...) -> typing.Iterator[bytes]</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.public_shares.get_share_dashboards_by_token_topologies_by_id_metrics_stream(
    token="token",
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

**token:** `str` 
    
</dd>
</dl>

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

<details><summary><code>client.public_shares.<a href="src/fern/public_shares/client.py#L369-L421">get_share_dashboards_by_token_datasources_by_id_alerts</a>(...) -> typing.List[PublicAlert]</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.public_shares.get_share_dashboards_by_token_datasources_by_id_alerts(
    token="token",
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

**token:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**time_range:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**active_only:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**min_severity:** `typing.Optional[GetShareDashboardsByTokenDatasourcesByIdAlertsRequestMinSeverity]` 
    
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

## DataSources
<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L47-L70">get_datasources_types</a>() -> DataSourcePluginList</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_sources.get_datasources_types()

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

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L72-L110">get_datasources_by_capability_by_capability</a>(...) -> DataSourceList</code></summary>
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
from fern.data_sources import GetDatasourcesByCapabilityByCapabilityRequestCapability

client = FernApi(
    token="<token>",
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_sources.get_datasources_by_capability_by_capability(
    capability=GetDatasourcesByCapabilityByCapabilityRequestCapability.TOPOLOGY,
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

**capability:** `GetDatasourcesByCapabilityByCapabilityRequestCapability` 
    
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

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L112-L146">get_datasources_by_id_config_options_by_key</a>(...) -> ConfigOptionsResult</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_sources.get_datasources_by_id_config_options_by_key(
    id="id",
    key="key",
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

**key:** `str` 
    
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

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L148-L181">get_datasources_by_id_connection_info</a>(...) -> ConnectionInfoResult</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_sources.get_datasources_by_id_connection_info(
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

**origin:** `typing.Optional[str]` 
    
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

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L183-L212">get_datasources_by_id_topologies</a>(...) -> AttachedTopologyList</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_sources.get_datasources_by_id_topologies(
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

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L214-L243">post_datasources_by_id_test</a>(...) -> ConnectionResult</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_sources.post_datasources_by_id_test(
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

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L245-L274">get_datasources_by_id_hosts</a>(...) -> HostList</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_sources.get_datasources_by_id_hosts(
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

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L276-L310">get_datasources_by_id_hosts_by_host_id_items</a>(...) -> HostItemList</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_sources.get_datasources_by_id_hosts_by_host_id_items(
    id="id",
    host_id="hostId",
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

**host_id:** `str` 
    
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

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L312-L346">get_datasources_by_id_hosts_by_host_id_neighbors</a>(...) -> InterfaceNeighborList</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_sources.get_datasources_by_id_hosts_by_host_id_neighbors(
    id="id",
    host_id="hostId",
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

**host_id:** `str` 
    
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

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L348-L382">get_datasources_by_id_hosts_by_host_id_metrics</a>(...) -> DiscoveredMetricList</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_sources.get_datasources_by_id_hosts_by_host_id_metrics(
    id="id",
    host_id="hostId",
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

**host_id:** `str` 
    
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

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L384-L415">get_datasources_by_id_filter_options</a>(...) -> FilterOptions</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Compatibility endpoint for NetBox site and tag selectors. Prefer config-options for new plugins.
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_sources.get_datasources_by_id_filter_options(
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

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L417-L464">get_datasources_by_id_alerts</a>(...) -> AlertList</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_sources.get_datasources_by_id_alerts(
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

**time_range:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**active_only:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**min_severity:** `typing.Optional[GetDatasourcesByIdAlertsRequestMinSeverity]` 
    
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

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L466-L506">post_datasources_by_id_scan</a>(...) -> DataSourceScanResult</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_sources.post_datasources_by_id_scan(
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

**topology_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**seeds:** `typing.Optional[typing.List[str]]` 
    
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

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L508-L531">get_datasources</a>() -> DataSourceList</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_sources.get_datasources()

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

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L533-L570">post_datasources</a>(...) -> DataSource</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_sources.post_datasources(
    name="name",
    type="type",
    config_json="configJson",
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

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**config_json:** `str` 
    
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

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L572-L599">get_datasources_by_id</a>(...) -> DataSource</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_sources.get_datasources_by_id(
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

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L601-L644">put_datasources_by_id</a>(...) -> DataSource</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_sources.put_datasources_by_id(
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

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**config_json:** `typing.Optional[str]` 
    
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

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L646-L675">delete_datasources_by_id</a>(...) -> DeleteDataSourceResult</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_sources.delete_datasources_by_id(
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

## Development
<details><summary><code>client.development.<a href="src/fern/development/client.py#L29-L72">post_datasources_by_id_native</a>(...) -> NativeApiResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Development-only escape hatch for loopback API automation.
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.development.post_datasources_by_id_native(
    id="id",
    method="method",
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

**method:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**params:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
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

## Dashboards
<details><summary><code>client.dashboards.<a href="src/fern/dashboards/client.py#L32-L55">get_dashboards</a>() -> DashboardList</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.dashboards.get_dashboards()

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

<details><summary><code>client.dashboards.<a href="src/fern/dashboards/client.py#L57-L94">post_dashboards</a>(...) -> Dashboard</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.dashboards.post_dashboards(
    name="name",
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

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**layout_json:** `typing.Optional[str]` 
    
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

<details><summary><code>client.dashboards.<a href="src/fern/dashboards/client.py#L96-L123">get_dashboards_by_id</a>(...) -> Dashboard</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.dashboards.get_dashboards_by_id(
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

<details><summary><code>client.dashboards.<a href="src/fern/dashboards/client.py#L125-L165">put_dashboards_by_id</a>(...) -> Dashboard</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.dashboards.put_dashboards_by_id(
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

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**layout_json:** `typing.Optional[str]` 
    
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

<details><summary><code>client.dashboards.<a href="src/fern/dashboards/client.py#L167-L194">delete_dashboards_by_id</a>(...) -> Success</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.dashboards.delete_dashboards_by_id(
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

<details><summary><code>client.dashboards.<a href="src/fern/dashboards/client.py#L196-L225">post_dashboards_by_id_share</a>(...) -> DashboardShareResult</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.dashboards.post_dashboards_by_id_share(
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

<details><summary><code>client.dashboards.<a href="src/fern/dashboards/client.py#L227-L256">delete_dashboards_by_id_share</a>(...) -> Success</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.dashboards.delete_dashboards_by_id_share(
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

## Settings
<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L31-L54">get_settings</a>() -> Settings</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.settings.get_settings()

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

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L56-L85">put_settings</a>(...) -> SettingsSuccess</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.settings.put_settings(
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

**request:** `Settings` 
    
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

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L87-L114">get_settings_by_key</a>(...) -> Setting</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.settings.get_settings_by_key(
    key="key",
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

**key:** `str` 
    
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

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L116-L148">put_settings_by_key</a>(...) -> Setting</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.settings.put_settings_by_key(
    key="key",
    value="value",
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

**key:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**value:** `str` 
    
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

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L150-L179">delete_settings_by_key</a>(...) -> SettingsSuccess</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.settings.delete_settings_by_key(
    key="key",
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

**key:** `str` 
    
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

## Plugins
<details><summary><code>client.plugins.<a href="src/fern/plugins/client.py#L34-L57">get_plugins</a>() -> PluginList</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.plugins.get_plugins()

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

<details><summary><code>client.plugins.<a href="src/fern/plugins/client.py#L59-L97">post_plugins</a>(...) -> PluginInfo</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.plugins.post_plugins()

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

**path:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**subdirectory:** `typing.Optional[str]` 
    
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

<details><summary><code>client.plugins.<a href="src/fern/plugins/client.py#L99-L128">get_plugins_by_id_manifest</a>(...) -> PluginManifest</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.plugins.get_plugins_by_id_manifest(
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

<details><summary><code>client.plugins.<a href="src/fern/plugins/client.py#L130-L166">post_plugins_upload</a>(...) -> PluginInfo</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.plugins.post_plugins_upload(
    file="example_file",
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

**file:** `core.File` 
    
</dd>
</dl>

<dl>
<dd>

**subdirectory:** `typing.Optional[str]` 
    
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

<details><summary><code>client.plugins.<a href="src/fern/plugins/client.py#L168-L205">delete_plugins_by_id</a>(...) -> PluginSuccess</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.plugins.delete_plugins_by_id(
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

**delete_files:** `typing.Optional[str]` 
    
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

<details><summary><code>client.plugins.<a href="src/fern/plugins/client.py#L207-L239">patch_plugins_by_id</a>(...) -> PluginSuccess</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.plugins.patch_plugins_by_id(
    id="id",
    enabled=True,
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

**enabled:** `bool` 
    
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

<details><summary><code>client.plugins.<a href="src/fern/plugins/client.py#L241-L264">post_plugins_reload</a>() -> ReloadPluginsResult</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.plugins.post_plugins_reload()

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

## Topologies
<details><summary><code>client.topologies.<a href="src/fern/topologies/client.py#L48-L71">get_topologies</a>() -> TopologyList</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topologies.get_topologies()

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

<details><summary><code>client.topologies.<a href="src/fern/topologies/client.py#L73-L100">post_topologies</a>(...) -> Topology</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topologies.post_topologies(
    name="name",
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

**name:** `str` 
    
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

<details><summary><code>client.topologies.<a href="src/fern/topologies/client.py#L102-L129">get_topologies_by_id</a>(...) -> Topology</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topologies.get_topologies_by_id(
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

<details><summary><code>client.topologies.<a href="src/fern/topologies/client.py#L131-L162">put_topologies_by_id</a>(...) -> Topology</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topologies.put_topologies_by_id(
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

**name:** `typing.Optional[str]` 
    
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

<details><summary><code>client.topologies.<a href="src/fern/topologies/client.py#L164-L193">delete_topologies_by_id</a>(...) -> DeleteTopologyResult</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topologies.delete_topologies_by_id(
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

<details><summary><code>client.topologies.<a href="src/fern/topologies/client.py#L195-L224">get_topologies_by_id_resolved</a>(...) -> ResolvedTopology</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topologies.get_topologies_by_id_resolved(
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

<details><summary><code>client.topologies.<a href="src/fern/topologies/client.py#L226-L255">get_topologies_by_id_display_settings</a>(...) -> TopologyDisplaySettings</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topologies.get_topologies_by_id_display_settings(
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

<details><summary><code>client.topologies.<a href="src/fern/topologies/client.py#L257-L304">put_topologies_by_id_display_settings</a>(...) -> OkResult</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topologies.put_topologies_by_id_display_settings(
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

**edge_style:** `typing.Optional[UpdateTopologyDisplaySettingsEdgeStyle]` 
    
</dd>
</dl>

<dl>
<dd>

**spline_mode:** `typing.Optional[UpdateTopologyDisplaySettingsSplineMode]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_disconnected:** `typing.Optional[bool]` 
    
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

<details><summary><code>client.topologies.<a href="src/fern/topologies/client.py#L306-L335">get_topologies_by_id_parsed</a>(...) -> ParsedTopology</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topologies.get_topologies_by_id_parsed(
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

<details><summary><code>client.topologies.<a href="src/fern/topologies/client.py#L337-L366">get_topologies_by_id_graph</a>(...) -> TopologyGraph</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topologies.get_topologies_by_id_graph(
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

<details><summary><code>client.topologies.<a href="src/fern/topologies/client.py#L368-L397">get_topologies_by_id_view</a>(...) -> TopologyView</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topologies.get_topologies_by_id_view(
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

<details><summary><code>client.topologies.<a href="src/fern/topologies/client.py#L399-L428">get_topologies_by_id_render</a>(...) -> TopologyRender</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topologies.get_topologies_by_id_render(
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

<details><summary><code>client.topologies.<a href="src/fern/topologies/client.py#L430-L476">get_topologies_by_id_export</a>(...) -> typing.Iterator[bytes]</code></summary>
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
from fern.topologies import GetTopologiesByIdExportRequestFormat

client = FernApi(
    token="<token>",
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topologies.get_topologies_by_id_export(
    id="id",
    format=GetTopologiesByIdExportRequestFormat.SVG,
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

**format:** `GetTopologiesByIdExportRequestFormat` 
    
</dd>
</dl>

<dl>
<dd>

**sheet:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**scale:** `typing.Optional[float]` 
    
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

<details><summary><code>client.topologies.<a href="src/fern/topologies/client.py#L478-L507">get_topologies_by_id_context</a>(...) -> TopologyContext</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topologies.get_topologies_by_id_context(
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

<details><summary><code>client.topologies.<a href="src/fern/topologies/client.py#L509-L538">get_topologies_by_id_composition</a>(...) -> TopologyComposition</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topologies.get_topologies_by_id_composition(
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

<details><summary><code>client.topologies.<a href="src/fern/topologies/client.py#L540-L591">put_topologies_by_id_composition</a>(...) -> TopologyComposition</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topologies.put_topologies_by_id_composition(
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

**scope_mode:** `typing.Optional[PutTopologiesByIdCompositionRequestScopeMode]` 
    
</dd>
</dl>

<dl>
<dd>

**scope_source_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**scope:** `typing.Optional[PutTopologiesByIdCompositionRequestScope]` 
    
</dd>
</dl>

<dl>
<dd>

**composition_mode:** `typing.Optional[PutTopologiesByIdCompositionRequestCompositionMode]` 
    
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

## TopologyObservations
<details><summary><code>client.topology_observations.<a href="src/fern/topology_observations/client.py#L38-L69">get_topologies_by_id_observations</a>(...) -> typing.List[GetTopologiesByIdObservationsResponseItem]</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_observations.get_topologies_by_id_observations(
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

**limit:** `typing.Optional[int]` 
    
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

<details><summary><code>client.topology_observations.<a href="src/fern/topology_observations/client.py#L71-L105">get_topologies_by_id_observations_by_obs_id</a>(...) -> TopologyObservation</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_observations.get_topologies_by_id_observations_by_obs_id(
    id="id",
    obs_id="obsId",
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

**obs_id:** `str` 
    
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

<details><summary><code>client.topology_observations.<a href="src/fern/topology_observations/client.py#L107-L141">get_topologies_by_topology_id_sources_by_source_id_latest_snapshot</a>(...) -> LatestTopologySnapshot</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_observations.get_topologies_by_topology_id_sources_by_source_id_latest_snapshot(
    topology_id="topologyId",
    source_id="sourceId",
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

**topology_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**source_id:** `str` 
    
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

<details><summary><code>client.topology_observations.<a href="src/fern/topology_observations/client.py#L143-L191">post_topologies_by_topology_id_sources_by_source_id_observation</a>(...) -> PostTopologiesByTopologyIdSourcesBySourceIdObservationResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, NetworkGraph
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_observations.post_topologies_by_topology_id_sources_by_source_id_observation(
    topology_id="topologyId",
    source_id="sourceId",
    graph=NetworkGraph(
        nodes=[
            {
                "key": "value"
            }
        ],
        links=[
            {
                "key": "value"
            }
        ],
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

**topology_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**source_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**graph:** `NetworkGraph` 
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[PostTopologiesByTopologyIdSourcesBySourceIdObservationRequestStatus]` 
    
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

## TopologyMappings
<details><summary><code>client.topology_mappings.<a href="src/fern/topology_mappings/client.py#L42-L79">get_topologies_by_id_mapping</a>(...) -> MetricsMapping</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_mappings.get_topologies_by_id_mapping(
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

**source_id:** `typing.Optional[str]` 
    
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

<details><summary><code>client.topology_mappings.<a href="src/fern/topology_mappings/client.py#L81-L130">put_topologies_by_id_mapping</a>(...) -> PutTopologiesByIdMappingResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, MetricsMapping, MetricsMappingNodesValue, MetricsMappingLinksValue
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_mappings.put_topologies_by_id_mapping(
    id="id",
    mapping=MetricsMapping(
        nodes={
            "key": MetricsMappingNodesValue()
        },
        links={
            "key": MetricsMappingLinksValue()
        },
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**mapping:** `MetricsMapping` 
    
</dd>
</dl>

<dl>
<dd>

**source_id:** `typing.Optional[str]` 
    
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

<details><summary><code>client.topology_mappings.<a href="src/fern/topology_mappings/client.py#L132-L161">get_topologies_by_id_mapping_sources</a>(...) -> typing.List[GetTopologiesByIdMappingSourcesResponseItem]</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_mappings.get_topologies_by_id_mapping_sources(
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

<details><summary><code>client.topology_mappings.<a href="src/fern/topology_mappings/client.py#L163-L192">get_topologies_by_id_mapping_orphans</a>(...) -> GetTopologiesByIdMappingOrphansResponse</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_mappings.get_topologies_by_id_mapping_orphans(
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

<details><summary><code>client.topology_mappings.<a href="src/fern/topology_mappings/client.py#L194-L231">post_topologies_by_id_mapping_orphans_by_entity_id_reassign</a>(...) -> MappingSuccess</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_mappings.post_topologies_by_id_mapping_orphans_by_entity_id_reassign(
    id="id",
    entity_id="entityId",
    to_entity_id="toEntityId",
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

**entity_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**to_entity_id:** `str` 
    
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

<details><summary><code>client.topology_mappings.<a href="src/fern/topology_mappings/client.py#L233-L267">delete_topologies_by_id_mapping_orphans_by_entity_id</a>(...) -> MappingSuccess</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_mappings.delete_topologies_by_id_mapping_orphans_by_entity_id(
    id="id",
    entity_id="entityId",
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

**entity_id:** `str` 
    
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

<details><summary><code>client.topology_mappings.<a href="src/fern/topology_mappings/client.py#L269-L298">post_topologies_by_id_registry_reset</a>(...) -> MappingSuccess</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_mappings.post_topologies_by_id_registry_reset(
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

<details><summary><code>client.topology_mappings.<a href="src/fern/topology_mappings/client.py#L300-L347">patch_topologies_by_id_mapping_nodes_by_node_id</a>(...) -> PatchTopologiesByIdMappingNodesByNodeIdResponse</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_mappings.patch_topologies_by_id_mapping_nodes_by_node_id(
    id="id",
    node_id="nodeId",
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

**node_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**host_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**host_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**source_id:** `typing.Optional[str]` 
    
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

<details><summary><code>client.topology_mappings.<a href="src/fern/topology_mappings/client.py#L349-L405">patch_topologies_by_id_mapping_links_by_link_id</a>(...) -> PatchTopologiesByIdMappingLinksByLinkIdResponse</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_mappings.patch_topologies_by_id_mapping_links_by_link_id(
    id="id",
    link_id="linkId",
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

**link_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**monitored_node_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**interface:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**bandwidth:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**source_id:** `typing.Optional[str]` 
    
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

<details><summary><code>client.topology_mappings.<a href="src/fern/topology_mappings/client.py#L407-L444">delete_topologies_by_id_mapping_nodes</a>(...) -> DeleteTopologiesByIdMappingNodesResponse</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_mappings.delete_topologies_by_id_mapping_nodes(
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

**source_id:** `typing.Optional[str]` 
    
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

<details><summary><code>client.topology_mappings.<a href="src/fern/topology_mappings/client.py#L446-L483">delete_topologies_by_id_mapping_links</a>(...) -> DeleteTopologiesByIdMappingLinksResponse</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_mappings.delete_topologies_by_id_mapping_links(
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

**source_id:** `typing.Optional[str]` 
    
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

<details><summary><code>client.topology_mappings.<a href="src/fern/topology_mappings/client.py#L485-L525">post_topologies_by_id_mapping_auto_map_links</a>(...) -> PostTopologiesByIdMappingAutoMapLinksResponse</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_mappings.post_topologies_by_id_mapping_auto_map_links(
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

**overwrite:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**source_id:** `typing.Optional[str]` 
    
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

## TopologySources
<details><summary><code>client.topology_sources.<a href="src/fern/topology_sources/client.py#L45-L74">get_topologies_by_topology_id_sources</a>(...) -> typing.List[TopologyDataSource]</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_sources.get_topologies_by_topology_id_sources(
    topology_id="topologyId",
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

**topology_id:** `str` 
    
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

<details><summary><code>client.topology_sources.<a href="src/fern/topology_sources/client.py#L76-L117">post_topologies_by_topology_id_sources</a>(...) -> PostTopologiesByTopologyIdSourcesResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AddTopologySourceDataSourceId, AddTopologySourceDataSourceIdPurpose
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_sources.post_topologies_by_topology_id_sources(
    topology_id="topologyId",
    request=AddTopologySourceDataSourceId(
        data_source_id="dataSourceId",
        purpose=AddTopologySourceDataSourceIdPurpose.TOPOLOGY,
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

**topology_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `AddTopologySource` 
    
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

<details><summary><code>client.topology_sources.<a href="src/fern/topology_sources/client.py#L119-L167">put_topologies_by_topology_id_sources</a>(...) -> typing.List[TopologyDataSource]</code></summary>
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
from fern.topology_sources import PutTopologiesByTopologyIdSourcesRequestSourcesItem, PutTopologiesByTopologyIdSourcesRequestSourcesItemPurpose

client = FernApi(
    token="<token>",
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_sources.put_topologies_by_topology_id_sources(
    topology_id="topologyId",
    sources=[
        PutTopologiesByTopologyIdSourcesRequestSourcesItem(
            data_source_id="dataSourceId",
            purpose=PutTopologiesByTopologyIdSourcesRequestSourcesItemPurpose.TOPOLOGY,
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

**topology_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**sources:** `typing.List[PutTopologiesByTopologyIdSourcesRequestSourcesItem]` 
    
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

<details><summary><code>client.topology_sources.<a href="src/fern/topology_sources/client.py#L169-L229">put_topologies_by_topology_id_sources_by_source_id</a>(...) -> TopologyDataSource</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_sources.put_topologies_by_topology_id_sources_by_source_id(
    topology_id="topologyId",
    source_id="sourceId",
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

**topology_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**source_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**sync_mode:** `typing.Optional[UpdateTopologySourceSyncMode]` 
    
</dd>
</dl>

<dl>
<dd>

**priority:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**options_json:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**node_contribution:** `typing.Optional[UpdateTopologySourceNodeContribution]` 
    
</dd>
</dl>

<dl>
<dd>

**link_contribution:** `typing.Optional[UpdateTopologySourceLinkContribution]` 
    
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

<details><summary><code>client.topology_sources.<a href="src/fern/topology_sources/client.py#L231-L265">delete_topologies_by_topology_id_sources_by_source_id</a>(...) -> TopologySourceSuccess</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_sources.delete_topologies_by_topology_id_sources_by_source_id(
    topology_id="topologyId",
    source_id="sourceId",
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

**topology_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**source_id:** `str` 
    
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

<details><summary><code>client.topology_sources.<a href="src/fern/topology_sources/client.py#L267-L301">post_topologies_by_topology_id_sources_by_source_id_clear</a>(...) -> PostTopologiesByTopologyIdSourcesBySourceIdClearResponse</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_sources.post_topologies_by_topology_id_sources_by_source_id_clear(
    topology_id="topologyId",
    source_id="sourceId",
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

**topology_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**source_id:** `str` 
    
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

<details><summary><code>client.topology_sources.<a href="src/fern/topology_sources/client.py#L303-L345">post_topologies_by_topology_id_sources_by_source_id_probe</a>(...) -> PostTopologiesByTopologyIdSourcesBySourceIdProbeResponse</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_sources.post_topologies_by_topology_id_sources_by_source_id_probe(
    topology_id="topologyId",
    source_id="sourceId",
    seeds=[
        "seeds"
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

**topology_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**source_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**seeds:** `typing.List[str]` 
    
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

<details><summary><code>client.topology_sources.<a href="src/fern/topology_sources/client.py#L347-L381">post_topologies_by_topology_id_sources_by_source_id_sync</a>(...) -> SyncTopologySourceResult</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_sources.post_topologies_by_topology_id_sources_by_source_id_sync(
    topology_id="topologyId",
    source_id="sourceId",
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

**topology_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**source_id:** `str` 
    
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

## TopologySync
<details><summary><code>client.topology_sync.<a href="src/fern/topology_sync/client.py#L27-L56">post_topologies_by_id_sync_from_source</a>(...) -> StartedTopologySyncJobResult</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_sync.post_topologies_by_id_sync_from_source(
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

<details><summary><code>client.topology_sync.<a href="src/fern/topology_sync/client.py#L58-L87">post_topologies_by_id_rebuild</a>(...) -> StartedTopologySyncJobResult</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_sync.post_topologies_by_id_rebuild(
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

<details><summary><code>client.topology_sync.<a href="src/fern/topology_sync/client.py#L89-L118">get_topologies_by_id_sync_job</a>(...) -> TopologySyncJobResult</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_sync.get_topologies_by_id_sync_job(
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

<details><summary><code>client.topology_sync.<a href="src/fern/topology_sync/client.py#L120-L149">post_topologies_by_id_sync_job_cancel</a>(...) -> TopologySyncJobResult</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_sync.post_topologies_by_id_sync_job_cancel(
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

## TopologySharing
<details><summary><code>client.topology_sharing.<a href="src/fern/topology_sharing/client.py#L27-L56">post_topologies_by_id_share</a>(...) -> ShareTopologyResult</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_sharing.post_topologies_by_id_share(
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

<details><summary><code>client.topology_sharing.<a href="src/fern/topology_sharing/client.py#L58-L87">delete_topologies_by_id_share</a>(...) -> UnshareTopologyResult</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology_sharing.delete_topologies_by_id_share(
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

## DiscoveryPolicy
<details><summary><code>client.discovery_policy.<a href="src/fern/discovery_policy/client.py#L40-L69">get_topologies_by_id_discovery_policy</a>(...) -> DiscoveryPolicy</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.discovery_policy.get_topologies_by_id_discovery_policy(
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

<details><summary><code>client.discovery_policy.<a href="src/fern/discovery_policy/client.py#L71-L129">patch_topologies_by_id_discovery_policy</a>(...) -> PatchTopologiesByIdDiscoveryPolicyResponse</code></summary>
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
from fern.discovery_policy import PatchTopologiesByIdDiscoveryPolicyRequestScope

client = FernApi(
    token="<token>",
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.discovery_policy.patch_topologies_by_id_discovery_policy(
    id_path_param="id",
    scope=PatchTopologiesByIdDiscoveryPolicyRequestScope.TOPOLOGY,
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

**scope:** `PatchTopologiesByIdDiscoveryPolicyRequestScope` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**attachments:** `typing.Optional[typing.List[PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem]]` 
    
</dd>
</dl>

<dl>
<dd>

**label:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**suppressed_attachments:** `typing.Optional[typing.List[str]]` 
    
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

<details><summary><code>client.discovery_policy.<a href="src/fern/discovery_policy/client.py#L131-L174">post_topologies_by_id_discovery_policy_exclusions</a>(...) -> PostTopologiesByIdDiscoveryPolicyExclusionsResponse</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.discovery_policy.post_topologies_by_id_discovery_policy_exclusions(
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

**mgmt_ip:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**chassis_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**sys_name:** `typing.Optional[str]` 
    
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

<details><summary><code>client.discovery_policy.<a href="src/fern/discovery_policy/client.py#L176-L219">delete_topologies_by_id_discovery_policy_exclusions</a>(...) -> DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.discovery_policy.delete_topologies_by_id_discovery_policy_exclusions(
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

**mgmt_ip:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**chassis_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**sys_name:** `typing.Optional[str]` 
    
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

## Webhooks
<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L30-L75">post_webhooks_by_type_by_id</a>(...) -> WebhookResult</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.webhooks.post_webhooks_by_type_by_id(
    type="type",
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

**type:** `str` 
    
</dd>
</dl>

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

**secret:** `typing.Optional[str]` 
    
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

<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L77-L100">get_webhooks_health</a>() -> WebhookHealth</code></summary>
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.webhooks.get_webhooks_health()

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

## Admin
<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L26-L51">get_admin_status</a>() -> AdminStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns redacted operational state for diagnostics and automation.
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
    webhook_secret="<X-Webhook-Secret>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admin.get_admin_status()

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

