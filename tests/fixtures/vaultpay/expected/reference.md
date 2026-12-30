# Reference
## Authentication
<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L30-L93">create_token</a>(...) -> TokenResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Exchange client credentials for a time-limited access token.
Tokens expire after 3600 seconds (1 hour).
</dd>
</dl>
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
from fern.authentication import CreateTokenRequestGrantType

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.authentication.create_token(
    grant_type=CreateTokenRequestGrantType.CLIENT_CREDENTIALS,
    client_id="vp_live_ck_9f8a7b6c5d4e3f2a",
    client_secret="vp_live_sk_1a2b3c4d5e6f7g8h",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**grant_type:** `CreateTokenRequestGrantType` — OAuth 2.0 grant type
    
</dd>
</dl>

<dl>
<dd>

**client_id:** `str` — Your application's client ID
    
</dd>
</dl>

<dl>
<dd>

**client_secret:** `str` — Your application's client secret
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` — Authorization code (required for `authorization_code` grant)
    
</dd>
</dl>

<dl>
<dd>

**refresh_token:** `typing.Optional[str]` — Refresh token (required for `refresh_token` grant)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Charges
<details><summary><code>client.charges.<a href="src/fern/charges/client.py#L38-L104">list_charges</a>(...) -> ChargeList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a paginated list of charges, sorted by creation date (newest first).
</dd>
</dl>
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.charges.list_charges()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Number of results per page (1-100)
    
</dd>
</dl>

<dl>
<dd>

**starting_after:** `typing.Optional[str]` — Cursor for forward pagination. Pass the `id` of the last item in the previous page.
    
</dd>
</dl>

<dl>
<dd>

**ending_before:** `typing.Optional[str]` — Cursor for backward pagination.
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[ListChargesRequestStatus]` — Filter by charge status
    
</dd>
</dl>

<dl>
<dd>

**customer_id:** `typing.Optional[str]` — Filter by customer
    
</dd>
</dl>

<dl>
<dd>

**created_gte:** `typing.Optional[datetime.datetime]` — Filter: created at or after this timestamp (ISO 8601)
    
</dd>
</dl>

<dl>
<dd>

**created_lte:** `typing.Optional[datetime.datetime]` — Filter: created at or before this timestamp (ISO 8601)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.charges.<a href="src/fern/charges/client.py#L106-L205">create_charge</a>(...) -> Charge</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Initiate a payment charge against a customer's payment method.

Charges are processed asynchronously for ACH and wire rails, and synchronously
for card and RTP/FedNow rails. Use webhooks or polling to track status changes.
</dd>
</dl>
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
from fern.charges import CreateChargeRequestCurrency

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.charges.create_charge(
    idempotency_key="550e8400-e29b-41d4-a716-446655440000",
    amount=5000,
    currency=CreateChargeRequestCurrency.USD,
    payment_method_id="pm_card_4242424242424242",
    customer_id="cus_9f8a7b6c",
    description="Annual subscription renewal",
    metadata={
        "order_id": "ORD-2026-001",
        "invoice_ref": "INV-44821"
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

**amount:** `int` — Amount in the smallest currency unit (e.g., cents for USD). $50.00 = 5000.
    
</dd>
</dl>

<dl>
<dd>

**currency:** `CreateChargeRequestCurrency` — Three-letter ISO 4217 currency code
    
</dd>
</dl>

<dl>
<dd>

**payment_method_id:** `str` — ID of the payment method to charge
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `typing.Optional[str]` 

Unique key to ensure idempotent requests. Use a UUID v4.
Requests with the same key within 24 hours return the cached response.
    
</dd>
</dl>

<dl>
<dd>

**customer_id:** `typing.Optional[str]` — ID of the customer (required if payment method is not tokenized)
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Arbitrary description for your records
    
</dd>
</dl>

<dl>
<dd>

**rail:** `typing.Optional[CreateChargeRequestRail]` — Payment rail. Auto-detected from payment method if omitted.
    
</dd>
</dl>

<dl>
<dd>

**capture_method:** `typing.Optional[CreateChargeRequestCaptureMethod]` 

`automatic` — Charge is captured immediately.
`manual` — Authorize only; call `/charges/{id}/capture` to capture.
    
</dd>
</dl>

<dl>
<dd>

**ach_details:** `typing.Optional[AchDetails]` 
    
</dd>
</dl>

<dl>
<dd>

**three_d_secure:** `typing.Optional[ThreeDSecureRequest]` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, str]]` — Up to 20 key-value pairs for your use. Keys max 40 chars, values max 500 chars.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.charges.<a href="src/fern/charges/client.py#L207-L237">get_charge</a>(...) -> Charge</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves the details of an existing charge by its unique identifier.
</dd>
</dl>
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.charges.get_charge(
    charge_id="ch_1a2b3c4d5e6f",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**charge_id:** `str` — Unique identifier for the charge
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.charges.<a href="src/fern/charges/client.py#L239-L282">capture_charge</a>(...) -> Charge</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Captures a previously authorized charge. Only applicable when `capture_method`
was set to `manual` during charge creation. Must be captured within 7 days
of authorization, or the authorization expires.
</dd>
</dl>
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.charges.capture_charge(
    charge_id="ch_1a2b3c4d5e6f",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**charge_id:** `str` — Unique identifier for the charge
    
</dd>
</dl>

<dl>
<dd>

**amount:** `typing.Optional[int]` 

Amount to capture in the smallest currency unit (e.g., cents).
Must be less than or equal to the authorized amount.
If omitted, the full authorized amount is captured.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.charges.<a href="src/fern/charges/client.py#L284-L325">cancel_charge</a>(...) -> Charge</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Cancels a charge that has not yet been captured or settled.
For ACH charges, cancellation is only possible before the batch
submission window closes (typically 4:00 PM ET).
</dd>
</dl>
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.charges.cancel_charge(
    charge_id="ch_1a2b3c4d5e6f",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**charge_id:** `str` — Unique identifier for the charge
    
</dd>
</dl>

<dl>
<dd>

**reason:** `typing.Optional[CancelChargeRequestReason]` — Reason for cancellation
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Refunds
<details><summary><code>client.refunds.<a href="src/fern/refunds/client.py#L30-L94">create_refund</a>(...) -> Refund</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a full or partial refund for a previously succeeded charge.

- **Card refunds**: Processed within 5-10 business days
- **ACH refunds**: Processed within 3-5 business days
- **RTP refunds**: Not supported (use a new outbound payment instead)
- **Wire refunds**: Manual process, contact support
</dd>
</dl>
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.refunds.create_refund(
    idempotency_key="550e8400-e29b-41d4-a716-446655440000",
    charge_id="charge_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**charge_id:** `str` — ID of the charge to refund
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `typing.Optional[str]` 

Unique key to ensure idempotent requests. Use a UUID v4.
Requests with the same key within 24 hours return the cached response.
    
</dd>
</dl>

<dl>
<dd>

**amount:** `typing.Optional[int]` 

Amount to refund in smallest currency unit.
If omitted, a full refund is issued.
    
</dd>
</dl>

<dl>
<dd>

**reason:** `typing.Optional[CreateRefundRequestReason]` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, str]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Customers
<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L32-L68">list_customers</a>(...) -> ListCustomersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a paginated list of customers.
</dd>
</dl>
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.customers.list_customers()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[str]` — Filter by exact email match
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L70-L119">create_customer</a>(...) -> Customer</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new customer profile. Customer profiles allow you to store payment methods and track charge history.
</dd>
</dl>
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.customers.create_customer(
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

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**phone:** `typing.Optional[str]` — Phone number in E.164 format
    
</dd>
</dl>

<dl>
<dd>

**address:** `typing.Optional[Address]` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, str]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L121-L148">get_customer</a>(...) -> Customer</code></summary>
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.customers.get_customer(
    customer_id="customer_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**customer_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L150-L184">delete_customer</a>(...) -> DeleteCustomerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

**Deprecated.** Use `POST /customers/{customer_id}/archive` instead.

Permanently deletes a customer and all associated payment methods.
This action cannot be undone. Any active subscriptions are immediately canceled.
</dd>
</dl>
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.customers.delete_customer(
    customer_id="customer_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**customer_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L186-L234">update_customer</a>(...) -> Customer</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the specified customer by setting the values of the parameters passed. Any parameters not provided are left unchanged.
</dd>
</dl>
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.customers.update_customer(
    customer_id="customer_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**customer_id:** `str` 
    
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

**phone:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, str]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Payment Methods
<details><summary><code>client.payment_methods.<a href="src/fern/payment_methods/client.py#L33-L90">create_payment_method</a>(...) -> PaymentMethod</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Attaches a new payment method to a customer. Supports card, ACH bank account,
and wire transfer instruments.
</dd>
</dl>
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
from fern.payment_methods import CreatePaymentMethodRequestType

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.payment_methods.create_payment_method(
    type=CreatePaymentMethodRequestType.CARD,
    customer_id="customer_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `CreatePaymentMethodRequestType` 
    
</dd>
</dl>

<dl>
<dd>

**customer_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**card:** `typing.Optional[CardDetails]` 
    
</dd>
</dl>

<dl>
<dd>

**ach_bank_account:** `typing.Optional[AchBankAccount]` 
    
</dd>
</dl>

<dl>
<dd>

**billing_address:** `typing.Optional[Address]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Disputes
<details><summary><code>client.disputes.<a href="src/fern/disputes/client.py#L29-L58">get_dispute</a>(...) -> Dispute</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves details of a chargeback or inquiry dispute.
</dd>
</dl>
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.disputes.get_dispute(
    dispute_id="dispute_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dispute_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.disputes.<a href="src/fern/disputes/client.py#L60-L123">submit_dispute_evidence</a>(...) -> Dispute</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Submit evidence to contest a dispute. Evidence must be submitted before
the `evidence_due_by` deadline. Once submitted, evidence cannot be modified.
</dd>
</dl>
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.disputes.submit_dispute_evidence(
    dispute_id="dispute_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dispute_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**customer_communication:** `typing.Optional[str]` — Relevant emails or chat logs with the customer
    
</dd>
</dl>

<dl>
<dd>

**receipt:** `typing.Optional[str]` — URL to the receipt or proof of delivery
    
</dd>
</dl>

<dl>
<dd>

**service_documentation:** `typing.Optional[str]` — Documentation proving the service was provided
    
</dd>
</dl>

<dl>
<dd>

**shipping_tracking:** `typing.Optional[str]` — Shipping carrier and tracking number
    
</dd>
</dl>

<dl>
<dd>

**uncategorized_text:** `typing.Optional[str]` — Any additional context
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L30-L87">create_webhook_endpoint</a>(...) -> CreateWebhookEndpointResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Register a URL to receive event notifications. VaultPay signs all webhook
payloads with HMAC-SHA256. See the [Webhook Verification Guide](#) for details.

**Retry policy:** Failed deliveries are retried up to 5 times with exponential
backoff (1min, 5min, 30min, 2hr, 24hr).
</dd>
</dl>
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
from fern.webhooks import CreateWebhookEndpointRequestEventsItem

client = FernApi(
    token="<token>",
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.webhooks.create_webhook_endpoint(
    url="https://example.com/webhooks/vaultpay",
    events=[
        CreateWebhookEndpointRequestEventsItem.CHARGE_CREATED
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

**url:** `str` — The HTTPS URL that will receive webhook events
    
</dd>
</dl>

<dl>
<dd>

**events:** `typing.List[CreateWebhookEndpointRequestEventsItem]` — List of event types to subscribe to. Use `["*"]` for all events.
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Optional description for this endpoint
    
</dd>
</dl>

<dl>
<dd>

**secret:** `typing.Optional[str]` 

Optional custom signing secret. If omitted, VaultPay generates one.
Must be at least 32 characters.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

