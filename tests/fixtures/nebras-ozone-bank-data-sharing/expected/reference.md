# Reference
## accounts
<details><summary><code>client.accounts.<a href="src/fern/accounts/client.py#L27-L79">find_accounts</a>(...) -> AccountsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the list of accounts that match the value of the `accountIds` parameter.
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
    o3provider_id="<o3-provider-id>",
    o3aspsp_id="<o3-aspsp-id>",
    o3caller_org_id="<o3-caller-org-id>",
    o3caller_client_id="<o3-caller-client-id>",
    o3caller_software_statement_id="<o3-caller-software-statement-id>",
    o3api_uri="<o3-api-uri>",
    o3api_operation="<o3-api-operation>",
    o3ozone_interaction_id="<o3-ozone-interaction-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.accounts.find_accounts(
    account_ids="accountIds",
    page=1,
    page_size=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_ids:** `str` — Comma separated ids of the accounts to be returned.
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Page of results to request (standard pagination)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `int` — Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.accounts.<a href="src/fern/accounts/client.py#L81-L123">find_by_account_id</a>(...) -> AccountResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the account details for the account indicated by the value of the `accountId` parameter.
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
    o3provider_id="<o3-provider-id>",
    o3aspsp_id="<o3-aspsp-id>",
    o3caller_org_id="<o3-caller-org-id>",
    o3caller_client_id="<o3-caller-client-id>",
    o3caller_software_statement_id="<o3-caller-software-statement-id>",
    o3api_uri="<o3-api-uri>",
    o3api_operation="<o3-api-operation>",
    o3ozone_interaction_id="<o3-ozone-interaction-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.accounts.find_by_account_id(
    account_id="accountId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `str` — Id of the account to be queried
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## balances
<details><summary><code>client.balances.<a href="src/fern/balances/client.py#L26-L78">find_balances_by_account_id</a>(...) -> BalancesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The financial institution may return more than one balance record for each account. Each array element represents a balance of a different type, mapped to a specific ISO 20022 code.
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
    o3provider_id="<o3-provider-id>",
    o3aspsp_id="<o3-aspsp-id>",
    o3caller_org_id="<o3-caller-org-id>",
    o3caller_client_id="<o3-caller-client-id>",
    o3caller_software_statement_id="<o3-caller-software-statement-id>",
    o3api_uri="<o3-api-uri>",
    o3api_operation="<o3-api-operation>",
    o3ozone_interaction_id="<o3-ozone-interaction-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.balances.find_balances_by_account_id(
    account_id="accountId",
    page=1,
    page_size=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `str` — Id of the account to be queried
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Page of results to request (standard pagination)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `int` — Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## transactions
<details><summary><code>client.transactions.<a href="src/fern/transactions/client.py#L27-L102">find_transactions_by_account_id</a>(...) -> TransactionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return all transactions for the account, filtered on date range parameters as required.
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
    o3provider_id="<o3-provider-id>",
    o3aspsp_id="<o3-aspsp-id>",
    o3caller_org_id="<o3-caller-org-id>",
    o3caller_client_id="<o3-caller-client-id>",
    o3caller_software_statement_id="<o3-caller-software-statement-id>",
    o3api_uri="<o3-api-uri>",
    o3api_operation="<o3-api-operation>",
    o3ozone_interaction_id="<o3-ozone-interaction-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.transactions.find_transactions_by_account_id(
    account_id="abc-123",
    page=1,
    page_size=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `str` — Id of the account to be queried
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Page of results to request (standard pagination)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `int` — Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.
    
</dd>
</dl>

<dl>
<dd>

**from_booking_date_time:** `typing.Optional[TransactionFilterDateTime]` — If specified, the API should only return transactions which have a `bookingDateTime` that occurs on or after the specified date-time.
    
</dd>
</dl>

<dl>
<dd>

**to_booking_date_time:** `typing.Optional[TransactionFilterDateTime]` — If specified, the API should only return transactions which have a `bookingDateTime` that occurs on or before the specified date-time.
    
</dd>
</dl>

<dl>
<dd>

**o3fx_transactions:** `typing.Optional[bool]` — Indicates that only FX-related transactions should be returned, based on permissions set in the related consent
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## direct-debits
<details><summary><code>client.direct_debits.<a href="src/fern/direct_debits/client.py#L26-L78">find_direct_debit_by_account_id</a>(...) -> DirectDebitsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the direct debits for the account specified by the accountId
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
    o3provider_id="<o3-provider-id>",
    o3aspsp_id="<o3-aspsp-id>",
    o3caller_org_id="<o3-caller-org-id>",
    o3caller_client_id="<o3-caller-client-id>",
    o3caller_software_statement_id="<o3-caller-software-statement-id>",
    o3api_uri="<o3-api-uri>",
    o3api_operation="<o3-api-operation>",
    o3ozone_interaction_id="<o3-ozone-interaction-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.direct_debits.find_direct_debit_by_account_id(
    account_id="accountId",
    page=1,
    page_size=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `str` — Id of the account to be queried
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Page of results to request (standard pagination)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `int` — Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## scheduled-payments
<details><summary><code>client.scheduled_payments.<a href="src/fern/scheduled_payments/client.py#L26-L78">find_scheduled_payment_by_account_id</a>(...) -> ScheduledPaymentsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the scheduled payments for the account specified by the accountId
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
    o3provider_id="<o3-provider-id>",
    o3aspsp_id="<o3-aspsp-id>",
    o3caller_org_id="<o3-caller-org-id>",
    o3caller_client_id="<o3-caller-client-id>",
    o3caller_software_statement_id="<o3-caller-software-statement-id>",
    o3api_uri="<o3-api-uri>",
    o3api_operation="<o3-api-operation>",
    o3ozone_interaction_id="<o3-ozone-interaction-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.scheduled_payments.find_scheduled_payment_by_account_id(
    account_id="accountId",
    page=1,
    page_size=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `str` — Id of the account to be queried
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Page of results to request (standard pagination)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `int` — Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## standing-orders
<details><summary><code>client.standing_orders.<a href="src/fern/standing_orders/client.py#L26-L78">find_standing_order_by_account_id</a>(...) -> StandingOrdersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the standing orders for the account specified by the accountId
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
    o3provider_id="<o3-provider-id>",
    o3aspsp_id="<o3-aspsp-id>",
    o3caller_org_id="<o3-caller-org-id>",
    o3caller_client_id="<o3-caller-client-id>",
    o3caller_software_statement_id="<o3-caller-software-statement-id>",
    o3api_uri="<o3-api-uri>",
    o3api_operation="<o3-api-operation>",
    o3ozone_interaction_id="<o3-ozone-interaction-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.standing_orders.find_standing_order_by_account_id(
    account_id="accountId",
    page=1,
    page_size=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `str` — Id of the account to be queried
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Page of results to request (standard pagination)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `int` — Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## customers
<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L32-L67">find_customer</a>() -> CustomerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the customer details for the User identified by the `o3-psu-identifier` header.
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
    o3provider_id="<o3-provider-id>",
    o3aspsp_id="<o3-aspsp-id>",
    o3caller_org_id="<o3-caller-org-id>",
    o3caller_client_id="<o3-caller-client-id>",
    o3caller_software_statement_id="<o3-caller-software-statement-id>",
    o3api_uri="<o3-api-uri>",
    o3api_operation="<o3-api-operation>",
    o3ozone_interaction_id="<o3-ozone-interaction-id>",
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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L69-L138">find_customer_for_cop</a>(...) -> ConfirmationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The API is used by Ozone to find customer records from the LFI based on a confirmation of payee query.

Ozone will send a query to the LFI that identifies a customer account. The financial institution must return the customer records associated with specified account.

Ozone takes on the responsibility of implementing the COP name matching rules. The financial institution must return the customer records that match the COP query.

The financial institution may return multiple customer records for a single account. (e.g. for joint accounts)

In situations where the customer is not found, the financial institution must return a success status code `200` with an empty `data` object. e.g.
  - account is not found
  - account is under a bar
  - customer has opted out of COP

Note that this operation is not carried out under a consent and the call will not have a `o3-consent-id` header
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
    o3provider_id="<o3-provider-id>",
    o3aspsp_id="<o3-aspsp-id>",
    o3caller_org_id="<o3-caller-org-id>",
    o3caller_client_id="<o3-caller-client-id>",
    o3caller_software_statement_id="<o3-caller-software-statement-id>",
    o3api_uri="<o3-api-uri>",
    o3api_operation="<o3-api-operation>",
    o3ozone_interaction_id="<o3-ozone-interaction-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.customers.find_customer_for_cop(
    page=1,
    page_size=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `int` — Page of results to request (standard pagination)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `int` — Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Optional[ConfirmationRequestData]` — Primary data for the resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L140-L192">find_customer_by_account_id</a>(...) -> CustomersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the customer details for the account specified by the accountId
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
    o3provider_id="<o3-provider-id>",
    o3aspsp_id="<o3-aspsp-id>",
    o3caller_org_id="<o3-caller-org-id>",
    o3caller_client_id="<o3-caller-client-id>",
    o3caller_software_statement_id="<o3-caller-software-statement-id>",
    o3api_uri="<o3-api-uri>",
    o3api_operation="<o3-api-operation>",
    o3ozone_interaction_id="<o3-ozone-interaction-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.customers.find_customer_by_account_id(
    account_id="abc-123",
    page=1,
    page_size=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `str` — Id of the account to be queried
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Page of results to request (standard pagination)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `int` — Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## beneficiaries
<details><summary><code>client.beneficiaries.<a href="src/fern/beneficiaries/client.py#L26-L78">find_beneficiaries_by_account_id</a>(...) -> BeneficiariesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the beneficiaries for the account specified by the accountId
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
    o3provider_id="<o3-provider-id>",
    o3aspsp_id="<o3-aspsp-id>",
    o3caller_org_id="<o3-caller-org-id>",
    o3caller_client_id="<o3-caller-client-id>",
    o3caller_software_statement_id="<o3-caller-software-statement-id>",
    o3api_uri="<o3-api-uri>",
    o3api_operation="<o3-api-operation>",
    o3ozone_interaction_id="<o3-ozone-interaction-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.beneficiaries.find_beneficiaries_by_account_id(
    account_id="accountId",
    page=1,
    page_size=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `str` — Id of the account to be queried
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Page of results to request (standard pagination)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `int` — Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## products
<details><summary><code>client.products.<a href="src/fern/products/client.py#L26-L82">find_products</a>(...) -> ProductsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>


The API must return the products linked to the account identified by the `accountId` path parameter.

If no products are found for the account, the call must return a success status code `200` with an empty `data`
array.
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
    o3provider_id="<o3-provider-id>",
    o3aspsp_id="<o3-aspsp-id>",
    o3caller_org_id="<o3-caller-org-id>",
    o3caller_client_id="<o3-caller-client-id>",
    o3caller_software_statement_id="<o3-caller-software-statement-id>",
    o3api_uri="<o3-api-uri>",
    o3api_operation="<o3-api-operation>",
    o3ozone_interaction_id="<o3-ozone-interaction-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.products.find_products(
    account_id="accountId",
    page=1,
    page_size=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `str` — Id of the account to be queried
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Page of results to request (standard pagination)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `int` — Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## statements
<details><summary><code>client.statements.<a href="src/fern/statements/client.py#L27-L95">get_statements_by_account_id</a>(...) -> GetStatementsByAccountIdResponse</code></summary>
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
    o3provider_id="<o3-provider-id>",
    o3aspsp_id="<o3-aspsp-id>",
    o3caller_org_id="<o3-caller-org-id>",
    o3caller_client_id="<o3-caller-client-id>",
    o3caller_software_statement_id="<o3-caller-software-statement-id>",
    o3api_uri="<o3-api-uri>",
    o3api_operation="<o3-api-operation>",
    o3ozone_interaction_id="<o3-ozone-interaction-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.statements.get_statements_by_account_id(
    account_id="accountId",
    page=1,
    page_size=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `str` — Id of the account to be queried
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Page of results to request (standard pagination)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `int` — Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.
    
</dd>
</dl>

<dl>
<dd>

**from_statement_date:** `typing.Optional[datetime.date]` — Start date for filtering of the Statements on the OpeningDate field. If this is not populated, the start date will be open ended
    
</dd>
</dl>

<dl>
<dd>

**to_statement_date:** `typing.Optional[datetime.date]` — End date for filtering of the Statements on the OpeningDate.  If this is not populated, the end date will be open ended
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

