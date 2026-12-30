# Reference
## Health
<details><summary><code>client.health.<a href="src/fern/health/client.py#L25-L49">health_controller_get_health</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves the current health of the app. If the app is running and it is connected to the database it always returns an empty 200 OK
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.health.health_controller_get_health()

```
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

## Settings
<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L29-L56">config_controller_get_settings</a>() -> RuntimeConfigDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve dynamic settings for this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.settings.config_controller_get_settings()

```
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

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L58-L128">config_controller_update_settings</a>(...) -> RuntimeConfigDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the dynamic settings for this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.settings.config_controller_update_settings(
    gaia_x_support=False,
    title="My Company Wallet",
    accept_unauthenticated_credential_requests=False,
    issue_mobile_credentials=False,
    issue_debug_credentials=False,
    color="#3B8BF6",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `RuntimeConfigDto` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L130-L154">config_controller_upload_file</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Uploads logo for the control plane, receive a base64 encoded url.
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.settings.config_controller_upload_file()

```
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

## Status
<details><summary><code>client.status.<a href="src/fern/status/client.py#L26-L51">status_controller_get_status</a>() -> StatusDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves the current health of the control plane. With additional status information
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.status.status_controller_get_status()

```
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

## Management Presentation
<details><summary><code>client.management_presentation.<a href="src/fern/management_presentation/client.py#L34-L80">presentation_management_controller_status</a>(...) -> VerifiedCredentialStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the status of a credential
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_presentation.presentation_management_controller_status(
    status_list_credential="credential-identifier-123",
    status_list_index="1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**status_list_credential:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**status_list_index:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**optional_field:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_presentation.<a href="src/fern/management_presentation/client.py#L82-L125">presentation_management_controller_get_scopes</a>(...) -> typing.List[ScopeDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all defined scopes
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_presentation.presentation_management_controller_get_scopes()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**order:** `typing.Optional[PresentationManagementControllerGetScopesRequestOrder]` 
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_presentation.<a href="src/fern/management_presentation/client.py#L127-L187">presentation_management_controller_add_scope</a>(...) -> ScopeDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add a new scope definition to the wallet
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
from fern import FernApi, PresentationDefinition, InputDescriptor, Constraint

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_presentation.presentation_management_controller_add_scope(
    alias="nl.tsg.example-scope",
    discriminator="{scopeVar}",
    description="An example scope",
    presentation_definition=PresentationDefinition(
        id="44d1f3d6-f65d-4a7c-84db-f92ba826305e",
        input_descriptors=[
            InputDescriptor(
                id="44d1f3d6-f65d-4a7c-84db-f92ba826305e",
                constraints=Constraint(),
            )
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

**request:** `AddScope` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_presentation.<a href="src/fern/management_presentation/client.py#L189-L254">presentation_management_controller_update_scope</a>(...) -> ScopeDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an existing scope definition in the wallet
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
from fern import FernApi, PresentationDefinition, InputDescriptor, Constraint

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_presentation.presentation_management_controller_update_scope(
    id="id",
    alias="nl.tsg.example-scope",
    discriminator="{scopeVar}",
    description="An example scope",
    presentation_definition=PresentationDefinition(
        id="44d1f3d6-f65d-4a7c-84db-f92ba826305e",
        input_descriptors=[
            InputDescriptor(
                id="44d1f3d6-f65d-4a7c-84db-f92ba826305e",
                constraints=Constraint(),
            )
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `AddScope` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_presentation.<a href="src/fern/management_presentation/client.py#L256-L288">presentation_management_controller_delete_scope</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete an existing scope definition from the wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_presentation.presentation_management_controller_delete_scope(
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

## Presentation DCP
<details><summary><code>client.presentation_dcp.<a href="src/fern/presentation_dcp/client.py#L34-L84">dcp_holder_controller_presentation_query</a>(...) -> PresentationResponseMessage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Request a presentation with a SIOP-token and a PresentationQueryMessage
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.presentation_dcp.dcp_holder_controller_presentation_query(
    context=[
        "@context"
    ],
    type="PresentationQueryMessage",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**context:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**presentation_definition:** `typing.Optional[PresentationDefinition]` 
    
</dd>
</dl>

<dl>
<dd>

**scope:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.presentation_dcp.<a href="src/fern/presentation_dcp/client.py#L86-L122">dcp_holder_management_controller_create_si_token</a>(...) -> DcpHolderManagementControllerCreateSiTokenResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generates a SIOP token for the provided audience to allow it to request presentations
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.presentation_dcp.dcp_holder_management_controller_create_si_token(
    audience="audience",
    scope="scope",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**audience:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scope:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.presentation_dcp.<a href="src/fern/presentation_dcp/client.py#L124-L179">dcp_verifier_management_controller_verify</a>(...) -> typing.List[VerifiablePresentation]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Request a new DCP presentation flow to start as verifier, based on a presentation defintion and a holder SIOP token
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
from fern import FernApi, PresentationDefinition, InputDescriptor, Constraint

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.presentation_dcp.dcp_verifier_management_controller_verify(
    presentation_definition=PresentationDefinition(
        id="44d1f3d6-f65d-4a7c-84db-f92ba826305e",
        input_descriptors=[
            InputDescriptor(
                id="44d1f3d6-f65d-4a7c-84db-f92ba826305e",
                constraints=Constraint(),
            )
        ],
    ),
    scope="scope",
    holder_id_token="holderIdToken",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**presentation_definition:** `PresentationDefinition` 
    
</dd>
</dl>

<dl>
<dd>

**scope:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**holder_id_token:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Oid4Vp
<details><summary><code>client.oid4vp.<a href="src/fern/oid4vp/client.py#L31-L63">oid4vp_verifier_controller_get_authorization_request</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the Authorization Request according to the OID4VP specification.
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.oid4vp.oid4vp_verifier_controller_get_authorization_request(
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

<details><summary><code>client.oid4vp.<a href="src/fern/oid4vp/client.py#L65-L102">oid4vp_verifier_controller_status</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Submit an Authorization Response according to the OID4VP 1.0 specification using form-urlencoded format.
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
from fern import FernApi, VpToken

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.oid4vp.oid4vp_verifier_controller_status(
    vp_token=VpToken(),
    state="state123",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `Oid4VpAuthorizationResponse` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.oid4vp.<a href="src/fern/oid4vp/client.py#L104-L151">oid4vp_verifier_management_controller_create</a>(...) -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add an Authorization Request according to the OID4VP specification.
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
from fern import FernApi, CredentialQuery, CredentialQueryFormat, CredentialMeta

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.oid4vp.oid4vp_verifier_management_controller_create(
    credentials=[
        CredentialQuery(
            id="identity_credential",
            format=CredentialQueryFormat.JWT_VC_JSON,
            meta=CredentialMeta(),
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

**request:** `DcqlQuery` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.oid4vp.<a href="src/fern/oid4vp/client.py#L153-L200">oid4vp_verifier_management_controller_create_public</a>(...) -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add an Authorization Request according to the OID4VP specification, allowed for unauthenticated requests.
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
from fern import FernApi, CredentialQuery, CredentialQueryFormat, CredentialMeta

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.oid4vp.oid4vp_verifier_management_controller_create_public(
    credentials=[
        CredentialQuery(
            id="identity_credential",
            format=CredentialQueryFormat.JWT_VC_JSON,
            meta=CredentialMeta(),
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

**request:** `DcqlQuery` 
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L26-L53">auth_controller_get_user</a>() -> AuthControllerGetUserResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves current user state, whether someone is logged in or not a 200 result is provided. This is used in the frontend to determine whether certain aspects should be shown.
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.authentication.auth_controller_get_user()

```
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L55-L79">auth_controller_login</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Redirects user to the correct authorization server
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.authentication.auth_controller_login()

```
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L81-L105">auth_controller_logout</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes session information and redirects user the root of the frontend (`auth.redirectURL`)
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.authentication.auth_controller_logout()

```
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L107-L177">auth_controller_callback</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Users are redirected from the authorization server to this endpoint which will redirect them to the frontend (`auth.redirectURL`)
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.authentication.auth_controller_callback(
    state="randomState",
    code="code",
    token_type="Bearer",
    code_verifier="randomChallengeVerifier",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**state:** `typing.Optional[str]` — The state parameter
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` — The authorization code
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — The access token
    
</dd>
</dl>

<dl>
<dd>

**token_type:** `typing.Optional[str]` — The token type
    
</dd>
</dl>

<dl>
<dd>

**expires_in:** `typing.Optional[str]` — The token expiration in seconds
    
</dd>
</dl>

<dl>
<dd>

**id_token:** `typing.Optional[str]` — The ID token
    
</dd>
</dl>

<dl>
<dd>

**code_verifier:** `typing.Optional[str]` — The code verifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Credentials
<details><summary><code>client.credentials.<a href="src/fern/credentials/client.py#L27-L54">credentials_controller_get_credentials</a>() -> typing.List[CredentialsDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all credentials in this dataspace.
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.credentials.credentials_controller_get_credentials()

```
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

<details><summary><code>client.credentials.<a href="src/fern/credentials/client.py#L56-L89">credentials_controller_get_credential</a>(...) -> CredentialsControllerGetCredentialResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a specific Verifiable Credential issued by this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.credentials.credentials_controller_get_credential(
    credential_id="credentialId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**credential_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Management Credentials
<details><summary><code>client.management_credentials.<a href="src/fern/management_credentials/client.py#L39-L82">credentials_management_controller_get_credentials</a>(...) -> typing.List[CredentialsDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all credentials, that the current user is allowed to view, in this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_credentials.credentials_management_controller_get_credentials()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**order:** `typing.Optional[CredentialsManagementControllerGetCredentialsRequestOrder]` 
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_credentials.<a href="src/fern/management_credentials/client.py#L84-L157">credentials_management_controller_add_credential</a>(...) -> CredentialsDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Issue a new credential within this wallet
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
from fern import FernApi, CredentialConfigDtoProofType, CredentialSubject

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_credentials.credentials_management_controller_add_credential(
    id="credential-id-789",
    proof_type=CredentialConfigDtoProofType.LDP,
    credential_subject=CredentialSubject(
        id="did:example:subject-1",
    ),
    revocable=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `CredentialConfigDto` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_credentials.<a href="src/fern/management_credentials/client.py#L159-L191">credentials_management_controller_get_dataspace_credentials</a>(...) -> typing.List[CredentialsDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all credentials in this dataspace.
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_credentials.credentials_management_controller_get_dataspace_credentials()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**issuer_ids:** `typing.Optional[str]` — Comma-separated list of issuer IDs to retrieve dataspace credentials from
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_credentials.<a href="src/fern/management_credentials/client.py#L193-L220">credentials_management_controller_get_config</a>() -> CredentialConfigDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves credential configuration that can be used by this wallet. Contains both trust anchors and issue configurations.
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_credentials.credentials_management_controller_get_config()

```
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

<details><summary><code>client.management_credentials.<a href="src/fern/management_credentials/client.py#L222-L324">credentials_management_controller_import_credential</a>(...) -> CredentialsDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Import a credential issued by an external credential issuer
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
from fern import FernApi, VerifiableCredentialContextItem, VerifiableCredentialCredentialSubject, DataIntegrityProof, DataIntegrityProofType

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_credentials.credentials_management_controller_import_credential(
    context=[
        VerifiableCredentialContextItem.HTTPS_WWW_W3ORG_NS_CREDENTIALS_V2
    ],
    type=[
        "VerifiableCredential",
        "TestCredential"
    ],
    credential_subject=VerifiableCredentialCredentialSubject(
        id="did:example:subject-1",
    ),
    issuer="did:example:issuer",
    proof=[
        DataIntegrityProof(
            type=DataIntegrityProofType.DATA_INTEGRITY_PROOF,
            proof_purpose="assertionMethod",
            verification_method="did:example:123456#key-1",
            cryptosuite="eddsa-jcs-2022",
            created="created",
            proof_value="",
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

**request:** `VerifiableCredential` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_credentials.<a href="src/fern/management_credentials/client.py#L326-L359">credentials_management_controller_get_credential</a>(...) -> CredentialsDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a specific credential within this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_credentials.credentials_management_controller_get_credential(
    credential_id="credentialId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**credential_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_credentials.<a href="src/fern/management_credentials/client.py#L361-L439">credentials_management_controller_update_credential</a>(...) -> CredentialsDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a credential within this wallet. __*Note*__: this will either self-issue or import a credential.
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
from fern import FernApi, CredentialConfigDtoProofType, CredentialSubject

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_credentials.credentials_management_controller_update_credential(
    credential_id="credentialId",
    id="credential-id-789",
    proof_type=CredentialConfigDtoProofType.LDP,
    credential_subject=CredentialSubject(
        id="did:example:subject-1",
    ),
    revocable=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**credential_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `CredentialConfigDto` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_credentials.<a href="src/fern/management_credentials/client.py#L441-L473">credentials_management_controller_delete_credential</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an existing credential within this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_credentials.credentials_management_controller_delete_credential(
    credential_id="credentialId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**credential_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_credentials.<a href="src/fern/management_credentials/client.py#L475-L507">credentials_management_controller_revoke_credential</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Revoke credential via BitstringStatusList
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_credentials.credentials_management_controller_revoke_credential(
    credential_id="credentialId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**credential_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Management Gaia-X Credentials
<details><summary><code>client.management_gaia_x_credentials.<a href="src/fern/management_gaia_x_credentials/client.py#L31-L88">gaia_x_management_controller_request_legal_registration_number_credential</a>(...) -> CredentialsDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Self-issue a Legal Registration Number credential following the Gaia-X Trust Framework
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
from fern import FernApi, CredentialSubject

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_gaia_x_credentials.gaia_x_management_controller_request_legal_registration_number_credential(
    vc_id="vc-123",
    clearing_house="clearing-house-01",
    credential_subject=CredentialSubject(
        id="did:example:subject-1",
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

**vc_id:** `str` — Unique identifier for the VC
    
</dd>
</dl>

<dl>
<dd>

**clearing_house:** `str` — Clearing house identifier
    
</dd>
</dl>

<dl>
<dd>

**credential_subject:** `CredentialSubject` — The credential subject details
    
</dd>
</dl>

<dl>
<dd>

**additional_info:** `typing.Optional[str]` — Additional optional information
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_gaia_x_credentials.<a href="src/fern/management_gaia_x_credentials/client.py#L90-L193">gaia_x_management_controller_request_compliance_credential</a>(...) -> CredentialsDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Request a compliance credential from a Gaia-X Digital Clearing House based on existing credentials within this wallet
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
from fern import FernApi, VerifiableCredential, VerifiableCredentialContextItem, VerifiableCredentialCredentialSubject, DataIntegrityProof, DataIntegrityProofType

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_gaia_x_credentials.gaia_x_management_controller_request_compliance_credential(
    vc_id="vc-456",
    clearing_house="clearing-house-02",
    credentials=[
        VerifiableCredential(
            context=[
                VerifiableCredentialContextItem.HTTPS_WWW_W3ORG_NS_CREDENTIALS_V2
            ],
            type=[
                "VerifiableCredential",
                "TestCredential"
            ],
            credential_subject=VerifiableCredentialCredentialSubject(
                id="did:example:subject-1",
            ),
            issuer="issuer-1",
            proof=[
                DataIntegrityProof(
                    type=DataIntegrityProofType.DATA_INTEGRITY_PROOF,
                    proof_purpose="assertionMethod",
                    verification_method="did:example:123456#key-1",
                    cryptosuite="eddsa-jcs-2022",
                    created="created",
                    proof_value="",
                )
            ],
        ),
        VerifiableCredential(
            context=[
                VerifiableCredentialContextItem.HTTPS_WWW_W3ORG_NS_CREDENTIALS_V2
            ],
            type=[
                "VerifiableCredential",
                "TestCredential"
            ],
            credential_subject=VerifiableCredentialCredentialSubject(
                id="did:example:subject-1",
            ),
            issuer="issuer-2",
            proof=[
                DataIntegrityProof(
                    type=DataIntegrityProofType.DATA_INTEGRITY_PROOF,
                    proof_purpose="assertionMethod",
                    verification_method="did:example:123456#key-1",
                    cryptosuite="eddsa-jcs-2022",
                    created="created",
                    proof_value="",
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

**vc_id:** `str` — Unique identifier for the VC
    
</dd>
</dl>

<dl>
<dd>

**clearing_house:** `str` — Clearing house identifier
    
</dd>
</dl>

<dl>
<dd>

**credentials:** `typing.List[VerifiableCredential]` — An array of verifiable credentials
    
</dd>
</dl>

<dl>
<dd>

**note:** `typing.Optional[str]` — Additional optional note
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Management DID
<details><summary><code>client.management_did.<a href="src/fern/management_did/client.py#L31-L58">did_management_controller_get_did_document</a>() -> DidDocumentDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves the current DID document for this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_did.did_management_controller_get_did_document()

```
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

<details><summary><code>client.management_did.<a href="src/fern/management_did/client.py#L60-L103">did_management_controller_get_services</a>(...) -> typing.List[ServiceDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves the currently registered DID services for this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_did.did_management_controller_get_services()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**order:** `typing.Optional[DidManagementControllerGetServicesRequestOrder]` 
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_did.<a href="src/fern/management_did/client.py#L105-L144">did_management_controller_add_service</a>(...) -> ServiceDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Registers a new DID service for this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_did.did_management_controller_add_service(
    id="b86483f3-3792-4a54-b11e-f1c6face9935",
    type="connector",
    service_endpoint="https://dataspace.example/connector",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `DidServiceConfigDto` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_did.<a href="src/fern/management_did/client.py#L146-L194">did_management_controller_update_service</a>(...) -> ServiceDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates an existing DID service for this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_did.did_management_controller_update_service(
    id_="id",
    id="b86483f3-3792-4a54-b11e-f1c6face9935",
    type="connector",
    service_endpoint="https://dataspace.example/connector",
)

```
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

**request:** `DidServiceConfigDto` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_did.<a href="src/fern/management_did/client.py#L196-L226">did_management_controller_delete_service</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an existing DID service for this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_did.did_management_controller_delete_service(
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

## DidWeb
<details><summary><code>client.did_web.<a href="src/fern/did_web/client.py#L26-L51">did_web_controller_get_did</a>() -> DidDocumentDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves the public DID document on the well-known address for this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.did_web.did_web_controller_get_did()

```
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

## Keys
<details><summary><code>client.keys.<a href="src/fern/keys/client.py#L25-L54">keys_controller_get_ca_chain</a>(...) -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves the CA chain for a given key. Only supported for keys with type `X509`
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.keys.keys_controller_get_ca_chain(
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

## Management Keys
<details><summary><code>client.management_keys.<a href="src/fern/management_keys/client.py#L31-L74">keys_management_controller_get_keys</a>(...) -> typing.List[KeyInfoDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves all keys registered for this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_keys.keys_management_controller_get_keys()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**order:** `typing.Optional[KeysManagementControllerGetKeysRequestOrder]` 
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_keys.<a href="src/fern/management_keys/client.py#L76-L131">keys_management_controller_add_key</a>(...) -> KeyInfoDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generates a new key based on the provided configuration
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
from fern import FernApi, KeyType

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_keys.keys_management_controller_add_key(
    type=KeyType.ED_DSA,
    id="b86483f3-3792-4a54-b11e-f1c6face9935",
    default=False,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `KeyType` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**default:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**existing_key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**existing_certificate:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_keys.<a href="src/fern/management_keys/client.py#L133-L164">keys_management_controller_get_key</a>(...) -> KeyInfoDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves key information of a specific key within this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_keys.keys_management_controller_get_key(
    key_id="keyId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_keys.<a href="src/fern/management_keys/client.py#L166-L196">keys_management_controller_delete_key</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an existing key within this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_keys.keys_management_controller_delete_key(
    key_id="keyId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_keys.<a href="src/fern/management_keys/client.py#L198-L228">keys_management_controller_set_default_key</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the provided key as default key within this wallet, will remove the default key flag for other keys in this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_keys.keys_management_controller_set_default_key(
    key_id="keyId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ManagementSignatures
<details><summary><code>client.management_signatures.<a href="src/fern/management_signatures/client.py#L32-L89">signature_management_controller_sign</a>(...) -> ProofDocument</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sign a JSON document with default or defined key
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_signatures.signature_management_controller_sign(
    plain_document={
        "id": "document1",
        "content": "This is a sample document"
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

**plain_document:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**key_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**normalization:** `typing.Optional[SignRequestNormalization]` 
    
</dd>
</dl>

<dl>
<dd>

**proof_purpose:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**options:** `typing.Optional[PartialTypeClass]` 
    
</dd>
</dl>

<dl>
<dd>

**embedded_verification_method:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_signatures.<a href="src/fern/management_signatures/client.py#L91-L148">signature_management_controller_sign_jwt</a>(...) -> SignedJwtResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sign a JSON document as JWT with default or defined key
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_signatures.signature_management_controller_sign_jwt(
    body={
        "id": "document1",
        "content": "This is a sample document"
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

**body:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**audience:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**key_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**expiration_time:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**subject:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**typ:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_signatures.<a href="src/fern/management_signatures/client.py#L150-L184">signature_management_controller_validate</a>(...) -> ProofDocument</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Validates a document that includes a `proof` property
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_signatures.signature_management_controller_validate()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**proof_document:** `typing.Optional[ProofDocument]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_signatures.<a href="src/fern/management_signatures/client.py#L186-L223">signature_management_controller_validate_jwt</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Validates a signed JWT and returns the payload upon success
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_signatures.signature_management_controller_validate_jwt(
    jwt="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**jwt:** `str` — The JWT to be validated
    
</dd>
</dl>

<dl>
<dd>

**jti:** `typing.Optional[bool]` — Whether to check the 'jti' claim in the JWT
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## IssueConfigurations
<details><summary><code>client.issue_configurations.<a href="src/fern/issue_configurations/client.py#L25-L56">issue_configuration_controller_get_context</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves JSON-LD context document for the given issue configuration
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.issue_configurations.issue_configuration_controller_get_context(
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

<details><summary><code>client.issue_configurations.<a href="src/fern/issue_configurations/client.py#L58-L91">issue_configuration_controller_get_background_image</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves background image for the given issue configuration, if available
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.issue_configurations.issue_configuration_controller_get_background_image(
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

## ManagementIssueConfigurations
<details><summary><code>client.management_issue_configurations.<a href="src/fern/management_issue_configurations/client.py#L29-L58">issue_configuration_management_controller_get_issue_configurations</a>() -> typing.List[IssueConfigurationDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve all issue configurations registered in this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_issue_configurations.issue_configuration_management_controller_get_issue_configurations()

```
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

<details><summary><code>client.management_issue_configurations.<a href="src/fern/management_issue_configurations/client.py#L60-L138">issue_configuration_management_controller_add_issue_configuration</a>(...) -> IssueConfigurationDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Register a new issue configuration in this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_issue_configurations.issue_configuration_management_controller_add_issue_configuration(
    id="http://example.com/context",
    credential_type="VerifiableCredential",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `IssueConfigurationConfigDto` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_issue_configurations.<a href="src/fern/management_issue_configurations/client.py#L140-L223">issue_configuration_management_controller_update_issue_configuration</a>(...) -> IssueConfigurationDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an existing issue configuration in this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_issue_configurations.issue_configuration_management_controller_update_issue_configuration(
    id_="id",
    id="http://example.com/context",
    credential_type="VerifiableCredential",
)

```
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

**request:** `IssueConfigurationConfigDto` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_issue_configurations.<a href="src/fern/management_issue_configurations/client.py#L225-L257">issue_configuration_management_controller_delete_issue_configuration</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete an existing issue configuration in this wallet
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.management_issue_configurations.issue_configuration_management_controller_delete_issue_configuration(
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

## IssuanceManagement
<details><summary><code>client.issuance_management.<a href="src/fern/issuance_management/client.py#L35-L81">issuance_management_controller_request_dcp_credential</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requests a new credential via the Decentralized Claims Protocol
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.issuance_management.issuance_management_controller_request_dcp_credential(
    issuer_id="did:web:issuer.example",
    pre_authorized_code="pre-auth-code-xyz",
    credential_type=[
        "ExampleCredential"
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

**issuer_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**pre_authorized_code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**credential_type:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.issuance_management.<a href="src/fern/issuance_management/client.py#L83-L128">issuance_management_controller_request_oid4vci_credential</a>(...) -> typing.List[CredentialsDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requests a new credential via the OpenID 4 Verifiable Credential Issuance protocol.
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.issuance_management.issuance_management_controller_request_oid4vci_credential(
    issuer_url="https://issuer.example.com",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**issuer_url:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**pre_authorized_code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**authorized:** `typing.Optional[AuthorizedRequestParams]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.issuance_management.<a href="src/fern/issuance_management/client.py#L130-L173">issuance_management_controller_list_offers</a>(...) -> typing.List[CredentialOfferStatus]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves all credentials offered this wallet has offered to holders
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.issuance_management.issuance_management_controller_list_offers()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**order:** `typing.Optional[IssuanceManagementControllerListOffersRequestOrder]` 
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.issuance_management.<a href="src/fern/issuance_management/client.py#L175-L227">issuance_management_controller_offer_endpoint</a>(...) -> CredentialOfferStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new credential offer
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.issuance_management.issuance_management_controller_offer_endpoint(
    mobile=True,
    credential_issuer="credential-issuer-sample",
    credential_configuration_ids=[
        "config-id-1",
        "config-id-2"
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

**request:** `CredentialOffer` 
    
</dd>
</dl>

<dl>
<dd>

**mobile:** `typing.Optional[bool]` — Whether the offer is for mobile or server applications
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.issuance_management.<a href="src/fern/issuance_management/client.py#L229-L262">issuance_management_controller_list_general_offers</a>(...) -> typing.List[CredentialOfferStatus]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a specific credential offer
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.issuance_management.issuance_management_controller_list_general_offers(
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

<details><summary><code>client.issuance_management.<a href="src/fern/issuance_management/client.py#L264-L316">issuance_management_controller_public_offer_endpoint</a>(...) -> CredentialOfferStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new credential offer, allowed for unauthenticated requests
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.issuance_management.issuance_management_controller_public_offer_endpoint(
    mobile=True,
    credential_issuer="credential-issuer-sample",
    credential_configuration_ids=[
        "config-id-1",
        "config-id-2"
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

**request:** `CredentialOffer` 
    
</dd>
</dl>

<dl>
<dd>

**mobile:** `typing.Optional[bool]` — Whether the offer is for mobile or server applications
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.issuance_management.<a href="src/fern/issuance_management/client.py#L318-L349">issuance_management_controller_revoke_offer</a>(...) -> CredentialOfferStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Revokes an existing credential offer, so that it cannot be used anymore by the holder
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.issuance_management.issuance_management_controller_revoke_offer(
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

## DcpCredentialIssuance
<details><summary><code>client.dcp_credential_issuance.<a href="src/fern/dcp_credential_issuance/client.py#L34-L100">dcp_holder_controller_store_credential</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Stores a new credential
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
from fern.dcp_credential_issuance import CredentialMessageStatus

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.dcp_credential_issuance.dcp_holder_controller_store_credential(
    context=[
        "https://w3id.org/dspace-dcp/v1.0/dcp.jsonld"
    ],
    type="CredentialMessage",
    issuer_pid="issuerPid",
    holder_pid="holderPid",
    status=CredentialMessageStatus.ISSUED,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**context:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**issuer_pid:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**holder_pid:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**status:** `CredentialMessageStatus` 
    
</dd>
</dl>

<dl>
<dd>

**rejection_reason:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**credentials:** `typing.Optional[typing.List[CredentialContainer]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dcp_credential_issuance.<a href="src/fern/dcp_credential_issuance/client.py#L102-L158">dcp_holder_controller_credential_offer</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Offers a new or updated credential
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
from fern import FernApi, CredentialObject

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.dcp_credential_issuance.dcp_holder_controller_credential_offer(
    context=[
        "https://w3id.org/dspace-dcp/v1.0/dcp.jsonld"
    ],
    type="CredentialOfferMessage",
    issuer="issuer",
    credentials=[
        CredentialObject(
            id="db8a34c7-aa42-4aae-bb57-69cd805ef01a",
            type="CredentialObject",
            credential_type=[
                "credentialType"
            ],
            offer_reason="offerReason",
            binding_methods=[
                "bindingMethods"
            ],
            profile="profile",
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

**context:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**issuer:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**credentials:** `typing.List[CredentialObject]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dcp_credential_issuance.<a href="src/fern/dcp_credential_issuance/client.py#L160-L187">dcp_issuer_controller_metadata</a>() -> CredentialIssuerMetadata</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the metadata of the issuer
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.dcp_credential_issuance.dcp_issuer_controller_metadata()

```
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

<details><summary><code>client.dcp_credential_issuance.<a href="src/fern/dcp_credential_issuance/client.py#L189-L240">dcp_issuer_controller_credential_request</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requests a new credential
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
from fern import FernApi, CredentialRequestCredential

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.dcp_credential_issuance.dcp_issuer_controller_credential_request(
    context=[
        "https://w3id.org/dspace-dcp/v1.0/dcp.jsonld"
    ],
    type="CredentialRequestMessage",
    holder_pid="holderPid",
    credentials=[
        CredentialRequestCredential(
            id="id",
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

**context:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**holder_pid:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**credentials:** `typing.List[CredentialRequestCredential]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dcp_credential_issuance.<a href="src/fern/dcp_credential_issuance/client.py#L242-L275">dcp_issuer_controller_credential_status</a>(...) -> DcpCredentialStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the status of a credential request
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.dcp_credential_issuance.dcp_issuer_controller_credential_status(
    request_id="requestId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## OpenID 4 Verifiable Credential Issuance
<details><summary><code>client.open_id4verifiable_credential_issuance.<a href="src/fern/open_id4verifiable_credential_issuance/client.py#L40-L83">oid4vci_holder_controller_request_credential</a>(...) -> CredentialsDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requests a new credential via the OID4VCI Pre-authorized-code flow.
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.open_id4verifiable_credential_issuance.oid4vci_holder_controller_request_credential()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**issuer_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**pre_authorized_code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**authorized:** `typing.Optional[Oid4VciHolderControllerRequestCredentialRequestAuthorized]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.open_id4verifiable_credential_issuance.<a href="src/fern/open_id4verifiable_credential_issuance/client.py#L85-L110">oid4vci_issuer_controller_issuer_metadata</a>() -> CredentialIssuerMetadata</code></summary>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.open_id4verifiable_credential_issuance.oid4vci_issuer_controller_issuer_metadata()

```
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

<details><summary><code>client.open_id4verifiable_credential_issuance.<a href="src/fern/open_id4verifiable_credential_issuance/client.py#L112-L146">oid4vci_issuer_controller_token_endpoint</a>(...) -> AccessToken</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requests an access token based on a pre authorizated code the holder has received off-line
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.open_id4verifiable_credential_issuance.oid4vci_issuer_controller_token_endpoint()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pre_authorized_code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.open_id4verifiable_credential_issuance.<a href="src/fern/open_id4verifiable_credential_issuance/client.py#L148-L175">oid4vci_issuer_controller_nonce_endpoint</a>() -> NonceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requests a nonce for the OID4VCI flow. This is used to prevent replay attacks.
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.open_id4verifiable_credential_issuance.oid4vci_issuer_controller_nonce_endpoint()

```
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

<details><summary><code>client.open_id4verifiable_credential_issuance.<a href="src/fern/open_id4verifiable_credential_issuance/client.py#L177-L224">oid4vci_issuer_controller_credential_endpoint</a>(...) -> Oid4VciIssuerControllerCredentialEndpointResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requests a new credential based on a Credential Request via the OID4VCI flow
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

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.open_id4verifiable_credential_issuance.oid4vci_issuer_controller_credential_endpoint()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**credential_identifier:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**credential_configuration_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**proofs:** `typing.Optional[typing.List[CredentialRequestProofsItem]]` 
    
</dd>
</dl>

<dl>
<dd>

**credential_response_encryption:** `typing.Optional[CredentialRequestCredentialResponseEncryption]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

