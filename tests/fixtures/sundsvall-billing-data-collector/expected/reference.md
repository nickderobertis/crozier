# Reference
## Billing Data Collector
<details><summary><code>client.billing_data_collector.<a href="src/fern/billing_data_collector/client.py#L36-L67">get_scheduled_billing</a>(...) -> ScheduledBilling</code></summary>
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

client.billing_data_collector.get_scheduled_billing(
    municipality_id="municipalityId",
    id="b82bd8ac-1507-4d9a-958d-369261eecc14",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — id of scheduled billing
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing_data_collector.<a href="src/fern/billing_data_collector/client.py#L69-L155">update_scheduled_billing</a>(...) -> ScheduledBilling</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ScheduledBillingSource
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.billing_data_collector.update_scheduled_billing(
    municipality_id="municipalityId",
    id_="b82bd8ac-1507-4d9a-958d-369261eecc14",
    external_id="66c57446-72e7-4cc5-af7c-053919ce904b",
    source=ScheduledBillingSource.CONTRACT,
    billing_days_of_month=[
        1
    ],
    billing_months=[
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — id of scheduled billing
    
</dd>
</dl>

<dl>
<dd>

**request:** `ScheduledBilling` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing_data_collector.<a href="src/fern/billing_data_collector/client.py#L157-L187">delete_scheduled_billing</a>(...)</code></summary>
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

client.billing_data_collector.delete_scheduled_billing(
    municipality_id="municipalityId",
    id="b82bd8ac-1507-4d9a-958d-369261eecc14",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — id of scheduled billing
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing_data_collector.<a href="src/fern/billing_data_collector/client.py#L189-L249">handle_event</a>(...)</code></summary>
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
from fern.billing_data_collector import HandleEventRequestSource, EventRequestEventType

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.billing_data_collector.handle_event(
    municipality_id_path_param="municipalityId",
    source=HandleEventRequestSource.CONTRACT,
    id="2026-00001",
    event_type=EventRequestEventType.CREATED,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**municipality_id_path_param:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**source:** `HandleEventRequestSource` — Source system sending the event
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — External id
    
</dd>
</dl>

<dl>
<dd>

**event_type:** `EventRequestEventType` — Event type
    
</dd>
</dl>

<dl>
<dd>

**municipality_id:** `typing.Optional[str]` — Municipality id (taken from the path parameter when this event is delivered via the events endpoint)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing_data_collector.<a href="src/fern/billing_data_collector/client.py#L251-L305">trigger_billing</a>(...) -> typing.List[str]</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.billing_data_collector.trigger_billing(
    municipality_id="municipalityId",
    start_date=datetime.date.fromisoformat("2023-01-15"),
    end_date=datetime.date.fromisoformat("2023-01-15"),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**start_date:** `datetime.date` 
    
</dd>
</dl>

<dl>
<dd>

**end_date:** `datetime.date` 
    
</dd>
</dl>

<dl>
<dd>

**family_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — FamilyIds to trigger billing for. If not provided, billing will be triggered for all supported familyIds
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing_data_collector.<a href="src/fern/billing_data_collector/client.py#L307-L339">trigger_billing1</a>(...)</code></summary>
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

client.billing_data_collector.trigger_billing1(
    municipality_id="municipalityId",
    flow_instance_id="flowInstanceId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**flow_instance_id:** `str` — flowInstanceId to trigger billing for
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing_data_collector.<a href="src/fern/billing_data_collector/client.py#L341-L385">get_scheduled_billings</a>(...) -> PageScheduledBilling</code></summary>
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

client.billing_data_collector.get_scheduled_billings(
    municipality_id="municipalityId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Zero-based page index (0..N)
    
</dd>
</dl>

<dl>
<dd>

**size:** `typing.Optional[int]` — The size of the page to be returned
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort criteria are supported.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing_data_collector.<a href="src/fern/billing_data_collector/client.py#L387-L466">add_scheduled_billing</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ScheduledBillingSource
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.billing_data_collector.add_scheduled_billing(
    municipality_id="municipalityId",
    external_id="66c57446-72e7-4cc5-af7c-053919ce904b",
    source=ScheduledBillingSource.CONTRACT,
    billing_days_of_month=[
        1
    ],
    billing_months=[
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

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**request:** `ScheduledBilling` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing_data_collector.<a href="src/fern/billing_data_collector/client.py#L468-L514">get_scheduled_billing_external_id</a>(...) -> ScheduledBilling</code></summary>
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
from fern.billing_data_collector import GetScheduledBillingExternalIdRequestSource

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.billing_data_collector.get_scheduled_billing_external_id(
    municipality_id="municipalityId",
    source=GetScheduledBillingExternalIdRequestSource.CONTRACT,
    external_id="b82bd8ac-1507-4d9a-958d-369261eecc14",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**source:** `GetScheduledBillingExternalIdRequestSource` — Source system where data is collected
    
</dd>
</dl>

<dl>
<dd>

**external_id:** `str` — externalId of scheduled billing
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## SCB KPI
<details><summary><code>client.scb_kpi.<a href="src/fern/scb_kpi/client.py#L27-L71">get_kpi</a>(...) -> ScbKpiResponse</code></summary>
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
from fern.scb_kpi import GetKpiRequestBaseYear

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.scb_kpi.get_kpi(
    municipality_id="municipalityId",
    base_year=GetKpiRequestBaseYear.KPI80,
    period="2024-10",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**base_year:** `GetKpiRequestBaseYear` — KPI base year
    
</dd>
</dl>

<dl>
<dd>

**period:** `str` — Period (year-month) to look up
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Counterpart
<details><summary><code>client.counterpart.<a href="src/fern/counterpart/client.py#L25-L66">get_counterpart</a>(...) -> str</code></summary>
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

client.counterpart.get_counterpart(
    municipality_id="municipalityId",
    party_id="partyId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**municipality_id:** `str` — Municipality id
    
</dd>
</dl>

<dl>
<dd>

**party_id:** `str` — Party id
    
</dd>
</dl>

<dl>
<dd>

**stakeholder_type:** `typing.Optional[str]` — Stakeholder type
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Api
<details><summary><code>client.api.<a href="src/fern/api/client.py#L25-L44">get_api_docs</a>()</code></summary>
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

client.api.get_api_docs()

```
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

