# Reference
## Catalog
<details><summary><code>client.catalog.<a href="src/fern/catalog/client.py#L26-L46">get_catalog</a>() -> ProviderManifest</code></summary>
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

client.catalog.get_catalog()

```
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

## Orders
<details><summary><code>client.orders.<a href="src/fern/orders/client.py#L44-L184">submit_order</a>(...) -> OrderSummary</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, OrderEnvelopeMessageType, RequirementInstance, RequirementType, AssignedTo, RequirementStatus, LltpVersion, Participant, ParticipantRole, BiosecurityBlock, BiosecurityAttestation, BiosecurityStatus, Lineage
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.orders.submit_order(
    message_type=OrderEnvelopeMessageType.ORDER,
    service_id="service_id",
    requirements=[
        RequirementInstance(
            requirement_id="requirement_id",
            type=RequirementType.DATA,
            assigned_to=AssignedTo.REQUESTER,
            status=RequirementStatus.AWAITING,
        )
    ],
    payload={
        "key": "value"
    },
    lltp_version=LltpVersion.ZERO1,
    message_id="message_id",
    order_id="order_id",
    timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
    sender=Participant(
        id="id",
        role=ParticipantRole.DESIGN_PROVIDER,
    ),
    recipient=Participant(
        id="id",
        role=ParticipantRole.DESIGN_PROVIDER,
    ),
    biosecurity=BiosecurityBlock(
        attestations=[
            BiosecurityAttestation(
                hop=1,
                screened_by="screened_by",
                status=BiosecurityStatus.CLEARED,
                token="token",
                screened_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            )
        ],
    ),
    lineage=Lineage(
        root_order_id="root_order_id",
        parent_order_id="parent_order_id",
        depth=1,
        chain=[
            "chain"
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

**message_type:** `OrderEnvelopeMessageType` 
    
</dd>
</dl>

<dl>
<dd>

**service_id:** `ServiceId` 
    
</dd>
</dl>

<dl>
<dd>

**requirements:** `typing.List[RequirementInstance]` 
    
</dd>
</dl>

<dl>
<dd>

**payload:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**lltp_version:** `LltpVersion` 
    
</dd>
</dl>

<dl>
<dd>

**message_id:** `MessageId` 
    
</dd>
</dl>

<dl>
<dd>

**order_id:** `OrderId` 
    
</dd>
</dl>

<dl>
<dd>

**timestamp:** `Timestamp` 
    
</dd>
</dl>

<dl>
<dd>

**sender:** `Participant` 
    
</dd>
</dl>

<dl>
<dd>

**recipient:** `Participant` 
    
</dd>
</dl>

<dl>
<dd>

**biosecurity:** `BiosecurityBlock` 
    
</dd>
</dl>

<dl>
<dd>

**lineage:** `Lineage` 
    
</dd>
</dl>

<dl>
<dd>

**signature:** `typing.Optional[str]` — Detached JWS signature over canonicalized envelope (MUST for ORDER and RESULT)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.orders.<a href="src/fern/orders/client.py#L186-L210">get_order</a>(...) -> OrderSummary</code></summary>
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

client.orders.get_order(
    order_id="order_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**order_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.orders.<a href="src/fern/orders/client.py#L212-L238">get_order_status</a>(...) -> OrderStatusResponse</code></summary>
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

client.orders.get_order_status(
    order_id="order_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**order_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.orders.<a href="src/fern/orders/client.py#L240-L374">fulfill_requirement</a>(...) -> FulfillmentAck</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, FulfillmentEnvelopeMessageType, LltpVersion, Participant, ParticipantRole, BiosecurityBlock, BiosecurityAttestation, BiosecurityStatus, Lineage
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.orders.fulfill_requirement(
    order_id_path_param="order_id",
    requirement_id_path_param="requirement_id",
    message_type=FulfillmentEnvelopeMessageType.FULFILLMENT,
    requirement_id="requirement_id",
    payload={
        "key": "value"
    },
    lltp_version=LltpVersion.ZERO1,
    message_id="message_id",
    order_id="order_id",
    timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
    sender=Participant(
        id="id",
        role=ParticipantRole.DESIGN_PROVIDER,
    ),
    recipient=Participant(
        id="id",
        role=ParticipantRole.DESIGN_PROVIDER,
    ),
    biosecurity=BiosecurityBlock(
        attestations=[
            BiosecurityAttestation(
                hop=1,
                screened_by="screened_by",
                status=BiosecurityStatus.CLEARED,
                token="token",
                screened_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            )
        ],
    ),
    lineage=Lineage(
        root_order_id="root_order_id",
        parent_order_id="parent_order_id",
        depth=1,
        chain=[
            "chain"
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

**order_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**requirement_id_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**message_type:** `FulfillmentEnvelopeMessageType` 
    
</dd>
</dl>

<dl>
<dd>

**requirement_id:** `RequirementId` 
    
</dd>
</dl>

<dl>
<dd>

**payload:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**lltp_version:** `LltpVersion` 
    
</dd>
</dl>

<dl>
<dd>

**message_id:** `MessageId` 
    
</dd>
</dl>

<dl>
<dd>

**order_id:** `OrderId` 
    
</dd>
</dl>

<dl>
<dd>

**timestamp:** `Timestamp` 
    
</dd>
</dl>

<dl>
<dd>

**sender:** `Participant` 
    
</dd>
</dl>

<dl>
<dd>

**recipient:** `Participant` 
    
</dd>
</dl>

<dl>
<dd>

**biosecurity:** `BiosecurityBlock` 
    
</dd>
</dl>

<dl>
<dd>

**lineage:** `Lineage` 
    
</dd>
</dl>

<dl>
<dd>

**signature:** `typing.Optional[str]` — Detached JWS signature over canonicalized envelope (MUST for ORDER and RESULT)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.orders.<a href="src/fern/orders/client.py#L376-L400">cancel_order</a>(...) -> CancelAck</code></summary>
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

client.orders.cancel_order(
    order_id="order_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**order_id:** `str` 
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L29-L118">receive_webhook</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Receives STATUS and RESULT deltas from lab providers. Webhook
authentication via `X-LLTP-Signature` header is proposed in SEP-0001
and is not required in v0.1.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, StatusEnvelope, StatusEnvelopeMessageType, RequirementInstance, RequirementType, AssignedTo, RequirementStatus, LltpVersion, Participant, ParticipantRole, BiosecurityBlock, BiosecurityAttestation, BiosecurityStatus, Lineage
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.webhooks.receive_webhook(
    request=StatusEnvelope(
        message_type=StatusEnvelopeMessageType.STATUS,
        requirements=[
            RequirementInstance(
                requirement_id="requirement_id",
                type=RequirementType.DATA,
                assigned_to=AssignedTo.REQUESTER,
                status=RequirementStatus.AWAITING,
            )
        ],
        lltp_version=LltpVersion.ZERO1,
        message_id="message_id",
        order_id="order_id",
        timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        sender=Participant(
            id="id",
            role=ParticipantRole.DESIGN_PROVIDER,
        ),
        recipient=Participant(
            id="id",
            role=ParticipantRole.DESIGN_PROVIDER,
        ),
        biosecurity=BiosecurityBlock(
            attestations=[
                BiosecurityAttestation(
                    hop=1,
                    screened_by="screened_by",
                    status=BiosecurityStatus.CLEARED,
                    token="token",
                    screened_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
                )
            ],
        ),
        lineage=Lineage(
            root_order_id="root_order_id",
            parent_order_id="parent_order_id",
            depth=1,
            chain=[
                "chain"
            ],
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

**request:** `ReceiveWebhookRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

