# Reference
## Accounts
<details><summary><code>client.accounts.<a href="src/fern/accounts/client.py#L28-L60">list</a>(...) -> AccountsListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns rental operator accounts linked to your partner. Filter with `status`: `active` (default), `revoked`, or `all`.
</dd>
</dl>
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

client.accounts.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**status:** `typing.Optional[AccountsListRequestStatus]` — Filter linked accounts: `active` (default, operable links), `revoked` (disconnected), or `all`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.accounts.<a href="src/fern/accounts/client.py#L62-L91">revoke</a>(...) -> AccountsRevokeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Revokes the link between your partner and the given rental operator `account_id`. Further deposit operations for that account return **403** until re-linked.
</dd>
</dl>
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

client.accounts.revoke(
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

**id:** `str` — Rental operator account id (`accountId`)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Clients
<details><summary><code>client.clients.<a href="src/fern/clients/client.py#L33-L79">list</a>(...) -> ClientsListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns paginated clients for all active linked rental operator accounts, or for a specific linked account when `accountId` is provided.
</dd>
</dl>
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

client.clients.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `typing.Optional[str]` — Filter clients to this linked rental operator account
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page number (1-based)
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Items per page (max 100)
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Case-insensitive search on name, email, or company
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clients.<a href="src/fern/clients/client.py#L81-L129">create</a>(...) -> ClientsCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a client and returns its id. This id can then be sent as optional `client_id` in `POST /api/partner/deposits`. This endpoint is idempotent by email within account: when a client already exists, it returns 200 with the existing id.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, PartnerCreateClientBody_Particulier
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.clients.create(
    request=PartnerCreateClientBody_Particulier(
        account_id="acc_7k2m9x",
        first_name="Jean",
        last_name="Dupont",
        email="jean.dupont@example.com",
        phone="+33612345678",
        country="FR",
        city="Paris",
        postal_code="75001",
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

**request:** `PartnerCreateClientBody` 
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `typing.Optional[str]` — Optional UUID v4 for request deduplication (24h). Same key + same body replays the cached response; same key + different body returns 409 `idempotency_key_conflict`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clients.<a href="src/fern/clients/client.py#L131-L169">update</a>(...) -> ClientsUpdateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a client that belongs to one of the partner's linked rental operator accounts.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, PartnerClientPatchBody_Particulier
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.clients.update(
    id="id",
    request=PartnerClientPatchBody_Particulier(
        phone="+33698765432",
        city="Paris",
        postal_code="75008",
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

**id:** `str` — Client unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `PartnerClientPatchBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Deposits
<details><summary><code>client.deposits.<a href="src/fern/deposits/client.py#L44-L152">list</a>(...) -> DepositsListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists deposits across **all active** rental operator accounts linked to your partner.

Pass **`account_id`** to return only deposits for that single linked rental operator account.

Repeat query parameter **`status`** to filter by several statuses (e.g. `?status=pending&status=active`).

When `include_counts=true` **and** `account_id` is set, the response includes per-status counts for that account.
</dd>
</dl>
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

client.deposits.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `typing.Optional[str]` — When set, only deposits for this linked rental operator account (`account_id`)
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page number (1-based)
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Items per page (max 100)
    
</dd>
</dl>

<dl>
<dd>

**sort_by:** `typing.Optional[DepositsListRequestSortBy]` — Field to sort deposit results by
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[DepositsListRequestSortOrder]` — Sort direction: ascending or descending
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[typing.Union[DepositsListRequestStatusItem, typing.Sequence[DepositsListRequestStatusItem]]]` — Repeat `status` to filter by multiple deposit statuses
    
</dd>
</dl>

<dl>
<dd>

**client_id:** `typing.Optional[str]` — Filter deposits assigned to this client id
    
</dd>
</dl>

<dl>
<dd>

**amount_min:** `typing.Optional[float]` — Minimum deposit amount in euros (inclusive)
    
</dd>
</dl>

<dl>
<dd>

**amount_max:** `typing.Optional[float]` — Maximum deposit amount in euros (inclusive)
    
</dd>
</dl>

<dl>
<dd>

**start_at_from:** `typing.Optional[str]` — Filter: contract/start date on or after (ISO 8601)
    
</dd>
</dl>

<dl>
<dd>

**start_at_to:** `typing.Optional[str]` — Filter: contract/start date on or before (ISO 8601)
    
</dd>
</dl>

<dl>
<dd>

**expires_at_from:** `typing.Optional[str]` — Filter: expiry date on or after (ISO 8601)
    
</dd>
</dl>

<dl>
<dd>

**expires_at_to:** `typing.Optional[str]` — Filter: expiry date on or before (ISO 8601)
    
</dd>
</dl>

<dl>
<dd>

**include_counts:** `typing.Optional[DepositsListRequestIncludeCounts]` — When `true` or `1`, include per-status counts (requires `account_id`)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.deposits.<a href="src/fern/deposits/client.py#L154-L244">create</a>(...) -> DepositsCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a deposit on behalf of a linked rental operator (`account_id`). Optionally set `client_id` to attach an existing client from the same rental operator account.

**Inline redirect:** set `inline_redirect: true` and `return_url` to receive `deposit_url` and send the tenant straight to Gando. Same redirect query parameters as the rental operator API: `caution_id`, `caution_status`.

**Idempotency-Key:** optional UUID v4 header; replays return the same **201** and `data.id` within 24h when the body is unchanged.

See the **Accounts** tag description for authentication details and curl/fetch examples.
</dd>
</dl>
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

client.deposits.create(
    account_id="acc_7k2m9x",
    amount=800,
    rental_contract="CTR-2026-0421",
    contract_start_at="2026-06-01T10:00:00.000Z",
    contract_end_at="2026-06-15T18:00:00.000Z",
    client_id="cli_9f3k2a",
    inline_redirect=True,
    return_url="https://partner.example.com/deposits/return",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `str` — Rental operator account id. Must be actively linked to your partner.
    
</dd>
</dl>

<dl>
<dd>

**amount:** `float` — Deposit amount in euros (70–2500, same rules as the rental operator API)
    
</dd>
</dl>

<dl>
<dd>

**rental_contract:** `str` — Your rental contract or booking reference for reconciliation
    
</dd>
</dl>

<dl>
<dd>

**contract_start_at:** `str` — Contract start date (ISO 8601 or parseable date string)
    
</dd>
</dl>

<dl>
<dd>

**contract_end_at:** `str` — Contract end date. Must be on or after `contract_start_at`
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `typing.Optional[str]` — Optional UUID v4 for request deduplication (24h). Same key + same body replays the cached response; same key + different body returns 409 `idempotency_key_conflict`.
    
</dd>
</dl>

<dl>
<dd>

**client_id:** `typing.Optional[str]` — Optional client id from `POST /api/partner/clients` on the same rental operator account
    
</dd>
</dl>

<dl>
<dd>

**inline_redirect:** `typing.Optional[bool]` — When true, response includes `deposit_url` for immediate tenant redirect
    
</dd>
</dl>

<dl>
<dd>

**return_url:** `typing.Optional[str]` — HTTPS return URL (localhost allowed). Required with inline checkout; Gando appends `caution_id` and `caution_status` query params
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.deposits.<a href="src/fern/deposits/client.py#L246-L275">retrieve</a>(...) -> DepositsRetrieveResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the same deposit shape as the rental operator API (`CautionItem` fields). Deposit must belong to a linked rental operator.
</dd>
</dl>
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

client.deposits.retrieve(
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

**id:** `str` — Deposit (caution) unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.deposits.<a href="src/fern/deposits/client.py#L277-L306">delete</a>(...) -> DepositsDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Same semantics as rental-operator delete: remove when allowed, otherwise archive. Response uses top-level **`message`** (`Deleted` or `Archived`), not `data`.
</dd>
</dl>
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

client.deposits.delete(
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

**id:** `str` — Deposit (caution) unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.deposits.<a href="src/fern/deposits/client.py#L308-L353">update</a>(...) -> DepositsUpdateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Exactly one of:
- `client_id` — reassign client (must belong to the deposit's rental operator account)
- `action: "cancel"` — void the in-flight deposit payment and set status to `cancelled`
</dd>
</dl>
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

client.deposits.update(
    id="id",
    client_id="cli_9f3k2a",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Deposit (caution) unique identifier
    
</dd>
</dl>

<dl>
<dd>

**client_id:** `typing.Optional[str]` — Reassign deposit to another client on the same rental operator account
    
</dd>
</dl>

<dl>
<dd>

**action:** `typing.Optional[DepositsUpdateRequestAction]` — Void the in-flight deposit payment and set status to `cancelled` (not the same as POST …/cancel which closes an active deposit)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.deposits.<a href="src/fern/deposits/client.py#L355-L386">getcapture</a>(...) -> DepositsGetCaptureResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Prefers the latest **paid** capture; if none, returns the most recent capture of any status. **404** when no capture exists yet.
</dd>
</dl>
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

client.deposits.getcapture(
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

**id:** `str` — Deposit (caution) unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.deposits.<a href="src/fern/deposits/client.py#L388-L438">capture</a>(...) -> DepositsCaptureResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Charge the tenant card for the given amount in **cents** (min 1000). Requires a payment method on the deposit and capture-ready payout configuration on the linked rental operator's Gando account.
</dd>
</dl>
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

client.deposits.capture(
    id="id",
    amount=50000,
    reason="Vehicle damage — bumper scratch",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Deposit (caution) unique identifier
    
</dd>
</dl>

<dl>
<dd>

**amount:** `int` — Amount to capture in EUR cents (minimum 1000 = €10.00)
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `typing.Optional[str]` — Optional UUID v4 for request deduplication (24h). Same key + same body replays the cached response; same key + different body returns 409 `idempotency_key_conflict`.
    
</dd>
</dl>

<dl>
<dd>

**reason:** `typing.Optional[str]` — Optional reason shown in capture records and reporting
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.deposits.<a href="src/fern/deposits/client.py#L440-L475">sendemails</a>(...) -> DepositsSendEmailsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sends the deposit completion link to each address. Per-recipient success is returned in `results`; failed sends do not fail the whole request.
</dd>
</dl>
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

client.deposits.sendemails(
    id="id",
    emails=[
        "tenant@example.com",
        "tenant.spouse@example.com"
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

**id:** `str` — Deposit (caution) unique identifier
    
</dd>
</dl>

<dl>
<dd>

**emails:** `typing.List[str]` — Recipient email addresses for the deposit completion link
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.deposits.<a href="src/fern/deposits/client.py#L477-L512">senddepositmail</a>(...) -> DepositsSendDepositMailResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Single-recipient variant of `/email`. Returns provider `messageId` when available.
</dd>
</dl>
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

client.deposits.senddepositmail(
    id="id",
    email="tenant@example.com",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Deposit (caution) unique identifier
    
</dd>
</dl>

<dl>
<dd>

**email:** `str` — Single recipient for the deposit completion link
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.deposits.<a href="src/fern/deposits/client.py#L514-L552">cancel</a>(...) -> DepositsCancelResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the deposit status to `close` (end-of-contract closure) and may send the closed-caution email. **Different from** `PATCH …` with `action: cancel` which voids the in-flight deposit payment and sets status to `cancelled`.
</dd>
</dl>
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

client.deposits.cancel(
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

**id:** `str` — Deposit (caution) unique identifier
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `typing.Optional[str]` — Optional UUID v4 for request deduplication (24h). Same key + same body replays the cached response; same key + different body returns 409 `idempotency_key_conflict`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.deposits.<a href="src/fern/deposits/client.py#L554-L585">getpaymentmethod</a>(...) -> DepositsGetPaymentMethodResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requires payment processing to be configured and a saved payment method on the deposit.
</dd>
</dl>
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

client.deposits.getpaymentmethod(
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

**id:** `str` — Deposit (caution) unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.deposits.<a href="src/fern/deposits/client.py#L587-L616">getpdf</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns raw **application/pdf** bytes (not JSON).
</dd>
</dl>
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

client.deposits.getpdf(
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

**id:** `str` — Deposit (caution) unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Webhooks
<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L38-L62">list</a>() -> WebhooksListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve all configured webhook endpoints for the authenticated partner (`gando_pk_` key). Each item aggregates subscribed event types.
</dd>
</dl>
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

client.webhooks.list()

```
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

<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L64-L108">create</a>(...) -> WebhooksCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a webhook URL and signing secret for this partner, and subscribe it to the requested event types. Returns the plain signing secret **exactly once**. Default `events` include all available events (`rental_operator.linked`, `caution.status_changed`, `caution.activated`, `caution.captured`, `caution.expired`, `caution.cancelled`) when omitted.
</dd>
</dl>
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
from fern.webhooks import WebhooksCreateRequestEventsItem

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.webhooks.create(
    url="https://api.example.com/webhooks/gando",
    events=[
        WebhooksCreateRequestEventsItem.CAUTION_ACTIVATED,
        WebhooksCreateRequestEventsItem.CAUTION_STATUS_CHANGED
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

**url:** `str` — Destination URL (must start with http:// or https://)
    
</dd>
</dl>

<dl>
<dd>

**events:** `typing.Optional[typing.List[WebhooksCreateRequestEventsItem]]` — Event types to subscribe. Defaults to all partner events when omitted.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L110-L139">delete</a>(...) -> WebhooksDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a webhook endpoint and its event subscriptions for the authenticated partner.
</dd>
</dl>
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

client.webhooks.delete(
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

**id:** `str` — Partner webhook endpoint id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L141-L196">update</a>(...) -> WebhooksUpdateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update webhook URL, subscribed event types, or activation status. `{id}` is the partner webhook endpoint id.
</dd>
</dl>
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
from fern.webhooks import WebhooksUpdateRequestEventsItem

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.webhooks.update(
    id="id",
    events=[
        WebhooksUpdateRequestEventsItem.RENTAL_OPERATOR_LINKED,
        WebhooksUpdateRequestEventsItem.CAUTION_ACTIVATED
    ],
    is_active=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Partner webhook endpoint id
    
</dd>
</dl>

<dl>
<dd>

**url:** `typing.Optional[str]` — Destination URL (must start with http:// or https://)
    
</dd>
</dl>

<dl>
<dd>

**events:** `typing.Optional[typing.List[WebhooksUpdateRequestEventsItem]]` — Replace the subscribed event list
    
</dd>
</dl>

<dl>
<dd>

**is_active:** `typing.Optional[bool]` — Enable or disable deliveries for this endpoint
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L198-L229">rotatesecret</a>(...) -> WebhooksRotateSecretResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generate and return a new signing secret for a partner webhook endpoint.
</dd>
</dl>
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

client.webhooks.rotatesecret(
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

**id:** `str` — Partner webhook endpoint id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L231-L262">getsecret</a>(...) -> WebhooksGetSecretResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Decrypt and return the current signing secret for a partner webhook endpoint.
</dd>
</dl>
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

client.webhooks.getsecret(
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

**id:** `str` — Partner webhook endpoint id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L264-L320">test</a>(...) -> WebhooksTestResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sends a sample **`caution.activated`** payload to the endpoint URL. The endpoint must be subscribed to either `caution.activated` or the wildcard `caution.status_changed`.

Outbound payload schema reference: `#/components/schemas/WebhookCautionStatusChangedEvent` (see Models). The `data.rental_contract` field carries the partner-side contract id set by the rental operator.

Sample payload sent by this test and the production dispatcher:

```json
{
  "event": "caution.activated",
  "created_at": "2026-03-02T10:00:00.000Z",
  "data": {
    "id": "test_deposit_id",
    "reference": "GAN-TEST",
    "rental_contract": "CTR-TEST-2026",
    "status": "active",
    "previous_status": "pending",
    "amount_cents": 150000,
    "contract_start_at": null,
    "contract_end_at": null,
    "client": null,
    "partner_context": {
      "partner_id": "ptr_xxx",
      "partner_name": "Fleetee",
      "external_id": "fleet_operator_42"
    }
  }
}
```
</dd>
</dl>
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

client.webhooks.test(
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

**id:** `str` — Partner webhook endpoint id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L322-L364">getdeliveries</a>(...) -> WebhooksGetDeliveriesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Paginated delivery history for a partner webhook endpoint.
</dd>
</dl>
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

client.webhooks.getdeliveries(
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

**id:** `str` — Partner webhook endpoint id
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Page size (1–100, default 20)
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of deliveries to skip
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

