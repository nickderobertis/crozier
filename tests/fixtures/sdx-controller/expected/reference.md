# Reference
## topology
<details><summary><code>client.topology.<a href="src/fern/topology/client.py#L26-L51">get_topology</a>() -> Topology</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

ID of the topology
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
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology.get_topology()

```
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

<details><summary><code>client.topology.<a href="src/fern/topology/client.py#L53-L83">version</a>(...) -> Topology</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Topology version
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
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology.version(
    topology_id="topology_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**topology_id:** `str` — topology id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.topology.<a href="src/fern/topology/client.py#L85-L110">get_topologyby_grenml</a>() -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a single topology by grenml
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
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology.get_topologyby_grenml()

```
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

<details><summary><code>client.topology.<a href="src/fern/topology/client.py#L112-L137">get_topology_domains</a>() -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a list of all domains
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
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.topology.get_topology_domains()

```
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

## node
<details><summary><code>client.node.<a href="src/fern/node/client.py#L25-L49">get_node</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

ID of the node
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
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.node.get_node()

```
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

## link
<details><summary><code>client.link.<a href="src/fern/link/client.py#L25-L49">get_link</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

ID of the link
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
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.link.get_link()

```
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

## L2Vpn
<details><summary><code>client.l2vpn.<a href="src/fern/l2vpn/client.py#L31-L56">get_connections</a>() -> typing.List[Connection]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

connection details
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
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.l2vpn.get_connections()

```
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

<details><summary><code>client.l2vpn.<a href="src/fern/l2vpn/client.py#L58-L117">place_connection</a>(...) -> Connection</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Connection, Port, ConnectionStatus
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    token="<token>",
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.l2vpn.place_connection(
    request=Connection(
        id="id",
        name="name",
        ingress_port=Port(
            id="id",
            name="urn:sdx:port:amlight.net:Novi06:9",
            short_name="9",
            node="urn:sdx:port:amlight.net:Novi06",
            state="enabled",
            status="up",
        ),
        egress_port=Port(
            id="id",
            name="urn:sdx:port:amlight.net:Novi06:10",
            short_name="10",
            node="urn:sdx:port:amlight.net:Novi06",
            state="enabled",
            status="up",
        ),
        quantity=0,
        start_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        end_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        status=ConnectionStatus.SUCCESS,
        complete=False,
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

**request:** `L2VpnBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.l2vpn.<a href="src/fern/l2vpn/client.py#L119-L146">get_archived_connections</a>() -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

archived connection details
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
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.l2vpn.get_archived_connections()

```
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

<details><summary><code>client.l2vpn.<a href="src/fern/l2vpn/client.py#L148-L180">get_connection_by_id</a>(...) -> Connection</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

connection details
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
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.l2vpn.get_connection_by_id(
    service_id="service_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**service_id:** `str` — ID of l2vpn connection that needs to be fetched
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.l2vpn.<a href="src/fern/l2vpn/client.py#L182-L211">delete_connection</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

delete a connection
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
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.l2vpn.delete_connection(
    service_id="service_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**service_id:** `str` — ID of the connection that needs to be deleted
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.l2vpn.<a href="src/fern/l2vpn/client.py#L213-L276">patch_connection</a>(...) -> Connection</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Connection, Port, ConnectionStatus
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    token="<token>",
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.l2vpn.patch_connection(
    service_id="service_id",
    request=Connection(
        id="id",
        name="name",
        ingress_port=Port(
            id="id",
            name="urn:sdx:port:amlight.net:Novi06:9",
            short_name="9",
            node="urn:sdx:port:amlight.net:Novi06",
            state="enabled",
            status="up",
        ),
        egress_port=Port(
            id="id",
            name="urn:sdx:port:amlight.net:Novi06:10",
            short_name="10",
            node="urn:sdx:port:amlight.net:Novi06",
            state="enabled",
            status="up",
        ),
        quantity=0,
        start_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        end_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        status=ConnectionStatus.SUCCESS,
        complete=False,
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

**service_id:** `str` — ID of l2vpn connection that needs to be changed
    
</dd>
</dl>

<dl>
<dd>

**request:** `L2VpnServiceIdBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.l2vpn.<a href="src/fern/l2vpn/client.py#L278-L310">get_archived_connections_by_id</a>(...) -> Connection</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

connection historical events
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
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.l2vpn.get_archived_connections_by_id(
    service_id="service_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**service_id:** `str` — ID of l2vpn connection for querying history
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## user
<details><summary><code>client.user.<a href="src/fern/user/client.py#L29-L101">create_user</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This can only be done by the logged in user.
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
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user.create_user(
    id=0,
    username="username",
    first_name="firstName",
    last_name="lastName",
    email="email",
    password="password",
    phone="phone",
    user_status=6,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `User` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user.<a href="src/fern/user/client.py#L103-L142">create_users_with_array_input</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, User
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user.create_users_with_array_input(
    request=[
        User(
            id=0,
            username="username",
            first_name="firstName",
            last_name="lastName",
            email="email",
            password="password",
            phone="phone",
            user_status=6,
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

**request:** `typing.List[User]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user.<a href="src/fern/user/client.py#L144-L183">create_users_with_list_input</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, User
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user.create_users_with_list_input(
    request=[
        User(
            id=0,
            username="username",
            first_name="firstName",
            last_name="lastName",
            email="email",
            password="password",
            phone="phone",
            user_status=6,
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

**request:** `typing.List[User]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user.<a href="src/fern/user/client.py#L185-L219">login_user</a>(...) -> str</code></summary>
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
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user.login_user(
    username="username",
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

**username:** `str` — The user name for login
    
</dd>
</dl>

<dl>
<dd>

**password:** `str` — The password for login in clear text
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user.<a href="src/fern/user/client.py#L221-L243">logout_user</a>()</code></summary>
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
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user.logout_user()

```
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

<details><summary><code>client.user.<a href="src/fern/user/client.py#L245-L273">get_user_by_name</a>(...) -> User</code></summary>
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
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user.get_user_by_name(
    username="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — The name that needs to be fetched. Use user1 for testing.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user.<a href="src/fern/user/client.py#L275-L353">update_user</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This can only be done by the logged in user.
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
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user.update_user(
    username_="username",
    id=0,
    username="username",
    first_name="firstName",
    last_name="lastName",
    email="email",
    password="password",
    phone="phone",
    user_status=6,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — name that need to be updated
    
</dd>
</dl>

<dl>
<dd>

**request:** `User` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user.<a href="src/fern/user/client.py#L355-L384">delete_user</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This can only be done by the logged in user.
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
    api_key="<api_key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user.delete_user(
    username="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — The name that needs to be deleted
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

