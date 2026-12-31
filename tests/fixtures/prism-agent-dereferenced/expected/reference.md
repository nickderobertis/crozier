# Reference
## SchemaRegistry
<details><summary><code>client.schema_registry.<a href="src/fern/schema_registry/client.py#L30-L91">lookup_schemas_by_query</a>(...) -> CredentialSchemaResponsePage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lookup schemas by `author`, `name`, `tags` parameters and control the pagination by `offset` and `limit` parameters 
</dd>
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

client.schema_registry.lookup_schemas_by_query(
    author="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
    name="DrivingLicense",
    version="1.0.0",
    tags="driving",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**author:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**tags:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.schema_registry.<a href="src/fern/schema_registry/client.py#L93-L184">create_schema</a>(...) -> CredentialSchemaResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create the new credential schema record with metadata and internal JSON Schema on behalf of Cloud Agent. The credential schema will be signed by the keys of Cloud Agent and issued by the DID that corresponds to it.
</dd>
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

client.schema_registry.create_schema(
    name="DrivingLicense",
    version="1.0.0",
    description="Simple credential schema for the driving licence verifiable credential.",
    type="https://w3c-ccg.github.io/vc-json-schemas/schema/2.0/schema.json",
    schema={"$id": "https://example.com/driving-license-1.0", "$schema": "https://json-schema.org/draft/2020-12/schema", "description": "Driving License", "type": "object", "properties": {"emailAddress": {"type": "string", "format": "email"}, "givenName": {"type": "string"}, "familyName": {"type": "string"}, "dateOfIssuance": {"type": "string", "format": "date-time"}, "drivingLicenseID": {"type": "string"}, "drivingClass": {"type": "integer"}}, "required": ["emailAddress", "familyName", "dateOfIssuance", "drivingLicenseID", "drivingClass"], "additionalProperties": False},
    tags=[
        "driving",
        "licence",
        "id"
    ],
    author="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `CredentialSchemaInput` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.schema_registry.<a href="src/fern/schema_registry/client.py#L186-L289">update_schema</a>(...) -> CredentialSchemaResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Publish the new version of the credential schema record with metadata and internal JSON Schema on behalf of Cloud Agent. The credential schema will be signed by the keys of Cloud Agent and issued by the DID that corresponds to it.
</dd>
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

client.schema_registry.update_schema(
    author_="author",
    id="id",
    name="DrivingLicense",
    version="1.0.0",
    description="Simple credential schema for the driving licence verifiable credential.",
    type="https://w3c-ccg.github.io/vc-json-schemas/schema/2.0/schema.json",
    schema={"$id": "https://example.com/driving-license-1.0", "$schema": "https://json-schema.org/draft/2020-12/schema", "description": "Driving License", "type": "object", "properties": {"emailAddress": {"type": "string", "format": "email"}, "givenName": {"type": "string"}, "familyName": {"type": "string"}, "dateOfIssuance": {"type": "string", "format": "date-time"}, "drivingLicenseID": {"type": "string"}, "drivingClass": {"type": "integer"}}, "required": ["emailAddress", "familyName", "dateOfIssuance", "drivingLicenseID", "drivingClass"], "additionalProperties": False},
    tags=[
        "driving",
        "licence",
        "id"
    ],
    author="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**author:** `str` — DID of the identity which authored the credential schema. A piece of Metadata.
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — A locally unique identifier to address the schema. UUID is generated by the backend.
    
</dd>
</dl>

<dl>
<dd>

**request:** `CredentialSchemaInput` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.schema_registry.<a href="src/fern/schema_registry/client.py#L291-L320">get_schema_by_id</a>(...) -> CredentialSchemaResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetch the credential schema by the unique identifier
</dd>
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

client.schema_registry.get_schema_by_id(
    guid="guid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**guid:** `str` — Globally unique identifier of the credential schema record
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.schema_registry.<a href="src/fern/schema_registry/client.py#L322-L344">test</a>() -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Trace the request input from the point of view of the server
</dd>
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

client.schema_registry.test()

```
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

## Verification
<details><summary><code>client.verification.<a href="src/fern/verification/client.py#L31-L71">lookup_verification_policies_by_query</a>(...) -> VerificationPolicyPage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lookup verification policies by `name`, and control the pagination by `offset` and `limit` parameters
</dd>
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

client.verification.lookup_verification_policies_by_query()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.verification.<a href="src/fern/verification/client.py#L73-L127">create_verification_policy</a>(...) -> VerificationPolicy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create the new verification policy
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, VerificationPolicyConstraint
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.verification.create_verification_policy(
    id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
    name="name",
    description="description",
    constraints=[
        VerificationPolicyConstraint(
            schema_id="schemaId",
            trusted_issuers=[
                "trustedIssuers",
                "trustedIssuers"
            ],
        ),
        VerificationPolicyConstraint(
            schema_id="schemaId",
            trusted_issuers=[
                "trustedIssuers",
                "trustedIssuers"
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

**request:** `VerificationPolicyInput` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.verification.<a href="src/fern/verification/client.py#L129-L158">get_verification_policy_by_id</a>(...) -> VerificationPolicy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the verification policy by id
</dd>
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

client.verification.get_verification_policy_by_id(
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

**id:** `str` — Get the verification policy by id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.verification.<a href="src/fern/verification/client.py#L160-L229">update_verification_policy</a>(...) -> VerificationPolicy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the verification policy entry
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, VerificationPolicyConstraint
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.verification.update_verification_policy(
    id_="id",
    nonce=1,
    id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
    name="name",
    description="description",
    constraints=[
        VerificationPolicyConstraint(
            schema_id="schemaId",
            trusted_issuers=[
                "trustedIssuers",
                "trustedIssuers"
            ],
        ),
        VerificationPolicyConstraint(
            schema_id="schemaId",
            trusted_issuers=[
                "trustedIssuers",
                "trustedIssuers"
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**nonce:** `int` — Nonce of the previous VerificationPolicy
    
</dd>
</dl>

<dl>
<dd>

**request:** `VerificationPolicyInput` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.verification.<a href="src/fern/verification/client.py#L231-L259">delete_verification_policy_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the verification policy by id
</dd>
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

client.verification.delete_verification_policy_by_id(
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

**id:** `str` — Delete the verification policy by id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ConnectionsManagement
<details><summary><code>client.connections_management.<a href="src/fern/connections_management/client.py#L30-L68">get_connections</a>(...) -> ConnectionsPage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the list of connection records paginated
</dd>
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

client.connections_management.get_connections()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**thid:** `typing.Optional[str]` — The thid of a DIDComm communication.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.connections_management.<a href="src/fern/connections_management/client.py#L70-L102">create_connection</a>(...) -> Connection</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>


Generates a new Peer DID and creates an [Out of Band 2.0](https://identity.foundation/didcomm-messaging/spec/v2.0/#out-of-band-messages) invitation.
It returns a new connection record in `InvitationGenerated` state.
The request body may contain a `label` that can be used as a human readable alias for the connection, for example `{'label': "Bob"}`
</dd>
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

client.connections_management.create_connection(
    label="Peter",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**label:** `typing.Optional[str]` — A human readable alias for the connection.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.connections_management.<a href="src/fern/connections_management/client.py#L104-L133">get_connection</a>(...) -> Connection</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets an existing connection record by its unique identifier
</dd>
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

client.connections_management.get_connection(
    connection_id="connectionId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**connection_id:** `str` — The unique identifier of the connection record.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.connections_management.<a href="src/fern/connections_management/client.py#L135-L169">accept_connection_invitation</a>(...) -> Connection</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>


Accepts an [Out of Band 2.0](https://identity.foundation/didcomm-messaging/spec/v2.0/#out-of-band-messages) invitation, generates a new Peer DID,
and submits a Connection Request to the inviter.
It returns a connection object in `ConnectionRequestPending` state, until the Connection Request is eventually sent to the inviter by the prism-agent's background process. The connection object state will then automatically move to `ConnectionRequestSent`.
</dd>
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

client.connections_management.accept_connection_invitation(
    invitation="eyJAaWQiOiIzZmE4NWY2NC01NzE3LTQ1NjItYjNmYy0yYzk2M2Y2NmFmYTYiLCJAdHlwZSI6Imh0dHBzOi8vZGlkY29tbS5vcmcvbXktZmFtaWx5LzEuMC9teS1tZXNzYWdlLXR5cGUiLCJkaWQiOiJXZ1d4cXp0ck5vb0c5MlJYdnhTVFd2IiwiaW1hZ2VVcmwiOiJodHRwOi8vMTkyLjE2OC41Ni4xMDEvaW1nL2xvZ28uanBnIiwibGFiZWwiOiJCb2IiLCJyZWNpcGllbnRLZXlzIjpbIkgzQzJBVnZMTXY2Z21NTmFtM3VWQWpacGZrY0pDd0R3blpuNnozd1htcVBWIl0sInJvdXRpbmdLZXlzIjpbIkgzQzJBVnZMTXY2Z21NTmFtM3VWQWpacGZrY0pDd0R3blpuNnozd1htcVBWIl0sInNlcnZpY2VFbmRwb2ludCI6Imh0dHA6Ly8xOTIuMTY4LjU2LjEwMTo4MDIwIn0=",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**invitation:** `str` — The base64-encoded raw invitation.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Did
<details><summary><code>client.did.<a href="src/fern/did/client.py#L26-L56">get_did</a>(...) -> DidResolutionResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Resolve Prism DID to a W3C DID document representation.
The response can be the [DID resolution result](https://w3c-ccg.github.io/did-resolution/#did-resolution-result)
or [DID document representation](https://www.w3.org/TR/did-core/#representations) depending on the `Accept` request header.
The response is implemented according to [resolver HTTP binding](https://w3c-ccg.github.io/did-resolution/#bindings-https) in the DID resolution spec.
</dd>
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

client.did.get_did(
    did_ref="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**did_ref:** `str` — Prism DID according to [the Prism DID method syntax](https://github.com/input-output-hk/prism-did-method-spec/blob/main/w3c-spec/PRISM-method.md#prism-did-method-syntax)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## DidRegistrar
<details><summary><code>client.did_registrar.<a href="src/fern/did_registrar/client.py#L34-L68">get_did_registrar_dids</a>(...) -> ManagedDidPage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all DIDs stored in Prism Agent's wallet.
Return a paginated items ordered by created timestamp.
If the `limit` parameter is not set, it defaults to 100 items per page.
</dd>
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

client.did_registrar.get_did_registrar_dids()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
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

<details><summary><code>client.did_registrar.<a href="src/fern/did_registrar/client.py#L70-L135">post_did_registrar_dids</a>(...) -> CreateManagedDidResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create unpublished DID and store it inside Prism Agent's wallet. The private keys of the DID is
managed by Prism Agent. The DID can later be published to the VDR using publications endpoint.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CreateManagedDidRequestDocumentTemplate, ManagedDidKeyTemplate, Purpose, Service, Arr
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.did_registrar.post_did_registrar_dids(
    document_template=CreateManagedDidRequestDocumentTemplate(
        public_keys=[
            ManagedDidKeyTemplate(
                id="key-1",
                purpose=Purpose.AUTHENTICATION,
            ),
            ManagedDidKeyTemplate(
                id="key-1",
                purpose=Purpose.AUTHENTICATION,
            )
        ],
        services=[
            Service(
                id="service-1",
                type="Single(LinkedDomains)",
                service_endpoint=Arr(),
            ),
            Service(
                id="service-1",
                type="Single(LinkedDomains)",
                service_endpoint=Arr(),
            )
        ],
        contexts=[
            "contexts",
            "contexts"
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

**document_template:** `CreateManagedDidRequestDocumentTemplate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.did_registrar.<a href="src/fern/did_registrar/client.py#L137-L166">get_did_registrar_dids_didref</a>(...) -> ManagedDid</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get DID stored in Prism Agent's wallet
</dd>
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

client.did_registrar.get_did_registrar_dids_didref(
    did_ref="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**did_ref:** `str` — Prism DID according to [the Prism DID method syntax](https://github.com/input-output-hk/prism-did-method-spec/blob/main/w3c-spec/PRISM-method.md#prism-did-method-syntax)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.did_registrar.<a href="src/fern/did_registrar/client.py#L168-L199">post_did_registrar_dids_didref_publications</a>(...) -> DidOperationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Publish the DID stored in Prism Agent's wallet to the VDR.
</dd>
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

client.did_registrar.post_did_registrar_dids_didref_publications(
    did_ref="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**did_ref:** `str` — Prism DID according to [the Prism DID method syntax](https://github.com/input-output-hk/prism-did-method-spec/blob/main/w3c-spec/PRISM-method.md#prism-did-method-syntax)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.did_registrar.<a href="src/fern/did_registrar/client.py#L201-L304">post_did_registrar_dids_didref_updates</a>(...) -> DidOperationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update DID in Prism Agent's wallet and post update operation to the VDR.
This endpoint updates the DID document from the last confirmed operation.
Submitting multiple update operations without waiting for confirmation will result in
some operations being rejected as only one operation is allowed to be appended to the last confirmed operation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, UpdateManagedDidRequestAction, ActionType, ManagedDidKeyTemplate, Purpose, RemoveEntryById, Service, Arr, UpdateManagedDidServiceAction, PatchContextAction
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.did_registrar.post_did_registrar_dids_didref_updates(
    did_ref="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
    actions=[
        UpdateManagedDidRequestAction(
            action_type=ActionType.ADD_KEY,
            add_key=ManagedDidKeyTemplate(
                id="key-1",
                purpose=Purpose.AUTHENTICATION,
            ),
            remove_key=RemoveEntryById(
                id="id",
            ),
            add_service=Service(
                id="service-1",
                type="Single(LinkedDomains)",
                service_endpoint=Arr(),
            ),
            remove_service=RemoveEntryById(
                id="id",
            ),
            update_service=UpdateManagedDidServiceAction(
                id="service-1",
                type="LinkedDomains",
            ),
            patch_context=PatchContextAction(
                contexts=[
                    "contexts",
                    "contexts"
                ],
            ),
        ),
        UpdateManagedDidRequestAction(
            action_type=ActionType.ADD_KEY,
            add_key=ManagedDidKeyTemplate(
                id="key-1",
                purpose=Purpose.AUTHENTICATION,
            ),
            remove_key=RemoveEntryById(
                id="id",
            ),
            add_service=Service(
                id="service-1",
                type="Single(LinkedDomains)",
                service_endpoint=Arr(),
            ),
            remove_service=RemoveEntryById(
                id="id",
            ),
            update_service=UpdateManagedDidServiceAction(
                id="service-1",
                type="LinkedDomains",
            ),
            patch_context=PatchContextAction(
                contexts=[
                    "contexts",
                    "contexts"
                ],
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

**did_ref:** `str` — Prism DID according to [the Prism DID method syntax](https://github.com/input-output-hk/prism-did-method-spec/blob/main/w3c-spec/PRISM-method.md#prism-did-method-syntax)
    
</dd>
</dl>

<dl>
<dd>

**actions:** `typing.Optional[typing.List[UpdateManagedDidRequestAction]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.did_registrar.<a href="src/fern/did_registrar/client.py#L306-L337">post_did_registrar_dids_didref_deactivations</a>(...) -> DidOperationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deactivate DID in Prism Agent's wallet and post deactivate operation to the VDR.
</dd>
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

client.did_registrar.post_did_registrar_dids_didref_deactivations(
    did_ref="did:prism:4a5b5cf0a513e83b598bbea25cd6196746747f361a73ef77068268bc9bd732ff",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**did_ref:** `str` — Prism DID according to [the Prism DID method syntax](https://github.com/input-output-hk/prism-did-method-spec/blob/main/w3c-spec/PRISM-method.md#prism-did-method-syntax)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## IssueCredentialsProtocol
<details><summary><code>client.issue_credentials_protocol.<a href="src/fern/issue_credentials_protocol/client.py#L30-L94">create_credential_offer</a>(...) -> IssueCredentialRecord</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new credential offer in the database
</dd>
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

client.issue_credentials_protocol.create_credential_offer(
    validity_period=3600,
    schema_id="https://agent-host.com/prism-agent/schema-registry/schemas/d9569cec-c81e-4779-aa86-0d5994d82676",
    claims="(firstname,Alice)",
    automatic_issuance=True,
    issuing_did="did:prism:issuerofverifiablecredentials",
    connection_id="connectionId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**claims:** `typing.Any` 
    
</dd>
</dl>

<dl>
<dd>

**issuing_did:** `str` — The issuer DID of the verifiable credential object.
    
</dd>
</dl>

<dl>
<dd>

**connection_id:** `str` — The unique identifier of a DIDComm connection that already exists between the issuer and the holder, and that will be used to execute the issue credential protocol.
    
</dd>
</dl>

<dl>
<dd>

**validity_period:** `typing.Optional[float]` — The validity period in seconds of the verifiable credential that will be issued.
    
</dd>
</dl>

<dl>
<dd>

**schema_id:** `typing.Optional[str]` — The unique identifier of the schema used for this credential offer.
    
</dd>
</dl>

<dl>
<dd>

**automatic_issuance:** `typing.Optional[bool]` — Specifies whether or not the credential should be automatically generated and issued when receiving the `CredentialRequest` from the holder. If set to `false`, a manual approval by the issuer via API call will be required for the VC to be issued.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.issue_credentials_protocol.<a href="src/fern/issue_credentials_protocol/client.py#L96-L134">get_credential_records</a>(...) -> IssueCredentialRecordPage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the list of issue credential records paginated
</dd>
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

client.issue_credentials_protocol.get_credential_records()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**thid:** `typing.Optional[str]` — The thid of a DIDComm communication.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.issue_credentials_protocol.<a href="src/fern/issue_credentials_protocol/client.py#L136-L165">get_credential_record</a>(...) -> IssueCredentialRecord</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets issue credential records by record id
</dd>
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

client.issue_credentials_protocol.get_credential_record(
    record_id="recordId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**record_id:** `str` — The unique identifier of the issue credential record.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.issue_credentials_protocol.<a href="src/fern/issue_credentials_protocol/client.py#L167-L202">accept_credential_offer</a>(...) -> IssueCredentialRecord</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Accepts a credential offer received from a VC issuer and sends back a credential request.
</dd>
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

client.issue_credentials_protocol.accept_credential_offer(
    record_id="recordId",
    subject_id="did:prism:3bb0505d13fcb04d28a48234edb27b0d4e6d7e18a81e2c1abab58f3bbc21ce6f",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**record_id:** `str` — The unique identifier of the issue credential record.
    
</dd>
</dl>

<dl>
<dd>

**subject_id:** `str` — The short-form subject Prism DID to which the verifiable credential should be issued.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.issue_credentials_protocol.<a href="src/fern/issue_credentials_protocol/client.py#L204-L233">issue_credential</a>(...) -> IssueCredentialRecord</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sends credential to a holder (holder DID is specified in credential as subjectDid). Credential is constructed from the credential records found by credential id.
</dd>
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

client.issue_credentials_protocol.issue_credential(
    record_id="recordId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**record_id:** `str` — The unique identifier of the issue credential record.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## PresentProof
<details><summary><code>client.present_proof.<a href="src/fern/present_proof/client.py#L34-L71">get_all_presentation</a>(...) -> PresentationStatusPage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

list of presentation statuses
</dd>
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

client.present_proof.get_all_presentation()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**thid:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.present_proof.<a href="src/fern/present_proof/client.py#L73-L123">request_presentation</a>(...) -> RequestPresentationOutput</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Holder presents proof derived from the verifiable credential to verifier.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Options, ProofRequestAux
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.present_proof.request_presentation(
    connection_id="bc528dc8-69f1-4c5a-a508-5f8019047900",
    options=Options(
        challenge="11c91493-01b3-4c4d-ac36-b336bab5bddf",
        domain="https://example-verifier.com",
    ),
    proofs=[
        ProofRequestAux(
            schema_id="https://schema.org/Person",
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

**connection_id:** `str` — The unique identifier of an established connection between the verifier and the prover.
    
</dd>
</dl>

<dl>
<dd>

**options:** `typing.Optional[Options]` 
    
</dd>
</dl>

<dl>
<dd>

**proofs:** `typing.Optional[typing.List[ProofRequestAux]]` — The type of proofs requested in the context of this proof presentation request (e.g., VC schema, trusted issuers, etc.)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.present_proof.<a href="src/fern/present_proof/client.py#L125-L154">get_presentation</a>(...) -> PresentationStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an existing presentation record by id.
</dd>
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

client.present_proof.get_presentation(
    presentation_id="presentationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**presentation_id:** `str` — The unique identifier of the presentation record.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.present_proof.<a href="src/fern/present_proof/client.py#L156-L202">update_presentation</a>(...) -> PresentationStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Accept or reject presentation of proof request.
</dd>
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
from fern.present_proof import RequestPresentationActionAction

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.present_proof.update_presentation(
    presentation_id="presentationId",
    action=RequestPresentationActionAction.REQUEST_ACCEPT,
    proof_id=[
        "proofId",
        "proofId"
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

**presentation_id:** `str` — The unique identifier of the presentation record.
    
</dd>
</dl>

<dl>
<dd>

**action:** `RequestPresentationActionAction` — The action to perform on the proof presentation record.
    
</dd>
</dl>

<dl>
<dd>

**proof_id:** `typing.Optional[typing.List[str]]` — The unique identifier of the issue credential record - and hence VC - to use as the prover accepts the presentation request. Only applicable on the prover side when the action is `request-accept`.
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.system.<a href="src/fern/system/client.py#L26-L48">health</a>() -> HealthInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the health info object of the running service
</dd>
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

client.system.health()

```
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

<details><summary><code>client.system.<a href="src/fern/system/client.py#L50-L72">metrics</a>() -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the health info object of the running service
</dd>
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

client.system.metrics()

```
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

