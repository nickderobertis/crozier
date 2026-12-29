# Reference
## PmtApiPanelDecision
<details><summary><code>client.pmt_api_panel_decision.<a href="src/fern/pmt_api_panel_decision/client.py#L32-L114">create_panel_decision</a>(...) -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new panel decision for proposals in a panel.

Persists the panel decision in the underlying data store.

Returns:
    str: The identifier (id) of the created panel decision.
</dd>
</dl>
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

client.pmt_api_panel_decision.create_panel_decision(
    decision_id="decision_id",
    panel_id="panel_id",
    prsl_id="prsl_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `PanelDecision` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pmt_api_panel_decision.<a href="src/fern/pmt_api_panel_decision/client.py#L116-L152">get_panel_decision</a>(...) -> PanelDecision</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a decision for a panel from the ODA based on the decision_id.

Returns:
    PanelDecision: The created panel decision, validated against the schema.
    This includes the metadata such as `created_by`, and `created_on`.
</dd>
</dl>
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

client.pmt_api_panel_decision.get_panel_decision(
    decision_id="decision_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**decision_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pmt_api_panel_decision.<a href="src/fern/pmt_api_panel_decision/client.py#L154-L236">update_panel_decision</a>(...) -> PanelDecision</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a decision in the ODA.
</dd>
</dl>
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

client.pmt_api_panel_decision.update_panel_decision(
    decision_id_="decision_id",
    decision_id="decision_id",
    panel_id="panel_id",
    prsl_id="prsl_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**decision_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `PanelDecision` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pmt_api_panel_decision.<a href="src/fern/pmt_api_panel_decision/client.py#L238-L267">get_panel_decisions_for_user</a>() -> typing.List[PanelDecision]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves the latest panel Decision for all proposals from the
ODA, if available
</dd>
</dl>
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

client.pmt_api_panel_decision.get_panel_decisions_for_user()

```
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

