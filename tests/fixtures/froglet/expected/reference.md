# Reference
## Hosted Trial
<details><summary><code>client.hosted_trial.<a href="src/fern/hosted_trial/client.py#L26-L52">get_hosted_trial_preflight</a>() -> GetHostedTrialPreflightResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the client capabilities, authorized scope, and demo-service boundary required to run the public hosted proof. This endpoint is intended for LLM and MCP clients before they mint a session token. It does not require a session bearer token, but public origin deployments may gate it behind the hosted-trial worker/origin secret.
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

client.hosted_trial.get_hosted_trial_preflight()

```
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

## Common
<details><summary><code>client.common.<a href="src/fern/common/client.py#L28-L52">get_health</a>() -> GetHealthResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a static `{"status":"ok","service":"froglet"}` body. Suitable for use as a liveness probe.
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

client.common.get_health()

```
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

<details><summary><code>client.common.<a href="src/fern/common/client.py#L54-L78">get_node_capabilities</a>() -> NodeCapabilities</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the full capability set of this node: version, identity, transport endpoints, execution runtimes, resource limits, payment backend, and FaaS features. Requesters use this to decide whether a node is compatible with their workload.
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

client.common.get_node_capabilities()

```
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

<details><summary><code>client.common.<a href="src/fern/common/client.py#L80-L104">get_node_identity</a>() -> IdentityInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the node's stable identifier and x-only secp256k1 public key.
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

client.common.get_node_identity()

```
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

<details><summary><code>client.common.<a href="src/fern/common/client.py#L106-L129">get_open_api_spec</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the OpenAPI specification for this node's API. The spec is served as YAML from the same source embedded in the running binary. Use this endpoint to discover the exact schema supported by a node.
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

client.common.get_open_api_spec()

```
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

## Catalog
<details><summary><code>client.catalog.<a href="src/fern/catalog/client.py#L29-L55">get_provider_descriptor</a>() -> GetProviderDescriptorResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the signed descriptor artifact for this provider. The descriptor contains the provider's identity, transport endpoints, and capability advertisement. Requesters should verify the artifact signature before trusting any of its fields.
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

client.catalog.get_provider_descriptor()

```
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

<details><summary><code>client.catalog.<a href="src/fern/catalog/client.py#L57-L83">list_provider_offers</a>() -> typing.List[ListProviderOffersResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all signed offer artifacts currently published by this provider. Only `active` offers are returned by default. Each offer specifies a priced execution profile that requesters can reference in quote requests.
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

client.catalog.list_provider_offers()

```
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

<details><summary><code>client.catalog.<a href="src/fern/catalog/client.py#L85-L111">list_provider_services</a>() -> ListProviderServicesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a structured catalog of named services hosted by this provider. Services are a higher-level abstraction over offers, including human- readable summaries, input/output schemas, and publication state.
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

client.catalog.list_provider_services()

```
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

<details><summary><code>client.catalog.<a href="src/fern/catalog/client.py#L113-L144">get_provider_service</a>(...) -> GetProviderServiceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the full record for a specific named service.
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

client.catalog.get_provider_service(
    service_id="service_id",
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

**service_id:** `str` — The service identifier (e.g. `service.echo`).
    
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

## Deals (Provider)
<details><summary><code>client.deals_provider.<a href="src/fern/deals_provider/client.py#L36-L124">create_quote</a>(...) -> CreateQuoteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The requester sends a quote request specifying the offer, their node ID, and the workload. The provider validates the workload, checks resource limits and pricing, and returns a signed `quote` artifact that can be used to open a deal. Quotes expire at the `expires_at` timestamp in the payload.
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
from fern.deals_provider import CreateQuoteRequestKind

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.deals_provider.create_quote(
    offer_id="service.echo",
    requester_id="requester_id",
    create_quote_request_kind=CreateQuoteRequestKind.CONFIDENTIAL_SERVICE,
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

**offer_id:** `str` — The offer to quote against (e.g. `service.echo`).
    
</dd>
</dl>

<dl>
<dd>

**requester_id:** `str` — The requester's node ID (hex x-only secp256k1 public key).
    
</dd>
</dl>

<dl>
<dd>

**create_quote_request_kind:** `CreateQuoteRequestKind` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_sats:** `typing.Optional[int]` — Optional ceiling on the total price (base + success fee) in satoshis. The provider will reject the quote if its price exceeds this value.
    
</dd>
</dl>

<dl>
<dd>

**execution:** `typing.Optional[typing.Dict[str, typing.Any]]` — Describes a Python, container, WASM, or builtin execution. The full `ExecutionWorkload` struct fields depend on runtime.
    
</dd>
</dl>

<dl>
<dd>

**create_quote_request_submission:** `typing.Optional[CreateQuoteRequestSubmission]` — OCI image reference for a WASM module.
    
</dd>
</dl>

<dl>
<dd>

**kinds:** `typing.Optional[typing.List[str]]` — Event kind strings to query.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of events to return.
    
</dd>
</dl>

<dl>
<dd>

**confidential_session_hash:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**service_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_envelope:** `typing.Optional[typing.Dict[str, typing.Any]]` — Encrypted request envelope for the confidential session.
    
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

<details><summary><code>client.deals_provider.<a href="src/fern/deals_provider/client.py#L126-L234">create_deal</a>(...) -> DealRecord</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The requester submits a signed `deal` artifact alongside the previously obtained signed `quote` and the workload spec. The provider verifies both artifacts, checks that the deal payment hash is consistent, and begins execution (or queues a payment step for Lightning settlement). Returns a `DealRecord` with the initial status.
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
from fern import FernApi, SignedArtifact
from fern.environment import FernApiEnvironment
from fern.deals_provider import CreateDealRequestKind

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.deals_provider.create_deal(
    quote=SignedArtifact(
        artifact_type="deal",
        schema_version="froglet/v1",
        signer="abcd1234...",
        created_at=1000000,
        payload_hash="payload_hash",
        payload={
            "key": "value"
        },
        signature="signature",
    ),
    deal=SignedArtifact(
        artifact_type="deal",
        schema_version="froglet/v1",
        signer="abcd1234...",
        created_at=1000000,
        payload_hash="payload_hash",
        payload={
            "key": "value"
        },
        signature="signature",
    ),
    create_deal_request_kind=CreateDealRequestKind.CONFIDENTIAL_SERVICE,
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

**quote:** `SignedArtifact` — The signed quote artifact obtained from `POST /v1/provider/quotes`.
    
</dd>
</dl>

<dl>
<dd>

**deal:** `SignedArtifact` — The requester-signed deal artifact.
    
</dd>
</dl>

<dl>
<dd>

**create_deal_request_kind:** `CreateDealRequestKind` 
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `typing.Optional[str]` — Optional idempotency key (max 128 bytes). If a deal with this key already exists for the same requester, the existing deal record is returned instead of creating a new one.
    
</dd>
</dl>

<dl>
<dd>

**payment:** `typing.Optional[ProvidedPayment]` 
    
</dd>
</dl>

<dl>
<dd>

**execution:** `typing.Optional[typing.Dict[str, typing.Any]]` — Describes a Python, container, WASM, or builtin execution. The full `ExecutionWorkload` struct fields depend on runtime.
    
</dd>
</dl>

<dl>
<dd>

**create_deal_request_submission:** `typing.Optional[CreateDealRequestSubmission]` — OCI image reference for a WASM module.
    
</dd>
</dl>

<dl>
<dd>

**kinds:** `typing.Optional[typing.List[str]]` — Event kind strings to query.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of events to return.
    
</dd>
</dl>

<dl>
<dd>

**confidential_session_hash:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**service_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_envelope:** `typing.Optional[typing.Dict[str, typing.Any]]` — Encrypted request envelope for the confidential session.
    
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

<details><summary><code>client.deals_provider.<a href="src/fern/deals_provider/client.py#L236-L265">get_deal_status</a>(...) -> DealRecord</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the current `DealRecord` for a deal submitted to this provider. Poll this endpoint to observe status transitions. When `status` is `result_ready` or `succeeded` the `result` and `receipt` fields are populated.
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

client.deals_provider.get_deal_status(
    deal_id="deal_id",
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

**deal_id:** `str` — The deal identifier (artifact hash of the `deal` artifact).
    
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

## Settlement (Provider)
<details><summary><code>client.settlement_provider.<a href="src/fern/settlement_provider/client.py#L33-L81">release_deal_preimage</a>(...) -> DealRecord</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The requester calls this after confirming the result. Supplying the `success_preimage` allows the provider to settle the success-fee invoice. Optionally the requester can supply `expected_result_hash` for the provider to verify before releasing.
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

client.settlement_provider.release_deal_preimage(
    deal_id="deal_id",
    success_preimage="success_preimage",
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

**deal_id:** `str` — Deal identifier.
    
</dd>
</dl>

<dl>
<dd>

**success_preimage:** `str` — Hex-encoded 32-byte preimage whose SHA-256 matches the `success_payment_hash` in the deal.
    
</dd>
</dl>

<dl>
<dd>

**expected_result_hash:** `typing.Optional[str]` — Optional SHA-256 of the expected result. If supplied, the provider will verify the actual result hash matches before releasing the preimage.
    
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

<details><summary><code>client.settlement_provider.<a href="src/fern/settlement_provider/client.py#L83-L120">mock_pay_deal</a>(...) -> DealRecord</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Simulates Lightning payment on both invoice bundle legs. Only available when the node is running in `mock_hold_invoice` payment mode. Used in integration tests and local development to advance deals without a real Lightning node.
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

client.settlement_provider.mock_pay_deal(
    deal_id="deal_id",
    success_preimage="success_preimage",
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

**deal_id:** `str` — Deal identifier.
    
</dd>
</dl>

<dl>
<dd>

**success_preimage:** `str` — Hex-encoded 32-byte preimage to settle the success-fee invoice.
    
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

<details><summary><code>client.settlement_provider.<a href="src/fern/settlement_provider/client.py#L122-L153">get_deal_invoice_bundle</a>(...) -> GetDealInvoiceBundleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the signed `invoice_bundle` artifact for a deal that uses Lightning settlement. Contains two BOLT-11 hold invoices: `base_fee` (must be paid before execution) and `success_fee` (settled on success by the requester releasing the preimage).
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

client.settlement_provider.get_deal_invoice_bundle(
    deal_id="deal_id",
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

**deal_id:** `str` — Deal identifier.
    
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

<details><summary><code>client.settlement_provider.<a href="src/fern/settlement_provider/client.py#L155-L229">verify_invoice_bundle</a>(...) -> VerifyInvoiceBundleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Verifies the signature on an invoice bundle artifact and validates that it is correctly bound to the provided quote and deal artifacts. Returns a report listing any validation issues found.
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
from fern import FernApi, SignedArtifact
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.settlement_provider.verify_invoice_bundle(
    bundle=SignedArtifact(
        artifact_type="deal",
        schema_version="froglet/v1",
        signer="abcd1234...",
        created_at=1000000,
        payload_hash="payload_hash",
        payload={
            "key": "value"
        },
        signature="signature",
    ),
    quote=SignedArtifact(
        artifact_type="deal",
        schema_version="froglet/v1",
        signer="abcd1234...",
        created_at=1000000,
        payload_hash="payload_hash",
        payload={
            "key": "value"
        },
        signature="signature",
    ),
    deal=SignedArtifact(
        artifact_type="deal",
        schema_version="froglet/v1",
        signer="abcd1234...",
        created_at=1000000,
        payload_hash="payload_hash",
        payload={
            "key": "value"
        },
        signature="signature",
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

**bundle:** `SignedArtifact` — The signed invoice bundle artifact to verify.
    
</dd>
</dl>

<dl>
<dd>

**quote:** `SignedArtifact` — The signed quote artifact the bundle is bound to.
    
</dd>
</dl>

<dl>
<dd>

**deal:** `SignedArtifact` — The signed deal artifact the bundle is bound to.
    
</dd>
</dl>

<dl>
<dd>

**requester_id:** `typing.Optional[str]` — Optional requester ID to verify. If omitted, the check is skipped.
    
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

<details><summary><code>client.settlement_provider.<a href="src/fern/settlement_provider/client.py#L231-L270">verify_receipt</a>(...) -> VerifyReceiptResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Verifies the BIP340 Schnorr signature and semantic integrity of a `receipt` SignedArtifact. Returns a simple `{valid: bool}` response plus any validation issues.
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
from fern import FernApi, SignedArtifact
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.settlement_provider.verify_receipt(
    receipt=SignedArtifact(
        artifact_type="deal",
        schema_version="froglet/v1",
        signer="abcd1234...",
        created_at=1000000,
        payload_hash="payload_hash",
        payload={
            "key": "value"
        },
        signature="signature",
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

**receipt:** `SignedArtifact` — The signed receipt artifact to verify.
    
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
<details><summary><code>client.events.<a href="src/fern/events/client.py#L35-L73">publish_event</a>(...) -> PublishEventResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Stores a signed node event in the local event ledger. The event must be signed by the local node key. Maximum content size is 64 KiB. Events are retrievable via `POST /v1/node/events/query`.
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
from fern import FernApi, NodeEventEnvelope
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.publish_event(
    event=NodeEventEnvelope(
        id="id",
        pubkey="pubkey",
        created_at=1000000,
        kind="kind",
        tags=[
            [
                "tags"
            ]
        ],
        content="content",
        sig="sig",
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

**event:** `NodeEventEnvelope` 
    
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

<details><summary><code>client.events.<a href="src/fern/events/client.py#L75-L119">query_events</a>(...) -> QueryEventsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns stored node events matching the requested `kinds`. Results are ordered by `created_at` descending. The default page size is 100 and the hard maximum is 500.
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

client.events.query_events(
    kinds=[
        "froglet.deal.created",
        "froglet.deal.succeeded"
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

**kinds:** `typing.List[str]` — Event kind strings to filter by (maximum 100 kinds per request).
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of events to return (default 100, max 500).
    
</dd>
</dl>

<dl>
<dd>

**payment:** `typing.Optional[ProvidedPayment]` — Optional payment token if the provider charges for queries.
    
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

<details><summary><code>client.events.<a href="src/fern/events/client.py#L121-L159">verify_curated_list</a>(...) -> VerifyCuratedListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Verifies the signature and structure of a curator-signed list of provider IDs. Returns the list hash, curator identity, and expiry.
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
from fern import FernApi, SignedArtifact
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.verify_curated_list(
    curated_list=SignedArtifact(
        artifact_type="deal",
        schema_version="froglet/v1",
        signer="abcd1234...",
        created_at=1000000,
        payload_hash="payload_hash",
        payload={
            "key": "value"
        },
        signature="signature",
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

**curated_list:** `SignedArtifact` 
    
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

<details><summary><code>client.events.<a href="src/fern/events/client.py#L161-L192">verify_nostr_event</a>(...) -> VerifyNostrEventResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Verifies the BIP-340 Schnorr signature on a Nostr event and validates the event ID. Returns the event ID, pubkey, and kind on success.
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

client.events.verify_nostr_event(
    event={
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

**event:** `typing.Dict[str, typing.Any]` — A NIP-01 Nostr event object.
    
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

## Settlement
<details><summary><code>client.settlement.<a href="src/fern/settlement/client.py#L29-L69">stripe_webhook</a>(...) -> StripeWebhookResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Public Stripe webhook receiver for local/self-hosted Stripe MPP nodes. The route requires `FROGLET_STRIPE_WEBHOOK_SECRET`, verifies the raw request body against the `Stripe-Signature` header, and records each Stripe event id once so retries are idempotent. Use an HTTPS URL in Stripe test or live mode.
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

client.settlement.stripe_webhook(
    stripe_signature="Stripe-Signature",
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

**stripe_signature:** `str` — Stripe webhook signature header (`t=...,v1=...`).
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Dict[str, typing.Any]` 
    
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

## Execution
<details><summary><code>client.execution.<a href="src/fern/execution/client.py#L32-L78">execute_wasm</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Submits an inline WASM module (hex-encoded) with input for immediate execution. Blocks until execution completes or the per-node timeout elapses. Maximum module size is 512 KiB (hex). Maximum input is 128 KiB (hex). Only available on the runtime port and requires runtime bearer authentication.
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
from fern.execution import ExecuteWasmRequestSubmission

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.execution.execute_wasm(
    submission=ExecuteWasmRequestSubmission(
        schema_version="schema_version",
        submission_type="submission_type",
        workload={
            "key": "value"
        },
        module_bytes_hex="module_bytes_hex",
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

**submission:** `ExecuteWasmRequestSubmission` — WASM submission details.
    
</dd>
</dl>

<dl>
<dd>

**payment:** `typing.Optional[ProvidedPayment]` 
    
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

<details><summary><code>client.execution.<a href="src/fern/execution/client.py#L80-L126">create_job</a>(...) -> JobRecord</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Enqueues an async job. Supported job kinds: `wasm` (inline module), `oci_wasm` (OCI image reference), and `execution` (arbitrary execution workload). The job ID is returned immediately; poll `GET /v1/node/jobs/{job_id}` for status. An optional `idempotency_key` ensures at-most-once creation. Priced async jobs do not currently support token-based settlement: Lightning-priced work must use the signed quote/deal flow, and Stripe/x402 paid work must use synchronous `/v1/node/events/query` or `/v1/node/execute/wasm` until durable async payment reservations are implemented. Requires runtime bearer authentication.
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
from fern.execution import CreateJobRequestKind

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.execution.create_job(
    kind=CreateJobRequestKind.WASM,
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

**kind:** `CreateJobRequestKind` — Job variant discriminator.
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `typing.Optional[str]` — Optional idempotency key (max 128 bytes). Repeated requests with the same key return the existing job.
    
</dd>
</dl>

<dl>
<dd>

**payment:** `typing.Optional[ProvidedPayment]` — Reserved for future paid async-job support. Current priced async jobs are rejected before payment reservation.
    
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

<details><summary><code>client.execution.<a href="src/fern/execution/client.py#L128-L157">get_job_status</a>(...) -> JobRecord</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the current state of an async job. When `status` is `succeeded`, the `result` field contains the execution output. When `status` is `failed`, the `error` field is populated. Requires runtime bearer authentication.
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

client.execution.get_job_status(
    job_id="job_id",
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

**job_id:** `str` — Hex job identifier returned by `POST /v1/node/jobs`.
    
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

## Deals (Runtime)
<details><summary><code>client.deals_runtime.<a href="src/fern/deals_runtime/client.py#L37-L95">runtime_find_invocation</a>(...) -> RuntimeFindInvocationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reads the authenticated requester's local ledger without contacting the provider, creating work, consuming an invitation or initiating payment. Requires the original service, canonical JSON input hash, and at least one provider reference; supplied references must all match. A completed result can be recovered after unpublish or provider shutdown. Pending records remain pending; use the deal-status route to refresh them.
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

client.deals_runtime.runtime_find_invocation(
    idempotency_key="idempotency_key",
    service_id="service_id",
    input_hash="input_hash",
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

**idempotency_key:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**service_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**input_hash:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**provider_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**provider_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_sats:** `typing.Optional[int]` 
    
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

<details><summary><code>client.deals_runtime.<a href="src/fern/deals_runtime/client.py#L97-L197">runtime_create_deal</a>(...) -> RuntimeCreateDealResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Orchestrates the full quote-and-deal flow against a remote provider: fetches the descriptor, obtains a quote, builds and signs the deal artifact, and submits it to the provider. Returns the signed quote and the resulting `RequesterDealRecord`. If Lightning settlement is required, a `payment_intent` is included with the invoices to pay.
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
from fern.deals_runtime import RuntimeCreateDealRequestProvider, RuntimeCreateDealRequestKind

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.deals_runtime.runtime_create_deal(
    provider=RuntimeCreateDealRequestProvider(),
    offer_id="offer_id",
    runtime_create_deal_request_kind=RuntimeCreateDealRequestKind.CONFIDENTIAL_SERVICE,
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

**provider:** `RuntimeCreateDealRequestProvider` — Provider reference. Supply at least one of `provider_id` or `provider_url`.
    
</dd>
</dl>

<dl>
<dd>

**offer_id:** `str` — The offer to use (e.g. `service.echo`).
    
</dd>
</dl>

<dl>
<dd>

**runtime_create_deal_request_kind:** `RuntimeCreateDealRequestKind` 
    
</dd>
</dl>

<dl>
<dd>

**max_price_sats:** `typing.Optional[int]` — Optional price ceiling in satoshis. The deal is aborted if the provider's quote exceeds this amount.
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `typing.Optional[str]` — Optional idempotency key (max 128 bytes).
    
</dd>
</dl>

<dl>
<dd>

**payment:** `typing.Optional[ProvidedPayment]` 
    
</dd>
</dl>

<dl>
<dd>

**execution:** `typing.Optional[typing.Dict[str, typing.Any]]` — Describes a Python, container, WASM, or builtin execution. The full `ExecutionWorkload` struct fields depend on runtime.
    
</dd>
</dl>

<dl>
<dd>

**runtime_create_deal_request_submission:** `typing.Optional[RuntimeCreateDealRequestSubmission]` — OCI image reference for a WASM module.
    
</dd>
</dl>

<dl>
<dd>

**kinds:** `typing.Optional[typing.List[str]]` — Event kind strings to query.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of events to return.
    
</dd>
</dl>

<dl>
<dd>

**confidential_session_hash:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**service_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_envelope:** `typing.Optional[typing.Dict[str, typing.Any]]` — Encrypted request envelope for the confidential session.
    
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

<details><summary><code>client.deals_runtime.<a href="src/fern/deals_runtime/client.py#L199-L230">runtime_get_deal</a>(...) -> RuntimeGetDealResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetches the latest state of an outbound deal by syncing with the remote provider. Verifies the provider's receipt signature before updating the local state. Returns the `RequesterDealRecord`.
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

client.deals_runtime.runtime_get_deal(
    deal_id="deal_id",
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

**deal_id:** `str` — Deal identifier (artifact hash of the requester-signed deal).
    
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

<details><summary><code>client.deals_runtime.<a href="src/fern/deals_runtime/client.py#L232-L273">runtime_archive_subject</a>(...) -> RuntimeArchiveSubjectResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Exports a full cryptographic archive for a deal or job, including all signed artifacts, feed entries, execution evidence records, and Lightning invoice bundles. Useful for auditing and dispute resolution.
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
from fern.deals_runtime import RuntimeArchiveSubjectRequestSubjectKind

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.deals_runtime.runtime_archive_subject(
    subject_kind=RuntimeArchiveSubjectRequestSubjectKind.DEAL,
    subject_id="subject_id",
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

**subject_kind:** `RuntimeArchiveSubjectRequestSubjectKind` — Archive subject type. One of `deal`, `job`.
    
</dd>
</dl>

<dl>
<dd>

**subject_id:** `str` — The deal ID or job ID to archive.
    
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

## Discovery (Runtime)
<details><summary><code>client.discovery_runtime.<a href="src/fern/discovery_runtime/client.py#L28-L70">runtime_search</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Searches the configured marketplace. Requires `FROGLET_MARKETPLACE_URL` to be set. REST marketplaces are queried through `/v1/offers` and `/v1/providers`; older Froglet-native marketplace service deployments may still be reached through the `marketplace.search` deal flow.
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

client.discovery_runtime.runtime_search()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**offer_kind:** `typing.Optional[str]` — Filter by offer kind (e.g. `compute.execution.v1`).
    
</dd>
</dl>

<dl>
<dd>

**runtime:** `typing.Optional[str]` — Filter by execution runtime (e.g. `python`, `wasm`).
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of results (default 20).
    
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

<details><summary><code>client.discovery_runtime.<a href="src/fern/discovery_runtime/client.py#L72-L103">runtime_get_provider_details</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetches descriptor and offer details for a specific provider through the configured marketplace. Requires `FROGLET_MARKETPLACE_URL`. REST marketplaces are queried through `/v1/providers/{provider_id}` and `/v1/offers`; older Froglet-native marketplace service deployments may still be reached through the `marketplace.provider` deal flow.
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

client.discovery_runtime.runtime_get_provider_details(
    provider_id="provider_id",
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

**provider_id:** `str` — Provider node ID (hex x-only secp256k1 public key).
    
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

## Settlement (Runtime)
<details><summary><code>client.settlement_runtime.<a href="src/fern/settlement_runtime/client.py#L32-L58">get_runtime_wallet_balance</a>() -> GetRuntimeWalletBalanceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the current Lightning wallet balance and payment-backend status. `balance_known` will be `false` if the backend cannot report a balance (e.g. in mock mode or when the LND connection is down).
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

client.settlement_runtime.get_runtime_wallet_balance()

```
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

<details><summary><code>client.settlement_runtime.<a href="src/fern/settlement_runtime/client.py#L60-L91">get_runtime_deal_payment_intent</a>(...) -> GetRuntimeDealPaymentIntentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the current `LightningWalletIntent` for an outbound deal. Call this to obtain invoice details, check payment state, and determine whether the preimage can be released. Poll this endpoint as invoices are paid to observe state transitions.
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

client.settlement_runtime.get_runtime_deal_payment_intent(
    deal_id="deal_id",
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

**deal_id:** `str` — Deal identifier.
    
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

<details><summary><code>client.settlement_runtime.<a href="src/fern/settlement_runtime/client.py#L93-L131">runtime_mock_pay_deal</a>(...) -> RuntimeMockPayDealResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Simulates Lightning payment for an outbound deal on the runtime side. Only functional in `mock_hold_invoice` mode. Triggers the provider's mock-pay endpoint and returns the updated deal and payment intent.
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

client.settlement_runtime.runtime_mock_pay_deal(
    deal_id="deal_id",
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

**deal_id:** `str` — Deal identifier.
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Dict[str, typing.Any]` — Empty body accepted; no fields required for mock payment.
    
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

<details><summary><code>client.settlement_runtime.<a href="src/fern/settlement_runtime/client.py#L133-L173">runtime_accept_deal</a>(...) -> RuntimeAcceptDealResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Releases the success preimage to the provider, finalizing the Lightning success-fee settlement. Call this after verifying the deal result to your satisfaction. Optionally supply `expected_result_hash` as an additional safety check.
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

client.settlement_runtime.runtime_accept_deal(
    deal_id="deal_id",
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

**deal_id:** `str` — Deal identifier.
    
</dd>
</dl>

<dl>
<dd>

**expected_result_hash:** `typing.Optional[str]` — Optional SHA-256 hash of the expected result. If supplied, the runtime verifies the actual result hash matches before releasing the preimage.
    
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

## Provider Control
<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L61-L82">list_provider_invitations</a>()</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.provider_control.list_provider_invitations()

```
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L84-L122">issue_provider_invitation</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a random access_token once with Cache-Control no-store; only its SHA-256 hash is stored. Clients send X-Froglet-Access-Token on quote and deal creation over HTTPS. A normal invocation consumes two requests; refused or failed requests also count. This is provider-wide access, not a per-service grant or operator authority. It does not bypass the provider's persistent global allowances. Credentials never belong in URLs.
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

client.provider_control.issue_provider_invitation(
    name="name",
    expires_at=1,
    max_requests=1,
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

**expires_at:** `int` — Unix seconds; future expiry within 30 days.
    
</dd>
</dl>

<dl>
<dd>

**max_requests:** `int` 
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L124-L149">revoke_provider_invitation</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.provider_control.revoke_provider_invitation(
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L151-L175">provider_safeguard_status</a>() -> ProviderSafeguardStatusResponse</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.provider_control.provider_safeguard_status()

```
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L177-L212">update_provider_pause</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.provider_control.update_provider_pause(
    paused=True,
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

**paused:** `bool` 
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L214-L235">prune_provider_disposable_cache</a>()</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.provider_control.prune_provider_disposable_cache()

```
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L237-L459">publish_provider_artifact</a>(...) -> ProviderControlMutationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Provider-control endpoint for publishing a locally built artifact as a named service through `froglet.publication-intent.v1`. When a private verification fixture is supplied, the provider executes it locally before persistence and returns `LocalVerificationEvidence` plus a `froglet.publication-revision.v1` signed statement. These are application-layer publication records, not Kernel artifacts. `starter`, `input_schema`, and `output_schema` are client guidance metadata and do not replace handler-side validation.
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
from fern import FernApi, PublicationSettlement, PublicationCurrency, PublicationLimits
from fern.environment import FernApiEnvironment
from fern.provider_control import ProviderControlPublishArtifactRequestSchemaVersion, ProviderControlPublishArtifactRequestMode

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.provider_control.publish_provider_artifact(
    schema_version=ProviderControlPublishArtifactRequestSchemaVersion.FROGLET_PUBLICATION_INTENT_V1,
    service_id="echo-json",
    inline_source="def handler(event, context):\n    return event\n",
    runtime="python",
    package_kind="inline_source",
    entrypoint_kind="handler",
    entrypoint="handler",
    contract_version="froglet.python.handler_json.v1",
    capabilities=[
        "capabilities"
    ],
    mode=ProviderControlPublishArtifactRequestMode.SYNC,
    price_sats=0,
    settlement_method=PublicationSettlement.NONE,
    price_currency=PublicationCurrency.SAT,
    limits=PublicationLimits(
        max_input_bytes=16384,
        max_runtime_ms=5000,
        max_memory_bytes=16777216,
        max_output_bytes=16384,
        fuel_limit=0,
    ),
    verification={"input": {"message": "hello"}, "expected_output": {"message": "hello"}},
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

**service_id:** `str` — Named service identifier to expose in the provider catalog.
    
</dd>
</dl>

<dl>
<dd>

**price_sats:** `int` — Legacy whole-unit success amount. When `success_fee_msat` is also supplied it must equal `price_sats * 1000`.
    
</dd>
</dl>

<dl>
<dd>

**schema_version:** `typing.Optional[ProviderControlPublishArtifactRequestSchemaVersion]` — Required for current authoring adapters; legacy direct clients may omit it.
    
</dd>
</dl>

<dl>
<dd>

**offer_id:** `typing.Optional[str]` — Optional offer id; defaults to `service_id`.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` — Optional project identifier retained in provider metadata.
    
</dd>
</dl>

<dl>
<dd>

**artifact_path:** `typing.Optional[str]` — Local artifact path for Wasm modules or Python source.
    
</dd>
</dl>

<dl>
<dd>

**wasm_module_hex:** `typing.Optional[str]` — Inline Wasm module bytes encoded as hex.
    
</dd>
</dl>

<dl>
<dd>

**inline_source:** `typing.Optional[str]` — Compatibility-only raw Python source for `runtime=python package_kind=inline_source`. Current authoring adapters submit `python_bundle` instead.
    
</dd>
</dl>

<dl>
<dd>

**python_bundle:** `typing.Optional[LockedPythonBundleEnvelopeV1]` — Current provider-private locked Python package. It is mutually exclusive with raw `inline_source`, data, Wasm, and OCI source fields and requires matching `build_evidence`.
    
</dd>
</dl>

<dl>
<dd>

**source_kind:** `typing.Optional[str]` — Optional informational source classification retained by the provider.
    
</dd>
</dl>

<dl>
<dd>

**oci_reference:** `typing.Optional[str]` — OCI image reference for `package_kind=oci_image`.
    
</dd>
</dl>

<dl>
<dd>

**oci_digest:** `typing.Optional[str]` — Digest pin for the OCI image.
    
</dd>
</dl>

<dl>
<dd>

**runtime:** `typing.Optional[str]` — Runtime hint, for example `wasm`, `python`, or `container`.
    
</dd>
</dl>

<dl>
<dd>

**package_kind:** `typing.Optional[str]` — Package kind, for example `inline_module`, `inline_source`, or `oci_image`.
    
</dd>
</dl>

<dl>
<dd>

**entrypoint_kind:** `typing.Optional[str]` — Entrypoint kind, for example `handler`, `script`, `module`, or `builtin`.
    
</dd>
</dl>

<dl>
<dd>

**entrypoint:** `typing.Optional[str]` — Entrypoint path or identifier.
    
</dd>
</dl>

<dl>
<dd>

**contract_version:** `typing.Optional[str]` — Execution contract version for the service.
    
</dd>
</dl>

<dl>
<dd>

**mounts:** `typing.Optional[typing.List[PublicationMount]]` — Authoring mount handles must be unique within the intent.
    
</dd>
</dl>

<dl>
<dd>

**capabilities:** `typing.Optional[typing.List[str]]` — Provider-required capability strings such as `compute.gpu`.
    
</dd>
</dl>

<dl>
<dd>

**data_source:** `typing.Optional[PublicationDataSource]` — Typed native read-only data snapshot; mutually exclusive with executable artifact fields. CSV package identity binds both bytes and the explicit schema.
    
</dd>
</dl>

<dl>
<dd>

**build_evidence:** `typing.Optional[PublicationBuildEvidenceV1]` — Local builder evidence validated against the resulting package binding.
    
</dd>
</dl>

<dl>
<dd>

**summary:** `typing.Optional[str]` — Human-readable service summary.
    
</dd>
</dl>

<dl>
<dd>

**starter:** `typing.Optional[str]` — Compact JSON example input for LLM/client guidance; not stronger than `input_schema`.
    
</dd>
</dl>

<dl>
<dd>

**mode:** `typing.Optional[ProviderControlPublishArtifactRequestMode]` 
    
</dd>
</dl>

<dl>
<dd>

**base_fee_msat:** `typing.Optional[int]` — Raw base leg bound into the signed offer. Divide by 1000 for the currency minor-unit amount shown in a Publication Revision.
    
</dd>
</dl>

<dl>
<dd>

**success_fee_msat:** `typing.Optional[int]` — Raw success leg bound into the signed offer. Divide by 1000 for the currency minor-unit amount shown in a Publication Revision.
    
</dd>
</dl>

<dl>
<dd>

**settlement_method:** `typing.Optional[PublicationSettlement]` 
    
</dd>
</dl>

<dl>
<dd>

**price_currency:** `typing.Optional[PublicationCurrency]` 
    
</dd>
</dl>

<dl>
<dd>

**limits:** `typing.Optional[PublicationLimits]` 
    
</dd>
</dl>

<dl>
<dd>

**publication_state:** `typing.Optional[ProviderControlPublishArtifactRequestPublicationState]` 
    
</dd>
</dl>

<dl>
<dd>

**input_schema:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**output_schema:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**verification:** `typing.Optional[VerificationFixture]` 
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L461-L504">get_managed_publication_package_request</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Read-only target/profile lookup returning the canonical package request and digest-verified base OCI manifest/config bytes.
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

client.provider_control.get_managed_publication_package_request(
    bundle={
        "key": "value"
    },
    target="target",
    profile="profile",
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

**bundle:** `ManagedPublicationBundle` 
    
</dd>
</dl>

<dl>
<dd>

**target:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**profile:** `str` 
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L506-L553">plan_managed_publication</a>(...) -> ManagedPublicationPlan</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Read-only external-operator planning; no registry, host, DNS, or cloud mutation is allowed.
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

client.provider_control.plan_managed_publication(
    bundle={
        "key": "value"
    },
    package={
        "key": "value"
    },
    target="target",
    profile="profile",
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

**bundle:** `ManagedPublicationBundle` 
    
</dd>
</dl>

<dl>
<dd>

**package:** `ManagedPublicationPackage` 
    
</dd>
</dl>

<dl>
<dd>

**target:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**profile:** `str` 
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L555-L595">upload_managed_publication_image</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ManagedPublicationPlan
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.provider_control.upload_managed_publication_image(
    plan=ManagedPublicationPlan(
        plan_hash="plan_hash",
        payload={
            "key": "value"
        },
    ),
    layout={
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

**plan:** `ManagedPublicationPlan` 
    
</dd>
</dl>

<dl>
<dd>

**layout:** `typing.Dict[str, typing.Any]` 
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L597-L639">prepare_managed_publication_durably</a>(...) -> ManagedPublicationOperationRecord</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Idempotent compare-and-match gate required before registry upload; a different plan or consent conflicts.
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
from fern import FernApi, ManagedPublicationPlan
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.provider_control.prepare_managed_publication_durably(
    plan=ManagedPublicationPlan(
        plan_hash="plan_hash",
        payload={
            "key": "value"
        },
    ),
    consent_hash="consent_hash",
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

**plan:** `ManagedPublicationPlan` 
    
</dd>
</dl>

<dl>
<dd>

**consent_hash:** `str` 
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L641-L687">build_managed_publication_capsule</a>(...) -> ManagedPublicationCapsule</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Read-only derivation of an endpoint-specific Descriptor/Offer/Revision from one exact locally verified source revision.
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
from fern import FernApi, ManagedPublicationPlan
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.provider_control.build_managed_publication_capsule(
    plan=ManagedPublicationPlan(
        plan_hash="plan_hash",
        payload={
            "key": "value"
        },
    ),
    consent_hash="consent_hash",
    revision_hash="revision_hash",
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

**plan:** `ManagedPublicationPlan` 
    
</dd>
</dl>

<dl>
<dd>

**consent_hash:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**revision_hash:** `str` 
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L689-L728">import_managed_publication</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Managed-runner endpoint. It verifies paired identity, target configuration, private local fixture, Descriptor/Offer binding, and byte-identical Revision before atomic persistence.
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

client.provider_control.import_managed_publication(
    bundle={
        "key": "value"
    },
    capsule={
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

**bundle:** `ManagedPublicationBundle` 
    
</dd>
</dl>

<dl>
<dd>

**capsule:** `ManagedPublicationCapsule` 
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L730-L769">activate_managed_publication</a>(...) -> ManagedPublicationOperationRecord</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Records every external phase before mutation, executes only exact approval hashes, and invokes pre-approved compensation on failure.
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

client.provider_control.activate_managed_publication(
    bundle={
        "key": "value"
    },
    capsule={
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

**bundle:** `ManagedPublicationBundle` 
    
</dd>
</dl>

<dl>
<dd>

**capsule:** `ManagedPublicationCapsule` 
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L771-L800">get_managed_publication_operation</a>(...) -> ManagedPublicationOperationRecord</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.provider_control.get_managed_publication_operation(
    operation_id="operation_id",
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

**operation_id:** `str` — Domain-separated Managed Publication operation identifier.
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L802-L835">reconcile_managed_publication_operation</a>(...) -> ManagedPublicationOperationRecord</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Uses read-only adapter status; unknown outcomes are not blindly replayed.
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

client.provider_control.reconcile_managed_publication_operation(
    operation_id="operation_id",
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

**operation_id:** `str` — Domain-separated Managed Publication operation identifier.
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L837-L868">compensate_managed_publication_operation</a>(...) -> ManagedPublicationOperationRecord</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.provider_control.compensate_managed_publication_operation(
    operation_id="operation_id",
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

**operation_id:** `str` — Domain-separated Managed Publication operation identifier.
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L870-L901">begin_managed_publication_registration</a>(...) -> ManagedPublicationOperationRecord</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.provider_control.begin_managed_publication_registration(
    operation_id="operation_id",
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

**operation_id:** `str` — Domain-separated Managed Publication operation identifier.
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L903-L970">complete_managed_publication_registration</a>(...) -> ManagedPublicationOperationRecord</code></summary>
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
from fern.provider_control import ManagedPublicationRegistrationStatus

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.provider_control.complete_managed_publication_registration(
    operation_id="operation_id",
    marketplace_url="marketplace_url",
    status=ManagedPublicationRegistrationStatus.ACTIVE,
    provider_id="provider_id",
    validated_offer_hash="validated_offer_hash",
    validated_revision_hash="validated_revision_hash",
    registered_at_epoch_seconds=1000000,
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

**operation_id:** `str` — Domain-separated Managed Publication operation identifier.
    
</dd>
</dl>

<dl>
<dd>

**marketplace_url:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**status:** `ManagedPublicationRegistrationStatus` 
    
</dd>
</dl>

<dl>
<dd>

**provider_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**validated_offer_hash:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**validated_revision_hash:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**registered_at_epoch_seconds:** `int` 
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L972-L1029">activate_exact_relay_transport_grant</a>(...) -> RelayTransportActivationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Atomically validates and persists the exact service, revision, activation token, approval-bound public URL, and exact relay control endpoint, then opens or shares the relay tunnel and waits for that exact endpoint to report `up`. Repeating the same request is idempotent. Configuration alone never calls this endpoint and never opens forwarding.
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

client.provider_control.activate_exact_relay_transport_grant(
    service_id="service_id",
    revision_hash="revision_hash",
    activation_token="activation_token",
    public_url="public_url",
    relay_control_url="relay_control_url",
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

**request:** `RelayTransportActivationRequest` 
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L1031-L1088">deactivate_exact_relay_transport_grant</a>(...) -> RelayTransportDeactivationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Compare-and-delete withdrawal for one exact activation. The shared tunnel stays online while any other exact publication grant remains.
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

client.provider_control.deactivate_exact_relay_transport_grant(
    service_id="service_id",
    revision_hash="revision_hash",
    activation_token="activation_token",
    public_url="public_url",
    relay_control_url="relay_control_url",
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

**request:** `RelayTransportActivationRequest` 
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L1090-L1118">list_provider_publications</a>(...) -> ProviderPublicationsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the provider-local activation state for services that have a verified immutable Publication Revision. Legacy offers without such a revision are not synthesized into this list.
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

client.provider_control.list_provider_publications()

```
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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L1120-L1149">get_provider_publication</a>(...) -> ProviderPublicationResponse</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.provider_control.get_provider_publication(
    service_id="service_id",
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

**service_id:** `str` — Canonical publication service identifier, 1-128 bytes.
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L1151-L1188">list_provider_publication_revisions</a>(...) -> ProviderPublicationRevisionsResponse</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.provider_control.list_provider_publication_revisions(
    service_id="service_id",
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

**service_id:** `str` — Canonical publication service identifier, 1-128 bytes.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L1190-L1227">get_provider_publication_revision</a>(...) -> ProviderPublicationRevisionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Loads the exact revision, verifies its signature and stored metadata, and fails with 500 rather than returning corrupt local state.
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

client.provider_control.get_provider_publication_revision(
    service_id="service_id",
    revision_hash="revision_hash",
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

**service_id:** `str` — Canonical publication service identifier, 1-128 bytes.
    
</dd>
</dl>

<dl>
<dd>

**revision_hash:** `str` — Exact immutable Publication Revision hash.
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L1229-L1275">pause_exact_provider_publication_activation</a>(...) -> ProviderPublicationMutationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Compensation-only compare-and-swap operation. Both the immutable revision hash and its opaque activation token must match current lifecycle state. A delayed request cannot pause a later resume or rollback activation of the same revision.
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

client.provider_control.pause_exact_provider_publication_activation(
    service_id="service_id",
    revision_hash="revision_hash",
    activation_token="activation_token",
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

**service_id:** `str` — Canonical publication service identifier, 1-128 bytes.
    
</dd>
</dl>

<dl>
<dd>

**revision_hash:** `str` — Exact immutable Publication Revision hash.
    
</dd>
</dl>

<dl>
<dd>

**activation_token:** `str` — Token returned for the exact revision activation being compensated. A stale token fails with 409 and cannot pause a later activation of the same revision.
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L1277-L1314">list_provider_publication_operations</a>(...) -> ProviderPublicationOperationsResponse</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.provider_control.list_provider_publication_operations(
    service_id="service_id",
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

**service_id:** `str` — Canonical publication service identifier, 1-128 bytes.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L1316-L1347">pause_provider_publication</a>(...) -> ProviderPublicationMutationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Idempotent when already paused; cannot pause an unpublished service.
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

client.provider_control.pause_provider_publication(
    service_id="service_id",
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

**service_id:** `str` — Canonical publication service identifier, 1-128 bytes.
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L1349-L1380">resume_provider_publication</a>(...) -> ProviderPublicationMutationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Idempotent when already active; cannot resume an unpublished service.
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

client.provider_control.resume_provider_publication(
    service_id="service_id",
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

**service_id:** `str` — Canonical publication service identifier, 1-128 bytes.
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L1382-L1413">unpublish_provider_publication</a>(...) -> ProviderPublicationMutationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Clears the active revision and retains the selected revision for audit and explicit rollback. Direct HTTP calls carry no generic confirmation flag; the native MCP adapter requires `confirm_service_id` to equal the exact service ID before it sends this request.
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

client.provider_control.unpublish_provider_publication(
    service_id="service_id",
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

**service_id:** `str` — Canonical publication service identifier, 1-128 bytes.
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L1415-L1452">rollback_provider_publication</a>(...) -> ProviderPublicationMutationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Moves only the activation pointer and restores the provider definition stored with the target revision. It never accepts an unvalidated or cross-service revision.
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

client.provider_control.rollback_provider_publication(
    service_id="service_id",
    revision_hash="revision_hash",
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

**service_id:** `str` — Canonical publication service identifier, 1-128 bytes.
    
</dd>
</dl>

<dl>
<dd>

**revision_hash:** `str` — Exact immutable Publication Revision hash.
    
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

<details><summary><code>client.provider_control.<a href="src/fern/provider_control/client.py#L1454-L1518">invoke_publication_canary</a>(...) -> SignedPublicationCanaryResultV1</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Public, concurrency-bounded marketplace/requester canary. The request must identify the exact active offer and revision and provide the exact private fixture input already bound by `local_verification.input_hash`. A successful result is provider-signed and challenge-bound; it is not a Kernel artifact and does not by itself prove marketplace activation.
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
from fern.provider_control import PublicationCanaryRequestV1SchemaVersion

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.provider_control.invoke_publication_canary(
    revision_hash_path_param="revision_hashPathParam",
    schema_version=PublicationCanaryRequestV1SchemaVersion.FROGLET_PUBLICATION_CANARY_REQUEST_V1,
    revision_hash="revision_hash",
    offer_hash="offer_hash",
    challenge="challenge",
    input={"key": "value"},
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

**revision_hash_path_param:** `str` — Exact immutable Publication Revision hash.
    
</dd>
</dl>

<dl>
<dd>

**schema_version:** `PublicationCanaryRequestV1SchemaVersion` 
    
</dd>
</dl>

<dl>
<dd>

**revision_hash:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**offer_hash:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**challenge:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**input:** `typing.Any` 
    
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

## Feed & Artifacts
<details><summary><code>client.feed_artifacts.<a href="src/fern/feed_artifacts/client.py#L27-L63">get_artifact_feed</a>(...) -> GetArtifactFeedResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a cursor-paginated feed of all artifacts written to this node's ledger (deals, quotes, receipts, offers, etc.). Use the `next_cursor` value from a response as the `cursor` parameter on the next request to page forward. When `has_more` is `false` you have reached the end of the feed.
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

client.feed_artifacts.get_artifact_feed()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[int]` — Opaque integer cursor from a previous response's `next_cursor` field. Omit (or pass `0`) to start from the beginning of the feed.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of artifacts per page. Server may apply a lower cap.
    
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

<details><summary><code>client.feed_artifacts.<a href="src/fern/feed_artifacts/client.py#L65-L96">get_artifact</a>(...) -> SignedArtifact</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the full signed artifact document identified by its SHA-256 hash. The hash is the `hash` field of the `SignedArtifact` envelope.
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

client.feed_artifacts.get_artifact(
    artifact_hash="artifact_hash",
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

**artifact_hash:** `str` — SHA-256 hex digest of the artifact (the `hash` field of the SignedArtifact).
    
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

## Confidential
<details><summary><code>client.confidential.<a href="src/fern/confidential/client.py#L31-L62">get_confidential_profile</a>(...) -> GetConfidentialProfileResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the signed `confidential_profile` artifact for a TEE service. The profile describes the attestation platform, measurement, and encryption parameters that a requester must verify before opening a confidential session.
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

client.confidential.get_confidential_profile(
    artifact_hash="artifact_hash",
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

**artifact_hash:** `str` — SHA-256 hash of the confidential profile artifact.
    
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

<details><summary><code>client.confidential.<a href="src/fern/confidential/client.py#L64-L102">open_confidential_session</a>(...) -> OpenConfidentialSessionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Opens a TEE session for confidential workloads. The provider generates an ephemeral key pair inside the TEE, obtains an attestation bundle, and returns the signed session artifact alongside the attestation. The requester must verify the attestation measurement matches the expected value from the profile before encrypting any input.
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

client.confidential.open_confidential_session()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**profile_hash:** `typing.Optional[str]` — Hash of the confidential profile to use for this session.
    
</dd>
</dl>

<dl>
<dd>

**requester_public_key:** `typing.Optional[str]` — Requester's ephemeral curve25519 public key (hex). The provider will encrypt session output using this key.
    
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

<details><summary><code>client.confidential.<a href="src/fern/confidential/client.py#L104-L135">get_confidential_session</a>(...) -> GetConfidentialSessionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the current state of a confidential session, including the session artifact and attestation bundle. Use this to re-fetch session details if needed (e.g. after a restart).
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

client.confidential.get_confidential_session(
    session_id="session_id",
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

**session_id:** `str` — Session identifier returned by `POST /v1/provider/confidential/sessions`.
    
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

