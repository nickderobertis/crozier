# Reference
## System
<details><summary><code>client.system.<a href="src/fern/system/client.py#L26-L52">get_server_version</a>() -> GetServerVersionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves the current server version.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.system.get_server_version()

```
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

## Alerts
<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L31-L103">create_alert</a>(...) -> Alert</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new alert.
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
from fern.alerts import PostAlertsRequestConditionsItem

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.alerts.create_alert(
    user_id="me",
    alert_system="barchart.com",
    conditions=[
        PostAlertsRequestConditionsItem()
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

**user_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**alert_system:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**conditions:** `typing.List[PostAlertsRequestConditionsItem]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**alert_behavior:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**alert_type:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**user_notes:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**publishers:** `typing.Optional[typing.List[PostAlertsRequestPublishersItem]]` 
    
</dd>
</dl>

<dl>
<dd>

**schedules:** `typing.Optional[typing.List[typing.Dict[str, typing.Any]]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L105-L134">retrieve_alert</a>(...) -> Alert</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves an existing alert.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.alerts.retrieve_alert(
    alert_id="6bc32e9d-50ba-4f26-a633-a3cb3884b504",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**alert_id:** `str` — The UUID for the alert.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L136-L178">start_stop_alert</a>(...) -> Alert</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Starts or stops an alert.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.alerts.start_stop_alert(
    alert_id_path_param="6bc32e9d-50ba-4f26-a633-a3cb3884b504",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**alert_id_path_param:** `str` — The UUID for the alert
    
</dd>
</dl>

<dl>
<dd>

**alert_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**alert_state:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L180-L209">delete_alert</a>(...) -> Alert</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an existing alert, stopping it, if necessary.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.alerts.delete_alert(
    alert_id="6bc32e9d-50ba-4f26-a633-a3cb3884b504",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**alert_id:** `str` — The UUID for the alert
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L211-L246">retrieve_alerts_for_user</a>(...) -> typing.List[Alert]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves all alerts for a single user.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.alerts.retrieve_alerts_for_user(
    alert_system="alert_system",
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**alert_system:** `str` — The name of the user's system (e.g. "barchart.com" or "grains.com")
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` — The unique identifier of the user (in the :alert_system)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L248-L303">start_stop_multiple_alerts_for_user</a>(...) -> typing.List[Alert]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Starts or stops an zero to many alerts for a single user.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.alerts.start_stop_multiple_alerts_for_user(
    alert_system="alert_system",
    user_id_path_param="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**alert_system:** `str` — The name of the user's system (e.g. "barchart.com" or "grains.com")
    
</dd>
</dl>

<dl>
<dd>

**user_id_path_param:** `str` — The unique identifier of the user (in the :alert_system)
    
</dd>
</dl>

<dl>
<dd>

**alert_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**alert_state:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L305-L351">retrieve_alerts_by_remote_system_key</a>(...) -> typing.List[Alert]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves all alerts, for a single user, which have a specific "alert_system_key" property value.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.alerts.retrieve_alerts_by_remote_system_key(
    alert_system="alert_system",
    user_id="user_id",
    alert_system_key="alert_system_key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**alert_system:** `str` — The name of the user's system (e.g. "barchart.com" or "grains.com")
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` — The unique identifier of the user (in the :alert_system)
    
</dd>
</dl>

<dl>
<dd>

**alert_system_key:** `str` — The key (specified by the remote system at creation) to match
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Templates
<details><summary><code>client.templates.<a href="src/fern/templates/client.py#L26-L61">retrieve_templates_for_user</a>(...) -> typing.List[Template]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves all templates for a single user.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.templates.retrieve_templates_for_user(
    alert_system="alert_system",
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**alert_system:** `str` — The name of the user's system (e.g. "barchart.com" or "grains.com")
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` — The unique identifier of the user (in the :alert_system)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.templates.<a href="src/fern/templates/client.py#L63-L92">delete_template</a>(...) -> Template</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an existing template, stopping it, if necessary.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.templates.delete_template(
    template_id="6bc32e9d-50ba-4f26-a633-a3cb3884b504",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**template_id:** `str` — The UUID for the template
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Template
<details><summary><code>client.template.<a href="src/fern/template/client.py#L30-L82">create_template</a>(...) -> Alert</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new template.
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
from fern.template import PostTemplatesRequestConditionsItem

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.template.create_template(
    user_id="me",
    alert_system="barchart.com",
    conditions=[
        PostTemplatesRequestConditionsItem()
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

**user_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**alert_system:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**conditions:** `typing.List[PostTemplatesRequestConditionsItem]` 
    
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

## Market
<details><summary><code>client.market.<a href="src/fern/market/client.py#L28-L65">retrieve_market_data_configuration_for_user</a>(...) -> GetAlertMarketConfigurationAlertSystemUserIdResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves default publishing information for a single user.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.market.retrieve_market_data_configuration_for_user(
    alert_system="alert_system",
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**alert_system:** `str` — The name of the user's system (e.g. "barchart.com" or "grains.com")
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` — The unique identifier of the user (in the :alert_system)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Targets
<details><summary><code>client.targets.<a href="src/fern/targets/client.py#L27-L51">retrieve_targets</a>() -> typing.List[Target]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a list of valid targets.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.targets.retrieve_targets()

```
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

<details><summary><code>client.targets.<a href="src/fern/targets/client.py#L53-L77">retrieve_properties</a>() -> typing.List[Property]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a list of valid properties (of targets).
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.targets.retrieve_properties()

```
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

## Operators
<details><summary><code>client.operators.<a href="src/fern/operators/client.py#L26-L50">retrieve_operators</a>() -> Operator</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a list of operators (for use in conjunction with properties).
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.operators.retrieve_operators()

```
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

## Modifiers
<details><summary><code>client.modifiers.<a href="src/fern/modifiers/client.py#L26-L52">retrieve_modifiers</a>() -> typing.List[GetAlertModifiersResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a list of modifiers (for use in conjunction with properties).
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.modifiers.retrieve_modifiers()

```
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

## Publishers
<details><summary><code>client.publishers.<a href="src/fern/publishers/client.py#L38-L64">retrieve_publisher_types</a>() -> typing.List[GetAlertPublishersResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a list of publishers.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.publishers.retrieve_publisher_types()

```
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

<details><summary><code>client.publishers.<a href="src/fern/publishers/client.py#L66-L103">retrieve_publisher_type_defaults_for_user</a>(...) -> typing.List[GetAlertPublishersDefaultAlertSystemUserIdResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves default publishing information for a single user.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.publishers.retrieve_publisher_type_defaults_for_user(
    alert_system="alert_system",
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**alert_system:** `str` — The name of the user's system (e.g. "barchart.com" or "grains.com")
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` — The unique identifier of the user (in the :alert_system)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.publishers.<a href="src/fern/publishers/client.py#L105-L161">save_publisher_type_defaults_for_user</a>(...) -> typing.List[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates default publishing information for a single user.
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
from fern.publishers import PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.publishers.save_publisher_type_defaults_for_user(
    alert_system="alert_system",
    user_id="user_id",
    publisher_type_id=1,
    request=[
        PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem()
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

**alert_system:** `str` — The name of the user's system (e.g. "barchart.com" or "grains.com")
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` — The unique identifier of the user (in the :alert_system)
    
</dd>
</dl>

<dl>
<dd>

**publisher_type_id:** `int` — The publisher type to change.
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Triggers
<details><summary><code>client.triggers.<a href="src/fern/triggers/client.py#L29-L66">retrieve_an_alert_trigger_status</a>(...) -> typing.List[Trigger]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a single alert trigger status.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.triggers.retrieve_an_alert_trigger_status(
    alert_id=" 10afba84-5373-4df9-9af8-2baf64b6dd87",
    trigger_date="1722202540306",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**alert_id:** `str` — The alert identifier
    
</dd>
</dl>

<dl>
<dd>

**trigger_date:** `str` — The timestamp of the alert trigger.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.triggers.<a href="src/fern/triggers/client.py#L68-L112">updates_an_alert_trigger_statuses</a>(...) -> Trigger</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates specific alert trigger statuses.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.triggers.updates_an_alert_trigger_statuses(
    alert_system="barchart.com",
    user_id="barchart-test-user",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**alert_system:** `str` — The alert system.
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` — The user id.
    
</dd>
</dl>

<dl>
<dd>

**trigger_status:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.triggers.<a href="src/fern/triggers/client.py#L114-L169">retrieve_alert_trigger_statuses</a>(...) -> typing.List[Trigger]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a list of alerts trigger statuses.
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
    environment=FernApiEnvironment.PRODUCTION,
)

client.triggers.retrieve_alert_trigger_statuses(
    alert_system="barchart.com",
    user_id="barchart-test-user",
    trigger_date="1605874379489",
    trigger_status="Read",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**alert_system:** `str` — The alert system.
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` — The user id.
    
</dd>
</dl>

<dl>
<dd>

**trigger_date:** `typing.Optional[str]` — Gets alert trigger statuses after this date
    
</dd>
</dl>

<dl>
<dd>

**trigger_status:** `typing.Optional[str]` — Gets triggers with this status
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

