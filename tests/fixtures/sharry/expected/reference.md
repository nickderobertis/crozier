# Reference
## Information
<details><summary><code>client.information.<a href="src/fern/information/client.py#L27-L52">open_info_version</a>() -> VersionInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns version information about server application.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.information.open_info_version()

```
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

<details><summary><code>client.information.<a href="src/fern/information/client.py#L54-L79">open_info_appconfig</a>() -> AppConfig</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return basic information for setting up a web client.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.information.open_info_appconfig()

```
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

## Authentication
<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L29-L68">open_auth_login_post</a>(...) -> AuthResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Authenticate with account name and password.

If successful, an authentication token is returned that can be
used for subsequent calls to protected routes.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.open_auth_login_post(
    account="account",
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

**account:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**password:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L70-L105">open_auth_oauth_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The `id` must be a configured OAuth provider. This requests
will redirect the client to the configured provider. After
authentication there, the provider will redirect back to
sharry.

This only works, if sharry uses TLS (https), and the correct
callback-url is configured at the provider.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.open_auth_oauth_id(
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

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L107-L142">open_auth_oauth_id_resume</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint is for OAuth2 providers when delegating control
back to sharry. At this stage, sharry will do basic validation
and then finishes logging into the application.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.open_auth_oauth_id_resume(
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

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L144-L170">open_auth_proxy</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

When using an authenticating proxy in front, this login route
can be used to rely on trusted request headers to perform
login.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.open_auth_proxy()

```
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L172-L198">sec_auth_session</a>() -> AuthResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Authenticate with a token. This can be used to get a new
authentication token based on another valid one.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.sec_auth_session()

```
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L200-L225">sec_auth_logout</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This route informs the server about a logout. This is not
strictly necessary.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.sec_auth_logout()

```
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

## Registration
<details><summary><code>client.registration.<a href="src/fern/registration/client.py#L30-L73">open_signup_register</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new account.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.registration.open_signup_register(
    login="login",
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

**login:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**password:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**invite:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.registration.<a href="src/fern/registration/client.py#L75-L109">admin_signup_newinivite</a>(...) -> InviteResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

When signup mode is set to "invite", sharry requires an
invitation key when signing up. These keys can be created
here. Creating such keys requires an admin user. It also asks
for a password that must be set in the configuration file.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.registration.admin_signup_newinivite(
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

**password:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Account Management
<details><summary><code>client.account_management.<a href="src/fern/account_management/client.py#L32-L65">admin_account_get</a>(...) -> AccountList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists all available (internal and external) accounts. An
optional query parameter can be used to narrow the list down
by username. It is a simple substring search in the username
property.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.account_management.admin_account_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `typing.Optional[str]` — A query string
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.account_management.<a href="src/fern/account_management/client.py#L67-L124">admin_account_post</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new account. The account is marked as internal and
the provided password is used when authenticating. Sharry
supports external authentication, these accounts however,
cannot be directly created. They are created on demand.

The username and password properties are mandatory. The others
are optional or have a sensible default.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.account_management.admin_account_post(
    login="login",
    state="state",
    admin=True,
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

**login:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**state:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**admin:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**password:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.account_management.<a href="src/fern/account_management/client.py#L126-L159">admin_ccount_id_get</a>(...) -> AccountDetail</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns details about the account with the given id. Note that
the id is *not* the username, but the account-id.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.account_management.admin_ccount_id_get(
    account_id="accountId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `str` — A account identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.account_management.<a href="src/fern/account_management/client.py#L161-L220">admin_account_id_post</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Modifies an existing account. It is only possible to modify
`state`, `email` and the `admin` property.

If the `email` property is not supplied, an existing email is
removed from the account.

The password can be changed for an account. If it is `null` or
empty, it is left unchanged. Also, if the account is not
internal, a given password is ignored.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.account_management.admin_account_id_post(
    account_id="accountId",
    state="state",
    admin=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `str` — A account identifier
    
</dd>
</dl>

<dl>
<dd>

**state:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**admin:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**password:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.account_management.<a href="src/fern/account_management/client.py#L222-L254">admin_account_id_delete</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the account and all its related data.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.account_management.admin_account_id_delete(
    account_id="accountId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `str` — A account identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.account_management.<a href="src/fern/account_management/client.py#L256-L281">sec_settings_email_get</a>() -> EmailInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Allows the current user to get their e-mail address.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.account_management.sec_settings_email_get()

```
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

<details><summary><code>client.account_management.<a href="src/fern/account_management/client.py#L283-L314">sec_settings_email_post</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Allows the current user to change their e-mail address.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.account_management.sec_settings_email_post(
    email="email",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**email:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.account_management.<a href="src/fern/account_management/client.py#L316-L341">sec_settings_email_delete</a>() -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Allows the current user to remove their e-mail address.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.account_management.sec_settings_email_delete()

```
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

<details><summary><code>client.account_management.<a href="src/fern/account_management/client.py#L343-L370">sec_settings_password_get</a>() -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns wether the current account is available for a password
change. If this returns `false`, the POST request to this url
will always fail.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.account_management.sec_settings_password_get()

```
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

<details><summary><code>client.account_management.<a href="src/fern/account_management/client.py#L372-L409">sec_settings_password_post</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Allows users to change their password. This is only valid for
internal accounts.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.account_management.sec_settings_password_post(
    old_password="oldPassword",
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

**old_password:** `str` 
    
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

## Alias
<details><summary><code>client.alias.<a href="src/fern/alias/client.py#L33-L63">sec_alias_get</a>(...) -> AliasList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists all aliases of the current user.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.alias.sec_alias_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `typing.Optional[str]` — A query string
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alias.<a href="src/fern/alias/client.py#L65-L118">sec_alias_post</a>(...) -> IdResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new alias. The id is generated to some random string
if not specified, such that the URLs resulting from this alias
are not guessable.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.alias.sec_alias_post(
    name="name",
    validity=1,
    enabled=True,
    members=[
        "members"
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

**request:** `AliasChange` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alias.<a href="src/fern/alias/client.py#L120-L150">sec_alias_id_get</a>(...) -> AliasDetail</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns details about an alias for the given id.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.alias.sec_alias_id_get(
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

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alias.<a href="src/fern/alias/client.py#L152-L211">sec_alias_id_post</a>(...) -> IdResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Change some properties of an existing alias.

The id is optional; if it is not specified a new random one
will be generated.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.alias.sec_alias_id_post(
    id_="id",
    name="name",
    validity=1,
    enabled=True,
    members=[
        "members"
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

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `AliasChange` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alias.<a href="src/fern/alias/client.py#L213-L243">sec_alias_id_delete</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an alias.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.alias.sec_alias_id_delete(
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

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alias.<a href="src/fern/alias/client.py#L245-L276">sec_alias_member_get</a>(...) -> AccountLightList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a list of accounts suitable for adding them as members to
an alias.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.alias.sec_alias_member_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `typing.Optional[str]` — A query string
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Shares Upload
<details><summary><code>client.shares_upload.<a href="src/fern/shares_upload/client.py#L32-L82">sec_upload_post</a>(...) -> IdResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Allows to create a new share by uploading data using
`multipart/form-data` requests. All requests must have content
type `multipart/form-data`.

All parts of a `multipart/form-data` request are treated as
files except if one with name *"meta"* is found. This is
expected to contain a JSON structure with the metadata
(validity, password etc). If this is missing, default values
will be used. All other parts are added as files to the new
share. It is allowed to send only a "meta" part or even an
empty body. In these cases the new share will be created
without files..

If this route is at `/alias/` a `Sharry-Alias` header is
required.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares_upload.sec_upload_post(
    file=["example_file"],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**meta:** `typing.Optional[ShareProperties]` 
    
</dd>
</dl>

<dl>
<dd>

**file:** `typing.Optional[typing.List[core.File]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares_upload.<a href="src/fern/shares_upload/client.py#L84-L146">sec_upload_new_post</a>(...) -> IdResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows to only upload json data to create a new
empty share.

The same thing can be achieved by using `multipart/form-data`
requests to the `/sec/upload` endpoint containing only one part
named "meta". But this endpoint may be more convenient to use.

If this route is at `/alias/` a `Sharry-Alias` header is
required.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares_upload.sec_upload_new_post(
    validity=1,
    max_views=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `ShareProperties` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares_upload.<a href="src/fern/shares_upload/client.py#L148-L192">sec_upload_id_files_add</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint can be used to add more files to an existing
share. It must be a `multipart/form-data` request, where each
part results in a new file added to the share.

If this route is at `/alias/` a `Sharry-Alias` header is
required.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares_upload.sec_upload_id_files_add(
    id="id",
    file=["example_file"],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**file:** `typing.Optional[typing.List[core.File]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares_upload.<a href="src/fern/shares_upload/client.py#L194-L267">sec_upload_id_files_tus_post</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new (empty) file via tus' *creation* extension.

This follows the tus protocol, but uses different headers for
transporting the filename and filetype. While the tus protocol
defines a `Upload-Metadata` header, what it can contain is not
specified. It requires custom negotiation between server and
client, so we can as well use different headers that are
easier to read and write:

- `Sharry-File-Name` specifies the filename (percent-encoded)
- `Sharry-File-Type` specifies the content type
- `Sharry-File-Length` can be used to specifiy the total
  length in bytes. If not found `Upload-Length` is used.

The total length must be specified, name and content type are
optional.

Please see the
[protocol](https://tus.io/protocols/resumable-upload.html)
specification for more details.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares_upload.sec_upload_id_files_tus_post(
    id="id",
    upload_length=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**upload_length:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**sharry_file_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**sharry_file_type:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**sharry_file_length:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares_upload.<a href="src/fern/shares_upload/client.py#L269-L320">sec_upload_id_files_tus_fid_patch</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Endpoint for receiving the binary data belonging to a file.
The file must have been created before using a POST request to
the parent path url.

The `Upload-Offset` header must be specified, it may be set to
`0`.

You may also use the `POST` method instead.

Please see the
[protocol](https://tus.io/protocols/resumable-upload.html)
specification for more details.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares_upload.sec_upload_id_files_tus_fid_patch(
    id="id",
    fid="fid",
    upload_offset=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**fid:** `str` — A file identifier
    
</dd>
</dl>

<dl>
<dd>

**upload_offset:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares_upload.<a href="src/fern/shares_upload/client.py#L322-L364">sec_upload_id_files_tus_fid_head</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the upload status of the file. Returns the total
expected length and the number of bytes that have really been
saved. This is used by clients to determine the next
`Upload-Offset` to use.

Please see the
[protocol](https://tus.io/protocols/resumable-upload.html)
specification for more details.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares_upload.sec_upload_id_files_tus_fid_head(
    id="id",
    fid="fid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**fid:** `str` — A file identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Shares
<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L31-L74">sec_share_search_get</a>(...) -> ShareList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a list of all shares of the current user.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.sec_share_search_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `typing.Optional[str]` — A query string
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — The page number
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — The page size
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L76-L106">sec_share_id_get</a>(...) -> ShareDetail</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all details about a share.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.sec_share_id_get(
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

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L108-L138">sec_share_id_delete</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Allows to delete a share and all associated files.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.sec_share_id_delete(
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

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L140-L175">sec_share_id_name_post</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the name of the share.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.sec_share_id_name_post(
    id="id",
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

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `SingleString` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L177-L209">sec_share_id_name_delete</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A name is optional and can be removed via this route.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.sec_share_id_name_delete(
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

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L211-L246">sec_share_id_validity_post</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the validity property of the share to a new value.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.sec_share_id_validity_post(
    id="id",
    value=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `SingleNumber` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L248-L283">sec_share_id_description_post</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the description of share.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.sec_share_id_description_post(
    id="id",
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

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `SingleString` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L285-L320">sec_share_id_maxviews_post</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the maximum downloads property.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.sec_share_id_maxviews_post(
    id="id",
    value=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `SingleNumber` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L322-L359">sec_share_id_password_post</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets or changes the password of the share. If the share
already has a password defined, it must be given with the
request. Otherwise it may be empty.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.sec_share_id_password_post(
    id="id",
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

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `SingleString` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L361-L394">sec_share_id_password_delete</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes the password that has been set for this share. If this
share has no password set, a successful response is sent.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.sec_share_id_password_delete(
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

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L396-L441">sec_share_id_publish_post</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A share can be published. That means it is accessible by
everyone (no access protection!) using a different url and id.
This link can then be shared. Once the validity time is
expired, the public link won't work anymore.

If the share is already published, this is a no-op (resulting
in a successful response).

If the share was previously published the request can control,
wether the old id should be reused (resulting in the same
links as before), or a new random one should be generated.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.sec_share_id_publish_post(
    id="id",
    reuse_id=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**reuse_id:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L443-L476">sec_share_id_publish_delete</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

If a share is currently published it can be un-published using
this endpoint.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.sec_share_id_publish_delete(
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

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L478-L516">sec_share_id_file_fid_get</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a file from a share.

The response supports byte-serving and ETag.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.sec_share_id_file_fid_get(
    id="id",
    fid="fid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**fid:** `str` — A file identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L518-L554">sec_share_id_file_fid_delete</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a file from a share.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.sec_share_id_file_fid_delete(
    id="id",
    fid="fid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**fid:** `str` — A file identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L556-L605">sec_share_id_zip_get</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Streams files of a share as a single ZIP archive.

When one or more `file` query parameters are provided, only those files
are included in the archive and the size check is performed against the
selected subset. When no `file` parameter is given, all files in the
share are included.

Returns 404 if the share is not found, if the ZIP download feature is
disabled (zip-max-size = 0), or if the total size of the selected files
exceeds the configured zip-max-size limit.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.sec_share_id_zip_get(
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

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**file:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

ID of a file to include in the ZIP archive. Repeat this parameter
to select multiple files. When omitted, all files are included.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## SharesPublic
<details><summary><code>client.shares_public.<a href="src/fern/shares_public/client.py#L26-L73">open_share_pid_get</a>(...) -> ShareDetail</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all details about a share.

If the share is password protected, the password must be
supplied using the header `Sharry-Password`. If it is not
supplied, a 401 response is sent. If it is wrong, a 403
response will be returned.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares_public.open_share_pid_get(
    pid="pid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pid:** `str` — A public share identifier
    
</dd>
</dl>

<dl>
<dd>

**sharry_password:** `typing.Optional[str]` 

The password to access a protected share. Must be
percent-encoded.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares_public.<a href="src/fern/shares_public/client.py#L75-L113">open_share_pid_file_fid_get</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a file from a share.

The response supports byte-serving and ETag.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares_public.open_share_pid_file_fid_get(
    pid="pid",
    fid="fid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pid:** `str` — A public share identifier
    
</dd>
</dl>

<dl>
<dd>

**fid:** `str` — A file identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares_public.<a href="src/fern/shares_public/client.py#L115-L164">open_share_pid_zip_get</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Streams files of a share as a single ZIP archive.

When one or more `file` query parameters are provided, only those files
are included in the archive and the size check is performed against the
selected subset. When no `file` parameter is given, all files in the
share are included.

Returns 404 if the share is not found, if the ZIP download feature is
disabled (zip-max-size = 0), or if the total size of the selected files
exceeds the configured zip-max-size limit.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares_public.open_share_pid_zip_get(
    pid="pid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pid:** `str` — A public share identifier
    
</dd>
</dl>

<dl>
<dd>

**file:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

ID of a file to include in the ZIP archive. Repeat this parameter
to select multiple files. When omitted, all files are included.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Mail
<details><summary><code>client.mail.<a href="src/fern/mail/client.py#L30-L68">alias_mail_notify_id_post</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

After uploading some files via an alias page, the client can
request to notify the owner via e-mail that an upload just
finished.

The corresponding user must have an e-mail address in their
account and the mail feautre must be enabled in the config
file.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.mail.alias_mail_notify_id_post(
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

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mail.<a href="src/fern/mail/client.py#L70-L105">sec_mail_template_share_id_get</a>(...) -> MailTemplate</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

To send a link to a published share via e-mail, templates can
be specified in the configuration file. The server can then
insert the required data (like the cryptic url), so the user
is freed from copy-pasting things.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.mail.sec_mail_template_share_id_get(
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

**id:** `str` — A share identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mail.<a href="src/fern/mail/client.py#L107-L142">sec_mail_template_alias_aid_get</a>(...) -> MailTemplate</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

To send a link to an alias page via e-mail, templates can be
specified in the configuration file. The server can then
insert the required data (like the cryptic url), so the user
is freed from copy-pasting things.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.mail.sec_mail_template_alias_aid_get(
    aid="aid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**aid:** `str` — The alias identifier.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mail.<a href="src/fern/mail/client.py#L144-L190">sec_mail_send_post</a>(...) -> BasicResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This will send the given e-mail as is to the specified
recipients. This will only work, if the server enabled the
mail feature.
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
    api_key="<value>",
    sharry_alias="<Sharry-Alias>",
    environment=FernApiEnvironment.DEFAULT,
)

client.mail.sec_mail_send_post(
    recipients=[
        "recipients"
    ],
    subject="subject",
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

**recipients:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**subject:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**body:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

