# Reference
## Declarations
<details><summary><code>client.declarations.<a href="src/fern/declarations/client.py#L35-L68">get_declarations</a>(...) -> DeclarationsResponse</code></summary>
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

client.declarations.get_declarations()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**filter:** `typing.Optional[DeclarationsFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[PaginationFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.declarations.<a href="src/fern/declarations/client.py#L70-L120">create_declaration</a>(...) -> DeclarationCreateResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, DeclarationPre2025DataRequest, DeclarationPre2025DataRequestType, DeclarationPre2025RetainedAttributes, DeclarationPre2025RetainedAttributesDeclarationType, DeclarationPre2025RetainedAttributesCourseIdentifier, DeclarationPre2025RetainedAttributesEvidenceHeld
import datetime

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.declarations.create_declaration(
    data=DeclarationPre2025DataRequest(
        type=DeclarationPre2025DataRequestType.PARTICIPANT_DECLARATION,
        attributes=DeclarationPre2025RetainedAttributes(
            participant_id="3452b1a6-cbaa-422f-9ca9-40afa28583a2",
            declaration_type=DeclarationPre2025RetainedAttributesDeclarationType.RETAINED1,
            declaration_date=datetime.datetime.fromisoformat("2021-05-31T02:21:32+00:00"),
            course_identifier=DeclarationPre2025RetainedAttributesCourseIdentifier.ECF_INDUCTION,
            evidence_held=DeclarationPre2025RetainedAttributesEvidenceHeld.TRAINING_EVENT_ATTENDED,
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

**data:** `DeclarationCreateRequestData` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.declarations.<a href="src/fern/declarations/client.py#L122-L151">get_declaration</a>(...) -> DeclarationResponse</code></summary>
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

client.declarations.get_declaration(
    id="d0b4a32e-a272-489e-b30a-cb17131457fc",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `IdAttribute` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.declarations.<a href="src/fern/declarations/client.py#L153-L182">void_declaration</a>(...) -> DeclarationResponse</code></summary>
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

client.declarations.void_declaration(
    id="d0b4a32e-a272-489e-b30a-cb17131457fc",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `IdAttribute` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## DeliveryPartners
<details><summary><code>client.delivery_partners.<a href="src/fern/delivery_partners/client.py#L31-L69">get_delivery_partners</a>(...) -> DeliveryPartnersResponse</code></summary>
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

client.delivery_partners.get_delivery_partners()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**filter:** `typing.Optional[DeliveryPartnersFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[PaginationFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[SortingTimestamps]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.delivery_partners.<a href="src/fern/delivery_partners/client.py#L71-L100">get_delivery_partner</a>(...) -> DeliveryPartnerResponse</code></summary>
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

client.delivery_partners.get_delivery_partner(
    id="d0b4a32e-a272-489e-b30a-cb17131457fc",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `IdAttribute` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Participants
<details><summary><code>client.participants.<a href="src/fern/participants/client.py#L38-L76">get_participants</a>(...) -> ParticipantsResponse</code></summary>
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

client.participants.get_participants()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**filter:** `typing.Optional[ParticipantsFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[PaginationFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[SortingTimestamps]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.participants.<a href="src/fern/participants/client.py#L78-L107">get_participant</a>(...) -> ParticipantResponse</code></summary>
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

client.participants.get_participant(
    id="d0b4a32e-a272-489e-b30a-cb17131457fc",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `IdAttribute` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.participants.<a href="src/fern/participants/client.py#L109-L160">withdraw_participant</a>(...) -> ParticipantResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.participants import ParticipantWithdrawRequestData, ParticipantWithdrawRequestDataType, ParticipantWithdrawRequestDataAttributes, ParticipantWithdrawRequestDataAttributesReason, ParticipantWithdrawRequestDataAttributesCourseIdentifier

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.participants.withdraw_participant(
    id="d0b4a32e-a272-489e-b30a-cb17131457fc",
    data=ParticipantWithdrawRequestData(
        type=ParticipantWithdrawRequestDataType.PARTICIPANT_WITHDRAW,
        attributes=ParticipantWithdrawRequestDataAttributes(
            reason=ParticipantWithdrawRequestDataAttributesReason.LEFT_TEACHING_PROFESSION,
            course_identifier=ParticipantWithdrawRequestDataAttributesCourseIdentifier.ECF_MENTOR,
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

**id:** `IdAttribute` 
    
</dd>
</dl>

<dl>
<dd>

**data:** `ParticipantWithdrawRequestData` — A participant withdrawal
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.participants.<a href="src/fern/participants/client.py#L162-L213">defer_participant</a>(...) -> ParticipantResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.participants import ParticipantDeferRequestData, ParticipantDeferRequestDataType, ParticipantDeferRequestDataAttributes, ParticipantDeferRequestDataAttributesReason, ParticipantDeferRequestDataAttributesCourseIdentifier

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.participants.defer_participant(
    id="d0b4a32e-a272-489e-b30a-cb17131457fc",
    data=ParticipantDeferRequestData(
        type=ParticipantDeferRequestDataType.PARTICIPANT_DEFER,
        attributes=ParticipantDeferRequestDataAttributes(
            reason=ParticipantDeferRequestDataAttributesReason.BEREAVEMENT,
            course_identifier=ParticipantDeferRequestDataAttributesCourseIdentifier.ECF_MENTOR,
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

**id:** `IdAttribute` 
    
</dd>
</dl>

<dl>
<dd>

**data:** `ParticipantDeferRequestData` — A participant deferral
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.participants.<a href="src/fern/participants/client.py#L215-L264">resume_participant</a>(...) -> ParticipantResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.participants import ParticipantResumeRequestData, ParticipantResumeRequestDataType, ParticipantResumeRequestDataAttributes, ParticipantResumeRequestDataAttributesCourseIdentifier

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.participants.resume_participant(
    id="d0b4a32e-a272-489e-b30a-cb17131457fc",
    data=ParticipantResumeRequestData(
        type=ParticipantResumeRequestDataType.PARTICIPANT_RESUME,
        attributes=ParticipantResumeRequestDataAttributes(
            course_identifier=ParticipantResumeRequestDataAttributesCourseIdentifier.ECF_MENTOR,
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

**id:** `IdAttribute` 
    
</dd>
</dl>

<dl>
<dd>

**data:** `ParticipantResumeRequestData` — A participant resumption
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.participants.<a href="src/fern/participants/client.py#L266-L317">change_schedule_participant</a>(...) -> ParticipantResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.participants import ParticipantChangeScheduleRequestData, ParticipantChangeScheduleRequestDataType, ParticipantChangeScheduleRequestDataAttributes, ParticipantChangeScheduleRequestDataAttributesScheduleIdentifier, ParticipantChangeScheduleRequestDataAttributesCourseIdentifier

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.participants.change_schedule_participant(
    id="d0b4a32e-a272-489e-b30a-cb17131457fc",
    data=ParticipantChangeScheduleRequestData(
        type=ParticipantChangeScheduleRequestDataType.PARTICIPANT_CHANGE_SCHEDULE,
        attributes=ParticipantChangeScheduleRequestDataAttributes(
            schedule_identifier=ParticipantChangeScheduleRequestDataAttributesScheduleIdentifier.ECF_STANDARD_JANUARY,
            course_identifier=ParticipantChangeScheduleRequestDataAttributesCourseIdentifier.ECF_MENTOR,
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

**id:** `IdAttribute` 
    
</dd>
</dl>

<dl>
<dd>

**data:** `ParticipantChangeScheduleRequestData` — The change schedule request for a participant
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Partnerships
<details><summary><code>client.partnerships.<a href="src/fern/partnerships/client.py#L36-L74">get_partnerships</a>(...) -> PartnershipsResponse</code></summary>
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

client.partnerships.get_partnerships()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**filter:** `typing.Optional[PartnershipsFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[PaginationFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[SortingTimestamps]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.partnerships.<a href="src/fern/partnerships/client.py#L76-L119">create_partnership</a>(...) -> PartnershipResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.partnerships import PartnershipCreateRequestData, PartnershipCreateRequestDataType, PartnershipCreateRequestDataAttributes

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.partnerships.create_partnership(
    data=PartnershipCreateRequestData(
        type=PartnershipCreateRequestDataType.PARTNERSHIP,
        attributes=PartnershipCreateRequestDataAttributes(
            cohort="2022",
            school_id="24b61d1c-ad95-4000-aee0-afbdd542294a",
            delivery_partner_id="db2fbf67-b7b7-454f-a1b7-0020411e2314",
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

**data:** `PartnershipCreateRequestData` — A partnership
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.partnerships.<a href="src/fern/partnerships/client.py#L121-L150">get_partnership</a>(...) -> PartnershipResponse</code></summary>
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

client.partnerships.get_partnership(
    id="d0b4a32e-a272-489e-b30a-cb17131457fc",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `IdAttribute` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.partnerships.<a href="src/fern/partnerships/client.py#L152-L200">update_partnership</a>(...) -> PartnershipResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.partnerships import PartnershipUpdateRequestData, PartnershipUpdateRequestDataType, PartnershipUpdateRequestDataAttributes

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.partnerships.update_partnership(
    id="d0b4a32e-a272-489e-b30a-cb17131457fc",
    data=PartnershipUpdateRequestData(
        type=PartnershipUpdateRequestDataType.PARTNERSHIP,
        attributes=PartnershipUpdateRequestDataAttributes(
            delivery_partner_id="db2fbf67-b7b7-454f-a1b7-0020411e2314",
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

**id:** `IdAttribute` 
    
</dd>
</dl>

<dl>
<dd>

**data:** `PartnershipUpdateRequestData` — A partnership update
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Schools
<details><summary><code>client.schools.<a href="src/fern/schools/client.py#L32-L68">get_schools</a>(...) -> SchoolsResponse</code></summary>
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

client.schools.get_schools()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**filter:** `typing.Optional[SchoolsFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[PaginationFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[SortingTimestamps]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.schools.<a href="src/fern/schools/client.py#L70-L105">get_school</a>(...) -> SchoolResponse</code></summary>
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

client.schools.get_school(
    id="d0b4a32e-a272-489e-b30a-cb17131457fc",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `IdAttribute` 
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[SchoolFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Statements
<details><summary><code>client.statements.<a href="src/fern/statements/client.py#L30-L63">get_statements</a>(...) -> StatementsResponse</code></summary>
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

client.statements.get_statements()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**filter:** `typing.Optional[StatementsFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[PaginationFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.statements.<a href="src/fern/statements/client.py#L65-L94">get_statement</a>(...) -> StatementResponse</code></summary>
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

client.statements.get_statement(
    id="d0b4a32e-a272-489e-b30a-cb17131457fc",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `IdAttribute` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Transfers
<details><summary><code>client.transfers.<a href="src/fern/transfers/client.py#L31-L67">get_transfers</a>(...) -> ParticipantsTransfersResponse</code></summary>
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

client.transfers.get_transfers()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**filter:** `typing.Optional[ParticipantsTransfersFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[PaginationFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[SortingTimestamps]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.transfers.<a href="src/fern/transfers/client.py#L69-L98">get_transfer</a>(...) -> ParticipantTransfersResponse</code></summary>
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

client.transfers.get_transfer(
    id="d0b4a32e-a272-489e-b30a-cb17131457fc",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `IdAttribute` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## UnfundedMentors
<details><summary><code>client.unfunded_mentors.<a href="src/fern/unfunded_mentors/client.py#L31-L69">get_unfunded_mentors</a>(...) -> UnfundedMentorsResponse</code></summary>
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

client.unfunded_mentors.get_unfunded_mentors()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**filter:** `typing.Optional[UnfundedMentorsFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[PaginationFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[SortingTimestamps]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.unfunded_mentors.<a href="src/fern/unfunded_mentors/client.py#L71-L100">get_unfunded_mentor</a>(...) -> UnfundedMentorResponse</code></summary>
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

client.unfunded_mentors.get_unfunded_mentor(
    id="d0b4a32e-a272-489e-b30a-cb17131457fc",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `IdAttribute` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

