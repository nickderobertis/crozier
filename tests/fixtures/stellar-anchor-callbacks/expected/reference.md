# Reference
## Rates
<details><summary><code>client.rates.<a href="src/fern/rates/client.py#L27-L160">get_rates</a>(...) -> RateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Transactions that involve two non-equivalent on & off-chain assets (such as USDC on Stellar and fiat EUR) must
use exchange rates that are communicated to the client application requesting the transaction. When clients make
requests to the Platform for these exchange rates, the Platform sends this request to the anchor to fetch it.

Rates can be [indicative](https://www.investopedia.com/terms/i/indicativequote.asp) or
[firm](https://www.investopedia.com/terms/f/firmquote.asp). The anchor must provide an ID and expiration if the
client requests a firm rate.

Anchors can provide discounted rates specific client applications. The Platform includes the `client_id` parameter
for this reason.

Either `sell_amount` or `buy_amount` will be included in requests as parameters, but never both. In the same way,
either `sell_delivery_method` and `buy_delivery_method` may be included in requests, but never both, since either
`sell_asset` or `buy_asset` is a Stellar asset.


Upon receiving the response, the Anchor Platform will validate the amount and price of the response.

If the validation fails, the Platform will respond to the client application's request with a HTTP status
code of `502 Bad Gateway`.

The `sell_amount`, `buy_amount`, `price`, and `fee` are validated as follows:

- if `rate.fee` exists,
  - `rate.fee.asset` must have a positive value of `significant_decimals` defined in the asset configuration.
  - `rate.fee.total` must equal to the sum of `rate.fee.details.amount`.
  - if the `rate.fee.asset == rate.sell_asset`, `sell_amount ~= price * buy_amount + fee` must hold true.
  - if the `rate.fee.asset == rate.buy_asset`,  `sell_amount ~= price * (buy_amount + fee)` must hold true.
- if `rate.fee` does not exist, `sell_amount ~= price * buy_amount` must hold true.

The `~=` is defined as equality within rounding error.
    The rounding error is defined as `10^(-significant_decimals)`
</dd>
</dl>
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
from fern.rates import GetRatesRequestType

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.rates.get_rates(
    type=GetRatesRequestType.INDICATIVE,
    sell_asset="sell_asset",
    buy_asset="buy_asset",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `GetRatesRequestType` — The type of rate requested. If `firm`, the response must include `rate.id` and `rate.expires_at`.
    
</dd>
</dl>

<dl>
<dd>

**sell_asset:** `str` 

The asset the client application will send to the anchor in exchange for `buy_asset` in
[Asset Identification Format](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0038.md#asset-identification-format).
    
</dd>
</dl>

<dl>
<dd>

**buy_asset:** `str` 

The asset the that the anchor will send in exchange for `sell_asset` in
[Asset Identification Format](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0038.md#asset-identification-format).
    
</dd>
</dl>

<dl>
<dd>

**client_id:** `typing.Optional[str]` 

An identifier for the client application making the request. This ID can be used to offer different fees to different clients.

Client IDs will be the Stellar public key the public key used to authenticate via SEP-10. Anchors must ensure
that the public key specified in the request matches a public key known to belong to the sending anchor.

This parameter will only be specified if the client is authenticated via SEP-10. Anchors can define whether or not
authentication is required for fetching indicative rates. Firm rates always require authentication.
    
</dd>
</dl>

<dl>
<dd>

**sell_amount:** `typing.Optional[str]` 

The amount of `sell_asset` the client application will send in exchange for `buy_asset`. Will not be used in
conjunction with `buy_amount`.
    
</dd>
</dl>

<dl>
<dd>

**buy_amount:** `typing.Optional[str]` 

The amount of `buy_asset` the anchor will send in exchange for `sell_asset`. Will not be used in conjunction
with `sell_amount`.
    
</dd>
</dl>

<dl>
<dd>

**country_code:** `typing.Optional[str]` 

The [ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) code of the user's current address.
Anchors should expect this parameter to be provided if one of the assets of the buy/sell pair is fiat and it
is available in two or more countries.
    
</dd>
</dl>

<dl>
<dd>

**expire_after:** `typing.Optional[str]` 

The client's desired `expires_at` date and time for the quote that can be used if this is a firm quote. This should
be a [UTC ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html) string. Anchors should return `400 Bad
Request` if an expiration date on or after the requested value cannot be provided.
    
</dd>
</dl>

<dl>
<dd>

**sell_delivery_method:** `typing.Optional[str]` 

The method the client or user will use to deliver `sell_asset` to the Anchor. This value may affect the
expiration and price provided. The values used for this parameter is defined in the application's configuration.
Will not be used in conjunction with `buy_delivery_method`.
    
</dd>
</dl>

<dl>
<dd>

**buy_delivery_method:** `typing.Optional[str]` 

The method the client or user wants used to receive `buy_asset` from the Anchor. This value may affect the
expiration and price provided. The values used for this parameter is defined in the application's configuration.
Will not be used in conjunction with `sell_delivery_method`.
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L32-L116">get_customer</a>(...) -> GetCustomerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The request and response for this endpoint is identical to the
[`GET /customer`](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#customer-get)
request and response defined in SEP-12.

This endpoint allows clients to:

  1. Fetch the fields the server requires in order to register a new customer via a SEP-12
[`PUT /customer`](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#customer-put) request

If the server does not have a customer registered for the parameters sent in the request, it should return the
fields required in the response. The same response should be returned when no parameters are sent.

  2. Check the status of a customer that may already be registered

This allows clients to check whether the customers information was accepted, rejected, or still needs more info.
If the server still needs more info, or the server needs updated information, it should return the fields required.
</dd>
</dl>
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

client.customers.get_customer()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `typing.Optional[str]` — The ID of the customer as returned in the response of a previous PUT request.
    
</dd>
</dl>

<dl>
<dd>

**account:** `typing.Optional[str]` — The Stellar or Muxed Account authenticated with the Platform via SEP-10.
    
</dd>
</dl>

<dl>
<dd>

**memo:** `typing.Optional[str]` — The memo value identifying a customer with a shared account, where the shared account is `account`.
    
</dd>
</dl>

<dl>
<dd>

**memo_type:** `typing.Optional[GetCustomerRequestMemoType]` — The type of memo used to identify a customer with a shared account.
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[str]` 

The type of action the customer is being KYCd for. See the
[Type Specification](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#type-specification)
documented in SEP-12.
    
</dd>
</dl>

<dl>
<dd>

**transaction_id:** `typing.Optional[str]` 

The transaction id with which the customer's info is associated. When information from the customer depends on the
transaction (e.g., more information is required for larger amounts)
    
</dd>
</dl>

<dl>
<dd>

**lang:** `typing.Optional[str]` 

Defaults to `en`. Language code specified using ISO 639-1. Human readable descriptions, choices, and
messages should be in this language.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L118-L358">put_customer</a>(...) -> GetCustomerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

**The Anchor Platform does not persist any customer KYC data.**

The request and response for this endpoint are identical to the
[`PUT /customer`](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#customer-put)
request and response defined in SEP-12.

Client applications make requests with the following request body, which is forwarded to the anchor. Anchors
must validate and persist the data passed, and return the customer's `id`. Requests containing only string fields will
be forwarded to the anchor as with the `application/json` content type. Requests containing
binary fields will be forwarded to the anchor as with the `multipart/form-data` content type.
</dd>
</dl>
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

client.customers.put_customer()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `typing.Optional[str]` — The ID of the customer as returned in the response of a previous PUT request.
    
</dd>
</dl>

<dl>
<dd>

**account:** `typing.Optional[str]` — The Stellar or Muxed Account authenticated with the Platform via SEP-10.
    
</dd>
</dl>

<dl>
<dd>

**memo:** `typing.Optional[str]` — The memo value identifying a customer with a shared account, where the shared account is `account`.
    
</dd>
</dl>

<dl>
<dd>

**memo_type:** `typing.Optional[PutCustomerRequestMemoType]` — The type of memo used to identify a customer with a shared account.
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[str]` 

The type of action the customer is being KYCd for.
See the [Type Specification](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#type-specification) documented in SEP-12 for more info.
For SEP-31 you can define your own types in the assets configuration.
For SEP-24 pre-defined value `sep24-customer` is used.
    
</dd>
</dl>

<dl>
<dd>

**transaction_id:** `typing.Optional[str]` 

The transaction id with which the customer's info is associated. When information from the customer depends on the
transaction (e.g., more information is required for larger amounts)
    
</dd>
</dl>

<dl>
<dd>

**first_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**last_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**additional_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**address_country_code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**state_or_province:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**city:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**postal_code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**address:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**mobile_number:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**email_address:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**birth_date:** `typing.Optional[datetime.date]` 
    
</dd>
</dl>

<dl>
<dd>

**birth_place:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**birth_country_code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**bank_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**bank_account_number:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**bank_account_type:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**bank_number:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**bank_phone_number:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**bank_branch_number:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**external_transfer_memo:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**clabe_number:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**cbu_alias:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**mobile_money_number:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**mobile_money_provider:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**crypto_address:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**crypto_memo:** `typing.Optional[str]` — Deprecated. Use `external_transfer_memo` instead.
    
</dd>
</dl>

<dl>
<dd>

**tax_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**tax_id_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**occupation:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**employer_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**employer_address:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**language_code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**id_type:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**id_country_code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**id_issue_date:** `typing.Optional[datetime.date]` 
    
</dd>
</dl>

<dl>
<dd>

**id_expiration_date:** `typing.Optional[datetime.date]` 
    
</dd>
</dl>

<dl>
<dd>

**id_number:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**ip_address:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**sex:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**referral_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**mobile_number_verification:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**email_address_verification:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L360-L389">del_customer</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The request for this endpoint is identical to the
[`DELETE /customer`](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md#customer-delete)
request defined in SEP-12.

Delete the customer's data or queue the customers data for deletion.
</dd>
</dl>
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

client.customers.del_customer(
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

## Events
<details><summary><code>client.events.<a href="src/fern/events/client.py#L31-L85">post_event</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Receive a JSON object representing an event.
</dd>
</dl>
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
from fern.events import EventType, EventPayload
import datetime

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.events.post_event(
    id="id",
    type=EventType.TRANSACTION_CREATED,
    timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
    payload=EventPayload(),
)

```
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

**type:** `EventType` 

The transaction event type. Can be one of the following:
- `transaction_created` - a transaction was created through the SEP endpoints. The payload is in the `transaction` field.
- `transaction_status_changed` - the status of a transaction has changed. The payload is in the `transaction` field.
- `quote_created` - a quote was created via the SEP38 API. The payload is in the `quote` field.
    
</dd>
</dl>

<dl>
<dd>

**timestamp:** `datetime.datetime` 
    
</dd>
</dl>

<dl>
<dd>

**payload:** `EventPayload` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

