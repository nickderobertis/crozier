# Reference
## Notifications
<details><summary><code>client.notifications.<a href="src/fern/notifications/client.py#L32-L72">acknowledge_all</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets `acknowledged=true` on every unacknowledged notification belonging to the errand.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.notifications.acknowledge_all(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

<details><summary><code>client.notifications.<a href="src/fern/notifications/client.py#L74-L117">read_notifications_by_errand</a>(...) -> typing.List[Notification]</code></summary>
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

client.notifications.read_notifications_by_errand(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort criteria are supported.
    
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

<details><summary><code>client.notifications.<a href="src/fern/notifications/client.py#L119-L230">create_notification</a>(...)</code></summary>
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

client.notifications.create_notification(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id_="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `Notification` 
    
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

<details><summary><code>client.notifications.<a href="src/fern/notifications/client.py#L232-L275">read_notification</a>(...) -> Notification</code></summary>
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

client.notifications.read_notification(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
    notification_id="notificationId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**notification_id:** `str` 
    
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

<details><summary><code>client.notifications.<a href="src/fern/notifications/client.py#L277-L319">delete_notification</a>(...)</code></summary>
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

client.notifications.delete_notification(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
    notification_id="notificationId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**notification_id:** `str` 
    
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

<details><summary><code>client.notifications.<a href="src/fern/notifications/client.py#L321-L439">update_notification</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Partial update. Only `acknowledged`, `description`, `content`, `type`, and `subType` are honoured; other fields in the body are ignored.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.notifications.update_notification(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id_="errandId",
    notification_id="notificationId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**notification_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `Notification` 
    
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

<details><summary><code>client.notifications.<a href="src/fern/notifications/client.py#L441-L485">read_notifications_by_owner</a>(...) -> typing.List[Notification]</code></summary>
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

client.notifications.read_notifications_by_owner(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    owner_id="jane01doe",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**owner_id:** `str` — Recipient user id
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort criteria are supported.
    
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

## Financial Assistance · Monitorings
<details><summary><code>client.financial_assistance_monitorings.<a href="src/fern/financial_assistance_monitorings/client.py#L32-L75">get_monitoring</a>(...) -> Monitoring</code></summary>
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

client.financial_assistance_monitorings.get_monitoring(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    monitoring_id="monitoringId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**monitoring_id:** `str` 
    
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

<details><summary><code>client.financial_assistance_monitorings.<a href="src/fern/financial_assistance_monitorings/client.py#L77-L165">update_monitoring</a>(...) -> Monitoring</code></summary>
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
import datetime

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_monitorings.update_monitoring(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    monitoring_id="monitoringId",
    title="Follow up income details from CSN",
    start_date=datetime.date.fromisoformat("2023-01-15"),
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**monitoring_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `MonitoringRequest` 
    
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

<details><summary><code>client.financial_assistance_monitorings.<a href="src/fern/financial_assistance_monitorings/client.py#L167-L209">delete_monitoring</a>(...)</code></summary>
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

client.financial_assistance_monitorings.delete_monitoring(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    monitoring_id="monitoringId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**monitoring_id:** `str` 
    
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

<details><summary><code>client.financial_assistance_monitorings.<a href="src/fern/financial_assistance_monitorings/client.py#L211-L250">list_monitorings</a>(...) -> typing.List[Monitoring]</code></summary>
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

client.financial_assistance_monitorings.list_monitorings(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

<details><summary><code>client.financial_assistance_monitorings.<a href="src/fern/financial_assistance_monitorings/client.py#L252-L337">create_monitoring</a>(...) -> Monitoring</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a date-bound monitoring on the errand. Returns the created monitoring and its Location.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_monitorings.create_monitoring(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    title="Follow up income details from CSN",
    start_date=datetime.date.fromisoformat("2023-01-15"),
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `MonitoringRequest` 
    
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

<details><summary><code>client.financial_assistance_monitorings.<a href="src/fern/financial_assistance_monitorings/client.py#L339-L380">count_monitorings</a>(...) -> MonitoringCount</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

How many monitorings are on the errand. Not recorded in the event log.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_monitorings.count_monitorings(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

## Namespace config
<details><summary><code>client.namespace_config.<a href="src/fern/namespace_config/client.py#L30-L59">read_namespace_config</a>(...) -> NamespaceConfig</code></summary>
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

client.namespace_config.read_namespace_config(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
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

<details><summary><code>client.namespace_config.<a href="src/fern/namespace_config/client.py#L61-L122">create_namespace_config</a>(...)</code></summary>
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

client.namespace_config.create_namespace_config(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `NamespaceConfig` 
    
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

<details><summary><code>client.namespace_config.<a href="src/fern/namespace_config/client.py#L124-L154">delete_namespace_config</a>(...)</code></summary>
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

client.namespace_config.delete_namespace_config(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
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

<details><summary><code>client.namespace_config.<a href="src/fern/namespace_config/client.py#L156-L217">update_namespace_config</a>(...)</code></summary>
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

client.namespace_config.update_namespace_config(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `NamespaceConfig` 
    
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

## Metadata
<details><summary><code>client.metadata.<a href="src/fern/metadata/client.py#L35-L77">read_lookups</a>(...) -> typing.List[Lookup]</code></summary>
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
from fern.metadata import ReadLookupsRequestKind

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.metadata.read_lookups(
    municipality_id="municipalityId",
    namespace="namespace",
    kind=ReadLookupsRequestKind.CATEGORY,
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**kind:** `ReadLookupsRequestKind` — Lookup kind
    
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

<details><summary><code>client.metadata.<a href="src/fern/metadata/client.py#L79-L143">create_lookup</a>(...)</code></summary>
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
from fern.metadata import CreateLookupRequestKind

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.metadata.create_lookup(
    municipality_id="municipalityId",
    namespace="namespace",
    kind=CreateLookupRequestKind.CATEGORY,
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**kind:** `CreateLookupRequestKind` — Lookup kind
    
</dd>
</dl>

<dl>
<dd>

**request:** `Lookup` 
    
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

<details><summary><code>client.metadata.<a href="src/fern/metadata/client.py#L145-L191">read_lookup</a>(...) -> Lookup</code></summary>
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
from fern.metadata import ReadLookupRequestKind

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.metadata.read_lookup(
    municipality_id="municipalityId",
    namespace="namespace",
    name="name",
    kind=ReadLookupRequestKind.CATEGORY,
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**kind:** `ReadLookupRequestKind` — Lookup kind
    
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

<details><summary><code>client.metadata.<a href="src/fern/metadata/client.py#L193-L238">delete_lookup</a>(...)</code></summary>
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
from fern.metadata import DeleteLookupRequestKind

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.metadata.delete_lookup(
    municipality_id="municipalityId",
    namespace="namespace",
    name="name",
    kind=DeleteLookupRequestKind.CATEGORY,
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**kind:** `DeleteLookupRequestKind` — Lookup kind
    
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

<details><summary><code>client.metadata.<a href="src/fern/metadata/client.py#L240-L309">update_lookup</a>(...)</code></summary>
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
from fern.metadata import UpdateLookupRequestKind

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.metadata.update_lookup(
    municipality_id="municipalityId",
    namespace="namespace",
    name_="name",
    kind=UpdateLookupRequestKind.CATEGORY,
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**kind:** `UpdateLookupRequestKind` — Lookup kind
    
</dd>
</dl>

<dl>
<dd>

**request:** `Lookup` 
    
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

## Errands
<details><summary><code>client.errands.<a href="src/fern/errands/client.py#L32-L105">find_errands</a>(...) -> FindErrandsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Query for errands with optional spring-filter expression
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
    environment=FernApiEnvironment.DEFAULT,
)

client.errands.find_errands(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    filter="status:\'NEW\' and created>\'2024-01-01T00:00:00.000+01:00\'",
    notification_owner_id="jane01doe",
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

**namespace:** `str` — Namespace
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Syntax description: [spring-filter](https://github.com/turkraft/spring-filter/blob/85730f950a5f8623159cc0eb4d737555f9382bb7/README.md#syntax)
    
</dd>
</dl>

<dl>
<dd>

**has_unacknowledged_notifications:** `typing.Optional[bool]` — When true, only errands that have at least one unacknowledged notification are returned. Combine with notificationOwnerId to scope to a single recipient.
    
</dd>
</dl>

<dl>
<dd>

**notification_owner_id:** `typing.Optional[str]` — Scopes the unacknowledged-notification filter to notifications addressed to this recipient (caseworker). Only applied when hasUnacknowledgedNotifications=true.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Zero-based page index (0..N)
    
</dd>
</dl>

<dl>
<dd>

**size:** `typing.Optional[int]` — The size of the page to be returned
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort criteria are supported.
    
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

<details><summary><code>client.errands.<a href="src/fern/errands/client.py#L107-L232">create_errand</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new errand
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
    environment=FernApiEnvironment.DEFAULT,
)

client.errands.create_errand(
    municipality_id_="municipalityId",
    namespace_="MY_NAMESPACE",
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

**namespace:** `str` — Namespace
    
</dd>
</dl>

<dl>
<dd>

**request:** `Errand` 
    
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

<details><summary><code>client.errands.<a href="src/fern/errands/client.py#L234-L276">read_errand</a>(...) -> Errand</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetches the errand that matches the provided id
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
    environment=FernApiEnvironment.DEFAULT,
)

client.errands.read_errand(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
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

**namespace:** `str` — Namespace
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` — Errand id
    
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

<details><summary><code>client.errands.<a href="src/fern/errands/client.py#L278-L321">delete_errand</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the errand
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
    environment=FernApiEnvironment.DEFAULT,
)

client.errands.delete_errand(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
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

**namespace:** `str` — Namespace
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` — Errand id
    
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

<details><summary><code>client.errands.<a href="src/fern/errands/client.py#L323-L399">update_errand</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Patches the errand with the supplied attributes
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
    environment=FernApiEnvironment.DEFAULT,
)

client.errands.update_errand(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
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

**namespace:** `str` — Namespace
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` — Errand id
    
</dd>
</dl>

<dl>
<dd>

**title:** `typing.Optional[str]` — Title for the errand
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[str]` — Status of the errand
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Description of the errand
    
</dd>
</dl>

<dl>
<dd>

**priority:** `typing.Optional[str]` — Priority of the errand
    
</dd>
</dl>

<dl>
<dd>

**reporter_user_id:** `typing.Optional[str]` — User id of the reporter
    
</dd>
</dl>

<dl>
<dd>

**assigned_user_id:** `typing.Optional[str]` — User id of the assignee
    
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

<details><summary><code>client.errands.<a href="src/fern/errands/client.py#L401-L445">count_errands</a>(...) -> CountResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Counts errands matching the optional spring-filter expression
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
    environment=FernApiEnvironment.DEFAULT,
)

client.errands.count_errands(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    filter="status:\'NEW\' and created>\'2024-01-01T00:00:00.000+01:00\'",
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

**namespace:** `str` — Namespace
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Syntax description: [spring-filter](https://github.com/turkraft/spring-filter/blob/85730f950a5f8623159cc0eb4d737555f9382bb7/README.md#syntax)
    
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

## Financial Assistance · Errands
<details><summary><code>client.financial_assistance_errands.<a href="src/fern/financial_assistance_errands/client.py#L47-L109">create_errand1</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Multipart request. The 'request' part carries the application (JSON); the optional 'attachments' part carries the citizen's supporting files (any type); the optional 'caseData' part carries the application snapshot (case data), stored as a single CASE_DATA attachment renamed to {errandNumber}.pdf; the optional 'formSnapshot' part carries the self-describing JSON snapshot of the form exactly as the applicant saw it (every question, help/info/notice text, option label and answer), captured write-once for the legal record and readable back via GET .../form-snapshot. typeSlug is one of financial-assistance-new, financial-assistance-renewal, financial-assistance-supplementary. Each attachment is stored on the errand, and a single combined PDF merging them all is generated and stored alongside.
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
from fern import FernApi, CreateFinancialAssistanceRequest
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_errands.create_errand1(
    municipality_id="municipalityId",
    namespace="namespace",
    type_slug="typeSlug",
    attachments=["example_attachments"],
    case_data="example_caseData",
    request=CreateFinancialAssistanceRequest(),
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**type_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `CreateFinancialAssistanceRequest` 
    
</dd>
</dl>

<dl>
<dd>

**attachments:** `typing.Optional[typing.List[core.File]]` 
    
</dd>
</dl>

<dl>
<dd>

**case_data:** `typing.Optional[core.File]` 
    
</dd>
</dl>

<dl>
<dd>

**form_snapshot:** `typing.Optional[str]` 
    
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

<details><summary><code>client.financial_assistance_errands.<a href="src/fern/financial_assistance_errands/client.py#L111-L318">update_data</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

PATCH semantics: non-null fields replace the stored values, null fields are left untouched. Server-owned fields (applicationType, lastDailyRunAt, timestamps) are never written from client data.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_errands.update_data(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `FinancialAssistanceData` 
    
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

<details><summary><code>client.financial_assistance_errands.<a href="src/fern/financial_assistance_errands/client.py#L320-L359">read_errand1</a>(...) -> FinancialAssistanceView</code></summary>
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

client.financial_assistance_errands.read_errand1(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

<details><summary><code>client.financial_assistance_errands.<a href="src/fern/financial_assistance_errands/client.py#L361-L402">read_form_snapshot</a>(...) -> FormSnapshot</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The immutable, self-describing snapshot of the citizen-facing application form exactly as the applicant saw and answered it — every section, question label, help/info/notice text, option label and answer — captured at submission for the legal record. A generic renderer can walk it without the frontend that produced it. 404 when no snapshot was captured for the errand.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_errands.read_form_snapshot(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

## Errand stakeholders
<details><summary><code>client.errand_stakeholders.<a href="src/fern/errand_stakeholders/client.py#L30-L69">read_stakeholders</a>(...) -> typing.List[Stakeholder]</code></summary>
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

client.errand_stakeholders.read_stakeholders(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

<details><summary><code>client.errand_stakeholders.<a href="src/fern/errand_stakeholders/client.py#L71-L179">create_stakeholder</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new stakeholder on the errand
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
    environment=FernApiEnvironment.DEFAULT,
)

client.errand_stakeholders.create_stakeholder(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `Stakeholder` 
    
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

<details><summary><code>client.errand_stakeholders.<a href="src/fern/errand_stakeholders/client.py#L181-L224">read_stakeholder</a>(...) -> Stakeholder</code></summary>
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

client.errand_stakeholders.read_stakeholder(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
    stakeholder_id="stakeholderId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**stakeholder_id:** `str` 
    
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

<details><summary><code>client.errand_stakeholders.<a href="src/fern/errand_stakeholders/client.py#L226-L268">delete_stakeholder</a>(...)</code></summary>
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

client.errand_stakeholders.delete_stakeholder(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
    stakeholder_id="stakeholderId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**stakeholder_id:** `str` 
    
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

<details><summary><code>client.errand_stakeholders.<a href="src/fern/errand_stakeholders/client.py#L270-L381">update_stakeholder</a>(...)</code></summary>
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

client.errand_stakeholders.update_stakeholder(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
    stakeholder_id="stakeholderId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**stakeholder_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `Stakeholder` 
    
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

## RPA
<details><summary><code>client.rpa.<a href="src/fern/rpa/client.py#L29-L78">enqueue</a>(...)</code></summary>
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
from fern.rpa import RpaTaskRequestAction

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.rpa.enqueue(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    action=RpaTaskRequestAction.FETCH_SUPPLEMENTS,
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**action:** `RpaTaskRequestAction` — The RPA action — selects the Lifecare flow the robot runs
    
</dd>
</dl>

<dl>
<dd>

**parameters:** `typing.Optional[typing.Dict[str, str]]` — Optional extra hints for the robot, merged into the queue item SpecificContent
    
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

## Referrals
<details><summary><code>client.referrals.<a href="src/fern/referrals/client.py#L31-L70">read_referrals</a>(...) -> typing.List[Referral]</code></summary>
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

client.referrals.read_referrals(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

<details><summary><code>client.referrals.<a href="src/fern/referrals/client.py#L72-L158">create_referral</a>(...)</code></summary>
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

client.referrals.create_referral(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `Referral` 
    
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

<details><summary><code>client.referrals.<a href="src/fern/referrals/client.py#L160-L212">register_response</a>(...)</code></summary>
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

client.referrals.register_response(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    referral_id="referralId",
    response_text="The authority has no objection.",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**referral_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**response_text:** `str` — Response to the referral
    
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

<details><summary><code>client.referrals.<a href="src/fern/referrals/client.py#L214-L257">read_referral</a>(...) -> Referral</code></summary>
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

client.referrals.read_referral(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    referral_id="referralId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**referral_id:** `str` 
    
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

<details><summary><code>client.referrals.<a href="src/fern/referrals/client.py#L259-L301">delete_referral</a>(...)</code></summary>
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

client.referrals.delete_referral(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    referral_id="referralId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**referral_id:** `str` 
    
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

## Process messages
<details><summary><code>client.process_messages.<a href="src/fern/process_messages/client.py#L28-L82">send_process_message</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Correlates a BPMN message (e.g. a caseworker's APPROVE/REJECT decision, an external event) to the process instance whose business key equals this errand id. The matching receive task or message catch event resumes with the supplied process variables.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.process_messages.send_process_message(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
    message_name="PaymentDecisionReceived",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**message_name:** `str` — BPMN message name, matching the `name` attribute on the `<bpmn:message>` element the receive task references
    
</dd>
</dl>

<dl>
<dd>

**variables:** `typing.Optional[typing.Dict[str, typing.Any]]` — Process variables to set when correlating the message
    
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

## Permits
<details><summary><code>client.permits.<a href="src/fern/permits/client.py#L31-L70">read_permits</a>(...) -> typing.List[Permit]</code></summary>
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

client.permits.read_permits(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

<details><summary><code>client.permits.<a href="src/fern/permits/client.py#L72-L153">issue_permit</a>(...)</code></summary>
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

client.permits.issue_permit(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `Permit` 
    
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

<details><summary><code>client.permits.<a href="src/fern/permits/client.py#L155-L197">revoke_permit</a>(...)</code></summary>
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

client.permits.revoke_permit(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    permit_id="permitId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**permit_id:** `str` 
    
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

<details><summary><code>client.permits.<a href="src/fern/permits/client.py#L199-L237">revoke_all_permits</a>(...)</code></summary>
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

client.permits.revoke_all_permits(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

<details><summary><code>client.permits.<a href="src/fern/permits/client.py#L239-L282">read_permit</a>(...) -> Permit</code></summary>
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

client.permits.read_permit(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    permit_id="permitId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**permit_id:** `str` 
    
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

<details><summary><code>client.permits.<a href="src/fern/permits/client.py#L284-L326">delete_permit</a>(...)</code></summary>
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

client.permits.delete_permit(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    permit_id="permitId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**permit_id:** `str` 
    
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

## Notes
<details><summary><code>client.notes.<a href="src/fern/notes/client.py#L30-L67">list</a>(...) -> typing.List[Note]</code></summary>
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

client.notes.list(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

<details><summary><code>client.notes.<a href="src/fern/notes/client.py#L69-L114">create_note</a>(...)</code></summary>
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

client.notes.create_note(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    body="body",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**body:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**author:** `typing.Optional[str]` 
    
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

<details><summary><code>client.notes.<a href="src/fern/notes/client.py#L116-L159">read</a>(...) -> Note</code></summary>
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

client.notes.read(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    note_id="noteId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**note_id:** `str` 
    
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

<details><summary><code>client.notes.<a href="src/fern/notes/client.py#L161-L203">delete</a>(...)</code></summary>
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

client.notes.delete(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    note_id="noteId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**note_id:** `str` 
    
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

<details><summary><code>client.notes.<a href="src/fern/notes/client.py#L205-L261">update</a>(...) -> Note</code></summary>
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

client.notes.update(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    note_id="noteId",
    body="body",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**note_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**body:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**modified_by:** `typing.Optional[str]` 
    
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

<details><summary><code>client.notes.<a href="src/fern/notes/client.py#L263-L302">count</a>(...) -> NoteCount</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

How many notes are attached to the errand. Not recorded in the event log.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.notes.count(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

## Conversation
<details><summary><code>client.conversation.<a href="src/fern/conversation/client.py#L32-L69">list1</a>(...) -> typing.List[Message]</code></summary>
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

client.conversation.list1(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

<details><summary><code>client.conversation.<a href="src/fern/conversation/client.py#L71-L127">create_message</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Multipart request. The 'message' part carries the message (JSON) including the sender ('direction' and 'author'); the optional 'attachments' part carries the files to attach (any type).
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
from fern import FernApi, CreateMessage, CreateMessageDirection
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.conversation.create_message(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    attachments=["example_attachments"],
    message=CreateMessage(
        direction=CreateMessageDirection.INBOUND,
        body="Please complete your application with a valid certificate.",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**message:** `CreateMessage` 
    
</dd>
</dl>

<dl>
<dd>

**attachments:** `typing.Optional[typing.List[core.File]]` 
    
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

<details><summary><code>client.conversation.<a href="src/fern/conversation/client.py#L129-L184">mark_read</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Marks the given messages as read for the caller's side (derived from the 'X-Sent-By' header). Idempotent, and not recorded in the event log.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.conversation.mark_read(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    sent_by="joe001doe; type=adAccount",
    message_ids=[
        "f47ac10b-58cc-4372-a567-0e02b2c3d479"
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**sent_by:** `str` — Caller identity (type=adAccount → caseworker, type=partyId → applicant)
    
</dd>
</dl>

<dl>
<dd>

**message_ids:** `typing.List[str]` — Ids of the read messages. Must reference messages on the same errand.
    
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

<details><summary><code>client.conversation.<a href="src/fern/conversation/client.py#L186-L229">read3</a>(...) -> Message</code></summary>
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

client.conversation.read3(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    message_id="messageId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**message_id:** `str` 
    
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

<details><summary><code>client.conversation.<a href="src/fern/conversation/client.py#L231-L280">stream_attachment_file</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Streams the attachment file content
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
    environment=FernApiEnvironment.DEFAULT,
)

client.conversation.stream_attachment_file(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    message_id="messageId",
    attachment_id="attachmentId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**message_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**attachment_id:** `str` — Attachment id
    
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

<details><summary><code>client.conversation.<a href="src/fern/conversation/client.py#L282-L328">unread_count</a>(...) -> UnreadCount</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns how many messages addressed to the caller are unread. The caller's side is derived from the 'X-Sent-By' header (type=adAccount → caseworker, type=partyId → applicant). A read-only poll that is not recorded in the event log.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.conversation.unread_count(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    sent_by="joe001doe; type=adAccount",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**sent_by:** `str` — Caller identity (type=adAccount → caseworker, type=partyId → applicant)
    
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

## Journal
<details><summary><code>client.journal.<a href="src/fern/journal/client.py#L31-L68">list2</a>(...) -> typing.List[JournalEntry]</code></summary>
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

client.journal.list2(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

<details><summary><code>client.journal.<a href="src/fern/journal/client.py#L70-L143">create_journal_entry</a>(...)</code></summary>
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
import datetime

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.journal.create_journal_entry(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    type="Journalfört meddelande",
    heading="Journalfört meddelande: 2025-05-30 Info",
    entry_date_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `str` — Journal entry type (Lifecare 'Typ'/Journaltyp)
    
</dd>
</dl>

<dl>
<dd>

**heading:** `str` — Heading (Lifecare 'Rubrik')
    
</dd>
</dl>

<dl>
<dd>

**entry_date_time:** `datetime.datetime` — Documented date and time (Lifecare 'Datum'/'Tid')
    
</dd>
</dl>

<dl>
<dd>

**text:** `typing.Optional[str]` — Free-text body of the journal entry; optional
    
</dd>
</dl>

<dl>
<dd>

**created_by:** `typing.Optional[str]` — User id of the author (Lifecare 'Upprättad av'); optional
    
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

<details><summary><code>client.journal.<a href="src/fern/journal/client.py#L145-L197">lock</a>(...) -> JournalEntry</code></summary>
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

client.journal.lock(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    journal_entry_id="journalEntryId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**journal_entry_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**locked_by:** `typing.Optional[str]` — User id of whoever locks the entry; optional
    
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

<details><summary><code>client.journal.<a href="src/fern/journal/client.py#L199-L242">read1</a>(...) -> JournalEntry</code></summary>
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

client.journal.read1(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    journal_entry_id="journalEntryId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**journal_entry_id:** `str` 
    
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

<details><summary><code>client.journal.<a href="src/fern/journal/client.py#L244-L286">delete1</a>(...)</code></summary>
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

client.journal.delete1(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    journal_entry_id="journalEntryId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**journal_entry_id:** `str` 
    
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

<details><summary><code>client.journal.<a href="src/fern/journal/client.py#L288-L367">update1</a>(...) -> JournalEntry</code></summary>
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
import datetime

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.journal.update1(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    journal_entry_id="journalEntryId",
    type="Journalfört meddelande",
    heading="Journalfört meddelande: 2025-05-30 Info",
    entry_date_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**journal_entry_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `str` — Journal entry type (Lifecare 'Typ'/Journaltyp)
    
</dd>
</dl>

<dl>
<dd>

**heading:** `str` — Heading (Lifecare 'Rubrik')
    
</dd>
</dl>

<dl>
<dd>

**entry_date_time:** `datetime.datetime` — Documented date and time (Lifecare 'Datum'/'Tid')
    
</dd>
</dl>

<dl>
<dd>

**text:** `typing.Optional[str]` — Free-text body of the journal entry; optional
    
</dd>
</dl>

<dl>
<dd>

**modified_by:** `typing.Optional[str]` — User id of the editor (Lifecare 'Ändrat av'); optional
    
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

<details><summary><code>client.journal.<a href="src/fern/journal/client.py#L369-L398">metadata</a>(...) -> JournalEntryMetadata</code></summary>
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

client.journal.metadata(
    municipality_id="municipalityId",
    namespace="namespace",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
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

## Documents
<details><summary><code>client.documents.<a href="src/fern/documents/client.py#L31-L68">list3</a>(...) -> typing.List[Document]</code></summary>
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

client.documents.list3(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

<details><summary><code>client.documents.<a href="src/fern/documents/client.py#L70-L143">create_document</a>(...)</code></summary>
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
import datetime

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.documents.create_document(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    type="Brev",
    heading="Beslut om ekonomiskt bistånd 2025-05",
    document_date_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `str` — Document type (Lifecare 'Typ'/Dokumenttyp)
    
</dd>
</dl>

<dl>
<dd>

**heading:** `str` — Heading (Lifecare 'Rubrik')
    
</dd>
</dl>

<dl>
<dd>

**document_date_time:** `datetime.datetime` — Documented date and time (Lifecare 'Datum'/'Tid')
    
</dd>
</dl>

<dl>
<dd>

**text:** `typing.Optional[str]` — Free-text body of the document; optional
    
</dd>
</dl>

<dl>
<dd>

**created_by:** `typing.Optional[str]` — User id of the author (Lifecare 'Upprättad av'); optional
    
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

<details><summary><code>client.documents.<a href="src/fern/documents/client.py#L145-L192">lock1</a>(...) -> Document</code></summary>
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

client.documents.lock1(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    document_id="documentId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**document_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**locked_by:** `typing.Optional[str]` — User id of whoever locks the document; optional
    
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

<details><summary><code>client.documents.<a href="src/fern/documents/client.py#L194-L237">read2</a>(...) -> Document</code></summary>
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

client.documents.read2(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    document_id="documentId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**document_id:** `str` 
    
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

<details><summary><code>client.documents.<a href="src/fern/documents/client.py#L239-L281">delete2</a>(...)</code></summary>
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

client.documents.delete2(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    document_id="documentId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**document_id:** `str` 
    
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

<details><summary><code>client.documents.<a href="src/fern/documents/client.py#L283-L362">update2</a>(...) -> Document</code></summary>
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
import datetime

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.documents.update2(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    document_id="documentId",
    type="Brev",
    heading="Beslut om ekonomiskt bistånd 2025-05",
    document_date_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**document_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `str` — Document type (Lifecare 'Typ'/Dokumenttyp)
    
</dd>
</dl>

<dl>
<dd>

**heading:** `str` — Heading (Lifecare 'Rubrik')
    
</dd>
</dl>

<dl>
<dd>

**document_date_time:** `datetime.datetime` — Documented date and time (Lifecare 'Datum'/'Tid')
    
</dd>
</dl>

<dl>
<dd>

**text:** `typing.Optional[str]` — Free-text body of the document; optional
    
</dd>
</dl>

<dl>
<dd>

**modified_by:** `typing.Optional[str]` — User id of the editor (Lifecare 'Ändrat av'); optional
    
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

<details><summary><code>client.documents.<a href="src/fern/documents/client.py#L364-L393">metadata1</a>(...) -> DocumentMetadata</code></summary>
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

client.documents.metadata1(
    municipality_id="municipalityId",
    namespace="namespace",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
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

## Errand decisions
<details><summary><code>client.errand_decisions.<a href="src/fern/errand_decisions/client.py#L30-L69">read_decisions</a>(...) -> typing.List[Decision]</code></summary>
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

client.errand_decisions.read_decisions(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

<details><summary><code>client.errand_decisions.<a href="src/fern/errand_decisions/client.py#L71-L167">create_decision</a>(...)</code></summary>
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

client.errand_decisions.create_decision(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `Decision` 
    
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

<details><summary><code>client.errand_decisions.<a href="src/fern/errand_decisions/client.py#L169-L212">read_decision</a>(...) -> Decision</code></summary>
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

client.errand_decisions.read_decision(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
    decision_id="decisionId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**decision_id:** `str` 
    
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

<details><summary><code>client.errand_decisions.<a href="src/fern/errand_decisions/client.py#L214-L256">delete_decision</a>(...)</code></summary>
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

client.errand_decisions.delete_decision(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
    decision_id="decisionId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**decision_id:** `str` 
    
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

## Errand attachments
<details><summary><code>client.errand_attachments.<a href="src/fern/errand_attachments/client.py#L33-L90">read_attachments</a>(...) -> typing.List[Attachment]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetches all attachment metadata for the errand (application files, generated PDFs, manual uploads and conversation attachments), oldest first. Optionally filtered by documentType and/or sender role.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.errand_attachments.read_attachments(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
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

**namespace:** `str` — Namespace
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` — Errand id
    
</dd>
</dl>

<dl>
<dd>

**document_type:** `typing.Optional[ReadAttachmentsRequestDocumentType]` — Only return attachments with this documentType
    
</dd>
</dl>

<dl>
<dd>

**sender_role:** `typing.Optional[ReadAttachmentsRequestSenderRole]` — Only return attachments from this sender
    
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

<details><summary><code>client.errand_attachments.<a href="src/fern/errand_attachments/client.py#L92-L148">create_attachment</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Uploads a new attachment for the errand. The optional documentType tags what the file is: ERRAND (a plain manual upload, the default), CASE_DATA (a case-data document) or DECISION (a decision document). A CASE_DATA attachment is renamed to {errandNumber}.pdf and only one is allowed per errand — uploading a second returns 400.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.errand_attachments.create_attachment(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` — Namespace
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` — Errand id
    
</dd>
</dl>

<dl>
<dd>

**file:** `core.File` 
    
</dd>
</dl>

<dl>
<dd>

**document_type:** `typing.Optional[CreateAttachmentRequestDocumentType]` — What the uploaded file is: ERRAND (a plain manual upload, the default), CASE_DATA (a case-data document) or DECISION (a decision document). Defaults to ERRAND when omitted.
    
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

<details><summary><code>client.errand_attachments.<a href="src/fern/errand_attachments/client.py#L150-L199">read_attachment</a>(...) -> Attachment</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetches the attachment metadata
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
    environment=FernApiEnvironment.DEFAULT,
)

client.errand_attachments.read_attachment(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
    attachment_id="attachmentId",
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

**namespace:** `str` — Namespace
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` — Errand id
    
</dd>
</dl>

<dl>
<dd>

**attachment_id:** `str` — Attachment id
    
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

<details><summary><code>client.errand_attachments.<a href="src/fern/errand_attachments/client.py#L201-L249">delete_attachment</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the attachment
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
    environment=FernApiEnvironment.DEFAULT,
)

client.errand_attachments.delete_attachment(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
    attachment_id="attachmentId",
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

**namespace:** `str` — Namespace
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` — Errand id
    
</dd>
</dl>

<dl>
<dd>

**attachment_id:** `str` — Attachment id
    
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

<details><summary><code>client.errand_attachments.<a href="src/fern/errand_attachments/client.py#L251-L299">stream_attachment_file1</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Streams the attachment file content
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
    environment=FernApiEnvironment.DEFAULT,
)

client.errand_attachments.stream_attachment_file1(
    municipality_id="municipalityId",
    namespace="MY_NAMESPACE",
    errand_id="errandId",
    attachment_id="attachmentId",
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

**namespace:** `str` — Namespace
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` — Errand id
    
</dd>
</dl>

<dl>
<dd>

**attachment_id:** `str` — Attachment id
    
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

## Financial Assistance · Warnings
<details><summary><code>client.financial_assistance_warnings.<a href="src/fern/financial_assistance_warnings/client.py#L32-L73">list_warnings</a>(...) -> typing.List[Warning]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The acknowledgeable income warnings the caseworker reviews — unhandled incomes, significant changes, and income types still missing from SSBTEK. The daily prepare step reconciles them.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_warnings.list_warnings(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

<details><summary><code>client.financial_assistance_warnings.<a href="src/fern/financial_assistance_warnings/client.py#L75-L138">create_warning</a>(...) -> Warning</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates an acknowledgeable income warning directly on the errand — the careM temp stage, with no Lifecare round-trip. The warning is created OPEN; use the PATCH endpoint to acknowledge or close it.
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
from fern.financial_assistance_warnings import CreateWarningRequestType

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_warnings.create_warning(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    type=CreateWarningRequestType.UNHANDLED_INCOME,
    message="Swish deposits: 2 400 kr - not transferred, requires manual assessment",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `CreateWarningRequestType` — The warning type
    
</dd>
</dl>

<dl>
<dd>

**message:** `str` — Human-readable warning text
    
</dd>
</dl>

<dl>
<dd>

**source_key:** `typing.Optional[str]` — A stable key for the income the warning concerns (benefit/incomeType) — the dedup key. Derived from the message when omitted.
    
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

<details><summary><code>client.financial_assistance_warnings.<a href="src/fern/financial_assistance_warnings/client.py#L140-L192">update_warning</a>(...) -> Warning</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A caseworker acknowledges (seen, kept on record), closes (dismisses), or re-opens a warning to OPEN (undoing an earlier acknowledge/close).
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
from fern.financial_assistance_warnings import UpdateWarningRequestStatus

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_warnings.update_warning(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    warning_id="warningId",
    status=UpdateWarningRequestStatus.OPEN,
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**warning_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**status:** `UpdateWarningRequestStatus` — The target status
    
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

<details><summary><code>client.financial_assistance_warnings.<a href="src/fern/financial_assistance_warnings/client.py#L194-L235">count_warnings</a>(...) -> WarningCount</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

How many warnings are still active (OPEN or ACKNOWLEDGED) — closed ones are not counted. Not recorded in the event log.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_warnings.count_warnings(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

## Financial Assistance · Draft rows
<details><summary><code>client.financial_assistance_draft_rows.<a href="src/fern/financial_assistance_draft_rows/client.py#L34-L126">add_draft_person</a>(...) -> NormPersonRow</code></summary>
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

client.financial_assistance_draft_rows.add_draft_person(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `NormPersonInput` 
    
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

<details><summary><code>client.financial_assistance_draft_rows.<a href="src/fern/financial_assistance_draft_rows/client.py#L128-L171">restore_draft_person</a>(...) -> NormPersonRow</code></summary>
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

client.financial_assistance_draft_rows.restore_draft_person(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    row_id="rowId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**row_id:** `str` 
    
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

<details><summary><code>client.financial_assistance_draft_rows.<a href="src/fern/financial_assistance_draft_rows/client.py#L173-L250">add_draft_income</a>(...) -> NormIncomeRow</code></summary>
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

client.financial_assistance_draft_rows.add_draft_income(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `NormIncomeInput` 
    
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

<details><summary><code>client.financial_assistance_draft_rows.<a href="src/fern/financial_assistance_draft_rows/client.py#L252-L295">restore_draft_income</a>(...) -> NormIncomeRow</code></summary>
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

client.financial_assistance_draft_rows.restore_draft_income(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    row_id="rowId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**row_id:** `str` 
    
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

<details><summary><code>client.financial_assistance_draft_rows.<a href="src/fern/financial_assistance_draft_rows/client.py#L297-L374">add_draft_expense</a>(...) -> NormExpenseRow</code></summary>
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

client.financial_assistance_draft_rows.add_draft_expense(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `NormExpenseInput` 
    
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

<details><summary><code>client.financial_assistance_draft_rows.<a href="src/fern/financial_assistance_draft_rows/client.py#L376-L419">restore_draft_expense</a>(...) -> NormExpenseRow</code></summary>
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

client.financial_assistance_draft_rows.restore_draft_expense(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    row_id="rowId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**row_id:** `str` 
    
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

<details><summary><code>client.financial_assistance_draft_rows.<a href="src/fern/financial_assistance_draft_rows/client.py#L421-L464">delete_draft_person</a>(...) -> NormPersonRow</code></summary>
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

client.financial_assistance_draft_rows.delete_draft_person(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    row_id="rowId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**row_id:** `str` 
    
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

<details><summary><code>client.financial_assistance_draft_rows.<a href="src/fern/financial_assistance_draft_rows/client.py#L466-L563">patch_draft_person</a>(...) -> NormPersonRow</code></summary>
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

client.financial_assistance_draft_rows.patch_draft_person(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    row_id="rowId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**row_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `NormPersonInput` 
    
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

<details><summary><code>client.financial_assistance_draft_rows.<a href="src/fern/financial_assistance_draft_rows/client.py#L565-L608">delete_draft_income</a>(...) -> NormIncomeRow</code></summary>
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

client.financial_assistance_draft_rows.delete_draft_income(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    row_id="rowId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**row_id:** `str` 
    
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

<details><summary><code>client.financial_assistance_draft_rows.<a href="src/fern/financial_assistance_draft_rows/client.py#L610-L692">patch_draft_income</a>(...) -> NormIncomeRow</code></summary>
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

client.financial_assistance_draft_rows.patch_draft_income(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    row_id="rowId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**row_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `NormIncomeInput` 
    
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

<details><summary><code>client.financial_assistance_draft_rows.<a href="src/fern/financial_assistance_draft_rows/client.py#L694-L737">delete_draft_expense</a>(...) -> NormExpenseRow</code></summary>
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

client.financial_assistance_draft_rows.delete_draft_expense(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    row_id="rowId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**row_id:** `str` 
    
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

<details><summary><code>client.financial_assistance_draft_rows.<a href="src/fern/financial_assistance_draft_rows/client.py#L739-L821">patch_draft_expense</a>(...) -> NormExpenseRow</code></summary>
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

client.financial_assistance_draft_rows.patch_draft_expense(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    row_id="rowId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**row_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `NormExpenseInput` 
    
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

## Financial Assistance · Payment
<details><summary><code>client.financial_assistance_payment.<a href="src/fern/financial_assistance_payment/client.py#L29-L80">check_payment_status</a>(...) -> PaymentStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reads whether the manual Lifecare payment for the applicant and application month has been registered, returning the effectuated flag and (when effectuated) the payment date. caremanagement makes no payment — payment is a manual caseworker step in Lifecare; the process polls this to detect when it is done.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_payment.check_payment_status(
    municipality_id="municipalityId",
    namespace="namespace",
    applicant="f47ac10b-58cc-4372-a567-0e02b2c3d479",
    application_month="2026-06",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**applicant:** `str` — The applicant's partyId (personId GUID)
    
</dd>
</dl>

<dl>
<dd>

**application_month:** `str` — The application month (ISO year-month, yyyy-MM) the payment concerns
    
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

## Financial Assistance · Intake
<details><summary><code>client.financial_assistance_intake.<a href="src/fern/financial_assistance_intake/client.py#L36-L82">check_eligibility</a>(...) -> EligibilityResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Given an applicant (and an optional co-applicant) suggests which application — new application / renewal / supplementary application — to offer, checking this system and Lifecare (best-effort).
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_intake.check_eligibility(
    municipality_id="municipalityId",
    namespace="namespace",
    applicant="f47ac10b-58cc-4372-a567-0e02b2c3d479",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**applicant:** `str` — The applicant's partyId (personId GUID)
    
</dd>
</dl>

<dl>
<dd>

**co_applicant:** `typing.Optional[str]` — The co-applicant's (co-applicant) partyId (personId GUID), when applying together with a partner
    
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

<details><summary><code>client.financial_assistance_intake.<a href="src/fern/financial_assistance_intake/client.py#L84-L143">archive_to_actualisation</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Binds an uploaded document (e.g. a supplementary application) as an attachment to a specific Lifecare actualisation. The target actualisation must belong to the given applicant (partyId) — a foreign actualisation id yields 404 before anything is uploaded. Multipart request: the 'file' part carries the document; the optional 'request' part carries the metadata (errandId, title, documentType, documentSenderType, senderName) — title/documentType/documentSenderType/senderName each fall back to a server default, and the title defaults to the uploaded file name. caremanagement only forwards the bytes to Lifecare. When 'request.errandId' is set, the target actualisation id is recorded on that errand as a Decision(ACTUALISATION), setting the errand's Lifecare actualisation to the one archived to.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_intake.archive_to_actualisation(
    municipality_id="municipalityId",
    namespace="namespace",
    actualisation_id=1,
    party_id="partyId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**actualisation_id:** `int` — The target Lifecare actualisation id
    
</dd>
</dl>

<dl>
<dd>

**party_id:** `str` — The applicant's partyId (personId GUID) that owns the target actualisation
    
</dd>
</dl>

<dl>
<dd>

**file:** `core.File` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Optional[ArchiveActualisationRequest]` 
    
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

<details><summary><code>client.financial_assistance_intake.<a href="src/fern/financial_assistance_intake/client.py#L145-L201">create_actualisation</a>(...) -> ActualisationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Builds the actualisation against the applicant's Lifecare FamilyCare actualisation proposal and creates it in Lifecare, returning the created actualisation id. When the request carries an errandId, the creation is recorded on the errand as a Decision(ACTUALISATION) for the audit trail.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_intake.create_actualisation(
    municipality_id="municipalityId",
    namespace="namespace",
    applicant="f47ac10b-58cc-4372-a567-0e02b2c3d479",
    application_month="2026-06",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**applicant:** `str` — The applicant's partyId (personId GUID)
    
</dd>
</dl>

<dl>
<dd>

**application_month:** `str` — The application month (ISO year-month, yyyy-MM); the actualisation's intake date is the first day of this month
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `typing.Optional[str]` — The id of the caremanagement errand the actualisation concerns. When present, a Decision(ACTUALISATION) recording the created Lifecare actualisation id is added to the errand's audit trail; when omitted, the actualisation is created without recording anything on an errand.
    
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

<details><summary><code>client.financial_assistance_intake.<a href="src/fern/financial_assistance_intake/client.py#L203-L244">prefill</a>(...) -> RenewalPrefill</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the household children from the applicant's most recent Lifecare calculation to pre-fill a financial assistance renewal. The applicant is identified by partyId (resolved to a personnummer via the citizen service). Only children are pre-filled — the applicant is the logged-in citizen and the co-applicant comes from the portal. Best-effort — degrades to an empty result (lifecareChecked=false) when the partyId cannot be resolved or Lifecare is unreachable.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_intake.prefill(
    municipality_id="municipalityId",
    namespace="namespace",
    party_id="partyId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**party_id:** `str` 
    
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

<details><summary><code>client.financial_assistance_intake.<a href="src/fern/financial_assistance_intake/client.py#L246-L277">get_metadata</a>(...) -> FinancialAssistanceMetadata</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The complete income and cost type catalogue the frontend feeds its financial assistance dropdowns from. Each type carries a code, the citizen Mina-sidor label (externalDisplayName), the matching Lifecare caseworker dropdown label (internalDisplayName), the Mina-sidor form group as a stable code (HOUSING / WORK_AND_STUDIES / HEALTH / OTHER — null for income) and citizenReportable. citizenReportable=true types are the Mina-sidor form (code = the Income.incomeType / Cost.costType value, externalDisplayName set); citizenReportable=false types are caseworker-only Lifecare dropdowns (internalDisplayName only, externalDisplayName null, their codes are NOT citizen payload values). Static; a label/grouping layer that never changes the payload codes.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_intake.get_metadata(
    municipality_id="municipalityId",
    namespace="namespace",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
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

<details><summary><code>client.financial_assistance_intake.<a href="src/fern/financial_assistance_intake/client.py#L279-L329">list_actualisations</a>(...) -> typing.List[Actualisation]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The Lifecare actualisations (case intakes) registered on the applicant — what the frontend lists so a caseworker can pick which actualisation to archive a supplementary application to. The applicant is identified by partyId (resolved to a personnummer via the citizen service). The period defaults to the last 24 months up to today when from/to are omitted.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_intake.list_actualisations(
    municipality_id="municipalityId",
    namespace="namespace",
    party_id="partyId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**party_id:** `str` — The applicant's partyId (personId GUID)
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[datetime.date]` — Inclusive start of the listing period (ISO date). Defaults to 24 months before 'to'.
    
</dd>
</dl>

<dl>
<dd>

**to:** `typing.Optional[datetime.date]` — Inclusive end of the listing period (ISO date). Defaults to today.
    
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

## Financial Assistance · Calculation
<details><summary><code>client.financial_assistance_calculation.<a href="src/fern/financial_assistance_calculation/client.py#L32-L109">prepare_calculation</a>(...) -> CalculationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reports whether this month's classified incomes cover every income type the previous calculation had (informationComplete + missingIncomeTypes), records the income warnings on the errand as a single Decision(RECOMMENDATION), and reflects completeness in the errand status (SUPPLEMENT_REQUESTED ⇄ AWAITING_DECISION). Does NOT create a calculation in Lifecare — the financial assistance process calls this each daily loop. Use /commit after a decision to create it in Lifecare.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_calculation.prepare_calculation(
    municipality_id="municipalityId",
    namespace="namespace",
    applicant="f47ac10b-58cc-4372-a567-0e02b2c3d479",
    application_month="2026-06",
    errand_id="cb20c51f-fcf3-42c0-b613-de563634a8ec",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `CalculationRequest` 
    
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

<details><summary><code>client.financial_assistance_calculation.<a href="src/fern/financial_assistance_calculation/client.py#L111-L188">commit_from_application</a>(...) -> CalculationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Builds the calculation from the data the citizen declared in the application — incomes resolved to FamilyCare types by name, expenses and household from the same feeder the renewal path uses — and creates it in Lifecare FamilyCare in one shot, returning the created calculation id. No SSBTEK, no daily loop, no caseworker draft. Used by the new application process.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_calculation.commit_from_application(
    municipality_id="municipalityId",
    namespace="namespace",
    applicant="f47ac10b-58cc-4372-a567-0e02b2c3d479",
    application_month="2026-06",
    errand_id="cb20c51f-fcf3-42c0-b613-de563634a8ec",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `CalculationRequest` 
    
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

<details><summary><code>client.financial_assistance_calculation.<a href="src/fern/financial_assistance_calculation/client.py#L190-L267">commit_calculation</a>(...) -> CalculationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Builds the calculation from the classified incomes and creates it in Lifecare FamilyCare, returning the created calculation id. Called once a decision is taken — never during the daily SSBTEK loop.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_calculation.commit_calculation(
    municipality_id="municipalityId",
    namespace="namespace",
    applicant="f47ac10b-58cc-4372-a567-0e02b2c3d479",
    application_month="2026-06",
    errand_id="cb20c51f-fcf3-42c0-b613-de563634a8ec",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `CalculationRequest` 
    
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

<details><summary><code>client.financial_assistance_calculation.<a href="src/fern/financial_assistance_calculation/client.py#L269-L347">patch_draft_header</a>(...) -> CalculationDraft</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Set the norm, the calculation date window (from/to/date) and the custom household size (common costs). 404 when no draft exists.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_calculation.patch_draft_header(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**norm_id:** `typing.Optional[int]` — The selected FamilyCare norm id (Norm)
    
</dd>
</dl>

<dl>
<dd>

**norm_type:** `typing.Optional[typing.List[NormHeaderInputNormTypeItem]]` 
    
</dd>
</dl>

<dl>
<dd>

**calculation_from_date:** `typing.Optional[datetime.date]` — Calculation period start (from)
    
</dd>
</dl>

<dl>
<dd>

**calculation_to_date:** `typing.Optional[datetime.date]` — Calculation period end (to)
    
</dd>
</dl>

<dl>
<dd>

**calculation_date:** `typing.Optional[datetime.date]` — Calculation date (calculation date)
    
</dd>
</dl>

<dl>
<dd>

**has_custom_household_size:** `typing.Optional[bool]` — Whether a custom household size is used
    
</dd>
</dl>

<dl>
<dd>

**household_size:** `typing.Optional[int]` — The custom household size
    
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

<details><summary><code>client.financial_assistance_calculation.<a href="src/fern/financial_assistance_calculation/client.py#L349-L388">get_draft</a>(...) -> CalculationDraft</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The FamilyCare income rows the financial assistance process prepared (not yet created in Lifecare) for the caseworker to review and edit before a decision. 404 when no draft exists yet.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_calculation.get_draft(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

## Financial Assistance · Approvals
<details><summary><code>client.financial_assistance_approvals.<a href="src/fern/financial_assistance_approvals/client.py#L31-L84">set_section_approval</a>(...) -> SectionApproval</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A caseworker verifies one of the financial assistance view sections (CALCULATION / PAYMENT / DECISION) as approved, or withdraws an earlier approval. Approving stamps who/when; withdrawing clears them. Approving requires an identified caller (X-Sent-By) — an approval with no approver is rejected with 400.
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
from fern.financial_assistance_approvals import SetSectionApprovalRequestSection

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_approvals.set_section_approval(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
    section=SetSectionApprovalRequestSection.CALCULATION,
    approved=True,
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**section:** `SetSectionApprovalRequestSection` — The section to approve
    
</dd>
</dl>

<dl>
<dd>

**approved:** `bool` — Whether the section is approved (true) or its approval withdrawn (false)
    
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

<details><summary><code>client.financial_assistance_approvals.<a href="src/fern/financial_assistance_approvals/client.py#L86-L127">get_section_approvals</a>(...) -> SectionApprovals</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The caseworker approval state of the three financial assistance view sections (CALCULATION = calculation, PAYMENT = payment, DECISION = decision). Always returns all three — a section never approved is present with approved=false. The same object is embedded in the errand view.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_approvals.get_section_approvals(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

## Statistics
<details><summary><code>client.statistics.<a href="src/fern/statistics/client.py#L27-L76">get_statistics</a>(...) -> StatisticsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Aggregates the number of errands per status and per assigned user, optionally filtered by errand type and creation date.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.statistics.get_statistics(
    municipality_id="municipalityId",
    namespace="namespace",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**type_slug:** `typing.Optional[str]` — Filter on errand type (module). Omit for statistics across all types.
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[datetime.datetime]` — Count only errands created at or after this point in time (ISO-8601).
    
</dd>
</dl>

<dl>
<dd>

**to:** `typing.Optional[datetime.datetime]` — Count only errands created at or before this point in time (ISO-8601).
    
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

## Status History
<details><summary><code>client.status_history.<a href="src/fern/status_history/client.py#L26-L63">list4</a>(...) -> typing.List[StatusHistoryEntry]</code></summary>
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

client.status_history.list4(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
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

## Event Log
<details><summary><code>client.event_log.<a href="src/fern/event_log/client.py#L27-L87">list5</a>(...) -> typing.List[ErrandEventEntry]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Optionally filter by action (READ/CREATE/UPDATE/DELETE), actor (the X-Sent-By value, e.g. an AD account) and source (HTTP access log or EVENT change log). Set includeReads=false for a clean 'what changed' timeline without the read noise.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.event_log.list5(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**action:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**actor:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**source:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**include_reads:** `typing.Optional[bool]` 
    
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

<details><summary><code>client.event_log.<a href="src/fern/event_log/client.py#L89-L149">count1</a>(...) -> ErrandEventCount</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Honours the same filters as the list. With the defaults this is the total event count; set includeReads=false for the 'what changed' count without the read noise. Not recorded in the event log.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.event_log.count1(
    municipality_id="municipalityId",
    namespace="namespace",
    errand_id="errandId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**errand_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**action:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**actor:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**source:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**include_reads:** `typing.Optional[bool]` 
    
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

## Financial Assistance · Lifecare history
<details><summary><code>client.financial_assistance_lifecare_history.<a href="src/fern/financial_assistance_lifecare_history/client.py#L29-L79">list_documents</a>(...) -> typing.List[LifecareDocument]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The applicant's Lifecare documents over the period — metadata only (id, title, date, type, owner). Fetch a single document's content via the /documents/{documentId}/content endpoint. The applicant is identified by partyId (resolved to a personnummer via the citizen service). The period defaults to the last 24 months up to today when from/to are omitted.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_lifecare_history.list_documents(
    municipality_id="municipalityId",
    namespace="namespace",
    party_id="partyId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**party_id:** `str` — The applicant's partyId (personId GUID)
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[datetime.date]` — Inclusive start of the listing period (ISO date). Defaults to 24 months before 'to'.
    
</dd>
</dl>

<dl>
<dd>

**to:** `typing.Optional[datetime.date]` — Inclusive end of the listing period (ISO date). Defaults to today.
    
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

<details><summary><code>client.financial_assistance_lifecare_history.<a href="src/fern/financial_assistance_lifecare_history/client.py#L81-L142">read_document_content</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Streams a single Lifecare document's content (the generated PDF) straight from Lifecare. caremanagement only forwards the bytes. The document must belong to the given applicant (partyId) — a document id not in that applicant's list for the period yields 404, so a caller cannot read another applicant's document by its Lifecare id. 502 when Lifecare is unreachable; Lifecare answers 404 when the document has no generated PDF (content exists only for PDF-backed document types).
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_lifecare_history.read_document_content(
    municipality_id="municipalityId",
    namespace="namespace",
    document_id="documentId",
    party_id="partyId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**document_id:** `str` — The Lifecare document id
    
</dd>
</dl>

<dl>
<dd>

**party_id:** `str` — The applicant's partyId (personId GUID) that owns the document
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[datetime.date]` — Inclusive start of the ownership-check period (ISO date). Defaults to 24 months before 'to'.
    
</dd>
</dl>

<dl>
<dd>

**to:** `typing.Optional[datetime.date]` — Inclusive end of the ownership-check period (ISO date). Defaults to today.
    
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

<details><summary><code>client.financial_assistance_lifecare_history.<a href="src/fern/financial_assistance_lifecare_history/client.py#L144-L194">list_decisions</a>(...) -> typing.List[LifecareDecision]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The applicant's Lifecare decisions over the period — the decision header plus the persons each concerned — served straight from Lifecare. The applicant is identified by partyId (resolved to a personnummer via the citizen service). The period defaults to the last 24 months up to today when from/to are omitted.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_lifecare_history.list_decisions(
    municipality_id="municipalityId",
    namespace="namespace",
    party_id="partyId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**party_id:** `str` — The applicant's partyId (personId GUID)
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[datetime.date]` — Inclusive start of the listing period (ISO date). Defaults to 24 months before 'to'.
    
</dd>
</dl>

<dl>
<dd>

**to:** `typing.Optional[datetime.date]` — Inclusive end of the listing period (ISO date). Defaults to today.
    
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

<details><summary><code>client.financial_assistance_lifecare_history.<a href="src/fern/financial_assistance_lifecare_history/client.py#L196-L246">list_calculations</a>(...) -> typing.List[LifecareCalculation]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The applicant's Lifecare calculations over the period — the full breakdown (header sums plus income, expense, special-expense and household-member rows) the frontend renders straight from Lifecare. The applicant is identified by partyId (resolved to a personnummer via the citizen service). The period defaults to the last 24 months up to today when from/to are omitted.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.financial_assistance_lifecare_history.list_calculations(
    municipality_id="municipalityId",
    namespace="namespace",
    party_id="partyId",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**party_id:** `str` — The applicant's partyId (personId GUID)
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[datetime.date]` — Inclusive start of the listing period (ISO date). Defaults to 24 months before 'to'.
    
</dd>
</dl>

<dl>
<dd>

**to:** `typing.Optional[datetime.date]` — Inclusive end of the listing period (ISO date). Defaults to today.
    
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

## Errand Types
<details><summary><code>client.errand_types.<a href="src/fern/errand_types/client.py#L26-L57">find_errand_types</a>(...) -> typing.List[ErrandTypeSchema]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the descriptor for every registered errand type.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.errand_types.find_errand_types(
    municipality_id="municipalityId",
    namespace="namespace",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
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

<details><summary><code>client.errand_types.<a href="src/fern/errand_types/client.py#L59-L100">read_errand_type</a>(...) -> ErrandTypeSchema</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the descriptor for a single errand type slug, e.g. financial-assistance-renewal.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.errand_types.read_errand_type(
    municipality_id="municipalityId",
    namespace="namespace",
    type_slug="typeSlug",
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

**municipality_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**type_slug:** `str` 
    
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

