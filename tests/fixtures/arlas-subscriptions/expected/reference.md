# Reference
## admin
<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L31-L71">get</a>(...) -> UserSubscriptionWithLinks</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return a single subscription. Only creator can access their subscriptions.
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

client.admin.get(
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

**id:** `str` — ID of subscription to return
    
</dd>
</dl>

<dl>
<dd>

**deleted:** `typing.Optional[bool]` — Filter subscriptions whether they are deleted or not.
    
</dd>
</dl>

<dl>
<dd>

**pretty:** `typing.Optional[bool]` — Pretty print
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L73-L174">put</a>(...) -> UserSubscriptionWithLinks</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an existing subscription. 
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
from fern import FernApi, Subscription, Hits
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.admin.put(
    id_="id",
    created_by="created_by",
    active=True,
    starts_at=1000000,
    expires_at=1000000,
    title="title",
    subscription=Subscription(
        trigger={
            "key": {
                "key": "value"
            }
        },
        callback="callback",
        hits=Hits(
            filter="filter",
            projection="projection",
        ),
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

**id:** `str` — ID of subscription to return
    
</dd>
</dl>

<dl>
<dd>

**request:** `UserSubscription` 
    
</dd>
</dl>

<dl>
<dd>

**pretty:** `typing.Optional[bool]` — Pretty print
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L176-L208">delete</a>(...) -> UserSubscriptionWithLinks</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Mark a subscription as deleted.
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

client.admin.delete(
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

**id:** `str` — Subscription ID to delete
    
</dd>
</dl>

<dl>
<dd>

**pretty:** `typing.Optional[bool]` — Pretty print
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L210-L293">get_all</a>(...) -> SubscriptionListResource</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the list of all registered subscriptions from the latest created to the earliest.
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

client.admin.get_all()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**before:** `typing.Optional[int]` — Retrieve subscriptions created before given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[int]` — Retrieve subscriptions created after given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**active:** `typing.Optional[bool]` — Filter subscriptions whether they are active or not (returns all if missing, 'active' if 'true', 'not active' if 'false').
    
</dd>
</dl>

<dl>
<dd>

**started:** `typing.Optional[bool]` — Filter subscriptions whether they are started or not (returns all if missing, 'started' if 'true', 'not started' if 'false').
    
</dd>
</dl>

<dl>
<dd>

**expired:** `typing.Optional[bool]` — Filter subscriptions whether they are expired or not (returns all if missing, 'expired' if 'true', 'not expired' if 'false').
    
</dd>
</dl>

<dl>
<dd>

**created_by:** `typing.Optional[str]` — Filter subscriptions by creator's identifier
    
</dd>
</dl>

<dl>
<dd>

**deleted:** `typing.Optional[bool]` — Filter subscriptions whether they are deleted or not.
    
</dd>
</dl>

<dl>
<dd>

**created_by_admin:** `typing.Optional[bool]` — Filter subscriptions whether they have been created by admin or not (returns all if missing, 'created_by_admin' if 'true', 'not created_by_admin' if 'false').
    
</dd>
</dl>

<dl>
<dd>

**pretty:** `typing.Optional[bool]` — Pretty print
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page ID
    
</dd>
</dl>

<dl>
<dd>

**size:** `typing.Optional[int]` — Page Size
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L295-L390">post</a>(...) -> UserSubscriptionWithLinks</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Register a subscription for further notification.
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
from fern import FernApi, Subscription, Hits
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.admin.post(
    created_by="created_by",
    active=True,
    starts_at=1000000,
    expires_at=1000000,
    title="title",
    subscription=Subscription(
        trigger={
            "key": {
                "key": "value"
            }
        },
        callback="callback",
        hits=Hits(
            filter="filter",
            projection="projection",
        ),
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

**request:** `UserSubscription` 
    
</dd>
</dl>

<dl>
<dd>

**pretty:** `typing.Optional[bool]` — Pretty print
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## end-user
<details><summary><code>client.end_user.<a href="src/fern/end_user/client.py#L31-L63">get1</a>(...) -> UserSubscriptionWithLinks</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return a single subscription. Only creator can access their subscriptions.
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

client.end_user.get1(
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

**id:** `str` — ID of subscription to return
    
</dd>
</dl>

<dl>
<dd>

**pretty:** `typing.Optional[bool]` — Pretty print
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.end_user.<a href="src/fern/end_user/client.py#L65-L166">put1</a>(...) -> UserSubscriptionWithLinks</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an existing subscription. Only creator can update their own subscriptions.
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
from fern import FernApi, Subscription, Hits
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.end_user.put1(
    id_="id",
    created_by="created_by",
    active=True,
    starts_at=1000000,
    expires_at=1000000,
    title="title",
    subscription=Subscription(
        trigger={
            "key": {
                "key": "value"
            }
        },
        callback="callback",
        hits=Hits(
            filter="filter",
            projection="projection",
        ),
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

**id:** `str` — ID of subscription to return
    
</dd>
</dl>

<dl>
<dd>

**request:** `UserSubscription` 
    
</dd>
</dl>

<dl>
<dd>

**pretty:** `typing.Optional[bool]` — Pretty print
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.end_user.<a href="src/fern/end_user/client.py#L168-L200">delete1</a>(...) -> UserSubscriptionWithLinks</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Mark a subscription as deleted. Only creator can delete their own subscriptions.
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

client.end_user.delete1(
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

**id:** `str` — Subscription ID to delete
    
</dd>
</dl>

<dl>
<dd>

**pretty:** `typing.Optional[bool]` — Pretty print
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.end_user.<a href="src/fern/end_user/client.py#L202-L261">get_all1</a>(...) -> SubscriptionListResource</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the list of all registered subscriptions that are available for current user from the latest created to the earliest.
Only current user's subscriptions that are not deleted are listed.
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

client.end_user.get_all1()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**before:** `typing.Optional[int]` — Retrieve subscriptions created before given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**active:** `typing.Optional[bool]` — Filter subscriptions whether they are active or not (returns all if missing, 'active' if 'true', 'inactive' if 'false').
    
</dd>
</dl>

<dl>
<dd>

**expired:** `typing.Optional[bool]` — Filter subscriptions whether they are expired or not (returns all if missing, 'expired' if 'true', 'not expired' if 'false').
    
</dd>
</dl>

<dl>
<dd>

**pretty:** `typing.Optional[bool]` — Pretty print
    
</dd>
</dl>

<dl>
<dd>

**size:** `typing.Optional[int]` — Page Size
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.end_user.<a href="src/fern/end_user/client.py#L263-L358">post1</a>(...) -> UserSubscriptionWithLinks</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Register a subscription for further notification.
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
from fern import FernApi, Subscription, Hits
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.end_user.post1(
    created_by="created_by",
    active=True,
    starts_at=1000000,
    expires_at=1000000,
    title="title",
    subscription=Subscription(
        trigger={
            "key": {
                "key": "value"
            }
        },
        callback="callback",
        hits=Hits(
            filter="filter",
            projection="projection",
        ),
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

**request:** `UserSubscription` 
    
</dd>
</dl>

<dl>
<dd>

**pretty:** `typing.Optional[bool]` — Pretty print
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

