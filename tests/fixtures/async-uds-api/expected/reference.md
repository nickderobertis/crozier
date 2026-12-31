# Reference
## Settings
<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L27-L71">get_company_settings</a>(...) -> CompanySettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Acquisition of company settings, marketing settings and promo code for invitations.  
Marketing settings can be configured in [UDS Business](https://admin.uds.app/admin/options/loyalty-program/bonus).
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
import datetime

client = FernApi(
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.settings.get_company_settings(
    origin_request_id="X-Origin-Request-Id",
    timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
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

**origin_request_id:** `str` — Query identifier (UUID).
    
</dd>
</dl>

<dl>
<dd>

**timestamp:** `datetime.datetime` — Timestamp in ISO8601 date format.
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L34-L78">list_of_customers</a>(...) -> GetCustomersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generation of a list of company users.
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.customers.list_of_customers()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**max:** `typing.Optional[int]` — Limit number of results in response.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Rows count to skip.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Paginate results by cursor.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L80-L147">find_customer</a>(...) -> GetCustomersFindResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Search of the customer either by payment code, phone number or UID. Only one of the parameters needs to be sent: code, phone number or UID.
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.customers.find_customer()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**code:** `typing.Optional[str]` — Payment code.
    
</dd>
</dl>

<dl>
<dd>

**phone:** `typing.Optional[str]` — Phone number in E164 format in url encoded, for example, +79123456789 need to send as %2b79123456789.
    
</dd>
</dl>

<dl>
<dd>

**uid:** `typing.Optional[str]` — Customer UID in the UDS.
    
</dd>
</dl>

<dl>
<dd>

**exchange_code:** `typing.Optional[bool]` — Exchange existing payment promo code (if present in query) to a new long-term one.
    
</dd>
</dl>

<dl>
<dd>

**total:** `typing.Optional[float]` — Total bill amount (in currency units).
    
</dd>
</dl>

<dl>
<dd>

**skip_loyalty_total:** `typing.Optional[float]` — A part of the bill amount for which cashback is not credited and to which the discount does not apply (in currency units).
    
</dd>
</dl>

<dl>
<dd>

**unredeemable_total:** `typing.Optional[float]` — A part of total that cannot be redeemed with points.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L149-L182">get_customer_information</a>(...) -> CustomerDetail</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get customer information.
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.customers.get_customer_information(
    id=1000000,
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

**id:** `int` — Object ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L184-L217">customer_tags</a>(...) -> GetCustomersIdTagsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Request list of customer tags by customer ID.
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.customers.customer_tags(
    id=1000000,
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

**id:** `int` — Object ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L219-L256">set_customer_tags</a>(...) -> PostCustomersIdTagsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Set customer tags with the list of company tags ids.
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.customers.set_customer_tags(
    id=1000000,
    ids=[
        1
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

**id:** `int` — Object ID.
    
</dd>
</dl>

<dl>
<dd>

**ids:** `typing.List[TagId]` — List of company tags ids to be set to customer.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Operations
<details><summary><code>client.operations.<a href="src/fern/operations/client.py#L41-L85">list_of_transactions</a>(...) -> GetOperationsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetches list of company transactions.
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.operations.list_of_transactions()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**max:** `typing.Optional[int]` — Limit number of results in response.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Paginate results by given offset. Deprecated. Use cursor instead
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Paginate results by cursor.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.operations.<a href="src/fern/operations/client.py#L87-L191">create_transaction</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Transaction execution in UDS. Upon successful completion, the transaction will be displayed in the transaction history in UDS, and the administrator and user will receive a push notification of the purchase. 

### Marketing policy 

It depends on the policy chosen by the company (`baseDiscountPolicy` field) in the company settings. Two values are possible: 

* `APPLY_DISCOUNT` — discount application to the bill amount: it allows the user to receive a discount in currency units, when the transaction is completed, in the amount indicated in `participant.discountRate` field in the user information;
* `CHARGE_SCORES` — accrual of points. When the transaction is conducted, the user receives points in the amount specified in `participant.cashbackRate` field in the user information. 

### Key aspects 
* Fields `total` and `points` shall come from user input but `cash` field shall be calculated using POST `/operations/calc`; 
* User may be identified with either payment code passed in parameter `code` or with user uid in parameter `participant → uid` 
  or by user's phone number in parameter `participant → phone`; 
  Difference between them is that with `participant → uid` is not permitted to redeem points; 
  If given parameter is `participant → uid` then `points` shall be equal to `0.0`; 
  Otherwise an error will occur with code `withdrawNotPermitted`; 

* Only one of the parameters needs to be sent: `code`, `phone number` or `UID`. ; 
* All numbers shall be rounded off to two decimal places as per the "round half up" method; 
* `cash`, `points` and `total` fields MUST correlate with marketing settings in UDS; 
* A `nonce` is an arbitrary number that can only be used once. It shall be used for purchase by phone number. 
* The `externalId` field is an id of the cashier performing the transaction. It should consist of Latin letters, numbers and symbols like `_`, `-`. 
* If a cash register transmits information about the cashier who performed the transaction, to view detailed information about the cashier, enable the "Employees" module.   

### Errors 
Status | Error Code | Description 
------ | ---------- | ----------- 
 `400` | badRequest | Form validation errors occurred. See JSON `errors` property for detailed information about errors. 
 `400` |invalidChecksum| Given `total`, `cash` and `points` fields don't correlate with company marketing settings in UDS. 
 `400 `|withdrawNotPermitted| Method was called with `participant → uid` parameter field doesn't equal to `0.0`. 
 `400` |insufficientFunds| Given `points` value is greater than actual customer balance of points. 
 `400` |discountLimitExceed| Given `points/total` rate is more than allowed by marketing settings. 
 `400` |purchaseByPhoneDisabled| Trying to make purchase by phone number when it is disabled in company settings.| 
 `401`|unauthorized|API key or company id are incorrect.| 
 `404` |notFound| Customer with given code or ID is not found.|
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
from fern.operations import CreateOperationReceipt

client = FernApi(
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.operations.create_transaction(
    receipt=CreateOperationReceipt(
        total=1.1,
        cash=1.1,
        points=1.1,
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

**receipt:** `CreateOperationReceipt` — Receipt information.
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` — Payment code.
    
</dd>
</dl>

<dl>
<dd>

**participant:** `typing.Optional[CreateOperationParticipant]` — Customer information.
    
</dd>
</dl>

<dl>
<dd>

**nonce:** `typing.Optional[str]` — Transaction unique identifier (UUID).
    
</dd>
</dl>

<dl>
<dd>

**cashier:** `typing.Optional[CreateOperationCashier]` — Сashier information.
    
</dd>
</dl>

<dl>
<dd>

**tags:** `typing.Optional[typing.List[TagId]]` — List of company tags ids to be set to customer. Value `null` means that customer tags will not be changed.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.operations.<a href="src/fern/operations/client.py#L193-L226">get_transaction_information</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get transaction information.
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.operations.get_transaction_information(
    id=1000000,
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

**id:** `int` — Object ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.operations.<a href="src/fern/operations/client.py#L228-L290">create_voucher</a>(...) -> VoucherInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creation of a voucher for an operation in UDS. If successful, you will receive information for printing the code and a link to the graphic display of the QR code of the voucher on the check. 

### Marketing policy 

A prerequisite for using this functionality is to configure the loyalty program module in the settings of the UDS Business administrative panel (https://admin.uds.app/). You need to specify `Accrue bonus points` in the settings block `Discount method` 

### Errors 

Status | Error Code | Description 
------ | ---------- | ----------- 
 `400` | invalidChecksum |  Discount method is not `CHARGE_SCORES` 
 `400` | invalidChecksum |  Company charge scores rate is 0. 
 `400` | invalidChecksum |  Given `total` less then or is equal to `skipLoyaltyTotal`. |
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
from fern.operations import CreateVoucherReceipt

client = FernApi(
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.operations.create_voucher(
    receipt=CreateVoucherReceipt(
        total=1.1,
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

**receipt:** `CreateVoucherReceipt` — Receipt information.
    
</dd>
</dl>

<dl>
<dd>

**nonce:** `typing.Optional[str]` — Nonce for voucher (UUID)
    
</dd>
</dl>

<dl>
<dd>

**cashier:** `typing.Optional[CreateVoucherCashier]` — Cashier information.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.operations.<a href="src/fern/operations/client.py#L292-L334">refund_transaction</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Refund transaction by its ID. If parameter attribute `partialAmount` is set, refund will be partial, otherwise invocation of this method will cause full refund.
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.operations.refund_transaction(
    id=1000000,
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

**id:** `int` — Object ID.
    
</dd>
</dl>

<dl>
<dd>

**partial_amount:** `typing.Optional[float]` — Refund amount.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.operations.<a href="src/fern/operations/client.py#L336-L386">calculate_transaction_information</a>(...) -> PurchaseCalcResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Information on available points for deduction or discount rate (depending on bonus program settings), payable amount after applying discounts/rewards and number of points that will be accrued after transaction.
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
from fern.operations import PurchaseCalcRequestReceipt

client = FernApi(
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.operations.calculate_transaction_information(
    receipt=PurchaseCalcRequestReceipt(
        total=1.1,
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

**receipt:** `PurchaseCalcRequestReceipt` — Receipt information.
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` — Payment code.
    
</dd>
</dl>

<dl>
<dd>

**participant:** `typing.Optional[PurchaseCalcRequestParticipant]` — Customer information.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.operations.<a href="src/fern/operations/client.py#L388-L439">rewarding_users_with_points_gift</a>(...) -> PostOperationsRewardResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Rewards are accrued asynchronously separately for each user.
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.operations.rewarding_users_with_points_gift(
    points=1.1,
    participants=[
        "participants"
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

**points:** `float` — Number of points.
    
</dd>
</dl>

<dl>
<dd>

**participants:** `typing.List[str]` — List of users ID in the company.
    
</dd>
</dl>

<dl>
<dd>

**comment:** `typing.Optional[str]` — Comment visible for users.
    
</dd>
</dl>

<dl>
<dd>

**silent:** `typing.Optional[bool]` — Do not send push notification to customer (default false).
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L39-L87">transaction_created</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Operation_Purchase
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.webhooks.transaction_created(
    origin_request_id="X-Origin-Request-Id",
    timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
    request=Operation_Purchase(),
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

**origin_request_id:** `str` — Query identifier (UUID).
    
</dd>
</dl>

<dl>
<dd>

**timestamp:** `datetime.datetime` — Timestamp in ISO8601 date format.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Operation` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L89-L214">new_customer</a>(...)</code></summary>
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
import datetime

client = FernApi(
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.webhooks.new_customer(
    origin_request_id="X-Origin-Request-Id",
    timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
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

**origin_request_id:** `str` — Query identifier (UUID).
    
</dd>
</dl>

<dl>
<dd>

**timestamp:** `datetime.datetime` — Timestamp in ISO8601 date format.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Participant` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L216-L332">new_order</a>(...)</code></summary>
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
import datetime

client = FernApi(
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.webhooks.new_order(
    origin_request_id="X-Origin-Request-Id",
    timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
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

**origin_request_id:** `str` — Query identifier (UUID).
    
</dd>
</dl>

<dl>
<dd>

**timestamp:** `datetime.datetime` — Timestamp in ISO8601 date format.
    
</dd>
</dl>

<dl>
<dd>

**request:** `GoodsOrderDetailed` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Goods
<details><summary><code>client.goods.<a href="src/fern/goods/client.py#L32-L76">list_of_items_categories</a>(...) -> GetGoodsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List of items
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.goods.list_of_items_categories()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**max:** `typing.Optional[int]` — Limit number of results in response.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Rows count to skip.
    
</dd>
</dl>

<dl>
<dd>

**node_id:** `typing.Optional[int]` — Filter items by category ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.goods.<a href="src/fern/goods/client.py#L78-L176">create_item_category</a>(...) -> GoodsDetailed</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creation of an item or category in UDS. After successful creation, the item will be displayed in the UDS, and the ID of the created category can be used to specify 'nodeId' when creating other items, as well as to get a list of products. 

### Key aspects 
* The type of the edited object is indicated in the `data.type` field.  
3 values allowed: 
- `CATEGORY` - to create a category; 
- `ITEM` - to create an item; 
- `VARYING_ITEM` - to create an item with options;  
* You can create a subcategory within a category (three levels of nesting are allowed).  
* You can create 20 categories in the main list, 20 subcategories for each category and 20 subcategories for each subcategory.  
* To create an item without category, specify the value `null` in the` nodeId` field.  
* To create an item without quantity limit, send the value `null` in the` inStock` field.   

### Errors 
|Status|Error code|Description| 
|--- |--- |--- | 
| `400` |badRequest|Validation errors occurred. Refer to the `errors` field for detailed error information. 
| `400` | goods.nodeIndex.invalid| Specification of the identifier `nodeId` to create a category is not allowed| 
| `400` |goods.limitIsReached|Quantity limit exceeded| 
| `401` |unauthorized|API key or company id are incorrect.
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
from fern import FernApi, GoodsData_Category
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.goods.create_item_category(
    name="name",
    data=GoodsData_Category(),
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

**request:** `GoodsDetailed` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.goods.<a href="src/fern/goods/client.py#L178-L211">get_item_category_information</a>(...) -> GoodsDetailed</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get item/category information by ID.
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.goods.get_item_category_information(
    id=1000000,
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

**id:** `int` — Object ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.goods.<a href="src/fern/goods/client.py#L213-L312">update_item_category</a>(...) -> GoodsDetailed</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

### Key aspects 
* The type of the edited object is indicated in the `data.type` field.  

3 values allowed: 
- `CATEGORY` - to create a category; 
- `ITEM` - to create an item; 
- `VARYING_ITEM` - to create an item with options; 
* To move an item to another category, specify the category ID in `nodeId`; n* Moving a category into another category is not allowed; 
* For an item to become uncategorized, specify the value `null` in the` nodeId` field. 

### Errors 
Status|Error code|Description 
--- |--- |---  
 `400` | goods.nodeIndex.invalid| Specification of the identifier `nodeId` to create a category is not allowed 
 `400` | goods.limitIsReached|Quantity limit exceeded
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
from fern import FernApi, GoodsData_Category
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.goods.update_item_category(
    id_=1000000,
    name="name",
    data=GoodsData_Category(),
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

**id:** `int` — Object ID.
    
</dd>
</dl>

<dl>
<dd>

**request:** `GoodsDetailed` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.goods.<a href="src/fern/goods/client.py#L314-L344">delete_item_category</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete item/category by its ID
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.goods.delete_item_category(
    id=1000000,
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

**id:** `int` — Object ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.goods.<a href="src/fern/goods/client.py#L346-L381">get_item_category_information_by_external_identifier</a>(...) -> GoodsDetailed</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get item/category information by external identifier.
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.goods.get_item_category_information_by_external_identifier(
    external_id="externalId",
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

**external_id:** `str` — Object external identifier.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.goods.<a href="src/fern/goods/client.py#L383-L482">update_item_category_by_external_identifier</a>(...) -> GoodsDetailed</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

### Key aspects 
* The type of the edited object is indicated in the `data.type` field.  

3 values allowed: 
- `CATEGORY` - to create a category; 
- `ITEM` - to create an item; 
- `VARYING_ITEM` - to create an item with options; 
* To move an item to another category, specify the category ID in `nodeId`; 
* For an item to become uncategorized, specify the value `null` in the` nodeId` field. 

### Errors 
Status|Error code|Description 
--- |--- |---  
 `400` | goods.nodeIndex.invalid| Specification of the identifier `nodeId` to create a category is not allowed 
 `404` | notFound| Item with this external identifier not found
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
from fern import FernApi, GoodsData_Category
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.goods.update_item_category_by_external_identifier(
    external_id_="externalId",
    name="name",
    data=GoodsData_Category(),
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

**external_id:** `str` — Object external identifier.
    
</dd>
</dl>

<dl>
<dd>

**request:** `GoodsDetailed` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.goods.<a href="src/fern/goods/client.py#L484-L518">delete_item_category_by_external_identifier</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete item/category by external identifier.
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.goods.delete_item_category_by_external_identifier(
    external_id="externalId",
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

**external_id:** `str` — Object external identifier.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## GoodsOrder
<details><summary><code>client.goods_order.<a href="src/fern/goods_order/client.py#L36-L69">order_detailed_info</a>(...) -> GoodsOrderDetailed</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Order detailed info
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.goods_order.order_detailed_info(
    id=1000000,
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

**id:** `int` — Object ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.goods_order.<a href="src/fern/goods_order/client.py#L71-L114">change_the_order</a>(...) -> GoodsOrderDetailed</code></summary>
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.goods_order.change_the_order(
    id=1000000,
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

**id:** `int` — Object ID.
    
</dd>
</dl>

<dl>
<dd>

**delivery_case:** `typing.Optional[DeliveryCase]` 
    
</dd>
</dl>

<dl>
<dd>

**items:** `typing.Optional[typing.List[GoodsOrderUpdateItemsItem]]` — Items information.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.goods_order.<a href="src/fern/goods_order/client.py#L116-L149">completes_the_order</a>(...) -> PostGoodsOrdersIdCompleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Completes the order with the ID and creates a transaction.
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.goods_order.completes_the_order(
    id=1000000,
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

**id:** `int` — Object ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.goods_order.<a href="src/fern/goods_order/client.py#L151-L184">generate_code_to_complete_the_order</a>(...) -> PostGoodsOrdersIdCodeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generate code to complete the order with the ID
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.goods_order.generate_code_to_complete_the_order(
    id=1000000,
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

**id:** `int` — Object ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.goods_order.<a href="src/fern/goods_order/client.py#L186-L231">change_goods_order_processing_status</a>(...) -> GoodsOrderDetailed</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Method to change an goods order processing status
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
from fern.goods_order import PostGoodsOrdersIdChangeStatusRequestOrderStatus

client = FernApi(
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.goods_order.change_goods_order_processing_status(
    id=1000000,
    order_status=PostGoodsOrdersIdChangeStatusRequestOrderStatus.WAITING_PAYMENT,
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

**id:** `int` — Object ID.
    
</dd>
</dl>

<dl>
<dd>

**order_status:** `PostGoodsOrdersIdChangeStatusRequestOrderStatus` — Order processing status.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.goods_order.<a href="src/fern/goods_order/client.py#L233-L266">cancel_goods_order</a>(...) -> GoodsOrderDetailed</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Method to cancel an goods order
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.goods_order.cancel_goods_order(
    id=1000000,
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

**id:** `int` — Object ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ImageUploading
<details><summary><code>client.image_uploading.<a href="src/fern/image_uploading/client.py#L29-L62">generate_image_upload_presigned_url</a>(...) -> PostImageUploadUrlResponse</code></summary>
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.image_uploading.generate_image_upload_presigned_url(
    content_type="image/jpeg",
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

**content_type:** `str` — Image file content type.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Tags
<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L26-L52">list_of_company_tags</a>() -> GetTagsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Request company tags.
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
    username="<username>",
    password="<password>",
    signature="<X-Signature>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tags.list_of_company_tags()

```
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

