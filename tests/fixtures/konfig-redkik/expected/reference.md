# Reference
## ApiTokenController
<details><summary><code>client.api_token_controller.<a href="src/fern/api_token_controller/client.py#L29-L70">api_tokens_create_api_token</a>(...) -> ApiToken</code></summary>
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

client.api_token_controller.api_tokens_create_api_token(
    name="name",
    organization_id="organizationId",
    roles=[],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**roles:** `typing.List[typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.api_token_controller.<a href="src/fern/api_token_controller/client.py#L72-L98">api_tokens_delete_api_token</a>(...) -> bool</code></summary>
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

client.api_token_controller.api_tokens_delete_api_token(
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

## AuditController
<details><summary><code>client.audit_controller.<a href="src/fern/audit_controller/client.py#L32-L92">audits_fetch</a>(...) -> AuditsFetchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetches audits in batches set by perPage (default 20). Should be used mainly from UI.
</dd>
</dl>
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

client.audit_controller.audits_fetch()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[float]` — Index of page
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[float]` — Page size
    
</dd>
</dl>

<dl>
<dd>

**global_filter:** `typing.Optional[str]` — Global filter of filterable fields
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[typing.Dict[str, typing.Any]]` — Stringified TypeOrm order
    
</dd>
</dl>

<dl>
<dd>

**where:** `typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]` — Stringified TypeOrm where query
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Dict[str, typing.Any]]` — Stringified TypeOrm select query
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.audit_controller.<a href="src/fern/audit_controller/client.py#L94-L159">audits_create</a>(...) -> Audit</code></summary>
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
from fern.audit_controller import AuditCreationEntityType

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.audit_controller.audits_create(
    entity_id="entityId",
    entity_type=AuditCreationEntityType.BOOKING,
    message="message",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**entity_id:** `str` — The ID of the entity this audit is attached to
    
</dd>
</dl>

<dl>
<dd>

**entity_type:** `AuditCreationEntityType` — The type of entity this audit is attached to
    
</dd>
</dl>

<dl>
<dd>

**message:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**secondary_entity_id:** `typing.Optional[str]` — A secondary ID of the entity this audit is attached to, for example policy revision
    
</dd>
</dl>

<dl>
<dd>

**created_at:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Authentications
<details><summary><code>client.authentications.<a href="src/fern/authentications/client.py#L31-L94">oauth_authorize</a>(...) -> RenderDataResponse</code></summary>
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

client.authentications.oauth_authorize(
    response_type="response_type",
    client_id="client_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**response_type:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**client_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**redirect_uri:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**scope:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**code_challenge:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**code_challenge_method:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**error_code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authentications.<a href="src/fern/authentications/client.py#L96-L122">oauth_forgotten</a>(...) -> RenderDataResponse</code></summary>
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

client.authentications.oauth_forgotten()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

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

<details><summary><code>client.authentications.<a href="src/fern/authentications/client.py#L124-L151">oauth_login</a>(...)</code></summary>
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

client.authentications.oauth_login(
    request={
        "key": "value"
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

**request:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authentications.<a href="src/fern/authentications/client.py#L153-L180">oauth_reset_request</a>(...)</code></summary>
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

client.authentications.oauth_reset_request(
    request={
        "key": "value"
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

**request:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authentications.<a href="src/fern/authentications/client.py#L182-L252">oauth_access_token_request</a>(...) -> OAuthTokenResponse</code></summary>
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

client.authentications.oauth_access_token_request(
    grant_type="grant_type",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**grant_type:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**authorization:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**client_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**client_secret:** `typing.Optional[str]` 
    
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

**refresh_token:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**redirect_uri:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**code_verifier:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authentications.<a href="src/fern/authentications/client.py#L254-L280">oauth_exchange</a>(...) -> AccessToken</code></summary>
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

client.authentications.oauth_exchange()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**authorization:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authentications.<a href="src/fern/authentications/client.py#L282-L307">oauth_logout</a>(...)</code></summary>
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

client.authentications.oauth_logout()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**authorization:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authentications.<a href="src/fern/authentications/client.py#L309-L348">oauth_mfa_form</a>(...)</code></summary>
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

client.authentications.oauth_mfa_form()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**csrf_token:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**error:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authentications.<a href="src/fern/authentications/client.py#L350-L395">oauth_check_mfa_code</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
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

client.authentications.oauth_check_mfa_code(
    mfa_code="mfaCode",
    csrf_token="csrf_token",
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

**mfa_code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**csrf_token:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**state:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## OrganizationController
<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L53-L113">organizations_fetch</a>(...) -> OrganizationsFetchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetches organizations in batches set by perPage (default 20). Should be used mainly from UI.
</dd>
</dl>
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

client.organization_controller.organizations_fetch()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[float]` — Index of page
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[float]` — Page size
    
</dd>
</dl>

<dl>
<dd>

**global_filter:** `typing.Optional[str]` — Global filter of filterable fields
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[typing.Dict[str, typing.Any]]` — Stringified TypeOrm order
    
</dd>
</dl>

<dl>
<dd>

**where:** `typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]` — Stringified TypeOrm where query
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Dict[str, typing.Any]]` — Stringified TypeOrm select query
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L115-L368">organizations_create</a>(...) -> OrganizationFormDto</code></summary>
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
from fern.organization_controller import OrganizationFormDtoCreationCostBreakdown

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.organization_controller.organizations_create(
    name="name",
    allow_quotation=True,
    type=1.1,
    allow_referrals=True,
    allow_confirm=True,
    allow_modify_booking_fee=True,
    allow_beneficiary=True,
    allow_multi_commodity=True,
    allow_claims=True,
    require_notification=True,
    notification_method=1.1,
    hide_costs=True,
    cost_breakdown=OrganizationFormDtoCreationCostBreakdown.NONE,
    require_confirmation=True,
    formatted=None,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**allow_quotation:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**allow_referrals:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**allow_confirm:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**allow_modify_booking_fee:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**allow_beneficiary:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**allow_multi_commodity:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**allow_claims:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**require_notification:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**notification_method:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**hide_costs:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**cost_breakdown:** `OrganizationFormDtoCreationCostBreakdown` 
    
</dd>
</dl>

<dl>
<dd>

**require_confirmation:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_pay_card:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_pay_invoice:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_confirmation_pay_card:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_confirmation_pay_invoice:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allowed_immediate_payment_types:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_consignee:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_letter_of_credit:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_user_claim:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_policy_modify_tech_fee:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**users:** `typing.Optional[typing.List[User]]` 
    
</dd>
</dl>

<dl>
<dd>

**parent_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**stripe_account_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**external_reference:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**reference_prefix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**public_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**public_date_format:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**public_locale:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_refer_accepted:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**claim_template_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**last_invoiced_at:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**invoice_customer_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**billing_address:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**billing_email:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**contact_email:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_zero_values:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**street:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**city:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**postcode:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**country:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**formatted:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**tax_ruleset_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**descendants:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**allowed_address_types:** `typing.Optional[typing.List[OrganizationFormDtoCreationAllowedAddressTypesItem]]` 
    
</dd>
</dl>

<dl>
<dd>

**additional_fields:** `typing.Optional[typing.List[OrganizationFormDtoCreationAdditionalFieldsItem]]` 
    
</dd>
</dl>

<dl>
<dd>

**enforce_tracking_code:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L370-L396">organizations_fetch_chart</a>() -> OrganizationChartDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetches organization hierarchy chart
</dd>
</dl>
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

client.organization_controller.organizations_fetch_chart()

```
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

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L398-L450">organizations_fetch_all</a>(...) -> typing.List[OrganizationDto]</code></summary>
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

client.organization_controller.organizations_fetch_all()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**skip:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**take:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**relations:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**where:** `typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]` 
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L452-L484">organizations_find_by_ids</a>(...) -> typing.List[OrganizationDtoSystem]</code></summary>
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

client.organization_controller.organizations_find_by_ids()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L486-L538">organizations_list_all</a>(...) -> typing.List[OrganizationNameDto]</code></summary>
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

client.organization_controller.organizations_list_all()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**skip:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**take:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**relations:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**where:** `typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]` 
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L540-L604">organizations_fetch_endorsements</a>(...) -> OrganizationsFetchEndorsementsResponse</code></summary>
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

client.organization_controller.organizations_fetch_endorsements(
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

**page:** `typing.Optional[float]` — Index of page
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[float]` — Page size
    
</dd>
</dl>

<dl>
<dd>

**global_filter:** `typing.Optional[str]` — Global filter of filterable fields
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[typing.Dict[str, typing.Any]]` — Stringified TypeOrm order
    
</dd>
</dl>

<dl>
<dd>

**where:** `typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]` — Stringified TypeOrm where query
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Dict[str, typing.Any]]` — Stringified TypeOrm select query
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L606-L632">organizations_get</a>(...) -> Organization</code></summary>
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

client.organization_controller.organizations_get(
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

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L634-L660">organizations_soft_delete</a>(...) -> bool</code></summary>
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

client.organization_controller.organizations_soft_delete(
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

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L662-L902">organizations_update</a>(...) -> OrganizationFormDto</code></summary>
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

client.organization_controller.organizations_update(
    id_path_param="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_quotation:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_pay_card:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_pay_invoice:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_confirmation_pay_card:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_confirmation_pay_invoice:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allowed_immediate_payment_types:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_consignee:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_letter_of_credit:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_user_claim:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_policy_modify_tech_fee:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**users:** `typing.Optional[typing.List[User]]` 
    
</dd>
</dl>

<dl>
<dd>

**parent_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**stripe_account_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**external_reference:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**reference_prefix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**public_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**public_date_format:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**public_locale:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_referrals:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_refer_accepted:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_confirm:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_modify_booking_fee:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_beneficiary:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_multi_commodity:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_claims:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**claim_template_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**last_invoiced_at:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**invoice_customer_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**billing_address:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**billing_email:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**require_notification:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**notification_method:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**contact_email:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_costs:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**cost_breakdown:** `typing.Optional[OrganizationFormDtoUpdateCostBreakdown]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_zero_values:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**require_confirmation:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**street:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**city:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**postcode:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**country:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**formatted:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**tax_ruleset_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**descendants:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**allowed_address_types:** `typing.Optional[typing.List[OrganizationFormDtoUpdateAllowedAddressTypesItem]]` 
    
</dd>
</dl>

<dl>
<dd>

**additional_fields:** `typing.Optional[typing.List[OrganizationFormDtoUpdateAdditionalFieldsItem]]` 
    
</dd>
</dl>

<dl>
<dd>

**enforce_tracking_code:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L904-L931">organizations_get_stripe_account</a>(...)</code></summary>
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

client.organization_controller.organizations_get_stripe_account(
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

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L933-L960">organizations_get_values_from_tree</a>(...)</code></summary>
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

client.organization_controller.organizations_get_values_from_tree(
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

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L962-L992">organizations_fetch_organization_policies</a>(...) -> typing.List[OrganizationPolicyDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the assigned policies of a requested organization
</dd>
</dl>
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

client.organization_controller.organizations_fetch_organization_policies(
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

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L994-L1024">organizations_get_with_details</a>(...) -> OrganizationFormDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns detailed information for an organization
</dd>
</dl>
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

client.organization_controller.organizations_get_with_details(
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

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L1026-L1090">organizations_fetch_api_tokens</a>(...) -> OrganizationsFetchApiTokensResponse</code></summary>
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

client.organization_controller.organizations_fetch_api_tokens(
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

**page:** `typing.Optional[float]` — Index of page
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[float]` — Page size
    
</dd>
</dl>

<dl>
<dd>

**global_filter:** `typing.Optional[str]` — Global filter of filterable fields
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[typing.Dict[str, typing.Any]]` — Stringified TypeOrm order
    
</dd>
</dl>

<dl>
<dd>

**where:** `typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]` — Stringified TypeOrm where query
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Dict[str, typing.Any]]` — Stringified TypeOrm select query
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L1092-L1120">organizations_get_public_setup</a>(...) -> PublicSetupResponse</code></summary>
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

client.organization_controller.organizations_get_public_setup(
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

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L1122-L1150">organizations_get_descendant_ids</a>(...) -> typing.List[str]</code></summary>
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

client.organization_controller.organizations_get_descendant_ids(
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

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L1152-L1180">organizations_get_name</a>(...) -> OrganizationNameDto</code></summary>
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

client.organization_controller.organizations_get_name(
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

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L1182-L1210">organizations_get_insured_ids</a>(...) -> typing.List[str]</code></summary>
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

client.organization_controller.organizations_get_insured_ids(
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

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L1212-L1242">organizations_fetch_insurers</a>(...) -> typing.List[OrganizationNameDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns list of insurers assigned for requested organization
</dd>
</dl>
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

client.organization_controller.organizations_fetch_insurers(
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

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L1244-L1279">organizations_update_insurers</a>(...) -> OrganizationInsurersDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update list of insurers assigned for organization
</dd>
</dl>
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

client.organization_controller.organizations_update_insurers(
    id="id",
    insurer_ids=[
        "insurerIds"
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

**insurer_ids:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L1281-L1311">organizations_fetch_assigned_policies</a>(...) -> typing.List[OrganizationPolicyFormDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the assigned policies of a requested organization
</dd>
</dl>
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

client.organization_controller.organizations_fetch_assigned_policies(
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

<details><summary><code>client.organization_controller.<a href="src/fern/organization_controller/client.py#L1313-L1356">organizations_assign_policies</a>(...) -> typing.List[OrganizationPolicyDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Assign policies for requested organization
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, OrganizationPolicyFormDto
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.organization_controller.organizations_assign_policies(
    id="id",
    policies=[
        OrganizationPolicyFormDto(
            policy_id="policyId",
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

**policies:** `typing.List[OrganizationPolicyFormDto]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## OrganizationPolicyController
<details><summary><code>client.organization_policy_controller.<a href="src/fern/organization_policy_controller/client.py#L26-L54">organizations_get_organization_policy</a>(...) -> OrganizationPolicy</code></summary>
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

client.organization_policy_controller.organizations_get_organization_policy(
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

<details><summary><code>client.organization_policy_controller.<a href="src/fern/organization_policy_controller/client.py#L56-L84">organizations_remove_policy</a>(...) -> bool</code></summary>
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

client.organization_policy_controller.organizations_remove_policy(
    policy_id="policyId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**policy_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## RoleController
<details><summary><code>client.role_controller.<a href="src/fern/role_controller/client.py#L35-L95">roles_fetch</a>(...) -> RolesFetchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetches roles in batches set by perPage (default 20). Should be used mainly from UI.
</dd>
</dl>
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

client.role_controller.roles_fetch()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[float]` — Index of page
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[float]` — Page size
    
</dd>
</dl>

<dl>
<dd>

**global_filter:** `typing.Optional[str]` — Global filter of filterable fields
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[typing.Dict[str, typing.Any]]` — Stringified TypeOrm order
    
</dd>
</dl>

<dl>
<dd>

**where:** `typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]` — Stringified TypeOrm where query
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Dict[str, typing.Any]]` — Stringified TypeOrm select query
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.role_controller.<a href="src/fern/role_controller/client.py#L97-L165">roles_create</a>(...) -> Role</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Abac, AccessScope
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.role_controller.roles_create(
    name="name",
    description=None,
    abac=[
        Abac(
            access_scopes=[
                AccessScope(
                    subject=[
                        "subject"
                    ],
                    action=[
                        "action"
                    ],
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

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**abac:** `typing.List[Abac]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**mappings:** `typing.Optional[typing.List[RoleMapping]]` 
    
</dd>
</dl>

<dl>
<dd>

**client_mappings:** `typing.Optional[typing.List[ClientRoleMapping]]` 
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.role_controller.<a href="src/fern/role_controller/client.py#L167-L193">roles_get</a>(...) -> Role</code></summary>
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

client.role_controller.roles_get(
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

<details><summary><code>client.role_controller.<a href="src/fern/role_controller/client.py#L195-L221">roles_delete</a>(...) -> DeletedEntity</code></summary>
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

client.role_controller.roles_delete(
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

<details><summary><code>client.role_controller.<a href="src/fern/role_controller/client.py#L223-L289">roles_update</a>(...) -> Role</code></summary>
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

client.role_controller.roles_update(
    id_path_param="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**mappings:** `typing.Optional[typing.List[RoleMapping]]` 
    
</dd>
</dl>

<dl>
<dd>

**client_mappings:** `typing.Optional[typing.List[ClientRoleMapping]]` 
    
</dd>
</dl>

<dl>
<dd>

**abac:** `typing.Optional[typing.List[Abac]]` 
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## StatusController
<details><summary><code>client.status_controller.<a href="src/fern/status_controller/client.py#L26-L48">status_check_user_service_status</a>() -> Status</code></summary>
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

client.status_controller.status_check_user_service_status()

```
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

## UserController
<details><summary><code>client.user_controller.<a href="src/fern/user_controller/client.py#L39-L99">users_fetch</a>(...) -> UsersFetchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetches users in batches set by perPage (default 20). Should be used mainly from UI.
</dd>
</dl>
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

client.user_controller.users_fetch()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[float]` — Index of page
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[float]` — Page size
    
</dd>
</dl>

<dl>
<dd>

**global_filter:** `typing.Optional[str]` — Global filter of filterable fields
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[typing.Dict[str, typing.Any]]` — Stringified TypeOrm order
    
</dd>
</dl>

<dl>
<dd>

**where:** `typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]` — Stringified TypeOrm where query
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Dict[str, typing.Any]]` — Stringified TypeOrm select query
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_controller.<a href="src/fern/user_controller/client.py#L101-L184">users_create</a>(...) -> UserDto</code></summary>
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

client.user_controller.users_create(
    name="name",
    email="email",
    roles=[],
    date_format="dateFormat",
    timezone="timezone",
    locale="locale",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**email:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**roles:** `typing.List[typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**date_format:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**timezone:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**locale:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization:** `typing.Optional[Organization]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**profile:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**created_at:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**deleted_at:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_controller.<a href="src/fern/user_controller/client.py#L186-L238">users_fetch_all</a>(...) -> typing.List[UserDto]</code></summary>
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

client.user_controller.users_fetch_all()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**skip:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**take:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**relations:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**where:** `typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]` 
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_controller.<a href="src/fern/user_controller/client.py#L240-L264">users_generate_otp_secret</a>() -> GenerateSecretResponse</code></summary>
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

client.user_controller.users_generate_otp_secret()

```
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

<details><summary><code>client.user_controller.<a href="src/fern/user_controller/client.py#L266-L292">users_get_by_id</a>(...) -> UserFormDto</code></summary>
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

client.user_controller.users_get_by_id(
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

<details><summary><code>client.user_controller.<a href="src/fern/user_controller/client.py#L294-L320">users_soft_delete</a>(...) -> bool</code></summary>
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

client.user_controller.users_soft_delete(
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

<details><summary><code>client.user_controller.<a href="src/fern/user_controller/client.py#L322-L404">users_update</a>(...) -> UserDto</code></summary>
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

client.user_controller.users_update(
    id_path_param="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**roles:** `typing.Optional[typing.List[RoleMapping]]` 
    
</dd>
</dl>

<dl>
<dd>

**organization:** `typing.Optional[Organization]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**profile:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**date_format:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**timezone:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**locale:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**created_at:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**deleted_at:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_controller.<a href="src/fern/user_controller/client.py#L406-L432">users_profile</a>(...) -> User</code></summary>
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

client.user_controller.users_profile(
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

<details><summary><code>client.user_controller.<a href="src/fern/user_controller/client.py#L434-L512">users_update_profile</a>(...) -> UserProfileUpdate</code></summary>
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

client.user_controller.users_update_profile(
    id_="id",
    name="name",
    email="email",
    date_format="dateFormat",
    timezone="timezone",
)

```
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

**request:** `UserProfileUpdate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_controller.<a href="src/fern/user_controller/client.py#L514-L540">users_setup_otp</a>(...) -> UserProfileUpdate</code></summary>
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

client.user_controller.users_setup_otp()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**mfa_secret:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_controller.<a href="src/fern/user_controller/client.py#L542-L570">users_get_roles</a>(...) -> typing.List[RoleResponse]</code></summary>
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

client.user_controller.users_get_roles(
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

<details><summary><code>client.user_controller.<a href="src/fern/user_controller/client.py#L572-L606">users_change_password</a>(...) -> User</code></summary>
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

client.user_controller.users_change_password()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**oldpassword:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**newpassword:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_controller.<a href="src/fern/user_controller/client.py#L608-L634">users_reset_password</a>(...) -> bool</code></summary>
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

client.user_controller.users_reset_password()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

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

<details><summary><code>client.user_controller.<a href="src/fern/user_controller/client.py#L636-L662">users_reset_password_by_id</a>(...) -> bool</code></summary>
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

client.user_controller.users_reset_password_by_id(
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

<details><summary><code>client.user_controller.<a href="src/fern/user_controller/client.py#L664-L690">users_generate_mfa_code</a>(...) -> bool</code></summary>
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

client.user_controller.users_generate_mfa_code()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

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

<details><summary><code>client.user_controller.<a href="src/fern/user_controller/client.py#L692-L725">users_reset_mfa_type</a>(...) -> User</code></summary>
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

client.user_controller.users_reset_mfa_type(
    mfa_code="mfaCode",
    user_id="userId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**mfa_code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

