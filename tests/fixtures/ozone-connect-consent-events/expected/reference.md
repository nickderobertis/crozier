# Reference
## consent-events
<details><summary><code>client.consent_events.<a href="src/fern/consent_events/client.py#L35-L211">consent_event</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Used by financial institution to get a notification for updated consent.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AuthorizationDetails_UrnOpenfinanceuaeAccountAccessConsentV12, Tpp, SoftwareStatementProperties
from fern.environment import FernApiEnvironment
from fern.consent_events import ConsentEventRequestOperation

client = FernApi(
    api_key="<value>",
    o3provider_id="<o3-provider-id>",
    o3aspsp_id="<o3-aspsp-id>",
    o3caller_org_id="<o3-caller-org-id>",
    o3caller_client_id="<o3-caller-client-id>",
    o3caller_software_statement_id="<o3-caller-software-statement-id>",
    o3api_uri="<o3-api-uri>",
    o3api_operation="<o3-api-operation>",
    o3consent_id="<o3-consent-id>",
    o3ozone_interaction_id="<o3-ozone-interaction-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.consent_events.consent_event(
    operation=ConsentEventRequestOperation.POST,
    id="id",
    consent_type="consentType",
    request=AuthorizationDetails_UrnOpenfinanceuaeAccountAccessConsentV12(),
    request_headers={
        "key": "value"
    },
    tpp=Tpp(
        client_id="clientId",
        tpp_id="tppId",
        tpp_name="tppName",
        software_statement_id="softwareStatementId",
        decoded_ssa=SoftwareStatementProperties(),
        org_id="orgId",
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

**operation:** `ConsentEventRequestOperation` — specifies whether this is a POST or PATCH operation
    
</dd>
</dl>

<dl>
<dd>

**request:** `Consent` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## consent-actions
<details><summary><code>client.consent_actions.<a href="src/fern/consent_actions/client.py#L36-L211">augment_account_consent</a>(...) -> AugmentConsentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The API is called by Ozone to allow a Financial Institution to augment additional information that may apply to the account consent

The request body contains the entire consent record as stored in the Consent Manager.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AuthorizationDetails_UrnOpenfinanceuaeAccountAccessConsentV12, Tpp, SoftwareStatementProperties
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    o3provider_id="<o3-provider-id>",
    o3aspsp_id="<o3-aspsp-id>",
    o3caller_org_id="<o3-caller-org-id>",
    o3caller_client_id="<o3-caller-client-id>",
    o3caller_software_statement_id="<o3-caller-software-statement-id>",
    o3api_uri="<o3-api-uri>",
    o3api_operation="<o3-api-operation>",
    o3consent_id="<o3-consent-id>",
    o3ozone_interaction_id="<o3-ozone-interaction-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.consent_actions.augment_account_consent(
    id="id",
    consent_type="consentType",
    request=AuthorizationDetails_UrnOpenfinanceuaeAccountAccessConsentV12(),
    request_headers={
        "key": "value"
    },
    tpp=Tpp(
        client_id="clientId",
        tpp_id="tppId",
        tpp_name="tppName",
        software_statement_id="softwareStatementId",
        decoded_ssa=SoftwareStatementProperties(),
        org_id="orgId",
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

**request:** `Consent` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.consent_actions.<a href="src/fern/consent_actions/client.py#L213-L395">validate_consent</a>(...) -> ConsentValidateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The API is called by Ozone to allow a financial institution to carry out additional validations before a consent is created.

The request body contains the entire consent along with contextual information.

Typically this could be used for situations like:
- soft validation of the debtor account (e.g. to ensure that it is a debtor account managed by the financial institution)
- populating charges and exchange rate information

Note that a financial institution only need to implement this API where it needs to correlate information in the consent payload
with data held in its systems. If this is not the case, "local" validations can be configured in Ozone that do not require a remote call.

The financial institution must return a response that includes a status. If the status is set to `valid`, the consent is saved and processing continues.

If the status is set to `invalid` the processing fails and an error response is sent to the TPP.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AuthorizationDetails_UrnOpenfinanceuaeAccountAccessConsentV12, Tpp, SoftwareStatementProperties
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    o3provider_id="<o3-provider-id>",
    o3aspsp_id="<o3-aspsp-id>",
    o3caller_org_id="<o3-caller-org-id>",
    o3caller_client_id="<o3-caller-client-id>",
    o3caller_software_statement_id="<o3-caller-software-statement-id>",
    o3api_uri="<o3-api-uri>",
    o3api_operation="<o3-api-operation>",
    o3consent_id="<o3-consent-id>",
    o3ozone_interaction_id="<o3-ozone-interaction-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.consent_actions.validate_consent(
    id="id",
    consent_type="consentType",
    request=AuthorizationDetails_UrnOpenfinanceuaeAccountAccessConsentV12(),
    request_headers={
        "key": "value"
    },
    tpp=Tpp(
        client_id="clientId",
        tpp_id="tppId",
        tpp_name="tppName",
        software_statement_id="softwareStatementId",
        decoded_ssa=SoftwareStatementProperties(),
        org_id="orgId",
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

**request:** `Consent` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

