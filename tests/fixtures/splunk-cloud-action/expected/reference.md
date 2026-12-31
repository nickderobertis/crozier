# Reference
## Actions
<details><summary><code>client.actions.<a href="src/fern/actions/client.py#L35-L68">list_actions</a>(...) -> typing.List[Action]</code></summary>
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

client.actions.list_actions(
    tenant="wingdings-widgets",
    authorization="Authorization",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tenant:** `str` — The tenant name.
    
</dd>
</dl>

<dl>
<dd>

**authorization:** `str` — The access token, which is obtained from a known identity provider.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.actions.<a href="src/fern/actions/client.py#L70-L115">create_action</a>(...) -> Action</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Action_Email

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.actions.create_action(
    tenant="wingdings-widgets",
    authorization="Authorization",
    request=Action_Email(
        name="name",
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

**tenant:** `str` — The tenant name.
    
</dd>
</dl>

<dl>
<dd>

**authorization:** `str` — The access token, which is obtained from a known identity provider.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Action` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.actions.<a href="src/fern/actions/client.py#L117-L161">get_action</a>(...) -> Action</code></summary>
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

client.actions.get_action(
    tenant="wingdings-widgets",
    action_name="action_name",
    authorization="Authorization",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tenant:** `str` — The tenant name.
    
</dd>
</dl>

<dl>
<dd>

**action_name:** `str` — The name of the action as one or more identifier strings separated by periods. Each identifier string consists of lowercase letters, digits, and underscores, and cannot start with a digit.
    
</dd>
</dl>

<dl>
<dd>

**authorization:** `str` — The access token, which is obtained from a known identity provider.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.actions.<a href="src/fern/actions/client.py#L163-L236">trigger_action</a>(...)</code></summary>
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

client.actions.trigger_action(
    tenant_path_param="wingdings-widgets",
    action_name="action_name",
    authorization="Authorization",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tenant_path_param:** `str` — The tenant name.
    
</dd>
</dl>

<dl>
<dd>

**action_name:** `str` — The name of the action as one or more identifier strings separated by periods. Each identifier string consists of lowercase letters, digits, and underscores, and cannot start with a digit.
    
</dd>
</dl>

<dl>
<dd>

**authorization:** `str` — The access token, which is obtained from a known identity provider.
    
</dd>
</dl>

<dl>
<dd>

**action_metadata:** `typing.Optional[TriggerEventActionMetadata]` 
    
</dd>
</dl>

<dl>
<dd>

**kind:** `typing.Optional[TriggerEventKind]` 
    
</dd>
</dl>

<dl>
<dd>

**payload:** `typing.Optional[RawJsonPayload]` 
    
</dd>
</dl>

<dl>
<dd>

**trigger_condition:** `typing.Optional[str]` — A description of the condition that caused the trigger event.
    
</dd>
</dl>

<dl>
<dd>

**trigger_name:** `typing.Optional[str]` — The name of the trigger for which this event was created.
    
</dd>
</dl>

<dl>
<dd>

**ttl_seconds:** `typing.Optional[int]` — A time to live (TTL), expressed as seconds after createdAt, after which the trigger event will no longer be acted upon.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.actions.<a href="src/fern/actions/client.py#L238-L281">delete_action</a>(...)</code></summary>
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

client.actions.delete_action(
    tenant="wingdings-widgets",
    action_name="action_name",
    authorization="Authorization",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tenant:** `str` — The tenant name.
    
</dd>
</dl>

<dl>
<dd>

**action_name:** `str` — The name of the action as one or more identifier strings separated by periods. Each identifier string consists of lowercase letters, digits, and underscores, and cannot start with a digit.
    
</dd>
</dl>

<dl>
<dd>

**authorization:** `str` — The access token, which is obtained from a known identity provider.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.actions.<a href="src/fern/actions/client.py#L283-L331">update_action</a>(...) -> Action</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, EmailActionMutable

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.actions.update_action(
    tenant="wingdings-widgets",
    action_name="action_name",
    authorization="Authorization",
    request=EmailActionMutable(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tenant:** `str` — The tenant name.
    
</dd>
</dl>

<dl>
<dd>

**action_name:** `str` — The name of the action as one or more identifier strings separated by periods. Each identifier string consists of lowercase letters, digits, and underscores, and cannot start with a digit.
    
</dd>
</dl>

<dl>
<dd>

**authorization:** `str` — The access token, which is obtained from a known identity provider.
    
</dd>
</dl>

<dl>
<dd>

**request:** `ActionMutable` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.actions.<a href="src/fern/actions/client.py#L333-L382">get_action_status</a>(...) -> ActionResult</code></summary>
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

client.actions.get_action_status(
    tenant="wingdings-widgets",
    action_name="action_name",
    status_id="status_id",
    authorization="Authorization",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tenant:** `str` — The tenant name.
    
</dd>
</dl>

<dl>
<dd>

**action_name:** `str` — The name of the action as one or more identifier strings separated by periods. Each identifier string consists of lowercase letters, digits, and underscores, and cannot start with a digit.
    
</dd>
</dl>

<dl>
<dd>

**status_id:** `str` — The ID of the action status.
    
</dd>
</dl>

<dl>
<dd>

**authorization:** `str` — The access token, which is obtained from a known identity provider.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.actions.<a href="src/fern/actions/client.py#L384-L433">get_action_status_details</a>(...) -> typing.List[ActionResultEmailDetail]</code></summary>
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

client.actions.get_action_status_details(
    tenant="wingdings-widgets",
    action_name="action_name",
    status_id="status_id",
    authorization="Authorization",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tenant:** `str` — The tenant name.
    
</dd>
</dl>

<dl>
<dd>

**action_name:** `str` — The name of the action as one or more identifier strings separated by periods. Each identifier string consists of lowercase letters, digits, and underscores, and cannot start with a digit.
    
</dd>
</dl>

<dl>
<dd>

**status_id:** `str` — The ID of the action status.
    
</dd>
</dl>

<dl>
<dd>

**authorization:** `str` — The access token, which is obtained from a known identity provider.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## WebhookKeys
<details><summary><code>client.webhook_keys.<a href="src/fern/webhook_keys/client.py#L26-L50">get_public_webhook_keys</a>() -> typing.List[PublicWebhookKey]</code></summary>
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

client.webhook_keys.get_public_webhook_keys()

```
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

