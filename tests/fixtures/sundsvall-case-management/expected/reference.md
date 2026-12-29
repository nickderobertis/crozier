# Reference
## Cases
<details><summary><code>client.cases.<a href="src/fern/cases/client.py#L30-L82">put_case</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a case.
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
from fern import FernApi, ByggRCaseDto, OrganizationDto, StakeholderDtoType
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.cases.put_case(
    municipality_id="municipalityId",
    external_case_id="externalCaseId",
    request=ByggRCaseDto(
        external_case_id="caa230c6-abb4-4592-ad9a-34e263c2787b",
        case_type="NYBYGGNAD_ANSOKAN_OM_BYGGLOV",
        stakeholders=[
            OrganizationDto(
                type=StakeholderDtoType.PERSON,
                organization_name="Sundsvalls testfabrik",
                organization_number="20220622-2396",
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**external_case_id:** `str` — External case id
    
</dd>
</dl>

<dl>
<dd>

**request:** `CaseDto` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cases.<a href="src/fern/cases/client.py#L84-L126">post_cases</a>(...) -> CaseResourceResponseDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a case in ByggR, Ecos, CaseData, EDPFuture based on caseType. Also persists a connection between externalCaseId and the created case.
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
from fern import FernApi, ByggRCaseDto, OrganizationDto, StakeholderDtoType
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.cases.post_cases(
    municipality_id="municipalityId",
    request=ByggRCaseDto(
        external_case_id="caa230c6-abb4-4592-ad9a-34e263c2787b",
        case_type="NYBYGGNAD_ANSOKAN_OM_BYGGLOV",
        stakeholders=[
            OrganizationDto(
                type=StakeholderDtoType.PERSON,
                organization_name="Sundsvalls testfabrik",
                organization_number="20220622-2396",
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**request:** `CaseDto` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Attachments
<details><summary><code>client.attachments.<a href="src/fern/attachments/client.py#L29-L78">post_attachments_to_case</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Post attachments to a case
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
from fern import FernApi, AttachmentDto
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.attachments.post_attachments_to_case(
    municipality_id="municipalityId",
    external_case_id="externalCaseId",
    request=[
        AttachmentDto(
            name="Attachment name",
            extension=".pdf",
            mime_type="application/pdf",
            file="dGVzdA==",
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**external_case_id:** `str` — External case id
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[AttachmentDto]` 
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.status.<a href="src/fern/status/client.py#L26-L61">get_statuses_by_party_id</a>(...) -> typing.List[CaseStatusDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the case status for all cases where the specified party is involved.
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

client.status.get_statuses_by_party_id(
    municipality_id="municipalityId",
    party_id="partyId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**party_id:** `str` — Party id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.status.<a href="src/fern/status/client.py#L63-L98">get_status_by_org_nr</a>(...) -> typing.List[CaseStatusDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the latest status for each of the cases where the specified organization has the role "applicant".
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

client.status.get_status_by_org_nr(
    municipality_id="municipalityId",
    organization_number="20220622-2396",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**organization_number:** `str` — OrganizationNumber
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.status.<a href="src/fern/status/client.py#L100-L135">get_status_by_external_case_id</a>(...) -> CaseStatusDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the latest status for the case in the underlying system connected to the specified externalCaseId.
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

client.status.get_status_by_external_case_id(
    municipality_id="municipalityId",
    external_case_id="externalCaseId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**external_case_id:** `str` — External case id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## CaseMappings
<details><summary><code>client.case_mappings.<a href="src/fern/case_mappings/client.py#L26-L64">get_case_mapping</a>(...) -> typing.List[CaseMapping]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the connection between externalCaseId and the case in the underlying system.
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

client.case_mappings.get_case_mapping(
    municipality_id="municipalityId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**external_case_id:** `typing.Optional[str]` — External case id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Api
<details><summary><code>client.api.<a href="src/fern/api/client.py#L25-L44">get_api_docs</a>()</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.api.get_api_docs()

```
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

