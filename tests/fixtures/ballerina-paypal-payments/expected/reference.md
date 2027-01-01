# Reference
## authorizations
<details><summary><code>client.authorizations.<a href="src/fern/authorizations/client.py#L32-L61">get</a>(...) -> Authorization2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Shows details for an authorized payment, by ID.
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

client.authorizations.get(
    authorization_id="authorization_id",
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

**authorization_id:** `str` — The PayPal-generated ID for the authorized payment to void.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authorizations.<a href="src/fern/authorizations/client.py#L63-L141">capture</a>(...) -> Capture2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Captures an authorized payment, by ID.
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
from fern import FernApi, Money
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authorizations.capture(
    authorization_id="authorization_id",
    invoice_id="INVOICE-123",
    note_to_payer="If the ordered color is not available, we will substitute with a different color free of charge.",
    amount=Money(
        currency_code="USD",
        value="10.99",
    ),
    final_capture=True,
    soft_descriptor="Bob\'s Custom Sweaters",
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

**authorization_id:** `str` — The PayPal-generated ID for the authorized payment to void.
    
</dd>
</dl>

<dl>
<dd>

**prefer:** `typing.Literal` — The preferred server response upon successful completion of the request. Value is:<ul><li><code>return=minimal</code>. The server returns a minimal response to optimize communication between the API caller and the server. A minimal response includes the <code>id</code>, <code>status</code> and HATEOAS links.</li><li><code>return=representation</code>. The server returns a complete resource representation, including the current state of the resource.</li></ul>
    
</dd>
</dl>

<dl>
<dd>

**pay_pal_request_id:** `typing.Optional[str]` — The server stores keys for 45 days.
    
</dd>
</dl>

<dl>
<dd>

**invoice_id:** `typing.Optional[str]` — The API caller-provided external invoice number for this order. Appears in both the payer's transaction history and the emails that the payer receives.
    
</dd>
</dl>

<dl>
<dd>

**note_to_payer:** `typing.Optional[str]` — An informational note about this settlement. Appears in both the payer's transaction history and the emails that the payer receives.
    
</dd>
</dl>

<dl>
<dd>

**amount:** `typing.Optional[Money]` 
    
</dd>
</dl>

<dl>
<dd>

**final_capture:** `typing.Optional[bool]` — Indicates whether you can make additional captures against the authorized payment. Set to `true` if you do not intend to capture additional payments against the authorization. Set to `false` if you intend to capture additional payments against the authorization.
    
</dd>
</dl>

<dl>
<dd>

**payment_instruction:** `typing.Optional[PaymentInstruction]` 
    
</dd>
</dl>

<dl>
<dd>

**soft_descriptor:** `typing.Optional[str]` — The payment descriptor on the payer's account statement.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authorizations.<a href="src/fern/authorizations/client.py#L143-L190">reauthorize</a>(...) -> Authorization2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reauthorizes an authorized PayPal account payment, by ID. To ensure that funds are still available, reauthorize a payment after its initial three-day honor period expires. Within the 29-day authorization period, you can issue multiple re-authorizations after the honor period expires.<br/><br/>If 30 days have transpired since the date of the original authorization, you must create an authorized payment instead of reauthorizing the original authorized payment.<br/><br/>A reauthorized payment itself has a new honor period of three days.<br/><br/>You can reauthorize an authorized payment from 4 to 29 days after the 3-day honor period. The allowed amount depends on context and geography, for example in US it is up to 115% of the original authorized amount, not to exceed an increase of $75 USD.<br/><br/>Supports only the `amount` request parameter.<blockquote><strong>Note:</strong> This request is currently not supported for Partner use cases.</blockquote>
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
from fern import FernApi, Money
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authorizations.reauthorize(
    authorization_id="authorization_id",
    amount=Money(
        currency_code="USD",
        value="10.99",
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

**authorization_id:** `str` — The PayPal-generated ID for the authorized payment to void.
    
</dd>
</dl>

<dl>
<dd>

**prefer:** `typing.Literal` — The preferred server response upon successful completion of the request. Value is:<ul><li><code>return=minimal</code>. The server returns a minimal response to optimize communication between the API caller and the server. A minimal response includes the <code>id</code>, <code>status</code> and HATEOAS links.</li><li><code>return=representation</code>. The server returns a complete resource representation, including the current state of the resource.</li></ul>
    
</dd>
</dl>

<dl>
<dd>

**pay_pal_request_id:** `typing.Optional[str]` — The server stores keys for 45 days.
    
</dd>
</dl>

<dl>
<dd>

**amount:** `typing.Optional[Money]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authorizations.<a href="src/fern/authorizations/client.py#L192-L232">void</a>(...) -> typing.Optional[Authorization2]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Voids, or cancels, an authorized payment, by ID. You cannot void an authorized payment that has been fully captured.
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

client.authorizations.void(
    authorization_id="authorization_id",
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

**authorization_id:** `str` — The PayPal-generated ID for the authorized payment to void.
    
</dd>
</dl>

<dl>
<dd>

**prefer:** `typing.Literal` — The preferred server response upon successful completion of the request. Value is:<ul><li><code>return=minimal</code>. The server returns a minimal response to optimize communication between the API caller and the server. A minimal response includes the <code>id</code>, <code>status</code> and HATEOAS links.</li><li><code>return=representation</code>. The server returns a complete resource representation, including the current state of the resource.</li></ul>
    
</dd>
</dl>

<dl>
<dd>

**pay_pal_auth_assertion:** `typing.Optional[str]` — An API-caller-provided JSON Web Token (JWT) assertion that identifies the merchant. For details, see [PayPal-Auth-Assertion](/docs/api/reference/api-requests/#paypal-auth-assertion).<blockquote><strong>Note:</strong>For three party transactions in which a partner is managing the API calls on behalf of a merchant, the partner must identify the merchant using either a PayPal-Auth-Assertion header or an access token with target_subject.</blockquote>
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## captures
<details><summary><code>client.captures.<a href="src/fern/captures/client.py#L32-L61">get</a>(...) -> Capture2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Shows details for a captured payment, by ID.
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

client.captures.get(
    capture_id="capture_id",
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

**capture_id:** `str` — The PayPal-generated ID for the captured payment to refund.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.captures.<a href="src/fern/captures/client.py#L63-L149">refund</a>(...) -> Refund</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Refunds a captured payment, by ID. For a full refund, include an empty payload in the JSON request body. For a partial refund, include an <code>amount</code> object in the JSON request body.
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
from fern import FernApi, Money, PaymentInstruction2, PlatformFee
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.captures.refund(
    capture_id="capture_id",
    amount=Money(
        currency_code="USD",
        value="10.00",
    ),
    invoice_id="INVOICE-123",
    note_to_payer="DefectiveProduct",
    payment_instruction=PaymentInstruction2(
        platform_fees=[
            PlatformFee(
                amount=Money(
                    currency_code="USD",
                    value="1.00",
                ),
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

**capture_id:** `str` — The PayPal-generated ID for the captured payment to refund.
    
</dd>
</dl>

<dl>
<dd>

**prefer:** `typing.Literal` — The preferred server response upon successful completion of the request. Value is:<ul><li><code>return=minimal</code>. The server returns a minimal response to optimize communication between the API caller and the server. A minimal response includes the <code>id</code>, <code>status</code> and HATEOAS links.</li><li><code>return=representation</code>. The server returns a complete resource representation, including the current state of the resource.</li></ul>
    
</dd>
</dl>

<dl>
<dd>

**pay_pal_request_id:** `typing.Optional[str]` — The server stores keys for 45 days.
    
</dd>
</dl>

<dl>
<dd>

**pay_pal_auth_assertion:** `typing.Optional[str]` — An API-caller-provided JSON Web Token (JWT) assertion that identifies the merchant. For details, see [PayPal-Auth-Assertion](/docs/api/reference/api-requests/#paypal-auth-assertion).<blockquote><strong>Note:</strong>For three party transactions in which a partner is managing the API calls on behalf of a merchant, the partner must identify the merchant using either a PayPal-Auth-Assertion header or an access token with target_subject.</blockquote>
    
</dd>
</dl>

<dl>
<dd>

**amount:** `typing.Optional[Money]` 
    
</dd>
</dl>

<dl>
<dd>

**custom_id:** `typing.Optional[str]` — The API caller-provided external ID. Used to reconcile API caller-initiated transactions with PayPal transactions. Appears in transaction and settlement reports. The pattern is defined by an external party and supports Unicode.
    
</dd>
</dl>

<dl>
<dd>

**invoice_id:** `typing.Optional[str]` — The API caller-provided external invoice ID for this order. The pattern is defined by an external party and supports Unicode.
    
</dd>
</dl>

<dl>
<dd>

**note_to_payer:** `typing.Optional[str]` — The reason for the refund. Appears in both the payer's transaction history and the emails that the payer receives. The pattern is defined by an external party and supports Unicode.
    
</dd>
</dl>

<dl>
<dd>

**payment_instruction:** `typing.Optional[PaymentInstruction2]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## refunds
<details><summary><code>client.refunds.<a href="src/fern/refunds/client.py#L26-L55">get</a>(...) -> Refund</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Shows details for a refund, by ID.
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

client.refunds.get(
    refund_id="refund_id",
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

**refund_id:** `str` — The PayPal-generated ID for the refund for which to show details.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

