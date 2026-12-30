# Reference
## SettlementService
<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L83-L121">adminupdatesettlement</a>(...) -> SettlementV1AdminUpdateSettlementResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement not found
   - PERMISSION_DENIED (403): missing settlements:manage scope
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.adminupdatesettlement(
    id="id",
    diplomacy="diplomacy",
)

```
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

**diplomacy:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L123-L158">deletesettlement</a>(...) -> SettlementV1DeleteSettlementResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement not found
   - PERMISSION_DENIED (403): missing settlements:manage scope
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.deletesettlement(
    settlement_id="settlement_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L160-L212">listimperialfavorlogs</a>(...) -> SettlementV1ListImperialFavorLogsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - PERMISSION_DENIED (403): missing settlements:manage scope
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.listimperialfavorlogs(
    settlement_id="settlement_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**next_token:** `typing.Optional[str]` — (OPTIONAL) 
    
</dd>
</dl>

<dl>
<dd>

**admin_id:** `typing.Optional[str]` — (OPTIONAL) Filter logs by the admin who performed the operation.
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` 

(OPTIONAL) Sort order. Format: "field [asc|desc]". Default: "created_at desc".
 Allowed fields: created_at, settlement_id, admin_id.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L214-L271">addimperialfavor</a>(...) -> SettlementV1AddImperialFavorResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement not found
   - INVALID_ARGUMENT (400): amount must be positive
   - PERMISSION_DENIED (403): missing settlements:manage scope
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.addimperialfavor(
    settlement_id_path_param="settlement_id",
    settlement_id="settlement_id",
    amount=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**amount:** `SettlementServiceAddImperialFavorRequestAmount` 
    
</dd>
</dl>

<dl>
<dd>

**reason:** `typing.Optional[str]` — (OPTIONAL) 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L273-L330">deductimperialfavor</a>(...) -> SettlementV1DeductImperialFavorResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement not found
   - INVALID_ARGUMENT (400): amount must be positive; insufficient favor balance
   - PERMISSION_DENIED (403): missing settlements:manage scope
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.deductimperialfavor(
    settlement_id_path_param="settlement_id",
    settlement_id="settlement_id",
    amount=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**amount:** `SettlementServiceDeductImperialFavorRequestAmount` 
    
</dd>
</dl>

<dl>
<dd>

**reason:** `typing.Optional[str]` — (OPTIONAL) 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L332-L380">addowner</a>(...) -> SettlementV1AddOwnerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement or member not found
   - PERMISSION_DENIED (403): missing settlements:manage scope
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.addowner(
    settlement_id_path_param="settlement_id",
    settlement_id="settlement_id",
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**settlement_id:** `str` 
    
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

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L382-L421">removeowner</a>(...) -> SettlementV1RemoveOwnerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement or member not found
   - FAILED_PRECONDITION (400): cannot revoke the last owner
   - PERMISSION_DENIED (403): missing settlements:manage scope
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.removeowner(
    settlement_id="settlement_id",
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id:** `str` 
    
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

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L423-L470">setrolesenabled</a>(...) -> SettlementV1SetRolesEnabledResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement not found
   - PERMISSION_DENIED (403): missing settlements:manage scope
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.setrolesenabled(
    settlement_id_path_param="settlement_id",
    settlement_id="settlement_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L472-L498">list</a>() -> SettlementV1ListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - INTERNAL (500): database failure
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

client.settlementservice.list()

```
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

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L500-L578">submit</a>(...) -> SettlementV1SubmitResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

On first call creates a new request; on subsequent calls upgrades an approved settlement.

 Errors:
   - INVALID_ARGUMENT (400): attachments is empty; invalid settlement type
   - ALREADY_EXISTS (409): settlement request is already pending
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): storage upload or database failure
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
from fern import FernApi, SettlementV1SubmitRequestType, SettlementV1Vector2, SettlementV1SubmitRequestSubmitAttachment

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.settlementservice.submit(
    type=SettlementV1SubmitRequestType.TYPE_UNSPECIFIED,
    name="name",
    description="description",
    diplomacy="diplomacy",
    coordinates=SettlementV1Vector2(),
    attachments=[
        SettlementV1SubmitRequestSubmitAttachment(
            url="url",
            description="description",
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

**type:** `SettlementV1SubmitRequestType` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**diplomacy:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**coordinates:** `SettlementV1Vector2` 
    
</dd>
</dl>

<dl>
<dd>

**attachments:** `typing.List[SettlementV1SubmitRequestSubmitAttachment]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L580-L614">acceptinvitation</a>(...) -> SettlementV1AcceptInvitationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): invitation not found
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.acceptinvitation(
    invitation_id="invitation_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**invitation_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L616-L650">rejectinvitation</a>(...) -> SettlementV1RejectInvitationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): invitation not found for authenticated user
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.rejectinvitation(
    invitation_id="invitation_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**invitation_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L652-L686">canceljoinrequest</a>(...) -> SettlementV1CancelJoinRequestResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): join request not found for the caller
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.canceljoinrequest(
    join_request_id="join_request_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**join_request_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L688-L718">listpending</a>() -> SettlementV1ListPendingResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.settlementservice.listpending()

```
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

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L720-L777">transferimperialfavor</a>(...) -> SettlementV1TransferImperialFavorResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - INVALID_ARGUMENT (400): amount <= 0 or missing fields
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): caller is not the leader of from_settlement_id
   - FAILED_PRECONDITION (412): insufficient imperial favor balance
   - INTERNAL (500): database failure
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

client.settlementservice.transferimperialfavor(
    from_settlement_id_path_param="from_settlement_id",
    from_settlement_id="from_settlement_id",
    to_settlement_id="to_settlement_id",
    amount=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**from_settlement_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**from_settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**to_settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**amount:** `SettlementServiceTransferImperialFavorRequestAmount` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L779-L810">get</a>(...) -> SettlementV1GetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement not found
   - INTERNAL (500): database failure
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

client.settlementservice.get(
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

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L812-L870">updatesettlement</a>(...) -> SettlementV1UpdateSettlementResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement not found
   - PERMISSION_DENIED (403): caller is not the settlement leader
   - INVALID_ARGUMENT (400): attachments is empty; invalid attachment url
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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
from fern import FernApi, SettlementV1UpdateSettlementRequestUpdateAttachment

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.settlementservice.updatesettlement(
    id="id",
    name="name",
    description="description",
    attachments=[
        SettlementV1UpdateSettlementRequestUpdateAttachment(
            url="url",
            description="description",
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

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**attachments:** `typing.List[SettlementV1UpdateSettlementRequestUpdateAttachment]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L872-L908">approve</a>(...) -> SettlementV1ApproveResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement request not found
   - FAILED_PRECONDITION (400): settlement request already approved
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.settlementservice.approve(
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

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L910-L947">reject</a>(...) -> SettlementV1RejectResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.settlementservice.reject(
    id="id",
    rejection_reason="rejection_reason",
)

```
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

**rejection_reason:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L949-L1000">updatecontactinfo</a>(...) -> SettlementV1UpdateContactInfoResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement not found
   - INVALID_ARGUMENT (400): contact info too long or contains forbidden characters
   - PERMISSION_DENIED (403): caller is not an owner
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.updatecontactinfo(
    settlement_id_path_param="settlement_id",
    settlement_id="settlement_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**contact_info:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1002-L1036">getinvitations</a>(...) -> SettlementV1GetInvitationsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - PERMISSION_DENIED (403): caller is not the settlement leader
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.getinvitations(
    settlement_id="settlement_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1038-L1086">invitemember</a>(...) -> SettlementV1InviteMemberResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - PERMISSION_DENIED (403): caller is not the settlement leader
   - ALREADY_EXISTS (409): user is already a member of the settlement
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.invitemember(
    settlement_id_path_param="settlement_id",
    settlement_id="settlement_id",
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**settlement_id:** `str` 
    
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

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1088-L1144">revokeinvitation</a>(...) -> SettlementV1RevokeInvitationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - PERMISSION_DENIED (403): caller is not the settlement leader
   - NOT_FOUND (404): invitation not found
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.revokeinvitation(
    settlement_id_path_param="settlement_id",
    invitation_id_path_param="invitation_id",
    settlement_id="settlement_id",
    invitation_id="invitation_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**invitation_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**invitation_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1146-L1180">listjoinrequests</a>(...) -> SettlementV1ListJoinRequestsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - PERMISSION_DENIED (403): caller lacks the review_join_request permission
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.listjoinrequests(
    settlement_id="settlement_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1182-L1227">createjoinrequest</a>(...) -> SettlementV1CreateJoinRequestResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement not found
   - ALREADY_EXISTS (409): caller already belongs to a settlement or already applied here
   - RESOURCE_EXHAUSTED (429): caller has reached the active join-request limit
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.createjoinrequest(
    settlement_id_path_param="settlement_id",
    settlement_id="settlement_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1229-L1268">approvejoinrequest</a>(...) -> SettlementV1ApproveJoinRequestResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): join request not found
   - ALREADY_EXISTS (409): applicant already joined another settlement
   - PERMISSION_DENIED (403): caller lacks the review_join_request permission
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.approvejoinrequest(
    settlement_id="settlement_id",
    join_request_id="join_request_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**join_request_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1270-L1308">rejectjoinrequest</a>(...) -> SettlementV1RejectJoinRequestResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): join request not found
   - PERMISSION_DENIED (403): caller lacks the review_join_request permission
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.rejectjoinrequest(
    settlement_id="settlement_id",
    join_request_id="join_request_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**join_request_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1310-L1347">removemember</a>(...) -> SettlementV1RemoveMemberResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): caller is neither the settlement leader nor a moderator
   - INTERNAL (500): database failure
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

client.settlementservice.removemember(
    settlement_id="settlement_id",
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id:** `str` 
    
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

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1349-L1411">assignrole</a>(...) -> SettlementV1AssignRoleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement, role, or member not found
   - FAILED_PRECONDITION (400): roles disabled; cannot assign the owner role
   - PERMISSION_DENIED (403): caller is not an owner
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.assignrole(
    settlement_id_path_param="settlement_id",
    user_id_path_param="user_id",
    settlement_id="settlement_id",
    user_id="user_id",
    role_id="role_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**user_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**role_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1413-L1454">unassignrole</a>(...) -> SettlementV1UnassignRoleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement or member not found
   - PERMISSION_DENIED (403): caller is not an owner
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.unassignrole(
    settlement_id="settlement_id",
    user_id="user_id",
    role_id="role_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**role_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1456-L1507">transferownership</a>(...) -> SettlementV1TransferOwnershipResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement or target member not found
   - PERMISSION_DENIED (403): caller is not an owner
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.transferownership(
    settlement_id_path_param="settlement_id",
    settlement_id="settlement_id",
    to_user_id="to_user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**to_user_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1509-L1564">createrole</a>(...) -> SettlementV1CreateRoleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement not found
   - FAILED_PRECONDITION (400): roles disabled; role limit reached
   - PERMISSION_DENIED (403): caller is not an owner
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.createrole(
    settlement_id_path_param="settlement_id",
    settlement_id="settlement_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**permissions:** `typing.Optional[typing.List[SettlementV1Permission]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1566-L1604">deleterole</a>(...) -> SettlementV1DeleteRoleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement or role not found
   - PERMISSION_DENIED (403): caller is not an owner
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.deleterole(
    settlement_id="settlement_id",
    role_id="role_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**role_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1606-L1671">updaterole</a>(...) -> SettlementV1UpdateRoleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement or role not found
   - FAILED_PRECONDITION (400): roles disabled
   - PERMISSION_DENIED (403): caller is not an owner
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.updaterole(
    settlement_id_path_param="settlement_id",
    role_id_path_param="role_id",
    settlement_id="settlement_id",
    role_id="role_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**role_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**role_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**permissions:** `typing.Optional[typing.List[SettlementV1Permission]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1673-L1721">addtagtosettlement</a>(...) -> SettlementV1AddTagToSettlementResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement or tag not found
   - ALREADY_EXISTS (409): settlement already has this tag
   - FAILED_PRECONDITION (400): tag is not active; too many tags limit reached
   - PERMISSION_DENIED (403): requires tags:manage privilege
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.addtagtosettlement(
    settlement_id_path_param="settlement_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**settlement_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**tag_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1723-L1761">removetagfromsettlement</a>(...) -> SettlementV1RemoveTagFromSettlementResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement or tag not found
   - PERMISSION_DENIED (403): requires tags:manage privilege
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.removetagfromsettlement(
    settlement_id="settlement_id",
    tag_id="tag_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**tag_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1763-L1798">leavesettlement</a>(...) -> SettlementV1LeaveSettlementResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): caller does not belong to a settlement
   - FAILED_PRECONDITION (400): caller is the last owner
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.leavesettlement(
    settlement_id="settlement_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1800-L1833">getbyuserid</a>(...) -> SettlementV1GetByUserIdResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): settlement not found for user
   - INTERNAL (500): database failure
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

client.settlementservice.getbyuserid(
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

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

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1835-L1869">getuserinvitations</a>(...) -> SettlementV1GetUserInvitationsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - PERMISSION_DENIED (403): user_id in request does not match authenticated user
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.getuserinvitations(
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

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

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1871-L1904">getmyjoinrequests</a>(...) -> SettlementV1GetMyJoinRequestsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementservice.getmyjoinrequests(
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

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

<details><summary><code>client.settlementservice.<a href="src/fern/settlementservice/client.py#L1906-L1939">verificationstatus</a>(...) -> SettlementV1VerificationStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): no settlement request found for user
   - INTERNAL (500): database failure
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

client.settlementservice.verificationstatus(
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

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

## DiscordService
<details><summary><code>client.discordservice.<a href="src/fern/discordservice/client.py#L31-L80">listimages</a>(...) -> DiscordV1ListImagesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists image attachments from a Discord channel.

 Aggregates messages until the requested number of images is collected.

 Errors:
   - INVALID_ARGUMENT (400): missing channel_id or invalid limit
   - INTERNAL (500): Discord API error or JSON decode failure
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

client.discordservice.listimages(
    channel_id="channel_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**channel_id:** `str` — Discord channel ID.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of images. Allowed range: [1, 100].
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Message ID to fetch before (for pagination).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.discordservice.<a href="src/fern/discordservice/client.py#L82-L133">listmessages</a>(...) -> DiscordV1ListMessagesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists messages from a Discord channel.

 Returns cleaned Markdown text, resolved emojis, and derived message type.

 Errors:
   - INVALID_ARGUMENT (400): missing channel_id or invalid limit
   - INTERNAL (500): Discord API error or JSON decode failure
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

client.discordservice.listmessages(
    channel_id="channel_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**channel_id:** `str` — Discord channel ID.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of messages. Allowed range: [1, 100].
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Message ID to fetch before (for pagination).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.discordservice.<a href="src/fern/discordservice/client.py#L135-L196">sendnews</a>(...) -> GoogleProtobufEmpty</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sends a news embed to the configured Discord webhook.

 Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): missing news:create scope
   - INVALID_ARGUMENT (400): missing required fields
   - INTERNAL (500): webhook request failed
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

client.discordservice.sendnews(
    title="title",
    content="content",
    news_url="news_url",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**title:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**content:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**news_url:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**preview_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**author:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## DonateService
<details><summary><code>client.donateservice.<a href="src/fern/donateservice/client.py#L58-L87">getmybalance</a>() -> DonateV1GetMyBalanceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Player: get the caller's current coin balance.

 Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.donateservice.getmybalance()

```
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

<details><summary><code>client.donateservice.<a href="src/fern/donateservice/client.py#L89-L120">listmypurchases</a>() -> DonateV1ListMyPurchasesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Player: list the caller's own purchases.

 Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.donateservice.listmypurchases()

```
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

<details><summary><code>client.donateservice.<a href="src/fern/donateservice/client.py#L122-L160">admingetplayerbalance</a>(...) -> DonateV1AdminGetPlayerBalanceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Admin: get a player's current coin balance.

 Returns 0 coins if the wallet does not exist yet.

 Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.donateservice.admingetplayerbalance(
    player_id="player_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**player_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.donateservice.<a href="src/fern/donateservice/client.py#L162-L221">addcoins</a>(...) -> DonateV1AddCoinsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Admin: manually credit coins to a player's wallet.

 Errors:
   - INVALID_ARGUMENT (400): amount must be positive
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.donateservice.addcoins(
    player_id_path_param="player_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**player_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**player_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**player_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**amount:** `typing.Optional[DonateServiceAddCoinsRequestAmount]` 
    
</dd>
</dl>

<dl>
<dd>

**reason:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.donateservice.<a href="src/fern/donateservice/client.py#L223-L276">deductcoins</a>(...) -> DonateV1DeductCoinsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Admin: manually deduct coins from a player's wallet.

 Errors:
   - INVALID_ARGUMENT (400): amount must be positive
   - NOT_FOUND (404): wallet not found
   - FAILED_PRECONDITION (412): insufficient funds
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.donateservice.deductcoins(
    player_id_path_param="player_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**player_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**player_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**amount:** `typing.Optional[DonateServiceDeductCoinsRequestAmount]` 
    
</dd>
</dl>

<dl>
<dd>

**reason:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.donateservice.<a href="src/fern/donateservice/client.py#L278-L314">adminlistpurchases</a>(...) -> DonateV1AdminListPurchasesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Admin: list all purchases for a player.

 Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.donateservice.adminlistpurchases(
    player_id="player_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**player_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.donateservice.<a href="src/fern/donateservice/client.py#L316-L352">listtransactions</a>(...) -> DonateV1ListTransactionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Admin: list all coin transactions for a player.

 Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.donateservice.listtransactions(
    player_id="player_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**player_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.donateservice.<a href="src/fern/donateservice/client.py#L354-L398">adminlistallpurchases</a>(...) -> DonateV1AdminListAllPurchasesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Admin: list every purchase across all players, cursor-paginated.

 Returns newest purchases first. Pass the returned next_page_token to fetch the next page.

 Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.donateservice.adminlistallpurchases()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[DonateServiceAdminListAllPurchasesRequestLimit]` 
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.donateservice.<a href="src/fern/donateservice/client.py#L400-L444">adminlistpendingpurchases</a>(...) -> DonateV1AdminListPendingPurchasesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Admin: list purchases that have not been marked as issued yet (pending manual delivery).

 Returns only active (non-refunded) purchases.

 Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.donateservice.adminlistpendingpurchases()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[DonateServiceAdminListPendingPurchasesRequestLimit]` 
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.donateservice.<a href="src/fern/donateservice/client.py#L446-L494">markpurchaseissued</a>(...) -> DonateV1MarkPurchaseIssuedResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Admin: mark a purchase as manually issued by the calling admin.

 Idempotent — calling on an already-issued purchase returns the existing record unchanged.

 Errors:
   - NOT_FOUND (404): purchase not found
   - FAILED_PRECONDITION (412): purchase is refunded
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.donateservice.markpurchaseissued(
    purchase_id_path_param="purchase_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**purchase_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**purchase_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.donateservice.<a href="src/fern/donateservice/client.py#L496-L545">refund</a>(...) -> DonateV1RefundResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Admin: refund a purchase — restores coins to the player's wallet.

 Errors:
   - NOT_FOUND (404): purchase not found
   - FAILED_PRECONDITION (412): already refunded
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.donateservice.refund(
    purchase_id_path_param="purchase_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**purchase_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**purchase_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**reason:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.donateservice.<a href="src/fern/donateservice/client.py#L547-L578">listshopitems</a>() -> DonateV1ListShopItemsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Player: list all available shop items.

 Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.donateservice.listshopitems()

```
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

<details><summary><code>client.donateservice.<a href="src/fern/donateservice/client.py#L580-L665">createshopitem</a>(...) -> DonateV1CreateShopItemResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Admin: create a new shop item.

 Errors:
   - INVALID_ARGUMENT (400): missing or invalid fields
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.donateservice.createshopitem()

```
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

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**image_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**price:** `typing.Optional[DonateV1CreateShopItemRequestPrice]` 
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**item_type:** `typing.Optional[DonateV1ItemType]` 
    
</dd>
</dl>

<dl>
<dd>

**entries:** `typing.Optional[typing.List[DonateV1KitEntry]]` 
    
</dd>
</dl>

<dl>
<dd>

**has_discount:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**discount_percent:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**privileges:** `typing.Optional[typing.List[DonateV1Privilege]]` 
    
</dd>
</dl>

<dl>
<dd>

**discount_starts_at:** `typing.Optional[GoogleProtobufTimestamp]` 
    
</dd>
</dl>

<dl>
<dd>

**discount_ends_at:** `typing.Optional[GoogleProtobufTimestamp]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.donateservice.<a href="src/fern/donateservice/client.py#L667-L764">updateshopitem</a>(...) -> DonateV1UpdateShopItemResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Admin: update an existing shop item.

 Errors:
   - INVALID_ARGUMENT (400): missing or invalid fields
   - NOT_FOUND (404): item not found
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.donateservice.updateshopitem(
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

**image_url:** `typing.Optional[str]` — Leave empty to keep the existing image.
    
</dd>
</dl>

<dl>
<dd>

**price:** `typing.Optional[DonateServiceUpdateShopItemRequestPrice]` 
    
</dd>
</dl>

<dl>
<dd>

**is_available:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**item_type:** `typing.Optional[DonateV1ItemType]` 
    
</dd>
</dl>

<dl>
<dd>

**entries:** `typing.Optional[typing.List[DonateV1KitEntry]]` 
    
</dd>
</dl>

<dl>
<dd>

**has_discount:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**discount_percent:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**privileges:** `typing.Optional[typing.List[DonateV1Privilege]]` 
    
</dd>
</dl>

<dl>
<dd>

**discount_starts_at:** `typing.Optional[GoogleProtobufTimestamp]` 
    
</dd>
</dl>

<dl>
<dd>

**discount_ends_at:** `typing.Optional[GoogleProtobufTimestamp]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.donateservice.<a href="src/fern/donateservice/client.py#L766-L803">deleteshopitem</a>(...) -> DonateV1DeleteShopItemResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Admin: delete a shop item.

 Errors:
   - NOT_FOUND (404): item not found
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.donateservice.deleteshopitem(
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

<details><summary><code>client.donateservice.<a href="src/fern/donateservice/client.py#L805-L848">buyitem</a>(...) -> DonateV1BuyItemResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Player: purchase a shop item using coins.

 Errors:
   - NOT_FOUND (404): item not found or unavailable
   - FAILED_PRECONDITION (412): insufficient coins
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.donateservice.buyitem(
    item_id_path_param="item_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**item_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**item_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.donateservice.<a href="src/fern/donateservice/client.py#L850-L890">listwallets</a>(...) -> DonateV1ListWalletsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Admin: list all player wallets sorted by coins descending, cursor-paginated.

 Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.donateservice.listwallets()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page_token:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[DonateServiceListWalletsRequestLimit]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## HungerGamesService
<details><summary><code>client.hungergamesservice.<a href="src/fern/hungergamesservice/client.py#L38-L71">listleaderboard</a>(...) -> HungergamesV1ListLeaderboardResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the current season leaderboard sorted by ELO descending.

 Errors:
   - INTERNAL (500): database failure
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

client.hungergamesservice.listleaderboard()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of entries. Defaults to 25.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hungergamesservice.<a href="src/fern/hungergamesservice/client.py#L73-L121">recordmatch</a>(...) -> HungergamesV1RecordMatchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Records a match result and recalculates ELO for all participants.

 Requires an active season.

 Errors:
   - INVALID_ARGUMENT (400): fewer than 2 players, duplicate places, or no active season
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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
from fern import FernApi, HungergamesV1PlayerMatchResult

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.hungergamesservice.recordmatch(
    players=[
        HungergamesV1PlayerMatchResult(
            player_id="player_id",
            player_name="player_name",
            place=1,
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

**players:** `typing.List[HungergamesV1PlayerMatchResult]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hungergamesservice.<a href="src/fern/hungergamesservice/client.py#L123-L160">createseason</a>(...) -> HungergamesV1CreateSeasonResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new season. Fails if a season is already active.

 Errors:
   - ALREADY_EXISTS (409): active season already exists
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.hungergamesservice.createseason(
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

**request:** `HungergamesV1CreateSeasonRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hungergamesservice.<a href="src/fern/hungergamesservice/client.py#L162-L202">resetseason</a>(...) -> HungergamesV1ResetSeasonResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Distributes season rewards to top-N players and closes the current season.

 Archives the leaderboard. Does NOT create a new season.

 Errors:
   - NOT_FOUND (404): no active season
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.hungergamesservice.resetseason()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**rewards:** `typing.Optional[typing.List[HungergamesV1SeasonReward]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hungergamesservice.<a href="src/fern/hungergamesservice/client.py#L204-L244">listseasons</a>(...) -> HungergamesV1ListSeasonsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a paginated list of all seasons, newest first.

 Errors:
   - INTERNAL (500): database failure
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

client.hungergamesservice.listseasons()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**next:** `typing.Optional[str]` — Cursor from a previous response for pagination.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of seasons. Defaults to 20.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hungergamesservice.<a href="src/fern/hungergamesservice/client.py#L246-L281">getseasonleaderboard</a>(...) -> HungergamesV1GetSeasonLeaderboardResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the top 10 archived results for a specific past season.

 Errors:
   - NOT_FOUND (404): season not found
   - INTERNAL (500): database failure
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

client.hungergamesservice.getseasonleaderboard(
    season_id="season_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**season_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hungergamesservice.<a href="src/fern/hungergamesservice/client.py#L283-L324">getplayerstats</a>(...) -> HungergamesV1GetPlayerStatsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a player's stats for a specific season.

 For an active season returns current live stats (rank = 0).
 For a completed season returns the archived result including rank and reward.

 Errors:
   - NOT_FOUND (404): season or player stats not found
   - INTERNAL (500): database failure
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

client.hungergamesservice.getplayerstats(
    season_id="season_id",
    player_id="player_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**season_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**player_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ImperialPointService
<details><summary><code>client.imperialpointservice.<a href="src/fern/imperialpointservice/client.py#L34-L64">listpoints</a>() -> ImperialpointV1ListPointsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all imperial points.

 Errors:
   - INTERNAL (500): database failure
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

client.imperialpointservice.listpoints()

```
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

<details><summary><code>client.imperialpointservice.<a href="src/fern/imperialpointservice/client.py#L66-L121">createpoint</a>(...) -> ImperialpointV1ImperialPoint</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new imperial point. Requires imperialpoint:write scope.

 Errors:
   - INVALID_ARGUMENT (400): missing name
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): requires imperialpoint:write scope
   - INTERNAL (500): database failure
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

client.imperialpointservice.createpoint(
    name="name",
)

```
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

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**bi_rate_per_hour:** `typing.Optional[ImperialpointV1CreatePointRequestBiRatePerHour]` 
    
</dd>
</dl>

<dl>
<dd>

**tree_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.imperialpointservice.<a href="src/fern/imperialpointservice/client.py#L123-L158">getpoint</a>(...) -> ImperialpointV1ImperialPoint</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get an imperial point by ID.

 Errors:
   - NOT_FOUND (404): point not found
   - INTERNAL (500): database failure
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

client.imperialpointservice.getpoint(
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

<details><summary><code>client.imperialpointservice.<a href="src/fern/imperialpointservice/client.py#L160-L220">updatepoint</a>(...) -> ImperialpointV1ImperialPoint</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an imperial point config (name, description, bi_rate, tree_id).
 Requires imperialpoint:write scope.

 Errors:
   - NOT_FOUND (404): point not found
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): requires imperialpoint:write scope
   - INTERNAL (500): database failure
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

client.imperialpointservice.updatepoint(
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

**bi_rate_per_hour:** `typing.Optional[ImperialPointServiceUpdatePointRequestBiRatePerHour]` 
    
</dd>
</dl>

<dl>
<dd>

**tree_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.imperialpointservice.<a href="src/fern/imperialpointservice/client.py#L222-L265">releasecontrol</a>(...) -> ImperialpointV1ImperialPoint</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Release control of an imperial point. Rolls back the last purchased node.
 Requires imperialpoint:write scope.

 Errors:
   - NOT_FOUND (404): point not found
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): requires imperialpoint:write scope
   - INTERNAL (500): database failure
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

client.imperialpointservice.releasecontrol(
    point_id_path_param="point_id",
    point_id="point_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**point_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**point_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.imperialpointservice.<a href="src/fern/imperialpointservice/client.py#L267-L329">setcontrol</a>(...) -> ImperialpointV1ImperialPoint</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Set which settlement controls an imperial point.
 If the point was previously controlled by the opposite side, the last
 purchased node in the point's tree is rolled back (no БИ refund).
 Requires imperialpoint:write scope.

 Errors:
   - NOT_FOUND (404): point or settlement not found
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): requires imperialpoint:write scope
   - FAILED_PRECONDITION (412): side already controls 2 points
   - INTERNAL (500): database failure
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

client.imperialpointservice.setcontrol(
    point_id_path_param="point_id",
    point_id="point_id",
    settlement_id="settlement_id",
    side="side",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**point_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**point_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**side:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## TrademarketService
<details><summary><code>client.trademarketservice.<a href="src/fern/trademarketservice/client.py#L29-L58">create</a>(...) -> TrademarketV1CreateResponse</code></summary>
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

client.trademarketservice.create(
    name="name",
)

```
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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## KitDefService
<details><summary><code>client.kitdefservice.<a href="src/fern/kitdefservice/client.py#L30-L60">listkits</a>() -> KitdefV1ListKitsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all kits in one response — attr_snapshot is not exposed.

 Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): missing kit:edit scope
   - INTERNAL (500): database failure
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

client.kitdefservice.listkits()

```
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

<details><summary><code>client.kitdefservice.<a href="src/fern/kitdefservice/client.py#L62-L106">renamekit</a>(...) -> KitdefV1RenameKitResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

NotFound when the kit was never captured by the game — vsservice does not
 insert. Only the title changes; code/items/created_at stay the game's.

 Errors:
   - INVALID_ARGUMENT (400): empty code or title
   - NOT_FOUND (404): kit was never captured
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): missing kit:edit scope
   - INTERNAL (500): database failure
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

client.kitdefservice.renamekit(
    code="code",
    title="title",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**code:** `str` — Upsert key of the kit to rename.
    
</dd>
</dl>

<dl>
<dd>

**title:** `str` — New display title.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## KitService
<details><summary><code>client.kitservice.<a href="src/fern/kitservice/client.py#L31-L61">getavailablekits</a>() -> KitV1GetAvailableKitsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all available kits that can be assigned to users.

 Errors:
   - INTERNAL (500): database failure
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

client.kitservice.getavailablekits()

```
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

<details><summary><code>client.kitservice.<a href="src/fern/kitservice/client.py#L63-L118">assignkittouser</a>(...) -> KitV1AssignKitToUserResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Assign a specific kit to a user. Requires admin privileges.

 Errors:
   - INVALID_ARGUMENT (400): missing required fields or invalid timestamps
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.kitservice.assignkittouser(
    kit_name_path_param="kit_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**kit_name_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**user_game_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**kit_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.kitservice.<a href="src/fern/kitservice/client.py#L120-L156">listuserassignments</a>(...) -> KitV1ListUserAssignmentsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all kit assignments for a specific user. Caller must match user_id.

 Errors:
   - PERMISSION_DENIED (403): cannot list assignments for another user
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.kitservice.listuserassignments(
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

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

## LeaderboardService
<details><summary><code>client.leaderboardservice.<a href="src/fern/leaderboardservice/client.py#L29-L75">listentries</a>(...) -> LeaderboardV1LeaderboardResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List leaderboard entries sorted by the specified filter.

 Defaults to 25 entries if limit is not specified.

 Errors:
   - INVALID_ARGUMENT (400): unknown filter value
   - INTERNAL (500): database failure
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
from fern import FernApi, LeaderboardV1LeaderboardRequestLeaderboardFilter

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.leaderboardservice.listentries(
    filter=LeaderboardV1LeaderboardRequestLeaderboardFilter.LEADERBOARD_FILTER_DEATHS,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**filter:** `LeaderboardV1LeaderboardRequestLeaderboardFilter` — Leaderboard filter. Service will return entries sorted by provided filter.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 

The maximum number of entries to return.
 If unspecified, 25 entry will be returned.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## MailService
<details><summary><code>client.mailservice.<a href="src/fern/mailservice/client.py#L38-L68">listmail</a>() -> MailV1ListMailResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns targeted mails (recipient == caller) and broadcasts. State is
 derived: no claim row → UNREAD; revoked/expired computed at read.

 Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.mailservice.listmail()

```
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

<details><summary><code>client.mailservice.<a href="src/fern/mailservice/client.py#L70-L112">claim</a>(...) -> MailV1ClaimResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The claimed row is written before physical delivery (VintageAPI grants by
 reading Mongo). Not claimable when the mail has no attachments, is expired,
 or was revoked before the claim.

 Errors:
   - NOT_FOUND (404): mail does not exist or is not addressed to the caller
   - FAILED_PRECONDITION (412): nothing to claim, expired, or revoked
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.mailservice.claim(
    mail_id_path_param="mail_id",
    mail_id="mail_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**mail_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**mail_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mailservice.<a href="src/fern/mailservice/client.py#L114-L151">markread</a>(...) -> MailV1MarkReadResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): mail does not exist or is not addressed to the caller
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.mailservice.markread(
    mail_id_path_param="mail_id",
    mail_id="mail_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**mail_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**mail_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mailservice.<a href="src/fern/mailservice/client.py#L153-L194">revokemail</a>(...) -> MailV1RevokeMailResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the revoked flag on the document (not on claims). Non-claimers lose
 access (status revoked at read); already-claimed grants are NOT rolled back.

 Errors:
   - NOT_FOUND (404): mail not found
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.mailservice.revokemail(
    mail_id_path_param="mail_id",
    mail_id="mail_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**mail_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**mail_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mailservice.<a href="src/fern/mailservice/client.py#L196-L229">claimall</a>(...) -> MailV1ClaimAllResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.mailservice.claimall(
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

**request:** `MailV1ClaimAllRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mailservice.<a href="src/fern/mailservice/client.py#L231-L305">composemail</a>(...) -> MailV1ComposeMailResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Broadcast creates ONE document with recipient "broadcast"; there is no
 fan-out (per-player claim rows are created lazily on read/claim). An empty
 attachments list is a pure notification. Optional idempotency_key makes the
 call retry-safe: the same key returns the same mail.

 Errors:
   - INVALID_ARGUMENT (400): missing recipient, empty title/body, or bad attachment
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.mailservice.composemail(
    title="title",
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

**title:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**body:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**attachments:** `typing.Optional[typing.List[MailV1Attachment]]` 
    
</dd>
</dl>

<dl>
<dd>

**expires_at:** `typing.Optional[GoogleProtobufTimestamp]` 

nil = never expires; if set, must be in the future.
timestamp.gt_now = true
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `typing.Optional[str]` — Optional. Repeat with the same key to get the same mail; empty = always new.
    
</dd>
</dl>

<dl>
<dd>

**broadcast:** `typing.Optional[bool]` 
    
</dd>
</dl>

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

<details><summary><code>client.mailservice.<a href="src/fern/mailservice/client.py#L307-L388">composekitmail</a>(...) -> MailV1ComposeKitMailResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The kit is expanded at compose time into item attachments (game_code +
 type + quantity + attr_snapshot carried through as-is); the kit reference
 itself is never stored on the mail. A kit that was never captured is
 NOT_FOUND; a captured-but-empty kit is FAILED_PRECONDITION (an empty kit is
 treated as missing — a claimless kit-mail is never created). Optional
 idempotency_key makes the call retry-safe: the same key returns the same
 mail.

 Errors:
   - INVALID_ARGUMENT (400): missing recipient, empty kit_id/title/body
   - NOT_FOUND (404): kit was never captured
   - FAILED_PRECONDITION (412): kit is empty (nothing to grant)
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.mailservice.composekitmail(
    kit_id="kit_id",
    title="title",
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

**kit_id:** `str` — Code of a captured kit; expanded into item attachments at compose time.
    
</dd>
</dl>

<dl>
<dd>

**title:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**body:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**expires_at:** `typing.Optional[GoogleProtobufTimestamp]` 

nil = never expires; if set, must be in the future.
timestamp.gt_now = true
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `typing.Optional[str]` — Optional. Repeat with the same key to get the same mail; empty = always new.
    
</dd>
</dl>

<dl>
<dd>

**broadcast:** `typing.Optional[bool]` 
    
</dd>
</dl>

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

## MediaService
<details><summary><code>client.mediaservice.<a href="src/fern/mediaservice/client.py#L30-L84">createuploadurls</a>(...) -> MediaV1CreateUploadUrlsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns N presigned POST targets for uploading images.

 The required scope depends on the purpose (see the server-side per-purpose config).

 Errors:
   - INVALID_ARGUMENT (400): unknown purpose, count out of [1,20], or unsupported content_type
   - UNAUTHENTICATED (401)
   - PERMISSION_DENIED (403)
   - INTERNAL (500)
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
from fern import FernApi, MediaV1UploadPurpose

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.mediaservice.createuploadurls(
    purpose=MediaV1UploadPurpose.UPLOAD_PURPOSE_UNSPECIFIED,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**purpose:** `MediaV1UploadPurpose` — Must be a defined purpose other than UNSPECIFIED.
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[int]` — Number of presigned targets to issue. Allowed range: [1, 20].
    
</dd>
</dl>

<dl>
<dd>

**content_type:** `typing.Optional[str]` 

Optional. MIME type of the uploaded file; must be in the list allowed for
 the purpose. Empty → any image/* is allowed and the object gets a .webp extension.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## NewsService
<details><summary><code>client.newsservice.<a href="src/fern/newsservice/client.py#L32-L83">listnews</a>(...) -> NewsV1ListNewsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List news with pagination.

 Default page size is 15, maximum is 50.

 Errors:
   - INTERNAL (500): database failure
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

client.newsservice.listnews()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page_size:** `typing.Optional[int]` 

The maximum number of news to return. The service may return fewer than
 this value.
 If unspecified, at most 15 news will be returned.
 The maximum value is 50; values above 50 will be coerced to 50.
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` 

A page token, received from a previous `ListBooks` call.
 Provide this to retrieve the subsequent page.

 When paginating, all other parameters provided to `ListBooks` must match
 the call that provided the page token.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.newsservice.<a href="src/fern/newsservice/client.py#L85-L132">createnews</a>(...) -> NewsV1News</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a news entry. Requires admin privileges.

 Preview image is stored as WebP. Broadcasts a notification to all users.

 Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): storage or database failure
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

client.newsservice.createnews()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**title:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**content:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**preview:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.newsservice.<a href="src/fern/newsservice/client.py#L134-L168">getnews</a>(...) -> NewsV1News</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a specific news entry by ID.

 Errors:
   - NOT_FOUND (404): news not found
   - INTERNAL (500): database failure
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

client.newsservice.getnews(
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

**id:** `str` — The unique identifier of the news item to retrieve.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.newsservice.<a href="src/fern/newsservice/client.py#L170-L206">deletenews</a>(...) -> GoogleProtobufEmpty</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a news entry by ID. Requires admin privileges.

 Errors:
   - NOT_FOUND (404): news not found
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.newsservice.deletenews(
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

**id:** `str` — The unique identifier of the news item to delete.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.newsservice.<a href="src/fern/newsservice/client.py#L208-L246">marknewsviewed</a>(...) -> NewsV1MarkNewsViewedResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Mark a news item as viewed by the authenticated user. Increments view count once per user.
 Returns the updated view count.

 Errors:
   - NOT_FOUND (404): news not found
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.newsservice.marknewsviewed(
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

**id:** `str` — The unique identifier of the news item.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## NotificationService
<details><summary><code>client.notificationservice.<a href="src/fern/notificationservice/client.py#L27-L81">listnotifications</a>(...) -> NotificationV1ListNotificationsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists notifications for the authenticated user with pagination.

 Default page size is 15, maximum is 15.
 Supports order_by: "created_at" or "state" with optional " asc"/" desc" suffix.

 Errors:
   - NOT_FOUND (404): no notifications found for user
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.notificationservice.listnotifications()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page_size:** `typing.Optional[int]` 

The maximum number of notifications to return. The service may return fewer
 than this value. If unspecified, at most 15 notifications will be returned.
 The maximum value is 15; values above 15 will be coerced to 15.
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — A token identifying a page of results the server should return.
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` 

The field to sort by, followed by direction (e.g., "created_at desc" or "state asc").
 Supported fields: "created_at", "state". If unspecified, defaults to "created_at desc".
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.notificationservice.<a href="src/fern/notificationservice/client.py#L83-L119">markasread</a>(...) -> GoogleProtobufEmpty</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Mark a notification as read.

 Errors:
   - INVALID_ARGUMENT (400): invalid notification ID format
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.notificationservice.markasread(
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

The identifier of the notification to mark as read.
 Required.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ProgressionService
<details><summary><code>client.progressionservice.<a href="src/fern/progressionservice/client.py#L35-L75">getpointprogress</a>(...) -> ProgressionV1TalentProgress</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a point's progression for a specific side (east/west).

 Errors:
   - INTERNAL (500): database failure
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

client.progressionservice.getpointprogress(
    point_id="point_id",
    side="side",
    tree_id="tree_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**point_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**side:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**tree_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.progressionservice.<a href="src/fern/progressionservice/client.py#L77-L158">purchasepointnode</a>(...) -> ProgressionV1TalentProgress</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Purchase a node in a key point's talent tree.
 Caller must be the leader of the settlement that controls the point.

 Errors:
   - NOT_FOUND (404): point, tree, or node not found
   - INVALID_ARGUMENT (400): node already purchased or parent not purchased
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): caller's settlement does not control this point
   - FAILED_PRECONDITION (412): insufficient imperial favor
   - INTERNAL (500): database failure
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

client.progressionservice.purchasepointnode(
    point_id_path_param="point_id",
    side="side",
    tree_id_path_param="tree_id",
    node_id_path_param="node_id",
    point_id="point_id",
    tree_id="tree_id",
    node_id="node_id",
    settlement_id="settlement_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**point_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**side:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**tree_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**node_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**point_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**tree_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**node_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.progressionservice.<a href="src/fern/progressionservice/client.py#L160-L190">listpresets</a>() -> ProgressionV1ListPresetsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all presets.

 Errors:
   - INTERNAL (500): database failure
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

client.progressionservice.listpresets()

```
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

<details><summary><code>client.progressionservice.<a href="src/fern/progressionservice/client.py#L192-L236">createpreset</a>(...) -> ProgressionV1TalentPreset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a settlement preset (a named collection of tree IDs available to settlements).
 Requires progression:write scope.

 Errors:
   - INVALID_ARGUMENT (400): missing required fields
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): requires progression:write scope
   - INTERNAL (500): database failure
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

client.progressionservice.createpreset(
    name="name",
)

```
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

**tree_ids:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.progressionservice.<a href="src/fern/progressionservice/client.py#L238-L273">getpreset</a>(...) -> ProgressionV1TalentPreset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a preset by ID.

 Errors:
   - NOT_FOUND (404): preset not found
   - INTERNAL (500): database failure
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

client.progressionservice.getpreset(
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

<details><summary><code>client.progressionservice.<a href="src/fern/progressionservice/client.py#L275-L321">updatepreset</a>(...) -> ProgressionV1TalentPreset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a settlement preset. Requires progression:write scope.

 Errors:
   - NOT_FOUND (404): preset not found
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): requires progression:write scope
   - INTERNAL (500): database failure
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

client.progressionservice.updatepreset(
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

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**tree_ids:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.progressionservice.<a href="src/fern/progressionservice/client.py#L323-L360">getsettlementprogress</a>(...) -> ProgressionV1TalentProgress</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a settlement's progress on a specific tree.

 Errors:
   - INTERNAL (500): database failure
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

client.progressionservice.getsettlementprogress(
    settlement_id="settlement_id",
    tree_id="tree_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**tree_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.progressionservice.<a href="src/fern/progressionservice/client.py#L362-L433">purchasesettlementnode</a>(...) -> ProgressionV1TalentProgress</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Purchase a node in a settlement's talent tree.
 Caller must be the leader of settlement_id.

 Errors:
   - NOT_FOUND (404): tree or node not found
   - INVALID_ARGUMENT (400): node already purchased or parent not purchased
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): caller is not the leader of the settlement
   - FAILED_PRECONDITION (412): insufficient imperial favor
   - INTERNAL (500): database failure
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

client.progressionservice.purchasesettlementnode(
    settlement_id_path_param="settlement_id",
    tree_id_path_param="tree_id",
    node_id_path_param="node_id",
    settlement_id="settlement_id",
    tree_id="tree_id",
    node_id="node_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**settlement_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**tree_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**node_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**settlement_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**tree_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**node_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.progressionservice.<a href="src/fern/progressionservice/client.py#L435-L463">listtrees</a>() -> ProgressionV1ListTreesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all talent trees.

 Errors:
   - INTERNAL (500): database failure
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

client.progressionservice.listtrees()

```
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

<details><summary><code>client.progressionservice.<a href="src/fern/progressionservice/client.py#L465-L516">createtree</a>(...) -> ProgressionV1TalentTree</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new talent tree template. Requires progression:write scope.

 Errors:
   - INVALID_ARGUMENT (400): missing required fields
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): requires progression:write scope
   - INTERNAL (500): database failure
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

client.progressionservice.createtree(
    name="name",
)

```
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

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**nodes:** `typing.Optional[typing.List[ProgressionV1TalentNode]]` 
    
</dd>
</dl>

<dl>
<dd>

**edges:** `typing.Optional[typing.List[ProgressionV1TalentEdge]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.progressionservice.<a href="src/fern/progressionservice/client.py#L518-L552">gettree</a>(...) -> ProgressionV1TalentTree</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a talent tree by ID.

 Errors:
   - NOT_FOUND (404): tree not found
   - INVALID_ARGUMENT (400): invalid id format
   - INTERNAL (500): database failure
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

client.progressionservice.gettree(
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

<details><summary><code>client.progressionservice.<a href="src/fern/progressionservice/client.py#L554-L608">updatetree</a>(...) -> ProgressionV1TalentTree</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an existing talent tree template. Requires progression:write scope.

 Errors:
   - NOT_FOUND (404): tree not found
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): requires progression:write scope
   - INTERNAL (500): database failure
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

client.progressionservice.updatetree(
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

**nodes:** `typing.Optional[typing.List[ProgressionV1TalentNode]]` 
    
</dd>
</dl>

<dl>
<dd>

**edges:** `typing.Optional[typing.List[ProgressionV1TalentEdge]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ReferralService
<details><summary><code>client.referralservice.<a href="src/fern/referralservice/client.py#L31-L62">getmyreferralcode</a>() -> ReferralV1GetMyReferralCodeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the current player's referral code, generating one on first call.

 Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.referralservice.getmyreferralcode()

```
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

<details><summary><code>client.referralservice.<a href="src/fern/referralservice/client.py#L64-L95">getmyreferralstats</a>() -> ReferralV1GetMyReferralStatsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get referral stats for the current player (how many people they referred, coins earned).

 Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.referralservice.getmyreferralstats()

```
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

<details><summary><code>client.referralservice.<a href="src/fern/referralservice/client.py#L97-L134">usereferralcode</a>(...) -> GoogleProtobufEmpty</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Apply a referral code to the current player.

 Called once after first login; the frontend extracts the code from a ?ref= URL parameter.

 Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - NOT_FOUND (404): code does not exist
   - FAILED_PRECONDITION (409): code already used by this player, or attempting to use own code
   - INTERNAL (500): database failure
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

client.referralservice.usereferralcode()

```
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

## RuleService
<details><summary><code>client.ruleservice.<a href="src/fern/ruleservice/client.py#L32-L67">createquestion</a>(...) -> RulesV1CreateQuestionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new rule question. Requires admin privileges.

 Errors:
   - INVALID_ARGUMENT (400): question is empty
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.ruleservice.createquestion()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**question:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ruleservice.<a href="src/fern/ruleservice/client.py#L69-L106">deletequestion</a>(...) -> RulesV1DeleteQuestionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a rule question by ID. Requires admin privileges.

 Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - NOT_FOUND (404): question not found
   - INTERNAL (500): database failure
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

client.ruleservice.deletequestion(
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

<details><summary><code>client.ruleservice.<a href="src/fern/ruleservice/client.py#L108-L143">getrandomquestions</a>(...) -> RulesV1GetRandomQuestionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns random questions about server rules.

 Defaults to 5 questions if count is not specified.

 Errors:
   - INTERNAL (500): database failure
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

client.ruleservice.getrandomquestions()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**count:** `typing.Optional[int]` — Count of questions to return, if not specified, returns 5 questions
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ruleservice.<a href="src/fern/ruleservice/client.py#L145-L175">listquestions</a>() -> RulesV1ListQuestionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all rule questions. Requires admin privileges.

 Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.ruleservice.listquestions()

```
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

## ServerInfoService
<details><summary><code>client.serverinfoservice.<a href="src/fern/serverinfoservice/client.py#L27-L57">totalonline</a>() -> ServerinfoV1TotalOnlineResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the current and maximum player online counts.

 Errors:
   - INTERNAL (500): database failure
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

client.serverinfoservice.totalonline()

```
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

<details><summary><code>client.serverinfoservice.<a href="src/fern/serverinfoservice/client.py#L59-L87">worldtime</a>() -> ServerinfoV1WorldTimeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the current in-game world time.

 Errors:
   - INTERNAL (500): database failure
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

client.serverinfoservice.worldtime()

```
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

## SettlementTagService
<details><summary><code>client.settlementtagservice.<a href="src/fern/settlementtagservice/client.py#L33-L61">gettags</a>() -> SettlementV1GetTagsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all tags.

 Errors:
   - INTERNAL (500): database failure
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

client.settlementtagservice.gettags()

```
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

<details><summary><code>client.settlementtagservice.<a href="src/fern/settlementtagservice/client.py#L63-L118">createtag</a>(...) -> SettlementV1SettlementTag</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new tag. Requires tags:create privilege.

 Errors:
   - INVALID_ARGUMENT (400): invalid tag fields (name, description, or color)
   - PERMISSION_DENIED (403): requires tags:create privilege
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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
from fern import FernApi, GoogleTypeColor

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.settlementtagservice.createtag(
    name="name",
    color=GoogleTypeColor(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `SettlementV1SettlementTag` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementtagservice.<a href="src/fern/settlementtagservice/client.py#L120-L156">gettag</a>(...) -> SettlementV1SettlementTag</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a tag by ID.

 Errors:
   - NOT_FOUND (404): tag not found
   - INVALID_ARGUMENT (400): invalid tag_id format
   - INTERNAL (500): database failure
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

client.settlementtagservice.gettag(
    tag_id="tag_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tag_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementtagservice.<a href="src/fern/settlementtagservice/client.py#L158-L194">deletetag</a>(...) -> GoogleProtobufEmpty</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Soft-delete a tag by ID. Requires tags:delete privilege.

 Errors:
   - NOT_FOUND (404): tag not found
   - INVALID_ARGUMENT (400): invalid tag_id format
   - PERMISSION_DENIED (403): requires tags:delete privilege
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.settlementtagservice.deletetag(
    tag_id="tag_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tag_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settlementtagservice.<a href="src/fern/settlementtagservice/client.py#L196-L230">gettagsbyids</a>(...) -> SettlementV1GetTagsByIdsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get multiple tags by their IDs in a single batch request.

 Errors:
   - INTERNAL (500): database failure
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

client.settlementtagservice.gettagsbyids(
    tag_ids=[
        "tag_ids"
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

**tag_ids:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## StatsService
<details><summary><code>client.statsservice.<a href="src/fern/statsservice/client.py#L29-L70">getonlinestats</a>(...) -> StatsV1OnlineStatsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns online stats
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
from fern import FernApi, StatsV1OnlineStatsRequestStatsFilter

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.statsservice.getonlinestats(
    filter=StatsV1OnlineStatsRequestStatsFilter.UNSPECIFIED,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**filter:** `StatsV1OnlineStatsRequestStatsFilter` — Stats filter. Service will return count sorted by provided filter.
    
</dd>
</dl>

<dl>
<dd>

**started_at:** `typing.Optional[StatsServiceGetOnlineStatsRequestStartedAt]` — Start time for filtering
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.statsservice.<a href="src/fern/statsservice/client.py#L72-L103">getplayerstats</a>(...) -> StatsV1PlayerStatsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns player stats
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

client.statsservice.getplayerstats(
    name="name",
)

```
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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## VerificationService
<details><summary><code>client.verificationservice.<a href="src/fern/verificationservice/client.py#L35-L70">verifystatusbyname</a>(...) -> VerificationV1VerifyStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get verification status for a user by in-game name.

 Errors:
   - NOT_FOUND (404): user with given game name not found
   - INTERNAL (500): database failure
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

client.verificationservice.verifystatusbyname(
    user_game_name="user_game_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_game_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.verificationservice.<a href="src/fern/verificationservice/client.py#L72-L107">verificationstatus</a>(...) -> VerificationV1VerifyStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get verification status for a user by ID.

 Errors:
   - NOT_FOUND (404): verification request not found
   - INTERNAL (500): database failure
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

client.verificationservice.verificationstatus(
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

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

<details><summary><code>client.verificationservice.<a href="src/fern/verificationservice/client.py#L109-L169">submit</a>(...) -> VerificationV1SubmitResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Submit a verification request for the authenticated user.

 If a previous request exists and is re-submittable, it will be updated.

 Errors:
   - FAILED_PRECONDITION (400): verification is pending or already approved/verified
   - ALREADY_EXISTS (409): user is already verified
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database or SSO failure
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
from fern import FernApi, VerificationV1Answer

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.verificationservice.submit(
    user_name="user_name",
    user_game_name="user_game_name",
    contacts="contacts",
    answers=[
        VerificationV1Answer()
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

**user_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**user_game_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**contacts:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**answers:** `typing.List[VerificationV1Answer]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.verificationservice.<a href="src/fern/verificationservice/client.py#L171-L203">details</a>() -> VerificationV1DetailsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get verification details for the authenticated user.

 Possible statuses: pending, approved, rejected, verified.

 Errors:
   - NOT_FOUND (404): no verification request found for user
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.verificationservice.details()

```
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

<details><summary><code>client.verificationservice.<a href="src/fern/verificationservice/client.py#L205-L246">approve</a>(...) -> VerificationV1ApproveResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Approve a user's verification request. Requires admin privileges.

 Grants the "player" role to the user in SSO.

 Errors:
   - FAILED_PRECONDITION (400): verification is not in pending state
   - NOT_FOUND (404): verification request not found
   - ALREADY_EXISTS (409): user is already verified
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database or SSO failure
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

client.verificationservice.approve(
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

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

<details><summary><code>client.verificationservice.<a href="src/fern/verificationservice/client.py#L248-L292">reject</a>(...) -> VerificationV1RejectResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reject a user's verification request. Requires admin privileges.

 Errors:
   - FAILED_PRECONDITION (400): verification is not in pending state
   - NOT_FOUND (404): verification request not found
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.verificationservice.reject(
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `VerificationV1RejectRequestRejectReason` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.verificationservice.<a href="src/fern/verificationservice/client.py#L294-L324">list</a>() -> VerificationV1ListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all pending verification requests. Requires admin privileges.

 Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - PERMISSION_DENIED (403): insufficient privileges
   - INTERNAL (500): database failure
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

client.verificationservice.list()

```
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

## UserService
<details><summary><code>client.userservice.<a href="src/fern/userservice/client.py#L33-L66">searchusers</a>(...) -> UserV1SearchUsersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.userservice.searchusers(
    query="query",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**query:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.userservice.<a href="src/fern/userservice/client.py#L68-L99">getuser</a>(...) -> UserV1User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Errors:
   - NOT_FOUND (404): user not found
   - INTERNAL (500): database failure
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

client.userservice.getuser(
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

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

<details><summary><code>client.userservice.<a href="src/fern/userservice/client.py#L101-L151">updateavatar</a>(...) -> GoogleProtobufEmpty</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Avatar must be at most 3MB and exactly 512x512 pixels; converted to WebP internally.

 Errors:
   - INVALID_ARGUMENT (400): avatar is empty; exceeds 3MB; invalid dimensions (must be 512x512)
   - PERMISSION_DENIED (403): cannot update another user's avatar
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): image processing, storage, or SSO failure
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

client.userservice.updateavatar(
    user_id_path_param="user_id",
    avatar="avatar",
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**avatar:** `str` 
    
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

<details><summary><code>client.userservice.<a href="src/fern/userservice/client.py#L153-L205">changenickname</a>(...) -> UserV1ChangeNicknameResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Nickname must be 1-15 alphanumeric/underscore/dash characters.
 Change is subject to a 6-month cooldown per user.

 Errors:
   - INVALID_ARGUMENT (400): invalid nickname format; new nickname same as current
   - PERMISSION_DENIED (403): cannot change another user's nickname
   - FAILED_PRECONDITION (400): nickname change on cooldown; response includes next allowed date
   - UNAUTHENTICATED (401): missing or invalid auth token
   - INTERNAL (500): database failure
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

client.userservice.changenickname(
    user_id_path_param="user_id",
    user_id="user_id",
    new_nickname="new_nickname",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**new_nickname:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.userservice.<a href="src/fern/userservice/client.py#L207-L246">batchgetusers</a>(...) -> UserV1BatchGetUsersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns only the users that were found; missing IDs are silently omitted.

 Errors:
   - INVALID_ARGUMENT (400): user_ids is empty or has more than 100 entries
   - INTERNAL (500): database failure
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

client.userservice.batchgetusers(
    user_ids=[
        "user_ids"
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

**user_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — At least 1 and at most 100 user IDs.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

