# Reference
<details><summary><code>client.<a href="src/fern/client.py#L164-L193">get_dfsp_status</a>(...) -> DfspStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves dfsp status by phase and step completion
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

client.get_dfsp_status(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — ID of the dfsp to get satus
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Authentication
<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L26-L52">login</a>(...)</code></summary>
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

client.authentication.login(
    return_to="return_to",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**return_to:** `str` — URL to redirect to after successful authentication
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L54-L100">callback</a>(...)</code></summary>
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

client.authentication.callback(
    code="code",
    state="state",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**code:** `str` — Authorization code from the OpenID provider
    
</dd>
</dl>

<dl>
<dd>

**state:** `str` — State parameter for CSRF protection
    
</dd>
</dl>

<dl>
<dd>

**session_state:** `typing.Optional[str]` — Session state parameter from the OpenID provider
    
</dd>
</dl>

<dl>
<dd>

**iss:** `typing.Optional[str]` — Issuer identifier from the OpenID provider
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L102-L128">logout</a>(...)</code></summary>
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

client.authentication.logout(
    return_to="return_to",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**return_to:** `str` — URL to redirect to after logout
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L130-L152">profile</a>() -> ProfileResponse</code></summary>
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

client.authentication.profile()

```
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

## Health
<details><summary><code>client.health.<a href="src/fern/health/client.py#L26-L48">get_health</a>() -> GetHealthResponse</code></summary>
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

client.health.get_health()

```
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

## Hub-Endpoint-configuration
<details><summary><code>client.hub_endpoint_configuration.<a href="src/fern/hub_endpoint_configuration/client.py#L38-L60">get_hub_endpoints</a>() -> typing.List[EndPointAny]</code></summary>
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

client.hub_endpoint_configuration.get_hub_endpoints()

```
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

<details><summary><code>client.hub_endpoint_configuration.<a href="src/fern/hub_endpoint_configuration/client.py#L62-L86">get_hub_ingress_ips</a>() -> typing.List[EndPointIp]</code></summary>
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

client.hub_endpoint_configuration.get_hub_ingress_ips()

```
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

<details><summary><code>client.hub_endpoint_configuration.<a href="src/fern/hub_endpoint_configuration/client.py#L88-L118">create_hub_ingress_ip</a>(...) -> EndPointIp</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds the entry with state NEW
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
from fern import FernApi, IpEntry
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.hub_endpoint_configuration.create_hub_ingress_ip(
    value=IpEntry(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `InputIpValue` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_endpoint_configuration.<a href="src/fern/hub_endpoint_configuration/client.py#L120-L149">get_hub_ingress_ip_endpoint</a>(...) -> EndPointAny</code></summary>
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

client.hub_endpoint_configuration.get_hub_ingress_ip_endpoint(
    ep_id="epId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_endpoint_configuration.<a href="src/fern/hub_endpoint_configuration/client.py#L151-L183">update_hub_ingress_ip_endpoint</a>(...) -> EndPointAny</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, IpEntry
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.hub_endpoint_configuration.update_hub_ingress_ip_endpoint(
    ep_id="epId",
    value=IpEntry(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request:** `InputIpValue` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_endpoint_configuration.<a href="src/fern/hub_endpoint_configuration/client.py#L185-L213">delete_hub_ingress_ip_endpoint</a>(...)</code></summary>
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

client.hub_endpoint_configuration.delete_hub_ingress_ip_endpoint(
    ep_id="epId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_endpoint_configuration.<a href="src/fern/hub_endpoint_configuration/client.py#L215-L239">get_hub_ingress_urls</a>() -> typing.List[EndPointUrl]</code></summary>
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

client.hub_endpoint_configuration.get_hub_ingress_urls()

```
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

<details><summary><code>client.hub_endpoint_configuration.<a href="src/fern/hub_endpoint_configuration/client.py#L241-L271">create_hub_ingress_url</a>(...) -> EndPointUrl</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a Hub ingress URL with state NEW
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
from fern import FernApi, UrlEntry
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.hub_endpoint_configuration.create_hub_ingress_url(
    value=UrlEntry(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `InputUrlValue` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_endpoint_configuration.<a href="src/fern/hub_endpoint_configuration/client.py#L273-L302">get_hub_ingress_url_endpoint</a>(...) -> EndPointAny</code></summary>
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

client.hub_endpoint_configuration.get_hub_ingress_url_endpoint(
    ep_id="epId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_endpoint_configuration.<a href="src/fern/hub_endpoint_configuration/client.py#L304-L338">update_hub_ingress_url_endpoint</a>(...) -> EndPointAny</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, UrlEntry
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.hub_endpoint_configuration.update_hub_ingress_url_endpoint(
    ep_id="epId",
    value=UrlEntry(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request:** `InputUrlValue` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_endpoint_configuration.<a href="src/fern/hub_endpoint_configuration/client.py#L340-L368">delete_hub_ingress_url_endpoint</a>(...)</code></summary>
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

client.hub_endpoint_configuration.delete_hub_ingress_url_endpoint(
    ep_id="epId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_endpoint_configuration.<a href="src/fern/hub_endpoint_configuration/client.py#L370-L392">get_hub_egress_ips</a>() -> typing.List[EndPointIp]</code></summary>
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

client.hub_endpoint_configuration.get_hub_egress_ips()

```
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

<details><summary><code>client.hub_endpoint_configuration.<a href="src/fern/hub_endpoint_configuration/client.py#L394-L424">create_hub_egress_ip</a>(...) -> EndPointIp</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds the entry with state NEW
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
from fern import FernApi, IpEntry
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.hub_endpoint_configuration.create_hub_egress_ip(
    value=IpEntry(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `InputIpValue` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_endpoint_configuration.<a href="src/fern/hub_endpoint_configuration/client.py#L426-L455">get_hub_egress_ip_endpoint</a>(...) -> EndPointAny</code></summary>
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

client.hub_endpoint_configuration.get_hub_egress_ip_endpoint(
    ep_id="epId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_endpoint_configuration.<a href="src/fern/hub_endpoint_configuration/client.py#L457-L489">update_hub_egress_ip_endpoint</a>(...) -> EndPointAny</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, IpEntry
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.hub_endpoint_configuration.update_hub_egress_ip_endpoint(
    ep_id="epId",
    value=IpEntry(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request:** `InputIpValue` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_endpoint_configuration.<a href="src/fern/hub_endpoint_configuration/client.py#L491-L519">delete_hub_egress_ip_endpoint</a>(...)</code></summary>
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

client.hub_endpoint_configuration.delete_hub_egress_ip_endpoint(
    ep_id="epId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_endpoint_configuration.<a href="src/fern/hub_endpoint_configuration/client.py#L521-L548">get_hub_endpoint</a>(...) -> EndPointAny</code></summary>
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

client.hub_endpoint_configuration.get_hub_endpoint(
    ep_id="epId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_endpoint_configuration.<a href="src/fern/hub_endpoint_configuration/client.py#L550-L618">update_hub_endpoint</a>(...) -> EndPointAny</code></summary>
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

client.hub_endpoint_configuration.update_hub_endpoint(
    ep_id="epId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request:** `EndPointAny` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_endpoint_configuration.<a href="src/fern/hub_endpoint_configuration/client.py#L620-L646">delete_hub_endpoint</a>(...)</code></summary>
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

client.hub_endpoint_configuration.delete_hub_endpoint(
    ep_id="epId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Hub-server-certificates-configuration
<details><summary><code>client.hub_server_certificates_configuration.<a href="src/fern/hub_server_certificates_configuration/client.py#L26-L50">get_hub_server_certs</a>() -> ServerCert</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

TBD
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

client.hub_server_certificates_configuration.get_hub_server_certs()

```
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

<details><summary><code>client.hub_server_certificates_configuration.<a href="src/fern/hub_server_certificates_configuration/client.py#L52-L76">create_hub_server_certs</a>() -> ServerCert</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

TBD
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

client.hub_server_certificates_configuration.create_hub_server_certs()

```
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

<details><summary><code>client.hub_server_certificates_configuration.<a href="src/fern/hub_server_certificates_configuration/client.py#L78-L101">delete_hub_server_certs</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

TBD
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

client.hub_server_certificates_configuration.delete_hub_server_certs()

```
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

## Hub-Certificate-Authority
<details><summary><code>client.hub_certificate_authority.<a href="src/fern/hub_certificate_authority/client.py#L29-L51">get_hub_ca</a>() -> HubCaInfo</code></summary>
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

client.hub_certificate_authority.get_hub_ca()

```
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

<details><summary><code>client.hub_certificate_authority.<a href="src/fern/hub_certificate_authority/client.py#L53-L110">create_internal_hub_ca</a>(...) -> HubCaInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new Hub CA.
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

client.hub_certificate_authority.create_internal_hub_ca(
    cn="CN",
    o="O",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `CaCsrDn` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_certificate_authority.<a href="src/fern/hub_certificate_authority/client.py#L112-L167">create_external_hub_ca</a>(...) -> HubCaInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new Hub CA.

* rootCertificate: a root certificate used by the Hub. Can be a self-signed certificate, or a globally trusted CA like Digicert.
* intermediateChain: list of intermediate certificates.

The following combinations are possible

* no rootCertificate and no intermediateChain: The Hub uses a trusted CA to sign its certificates.
* rootCertificate and no intermediateChain: The Hub uses a self-signed CA to sign its certificates.
* no rootCertificate and intermediateChain: The Hub uses a chain of intermediate certificates ultimately signed by a trusted CA to sign its certificates.
* rootCertificate and intermediateChain: The Hub uses a chain of intermediate certificates ultimately signed by a self-signed CA to sign its certificates.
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

client.hub_certificate_authority.create_external_hub_ca()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `HubCaInfoInput` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_certificate_authority.<a href="src/fern/hub_certificate_authority/client.py#L169-L190">delete_hub_ca</a>()</code></summary>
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

client.hub_certificate_authority.delete_hub_ca()

```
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

## JWS-certificates-configuration
<details><summary><code>client.jws_certificates_configuration.<a href="src/fern/jws_certificates_configuration/client.py#L30-L54">get_hub_jws_certs</a>() -> JwsCert</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

TBD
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

client.jws_certificates_configuration.get_hub_jws_certs()

```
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

<details><summary><code>client.jws_certificates_configuration.<a href="src/fern/jws_certificates_configuration/client.py#L56-L96">set_hub_jws_certs</a>(...) -> JwsCert</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

TBD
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

client.jws_certificates_configuration.set_hub_jws_certs(
    public_key="publicKey",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `BaseJwsCert` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.jws_certificates_configuration.<a href="src/fern/jws_certificates_configuration/client.py#L98-L121">rotate_hub_jws_certs</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Triggers rotation of the Hub JWS certificate.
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

client.jws_certificates_configuration.rotate_hub_jws_certs()

```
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

<details><summary><code>client.jws_certificates_configuration.<a href="src/fern/jws_certificates_configuration/client.py#L123-L149">get_all_dfsp_jws_certs</a>() -> typing.List[DfspjwsCert]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

TBD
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

client.jws_certificates_configuration.get_all_dfsp_jws_certs()

```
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

<details><summary><code>client.jws_certificates_configuration.<a href="src/fern/jws_certificates_configuration/client.py#L151-L180">get_dfsp_jws_certs</a>(...) -> JwsCert</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

TBD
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

client.jws_certificates_configuration.get_dfsp_jws_certs(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.jws_certificates_configuration.<a href="src/fern/jws_certificates_configuration/client.py#L182-L227">create_dfsp_jws_certs</a>(...) -> JwsCert</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

TBD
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

client.jws_certificates_configuration.create_dfsp_jws_certs(
    dfsp_id="dfspId",
    public_key="publicKey",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request:** `BaseJwsCert` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.jws_certificates_configuration.<a href="src/fern/jws_certificates_configuration/client.py#L229-L257">delete_dfsp_jws_certs</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

TBD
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

client.jws_certificates_configuration.delete_dfsp_jws_certs(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ExternalDfsPsJwsCertificatesConfiguration
<details><summary><code>client.external_dfs_ps_jws_certificates_configuration.<a href="src/fern/external_dfs_ps_jws_certificates_configuration/client.py#L33-L67">create_dfsp_external_jws_certs</a>(...) -> typing.List[DfspjwsCert]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

TBD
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
from fern import FernApi, DfspjwsCertInput
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.external_dfs_ps_jws_certificates_configuration.create_dfsp_external_jws_certs(
    request=[
        DfspjwsCertInput(
            public_key="publicKey",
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

**request:** `typing.List[DfspjwsCertInput]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## dfsp-config
<details><summary><code>client.dfsp_config.<a href="src/fern/dfsp_config/client.py#L32-L54">get_dfs_ps</a>() -> typing.List[Dfsp]</code></summary>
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

client.dfsp_config.get_dfs_ps()

```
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

<details><summary><code>client.dfsp_config.<a href="src/fern/dfsp_config/client.py#L56-L127">create_dfsp</a>(...) -> ObjectCreatedResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates an entry to store DFSP related info

Returns the newly created object's id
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

client.dfsp_config.create_dfsp(
    dfsp_id="DFSP1",
    name="DFSP 1",
    monetary_zone_id="EUR",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `DfspCreate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_config.<a href="src/fern/dfsp_config/client.py#L129-L156">handle_get_dfsps_states_status</a>() -> DfspsConnectivityStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns connectivity status including ping status and state status information for all DFSPs.
Combines data from dfsps table (pingStatus, lastUpdatedPingStatusAt) with dfsp_states_status table.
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

client.dfsp_config.handle_get_dfsps_states_status()

```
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

<details><summary><code>client.dfsp_config.<a href="src/fern/dfsp_config/client.py#L158-L217">update_dfsp</a>(...) -> DfspUpdate</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates DFSP related info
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

client.dfsp_config.update_dfsp(
    dfsp_id="dfspId",
    name="DFSP 1",
    monetary_zone_id="EUR",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — ID of dfsp
    
</dd>
</dl>

<dl>
<dd>

**request:** `DfspUpdate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## DFSP-Endpoint-configuration
<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L42-L66">get_unprocessed_endpoint_items</a>() -> typing.List[EndPointAny]</code></summary>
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

client.dfsp_endpoint_configuration.get_unprocessed_endpoint_items()

```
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

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L68-L97">get_dfsp_endpoints</a>(...) -> typing.List[EndPointAny]</code></summary>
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

client.dfsp_endpoint_configuration.get_dfsp_endpoints(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L99-L128">get_unprocessed_dfsp_items</a>(...) -> typing.List[EndPointAny]</code></summary>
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

client.dfsp_endpoint_configuration.get_unprocessed_dfsp_items(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L130-L159">get_dfsp_ingress</a>(...) -> GetDfspIngressRes</code></summary>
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

client.dfsp_endpoint_configuration.get_dfsp_ingress(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L161-L195">create_dfsp_ingress</a>(...) -> CreateDfspIngressRes</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds the entry with state NEW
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

client.dfsp_endpoint_configuration.create_dfsp_ingress(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request:** `CreateDfspIngressReq` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L197-L226">get_dfsp_ingress_ips</a>(...) -> typing.List[EndPointIp]</code></summary>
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

client.dfsp_endpoint_configuration.get_dfsp_ingress_ips(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L228-L262">create_dfsp_ingress_ip</a>(...) -> EndPointIp</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds the entry with state NEW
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
from fern import FernApi, IpEntry
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.dfsp_endpoint_configuration.create_dfsp_ingress_ip(
    dfsp_id="dfspId",
    value=IpEntry(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request:** `InputIpValue` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L264-L297">get_dfsp_ingress_ip_endpoint</a>(...) -> EndPointAny</code></summary>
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

client.dfsp_endpoint_configuration.get_dfsp_ingress_ip_endpoint(
    dfsp_id="dfspId",
    ep_id="epId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L299-L337">update_dfsp_ingress_ip_endpoint</a>(...) -> EndPointAny</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, IpEntry
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.dfsp_endpoint_configuration.update_dfsp_ingress_ip_endpoint(
    dfsp_id="dfspId",
    ep_id="epId",
    value=IpEntry(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request:** `InputIpValue` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L339-L371">delete_dfsp_ingress_ip_endpoint</a>(...)</code></summary>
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

client.dfsp_endpoint_configuration.delete_dfsp_ingress_ip_endpoint(
    dfsp_id="dfspId",
    ep_id="epId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L373-L402">get_dfsp_ingress_urls</a>(...) -> typing.List[EndPointUrl]</code></summary>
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

client.dfsp_endpoint_configuration.get_dfsp_ingress_urls(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L404-L438">create_dfsp_ingress_url</a>(...) -> EndPointUrl</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a DFSP ingress URL with state NEW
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
from fern import FernApi, UrlEntry
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.dfsp_endpoint_configuration.create_dfsp_ingress_url(
    dfsp_id="dfspId",
    value=UrlEntry(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request:** `InputUrlValue` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L440-L473">get_dfsp_ingress_url_endpoint</a>(...) -> EndPointAny</code></summary>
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

client.dfsp_endpoint_configuration.get_dfsp_ingress_url_endpoint(
    dfsp_id="dfspId",
    ep_id="epId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L475-L513">update_dfsp_ingress_url_endpoint</a>(...) -> EndPointAny</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, UrlEntry
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.dfsp_endpoint_configuration.update_dfsp_ingress_url_endpoint(
    dfsp_id="dfspId",
    ep_id="epId",
    value=UrlEntry(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request:** `InputUrlValue` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L515-L547">delete_dfsp_ingress_url_endpoint</a>(...)</code></summary>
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

client.dfsp_endpoint_configuration.delete_dfsp_ingress_url_endpoint(
    dfsp_id="dfspId",
    ep_id="epId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L549-L578">get_dfsp_egress</a>(...) -> GetDfspEgressRes</code></summary>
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

client.dfsp_endpoint_configuration.get_dfsp_egress(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L580-L617">create_dfsp_egress</a>(...) -> CreateDfspEgressRes</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds the entry with state NEW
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

client.dfsp_endpoint_configuration.create_dfsp_egress(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request:** `CreateDfspEgressReq` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L619-L648">get_dfsp_egress_ips</a>(...) -> typing.List[EndPointIp]</code></summary>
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

client.dfsp_endpoint_configuration.get_dfsp_egress_ips(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L650-L684">create_dfsp_egress_ip</a>(...) -> EndPointIp</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds the entry with state NEW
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
from fern import FernApi, IpEntry
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.dfsp_endpoint_configuration.create_dfsp_egress_ip(
    dfsp_id="dfspId",
    value=IpEntry(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request:** `InputIpValue` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L686-L719">get_dfsp_egress_ip_endpoint</a>(...) -> EndPointAny</code></summary>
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

client.dfsp_endpoint_configuration.get_dfsp_egress_ip_endpoint(
    dfsp_id="dfspId",
    ep_id="epId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L721-L759">update_dfsp_egress_ip_endpoint</a>(...) -> EndPointAny</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, IpEntry
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.dfsp_endpoint_configuration.update_dfsp_egress_ip_endpoint(
    dfsp_id="dfspId",
    ep_id="epId",
    value=IpEntry(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request:** `InputIpValue` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L761-L793">delete_dfsp_egress_ip_endpoint</a>(...)</code></summary>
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

client.dfsp_endpoint_configuration.delete_dfsp_egress_ip_endpoint(
    dfsp_id="dfspId",
    ep_id="epId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L795-L828">get_dfsp_endpoint</a>(...) -> EndPointAny</code></summary>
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

client.dfsp_endpoint_configuration.get_dfsp_endpoint(
    dfsp_id="dfspId",
    ep_id="epId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L830-L904">update_dfsp_endpoint</a>(...) -> EndPointAny</code></summary>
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

client.dfsp_endpoint_configuration.update_dfsp_endpoint(
    dfsp_id_="dfspId",
    ep_id="epId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request:** `EndPointAny` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L906-L938">delete_dfsp_endpoint</a>(...)</code></summary>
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

client.dfsp_endpoint_configuration.delete_dfsp_endpoint(
    dfsp_id="dfspId",
    ep_id="epId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**ep_id:** `str` — Endpoint entry id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_endpoint_configuration.<a href="src/fern/dfsp_endpoint_configuration/client.py#L940-L973">confirm_endpoint_item</a>(...) -> EndPointAny</code></summary>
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

client.dfsp_endpoint_configuration.confirm_endpoint_item(
    dfsp_id="dfspId",
    ep_id=1.1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**ep_id:** `float` — ID of the endpoint item
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## DFSP-server-certificates-configuration
<details><summary><code>client.dfsp_server_certificates_configuration.<a href="src/fern/dfsp_server_certificates_configuration/client.py#L31-L57">get_all_dfsp_server_certs</a>() -> typing.List[DfspServerCert]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

TBD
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

client.dfsp_server_certificates_configuration.get_all_dfsp_server_certs()

```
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

<details><summary><code>client.dfsp_server_certificates_configuration.<a href="src/fern/dfsp_server_certificates_configuration/client.py#L59-L90">get_dfsp_server_certs</a>(...) -> ServerCert</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

TBD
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

client.dfsp_server_certificates_configuration.get_dfsp_server_certs(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_server_certificates_configuration.<a href="src/fern/dfsp_server_certificates_configuration/client.py#L92-L144">create_dfsp_server_certs</a>(...) -> ServerCert</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

TBD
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

client.dfsp_server_certificates_configuration.create_dfsp_server_certs(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request:** `BaseServerCert` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_server_certificates_configuration.<a href="src/fern/dfsp_server_certificates_configuration/client.py#L146-L198">update_dfsp_server_certs</a>(...) -> ServerCert</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

TBD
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

client.dfsp_server_certificates_configuration.update_dfsp_server_certs(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request:** `BaseServerCert` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_server_certificates_configuration.<a href="src/fern/dfsp_server_certificates_configuration/client.py#L200-L230">delete_dfsp_server_certs</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

TBD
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

client.dfsp_server_certificates_configuration.delete_dfsp_server_certs(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## DFSP-Certificate-Authority
<details><summary><code>client.dfsp_certificate_authority.<a href="src/fern/dfsp_certificate_authority/client.py#L31-L58">get_dfs_pca</a>(...) -> CaInfo</code></summary>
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

client.dfsp_certificate_authority.get_dfs_pca(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_certificate_authority.<a href="src/fern/dfsp_certificate_authority/client.py#L60-L130">set_dfs_pca</a>(...) -> CaInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Saves the DFSP certificates. Both parameters are optional. It replaces the previous CA if there was one.

* rootCertificate: a root certificate used by the DFSP. Can be a self-signed certificate, or a globally trusted CA like Digicert.
* intermediateChain: list of intermediate certificates.

The following combinations are possible

* no rootCertificate and no intermediateChain: The DFSP uses a trusted CA to sign its certificates.
* rootCertificate and no intermediateChain: The DFSP uses a self-signed CA to sign its certificates.
* no rootCertificate and intermediateChain: The DFSP uses a chain of intermediate certificates ultimately signed by a trusted CA to sign its certificates.
* rootCertificate and intermediateChain: The DFSP uses a chain of intermediate certificates ultimately signed by a self-signed CA to sign its certificates.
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

client.dfsp_certificate_authority.set_dfs_pca(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request:** `CaInfo` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## DFSP-client-certificate
<details><summary><code>client.dfsp_client_certificate.<a href="src/fern/dfsp_client_certificate/client.py#L30-L66">get_dfsp_inbound_enrollments</a>(...) -> typing.List[InboundEnrollment]</code></summary>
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

client.dfsp_client_certificate.get_dfsp_inbound_enrollments(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[str]` — state to filter enrollments by
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_client_certificate.<a href="src/fern/dfsp_client_certificate/client.py#L68-L105">create_dfsp_inbound_enrollment</a>(...) -> ObjectCreatedResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create an InboundEnrollment, associate the CSR to it, and set its state to CSR_LOADED. It validates that the CSR Public Key length is at least 4096 bits and that the CSR signature algorithm is 'sha256WithRSAEncryption'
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

client.dfsp_client_certificate.create_dfsp_inbound_enrollment(
    dfsp_id="dfspId",
    client_csr="clientCSR",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**client_csr:** `str` — PEM encoded CSR
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_client_certificate.<a href="src/fern/dfsp_client_certificate/client.py#L107-L140">get_dfsp_inbound_enrollment</a>(...) -> InboundEnrollment</code></summary>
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

client.dfsp_client_certificate.get_dfsp_inbound_enrollment(
    dfsp_id="dfspId",
    en_id="enId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**en_id:** `str` — Enrollment id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dfsp_client_certificate.<a href="src/fern/dfsp_client_certificate/client.py#L142-L177">sign_dfsp_inbound_enrollment</a>(...) -> InboundEnrollment</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The Connection Manager creates a Certificate based on the CSR, using the internal CA. It adds this certificate to the enrollment and updates its state to CERT_SIGNED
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

client.dfsp_client_certificate.sign_dfsp_inbound_enrollment(
    dfsp_id="dfspId",
    en_id="enId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**en_id:** `str` — Enrollment id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Hub-client-certificate
<details><summary><code>client.hub_client_certificate.<a href="src/fern/hub_client_certificate/client.py#L30-L68">get_dfsp_outbound_enrollments</a>(...) -> typing.List[OutboundEnrollment]</code></summary>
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

client.hub_client_certificate.get_dfsp_outbound_enrollments(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[str]` — state to filter enrollments by
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_client_certificate.<a href="src/fern/hub_client_certificate/client.py#L70-L101">create_csr_and_dfsp_outbound_enrollment</a>(...) -> ObjectCreatedResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a CSR, signed by the CA. Creates an OutboundEnrollment, associate the CSR to it, and set its state to CSR_LOADED.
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

client.hub_client_certificate.create_csr_and_dfsp_outbound_enrollment(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_client_certificate.<a href="src/fern/hub_client_certificate/client.py#L103-L131">onboard_dfsp</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Apply all certificates stored in Vault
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

client.hub_client_certificate.onboard_dfsp(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_client_certificate.<a href="src/fern/hub_client_certificate/client.py#L133-L166">get_dfsp_outbound_enrollment</a>(...) -> OutboundEnrollment</code></summary>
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

client.hub_client_certificate.get_dfsp_outbound_enrollment(
    dfsp_id="dfspId",
    en_id="enId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**en_id:** `str` — Enrollment id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_client_certificate.<a href="src/fern/hub_client_certificate/client.py#L168-L213">add_dfsp_outbound_enrollment_certificate</a>(...) -> OutboundEnrollment</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the certificate, and change the enrollment state to CERT_SIGNED. Returns the enrollment. This operation doesn't validate the certificate, see POST ./validate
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

client.hub_client_certificate.add_dfsp_outbound_enrollment_certificate(
    dfsp_id="dfspId",
    en_id="enId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**en_id:** `str` — Enrollment id
    
</dd>
</dl>

<dl>
<dd>

**request:** `Certificate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hub_client_certificate.<a href="src/fern/hub_client_certificate/client.py#L215-L252">validate_dfsp_outbound_enrollment_certificate</a>(...) -> OutboundEnrollment</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Validate a DFSP Outbound enrollment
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

client.hub_client_certificate.validate_dfsp_outbound_enrollment_certificate(
    dfsp_id="dfspId",
    en_id="enId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**en_id:** `str` — Enrollment id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## States
<details><summary><code>client.states.<a href="src/fern/states/client.py#L30-L107">upload_dfsp_states_status</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upload status of DFSP states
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

client.states.upload_dfsp_states_status(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP id
    
</dd>
</dl>

<dl>
<dd>

**peer_jws:** `typing.Optional[DfspStateStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**dfsp_jws:** `typing.Optional[DfspStateStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**dfsp_ca:** `typing.Optional[DfspStateStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**dfsp_server_cert:** `typing.Optional[DfspStateStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**dfsp_client_cert:** `typing.Optional[DfspStateStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**hub_ca:** `typing.Optional[DfspStateStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**hub_cert:** `typing.Optional[DfspStateStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**hub_client_cert:** `typing.Optional[DfspStateStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**endpoint_config:** `typing.Optional[DfspStateStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**upload_peer_jws:** `typing.Optional[DfspStateStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## API-Credentials
<details><summary><code>client.api_credentials.<a href="src/fern/api_credentials/client.py#L26-L57">get_credentials</a>(...) -> ApiCredentials</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the existing API client credentials for the specified DFSP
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

client.api_credentials.get_credentials(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.api_credentials.<a href="src/fern/api_credentials/client.py#L59-L90">create_credentials</a>(...) -> ApiCredentials</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates new API client credentials for the specified DFSP, replacing any existing ones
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

client.api_credentials.create_credentials(
    dfsp_id="dfspId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dfsp_id:** `str` — DFSP identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Monetaryzones
<details><summary><code>client.monetaryzones.<a href="src/fern/monetaryzones/client.py#L27-L51">get_monetary_zones</a>() -> typing.List[MonetaryZone]</code></summary>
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

client.monetaryzones.get_monetary_zones()

```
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

<details><summary><code>client.monetaryzones.<a href="src/fern/monetaryzones/client.py#L53-L82">get_dfsps_by_monetary_zones</a>(...) -> typing.List[DfspCreate]</code></summary>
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

client.monetaryzones.get_dfsps_by_monetary_zones(
    monetary_zone_id="monetaryZoneId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**monetary_zone_id:** `str` — ID of monetaryZone
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

