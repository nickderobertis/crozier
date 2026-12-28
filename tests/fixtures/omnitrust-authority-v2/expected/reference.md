# Reference
## Certificate Management
<details><summary><code>client.certificate_management.<a href="src/fern/certificate_management/client.py#L36-L113">revoke_certificate</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Revoke a certificate. The Authority Provider may complete the operation synchronously or asynchronously.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CertificateRevocationReason, RequestAttribute_V2, AttributeContentType
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.certificate_management.revoke_certificate(
    uuid_="uuid",
    reason=CertificateRevocationReason.UNSPECIFIED,
    ra_profile_attributes=[
        RequestAttribute_V2(
            uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
            name="Attribute",
            content_type=AttributeContentType.STRING,
        )
    ],
    attributes=[
        RequestAttribute_V2(
            uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
            name="Attribute",
            content_type=AttributeContentType.STRING,
        )
    ],
    certificate="certificate",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**reason:** `CertificateRevocationReason` — Revocation reason
    
</dd>
</dl>

<dl>
<dd>

**ra_profile_attributes:** `typing.List[RequestAttribute]` — List of RA Profiles attributes
    
</dd>
</dl>

<dl>
<dd>

**attributes:** `typing.List[RequestAttribute]` — List of Attributes to revoke Certificate
    
</dd>
</dl>

<dl>
<dd>

**certificate:** `str` — Base64 Certificate content. (Certificate to be revoked)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.certificate_management.<a href="src/fern/certificate_management/client.py#L115-L170">get_revoke_certificate_status</a>(...) -> CertificateOperationStatusResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the current status of an asynchronous certificate revocation.

Called for an asynchronous revocation that previously responded
`202 Accepted`. For revocation, the `certificateData` field of the response
is unused (revocation completion carries no payload).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RequestAttribute_V2, AttributeContentType
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.certificate_management.get_revoke_certificate_status(
    uuid_="uuid",
    ra_profile_attributes=[
        RequestAttribute_V2(
            uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
            name="Attribute",
            content_type=AttributeContentType.STRING,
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

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**request:** `CertificateOperationStatusRequestDto` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.certificate_management.<a href="src/fern/certificate_management/client.py#L172-L227">cancel_revoke_certificate</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Abort an in-flight certificate revocation.

Called for an asynchronous revocation that previously responded
`202 Accepted`. The request body carries the RA profile attributes and the
same `MetadataAttribute` entries returned in the original `202 Accepted`
response.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RequestAttribute_V2, AttributeContentType
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.certificate_management.cancel_revoke_certificate(
    uuid_="uuid",
    ra_profile_attributes=[
        RequestAttribute_V2(
            uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
            name="Attribute",
            content_type=AttributeContentType.STRING,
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

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**request:** `CertificateOperationCancelRequestDto` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.certificate_management.<a href="src/fern/certificate_management/client.py#L229-L272">validate_revoke_certificate_attributes</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RequestAttribute_V2, AttributeContentType
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.certificate_management.validate_revoke_certificate_attributes(
    uuid_="uuid",
    request=[
        RequestAttribute_V2(
            uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
            name="Attribute",
            content_type=AttributeContentType.STRING,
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

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[RequestAttribute]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.certificate_management.<a href="src/fern/certificate_management/client.py#L274-L365">renew_certificate</a>(...) -> CertificateDataResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Renew a certificate. The Authority Provider may complete the operation synchronously or asynchronously.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RequestAttribute_V2, AttributeContentType, MetadataAttributeV2, AttributeType, MetadataAttributeProperties
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.certificate_management.renew_certificate(
    uuid_="uuid",
    request="request",
    ra_profile_attributes=[
        RequestAttribute_V2(
            uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
            name="Attribute",
            content_type=AttributeContentType.STRING,
        )
    ],
    certificate="certificate",
    meta=[
        MetadataAttributeV2(
            uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
            name="Attribute",
            version=1,
            type=AttributeType.DATA,
            content_type=AttributeContentType.STRING,
            properties=MetadataAttributeProperties(
                label="Attribute Name",
                visible=True,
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

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**request:** `str` — Certificate signing request encoded as Base64 string
    
</dd>
</dl>

<dl>
<dd>

**ra_profile_attributes:** `typing.List[RequestAttribute]` — List of RA Profiles attributes
    
</dd>
</dl>

<dl>
<dd>

**certificate:** `str` — Base64 Certificate content. (Certificate to be renewed)
    
</dd>
</dl>

<dl>
<dd>

**meta:** `typing.List[MetadataAttribute]` — Metadata for the Certificate
    
</dd>
</dl>

<dl>
<dd>

**format:** `typing.Optional[CertificateRequestFormat]` — Certificate signing request format
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.certificate_management.<a href="src/fern/certificate_management/client.py#L367-L439">issue_certificate</a>(...) -> CertificateDataResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Issue a certificate. The Authority Provider may complete the operation synchronously or asynchronously.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RequestAttribute_V2, AttributeContentType
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.certificate_management.issue_certificate(
    uuid_="uuid",
    request="request",
    ra_profile_attributes=[
        RequestAttribute_V2(
            uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
            name="Attribute",
            content_type=AttributeContentType.STRING,
        )
    ],
    attributes=[
        RequestAttribute_V2(
            uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
            name="Attribute",
            content_type=AttributeContentType.STRING,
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

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**request:** `str` — Certificate signing request encoded as Base64 string
    
</dd>
</dl>

<dl>
<dd>

**ra_profile_attributes:** `typing.List[RequestAttribute]` — List of RA Profiles attributes
    
</dd>
</dl>

<dl>
<dd>

**attributes:** `typing.List[RequestAttribute]` — List of Attributes to issue Certificate
    
</dd>
</dl>

<dl>
<dd>

**format:** `typing.Optional[CertificateRequestFormat]` — Certificate signing request format
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.certificate_management.<a href="src/fern/certificate_management/client.py#L441-L497">get_issue_certificate_status</a>(...) -> CertificateOperationStatusResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the current status of an asynchronous certificate issuance.

Called for an asynchronous issuance or renewal that previously responded
`202 Accepted`. The request body carries the RA profile attributes and the
same `MetadataAttribute` entries returned in the original `202 Accepted`
response, so the Authority Provider can resolve the operation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RequestAttribute_V2, AttributeContentType
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.certificate_management.get_issue_certificate_status(
    uuid_="uuid",
    ra_profile_attributes=[
        RequestAttribute_V2(
            uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
            name="Attribute",
            content_type=AttributeContentType.STRING,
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

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**request:** `CertificateOperationStatusRequestDto` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.certificate_management.<a href="src/fern/certificate_management/client.py#L499-L555">cancel_issue_certificate</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Abort an in-flight certificate issuance or renewal.

Called for an asynchronous issuance, renewal, or rekey that previously
responded `202 Accepted`. The request body carries the RA profile
attributes and the same `MetadataAttribute` entries returned in the
original `202 Accepted` response, so the Authority Provider can resolve
the operation it must abort.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RequestAttribute_V2, AttributeContentType
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.certificate_management.cancel_issue_certificate(
    uuid_="uuid",
    ra_profile_attributes=[
        RequestAttribute_V2(
            uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
            name="Attribute",
            content_type=AttributeContentType.STRING,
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

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**request:** `CertificateOperationCancelRequestDto` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.certificate_management.<a href="src/fern/certificate_management/client.py#L557-L600">validate_issue_certificate_attributes</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RequestAttribute_V2, AttributeContentType
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.certificate_management.validate_issue_certificate_attributes(
    uuid_="uuid",
    request=[
        RequestAttribute_V2(
            uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
            name="Attribute",
            content_type=AttributeContentType.STRING,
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

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[RequestAttribute]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.certificate_management.<a href="src/fern/certificate_management/client.py#L602-L652">identify_certificate</a>(...) -> CertificateIdentificationResponseDto</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RequestAttribute_V2, AttributeContentType
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.certificate_management.identify_certificate(
    uuid_="uuid",
    certificate="certificate",
    ra_profile_attributes=[
        RequestAttribute_V2(
            uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
            name="Attribute",
            content_type=AttributeContentType.STRING,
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

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**certificate:** `str` — Base64 Certificate content. (certificate to be identified)
    
</dd>
</dl>

<dl>
<dd>

**ra_profile_attributes:** `typing.List[RequestAttribute]` — List of RA Profiles attributes
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.certificate_management.<a href="src/fern/certificate_management/client.py#L654-L683">list_revoke_certificate_attributes</a>(...) -> typing.List[BaseAttributeDto]</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.certificate_management.list_revoke_certificate_attributes(
    uuid_="uuid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.certificate_management.<a href="src/fern/certificate_management/client.py#L685-L714">list_issue_certificate_attributes</a>(...) -> typing.List[BaseAttributeDto]</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.certificate_management.list_issue_certificate_attributes(
    uuid_="uuid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Connector Attributes
<details><summary><code>client.connector_attributes.<a href="src/fern/connector_attributes/client.py#L31-L84">validate_attributes</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, FunctionGroupCode, RequestAttribute_V2, AttributeContentType
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.connector_attributes.validate_attributes(
    functional_group=FunctionGroupCode.CREDENTIAL_PROVIDER,
    kind="kind",
    request=[
        RequestAttribute_V2(
            uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
            name="Attribute",
            content_type=AttributeContentType.STRING,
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

**functional_group:** `FunctionGroupCode` — Function Group
    
</dd>
</dl>

<dl>
<dd>

**kind:** `str` — Kind
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[RequestAttribute]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.connector_attributes.<a href="src/fern/connector_attributes/client.py#L86-L119">list_attribute_definitions</a>(...) -> typing.List[BaseAttributeDto]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, FunctionGroupCode
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.connector_attributes.list_attribute_definitions(
    functional_group=FunctionGroupCode.CREDENTIAL_PROVIDER,
    kind="kind",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**functional_group:** `FunctionGroupCode` — Function Group
    
</dd>
</dl>

<dl>
<dd>

**kind:** `str` — Kind
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Authority Management
<details><summary><code>client.authority_management.<a href="src/fern/authority_management/client.py#L33-L57">list_authority_instances</a>() -> typing.List[AuthorityProviderInstanceDto]</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authority_management.list_authority_instances()

```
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

<details><summary><code>client.authority_management.<a href="src/fern/authority_management/client.py#L59-L109">create_authority_instance</a>(...) -> AuthorityProviderInstanceDto</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RequestAttribute_V2, AttributeContentType
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authority_management.create_authority_instance(
    name="name",
    kind="kind",
    attributes=[
        RequestAttribute_V2(
            uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
            name="Attribute",
            content_type=AttributeContentType.STRING,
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

**request:** `AuthorityProviderInstanceRequestDto` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authority_management.<a href="src/fern/authority_management/client.py#L111-L140">get_authority_instance</a>(...) -> AuthorityProviderInstanceDto</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authority_management.get_authority_instance(
    uuid_="uuid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authority_management.<a href="src/fern/authority_management/client.py#L142-L197">update_authority_instance</a>(...) -> AuthorityProviderInstanceDto</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RequestAttribute_V2, AttributeContentType
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authority_management.update_authority_instance(
    uuid_="uuid",
    name="name",
    kind="kind",
    attributes=[
        RequestAttribute_V2(
            uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
            name="Attribute",
            content_type=AttributeContentType.STRING,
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

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**request:** `AuthorityProviderInstanceRequestDto` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authority_management.<a href="src/fern/authority_management/client.py#L199-L225">remove_authority_instance</a>(...)</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authority_management.remove_authority_instance(
    uuid_="uuid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authority_management.<a href="src/fern/authority_management/client.py#L227-L270">validate_ra_profile_attributes</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RequestAttribute_V2, AttributeContentType
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authority_management.validate_ra_profile_attributes(
    uuid_="uuid",
    request=[
        RequestAttribute_V2(
            uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
            name="Attribute",
            content_type=AttributeContentType.STRING,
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

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[RequestAttribute]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authority_management.<a href="src/fern/authority_management/client.py#L272-L323">get_crl</a>(...) -> CertificateRevocationListResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the latest CRL for the Authority Instance. If delta is true, the delta CRL is returned, otherwise the full CRL is returned. When the CRL is not available for Authority Instance, null data is returned.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RequestAttribute_V2, AttributeContentType
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authority_management.get_crl(
    uuid_="uuid",
    ra_profile_attributes=[
        RequestAttribute_V2(
            uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
            name="Attribute",
            content_type=AttributeContentType.STRING,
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

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**ra_profile_attributes:** `typing.List[RequestAttribute]` — List of RA Profiles attributes
    
</dd>
</dl>

<dl>
<dd>

**delta:** `typing.Optional[bool]` — If true, the delta CRL is returned, otherwise the full CRL is returned
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authority_management.<a href="src/fern/authority_management/client.py#L325-L372">get_ca_certificates</a>(...) -> CaCertificatesResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the Authority Instance's certificate chain. The chain is returned as a list of Base64 encoded certificates, starting with the Authority Instance's certificate and ending with the root certificate, if available.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RequestAttribute_V2, AttributeContentType
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authority_management.get_ca_certificates(
    uuid_="uuid",
    ra_profile_attributes=[
        RequestAttribute_V2(
            uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
            name="Attribute",
            content_type=AttributeContentType.STRING,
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

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**ra_profile_attributes:** `typing.List[RequestAttribute]` — List of RA Profiles attributes
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authority_management.<a href="src/fern/authority_management/client.py#L374-L403">list_ra_profile_attributes</a>(...) -> typing.List[BaseAttributeDto]</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authority_management.list_ra_profile_attributes(
    uuid_="uuid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authority_management.<a href="src/fern/authority_management/client.py#L405-L431">get_connection</a>(...)</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authority_management.get_connection(
    uuid_="uuid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uuid:** `str` — Authority Instance UUID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Connector Info
<details><summary><code>client.connector_info.<a href="src/fern/connector_info/client.py#L26-L52">list_supported_functions</a>() -> typing.List[InfoResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns map of functional code and implemented end points
</dd>
</dl>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.connector_info.list_supported_functions()

```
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

## Health check
<details><summary><code>client.health_check.<a href="src/fern/health_check/client.py#L26-L48">check_health</a>() -> HealthDto</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.health_check.check_health()

```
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

