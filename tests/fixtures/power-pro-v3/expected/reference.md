# Reference
## Health
<details><summary><code>client.health.<a href="src/fern/health/client.py#L26-L51">health_check</a>() -> HealthResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Check API health status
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.health.health_check()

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

## Lifts
<details><summary><code>client.lifts.<a href="src/fern/lifts/client.py#L35-L89">list_all_lifts</a>(...) -> PaginatedLifts</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all lifts with pagination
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.lifts.list_all_lifts()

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

**page:** `typing.Optional[int]` — Page number (1-indexed)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Items per page (max 100)
    
</dd>
</dl>

<dl>
<dd>

**sort_by:** `typing.Optional[GetLiftsRequestSortBy]` 
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[GetLiftsRequestSortOrder]` 
    
</dd>
</dl>

<dl>
<dd>

**is_competition_lift:** `typing.Optional[bool]` — Filter by competition lift status
    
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

<details><summary><code>client.lifts.<a href="src/fern/lifts/client.py#L91-L149">create_a_lift</a>(...) -> Lift</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new lift (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.lifts.create_a_lift(
    name="name",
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

**name:** `str` — Lift name
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PostLiftsRequestXAdmin]` — Set to "true" for admin privileges
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` — URL-friendly identifier (auto-generated from name if omitted)
    
</dd>
</dl>

<dl>
<dd>

**is_competition_lift:** `typing.Optional[bool]` — Whether this is a competition lift
    
</dd>
</dl>

<dl>
<dd>

**parent_lift_id:** `typing.Optional[str]` — Parent lift ID for variations
    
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

<details><summary><code>client.lifts.<a href="src/fern/lifts/client.py#L151-L179">get_a_lift_by_id</a>(...) -> Lift</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.lifts.get_a_lift_by_id(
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

**id:** `str` — Lift ID
    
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

<details><summary><code>client.lifts.<a href="src/fern/lifts/client.py#L181-L245">update_a_lift</a>(...) -> Lift</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an existing lift (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.lifts.update_a_lift(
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

**id:** `str` — Lift ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PutLiftsIdRequestXAdmin]` — Set to "true" for admin privileges
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**is_competition_lift:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**parent_lift_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**clear_parent_lift:** `typing.Optional[bool]` — Set to true to remove parent lift
    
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

<details><summary><code>client.lifts.<a href="src/fern/lifts/client.py#L247-L285">delete_a_lift</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a lift (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.lifts.delete_a_lift(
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

**id:** `str` — Lift ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[DeleteLiftsIdRequestXAdmin]` — Set to "true" for admin privileges
    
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

<details><summary><code>client.lifts.<a href="src/fern/lifts/client.py#L287-L315">get_a_lift_by_slug</a>(...) -> Lift</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.lifts.get_a_lift_by_slug(
    slug="slug",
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

**slug:** `str` — Lift slug
    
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

## LiftMaxes
<details><summary><code>client.lift_maxes.<a href="src/fern/lift_maxes/client.py#L38-L101">list_lift_maxes_for_a_user</a>(...) -> PaginatedLiftMaxes</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all lift maxes for a user (owner/admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.lift_maxes.list_lift_maxes_for_a_user(
    user_id="userId",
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

**user_id:** `str` — User ID
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page number (1-indexed)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Items per page (max 100)
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[GetUsersUserIdLiftMaxesRequestSortOrder]` — Sort order (default desc by effective_date)
    
</dd>
</dl>

<dl>
<dd>

**lift_id:** `typing.Optional[str]` — Filter by lift ID
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[GetUsersUserIdLiftMaxesRequestType]` — Filter by max type
    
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

<details><summary><code>client.lift_maxes.<a href="src/fern/lift_maxes/client.py#L103-L162">create_a_lift_max</a>(...) -> LiftMaxWithWarnings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new lift max for a user (owner/admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.lift_maxes.create_a_lift_max(
    user_id="userId",
    lift_id="liftId",
    value=1.1,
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

**user_id:** `str` — User ID
    
</dd>
</dl>

<dl>
<dd>

**lift_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**value:** `float` — Weight value (must be positive). Training Max will be set to 90% of this value.
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[CreateLiftMaxRequestType]` — Ignored - always creates ONE_RM. Training Max is auto-calculated at 90%.
    
</dd>
</dl>

<dl>
<dd>

**effective_date:** `typing.Optional[datetime.datetime]` — Date when this max became effective
    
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

<details><summary><code>client.lift_maxes.<a href="src/fern/lift_maxes/client.py#L164-L213">get_current_lift_max</a>(...) -> LiftMax</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the most recent lift max for a user, lift, and type (owner/admin only)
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
from fern.lift_maxes import GetUsersUserIdLiftMaxesCurrentRequestType

client = FernApi(
    token="<token>",
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.lift_maxes.get_current_lift_max(
    user_id="userId",
    lift="lift",
    type=GetUsersUserIdLiftMaxesCurrentRequestType.ONE_RM,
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

**user_id:** `str` — User ID
    
</dd>
</dl>

<dl>
<dd>

**lift:** `str` — Lift ID
    
</dd>
</dl>

<dl>
<dd>

**type:** `GetUsersUserIdLiftMaxesCurrentRequestType` — Max type
    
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

<details><summary><code>client.lift_maxes.<a href="src/fern/lift_maxes/client.py#L215-L243">get_a_lift_max_by_id</a>(...) -> LiftMax</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.lift_maxes.get_a_lift_max_by_id(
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

**id:** `str` — Lift max ID
    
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

<details><summary><code>client.lift_maxes.<a href="src/fern/lift_maxes/client.py#L245-L286">update_a_lift_max</a>(...) -> LiftMaxWithWarnings</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.lift_maxes.update_a_lift_max(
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

**id:** `str` — Lift max ID
    
</dd>
</dl>

<dl>
<dd>

**value:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**effective_date:** `typing.Optional[datetime.datetime]` 
    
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

<details><summary><code>client.lift_maxes.<a href="src/fern/lift_maxes/client.py#L288-L315">delete_a_lift_max</a>(...)</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.lift_maxes.delete_a_lift_max(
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

**id:** `str` — Lift max ID
    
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

<details><summary><code>client.lift_maxes.<a href="src/fern/lift_maxes/client.py#L317-L365">convert_a_lift_max</a>(...) -> ConversionResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Convert a lift max between 1RM and Training Max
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
from fern.lift_maxes import GetLiftMaxesIdConvertRequestToType

client = FernApi(
    token="<token>",
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.lift_maxes.convert_a_lift_max(
    id="id",
    to_type=GetLiftMaxesIdConvertRequestToType.ONE_RM,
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

**id:** `str` — Lift max ID
    
</dd>
</dl>

<dl>
<dd>

**to_type:** `GetLiftMaxesIdConvertRequestToType` — Target type
    
</dd>
</dl>

<dl>
<dd>

**percentage:** `typing.Optional[float]` — Conversion percentage
    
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

## Prescriptions
<details><summary><code>client.prescriptions.<a href="src/fern/prescriptions/client.py#L39-L91">list_all_prescriptions</a>(...) -> PaginatedPrescriptions</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.prescriptions.list_all_prescriptions()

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

**page:** `typing.Optional[int]` — Page number (1-indexed)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Items per page (max 100)
    
</dd>
</dl>

<dl>
<dd>

**sort_by:** `typing.Optional[GetPrescriptionsRequestSortBy]` 
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[GetPrescriptionsRequestSortOrder]` 
    
</dd>
</dl>

<dl>
<dd>

**lift_id:** `typing.Optional[str]` — Filter by lift ID
    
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

<details><summary><code>client.prescriptions.<a href="src/fern/prescriptions/client.py#L93-L157">create_a_prescription</a>(...) -> Prescription</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new prescription (admin only)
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
from fern import FernApi, LoadStrategy, SetScheme_Fixed
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.prescriptions.create_a_prescription(
    lift_id="liftId",
    load_strategy=LoadStrategy(),
    set_scheme=SetScheme_Fixed(),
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

**lift_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**load_strategy:** `LoadStrategy` 
    
</dd>
</dl>

<dl>
<dd>

**set_scheme:** `SetScheme` 
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PostPrescriptionsRequestXAdmin]` — Set to "true" for admin privileges
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**notes:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**rest_seconds:** `typing.Optional[int]` 
    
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

<details><summary><code>client.prescriptions.<a href="src/fern/prescriptions/client.py#L159-L189">get_a_prescription_by_id</a>(...) -> Prescription</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.prescriptions.get_a_prescription_by_id(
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

**id:** `str` — Prescription ID
    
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

<details><summary><code>client.prescriptions.<a href="src/fern/prescriptions/client.py#L191-L262">update_a_prescription</a>(...) -> Prescription</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a prescription (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.prescriptions.update_a_prescription(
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

**id:** `str` — Prescription ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PutPrescriptionsIdRequestXAdmin]` — Set to "true" for admin privileges
    
</dd>
</dl>

<dl>
<dd>

**lift_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**load_strategy:** `typing.Optional[LoadStrategy]` 
    
</dd>
</dl>

<dl>
<dd>

**set_scheme:** `typing.Optional[SetScheme]` 
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**notes:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**rest_seconds:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**clear_rest_seconds:** `typing.Optional[bool]` 
    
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

<details><summary><code>client.prescriptions.<a href="src/fern/prescriptions/client.py#L264-L302">delete_a_prescription</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a prescription (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.prescriptions.delete_a_prescription(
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

**id:** `str` — Prescription ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[DeletePrescriptionsIdRequestXAdmin]` — Set to "true" for admin privileges
    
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

<details><summary><code>client.prescriptions.<a href="src/fern/prescriptions/client.py#L304-L339">resolve_a_prescription</a>(...) -> ResolvedPrescription</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Resolve a prescription to concrete sets/reps/weights for a user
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.prescriptions.resolve_a_prescription(
    id="id",
    user_id="userId",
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

**id:** `str` — Prescription ID
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` 
    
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

<details><summary><code>client.prescriptions.<a href="src/fern/prescriptions/client.py#L341-L381">resolve_multiple_prescriptions</a>(...) -> ResolveBatchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Resolve multiple prescriptions at once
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.prescriptions.resolve_multiple_prescriptions(
    prescription_ids=[
        "prescriptionIds"
    ],
    user_id="userId",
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

**prescription_ids:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` 
    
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

## Days
<details><summary><code>client.days.<a href="src/fern/days/client.py#L41-L93">list_all_days</a>(...) -> PaginatedDays</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.days.list_all_days()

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

**page:** `typing.Optional[int]` — Page number (1-indexed)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Items per page (max 100)
    
</dd>
</dl>

<dl>
<dd>

**sort_by:** `typing.Optional[GetDaysRequestSortBy]` 
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[GetDaysRequestSortOrder]` 
    
</dd>
</dl>

<dl>
<dd>

**program_id:** `typing.Optional[str]` — Filter by program ID
    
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

<details><summary><code>client.days.<a href="src/fern/days/client.py#L95-L144">create_a_day</a>(...) -> Day</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new day (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.days.create_a_day(
    name="name",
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

**admin:** `typing.Optional[PostDaysRequestXAdmin]` — Set to "true" for admin privileges
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**program_id:** `typing.Optional[str]` 
    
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

<details><summary><code>client.days.<a href="src/fern/days/client.py#L146-L178">get_a_day_by_id</a>(...) -> DayWithPrescriptions</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a day by ID with its prescriptions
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.days.get_a_day_by_id(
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

**id:** `str` — Day ID
    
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

<details><summary><code>client.days.<a href="src/fern/days/client.py#L180-L247">update_a_day</a>(...) -> Day</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a day (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.days.update_a_day(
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

**id:** `str` — Day ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PutDaysIdRequestXAdmin]` — Set to "true" for admin privileges
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**clear_metadata:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**program_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**clear_program_id:** `typing.Optional[bool]` 
    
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

<details><summary><code>client.days.<a href="src/fern/days/client.py#L249-L287">delete_a_day</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a day (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.days.delete_a_day(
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

**id:** `str` — Day ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[DeleteDaysIdRequestXAdmin]` — Set to "true" for admin privileges
    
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

<details><summary><code>client.days.<a href="src/fern/days/client.py#L289-L326">get_a_day_by_slug</a>(...) -> DayWithPrescriptions</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.days.get_a_day_by_slug(
    slug="slug",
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

**slug:** `str` — Day slug
    
</dd>
</dl>

<dl>
<dd>

**program_id:** `typing.Optional[str]` — Optional program ID to scope the search
    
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

<details><summary><code>client.days.<a href="src/fern/days/client.py#L328-L376">add_prescription_to_day</a>(...) -> DayWithPrescriptions</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add a prescription to a day (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.days.add_prescription_to_day(
    id="id",
    prescription_id="prescriptionId",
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

**id:** `str` — Day ID
    
</dd>
</dl>

<dl>
<dd>

**prescription_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PostDaysIdPrescriptionsRequestXAdmin]` — Set to "true" for admin privileges
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[int]` 
    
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

<details><summary><code>client.days.<a href="src/fern/days/client.py#L378-L423">remove_prescription_from_day</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove a prescription from a day (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.days.remove_prescription_from_day(
    id="id",
    prescription_id="prescriptionId",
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

**id:** `str` — Day ID
    
</dd>
</dl>

<dl>
<dd>

**prescription_id:** `str` — Prescription ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[DeleteDaysIdPrescriptionsPrescriptionIdRequestXAdmin]` — Set to "true" for admin privileges
    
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

<details><summary><code>client.days.<a href="src/fern/days/client.py#L425-L470">reorder_prescriptions_in_day</a>(...) -> DayWithPrescriptions</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reorder prescriptions within a day (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.days.reorder_prescriptions_in_day(
    id="id",
    prescription_ids=[
        "prescriptionIds"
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

**id:** `str` — Day ID
    
</dd>
</dl>

<dl>
<dd>

**prescription_ids:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PutDaysIdPrescriptionsReorderRequestXAdmin]` — Set to "true" for admin privileges
    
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

## Weeks
<details><summary><code>client.weeks.<a href="src/fern/weeks/client.py#L38-L81">list_all_weeks</a>(...) -> PaginatedWeeks</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.weeks.list_all_weeks()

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

**page:** `typing.Optional[int]` — Page number (1-indexed)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Items per page (max 100)
    
</dd>
</dl>

<dl>
<dd>

**sort_by:** `typing.Optional[GetWeeksRequestSortBy]` 
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[GetWeeksRequestSortOrder]` 
    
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

<details><summary><code>client.weeks.<a href="src/fern/weeks/client.py#L83-L130">create_a_week</a>(...) -> Week</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new week (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.weeks.create_a_week(
    cycle_id="cycleId",
    week_number=1,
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

**cycle_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**week_number:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PostWeeksRequestXAdmin]` — Set to "true" for admin privileges
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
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

<details><summary><code>client.weeks.<a href="src/fern/weeks/client.py#L132-L160">get_a_week_by_id</a>(...) -> WeekWithDays</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.weeks.get_a_week_by_id(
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

**id:** `str` — Week ID
    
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

<details><summary><code>client.weeks.<a href="src/fern/weeks/client.py#L162-L209">update_a_week</a>(...) -> Week</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a week (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.weeks.update_a_week(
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

**id:** `str` — Week ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PutWeeksIdRequestXAdmin]` — Set to "true" for admin privileges
    
</dd>
</dl>

<dl>
<dd>

**week_number:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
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

<details><summary><code>client.weeks.<a href="src/fern/weeks/client.py#L211-L249">delete_a_week</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a week (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.weeks.delete_a_week(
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

**id:** `str` — Week ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[DeleteWeeksIdRequestXAdmin]` — Set to "true" for admin privileges
    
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

<details><summary><code>client.weeks.<a href="src/fern/weeks/client.py#L251-L299">add_day_to_week</a>(...) -> WeekWithDays</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add a day to a week (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.weeks.add_day_to_week(
    id="id",
    day_id="dayId",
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

**id:** `str` — Week ID
    
</dd>
</dl>

<dl>
<dd>

**day_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PostWeeksIdDaysRequestXAdmin]` — Set to "true" for admin privileges
    
</dd>
</dl>

<dl>
<dd>

**position:** `typing.Optional[int]` 
    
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

<details><summary><code>client.weeks.<a href="src/fern/weeks/client.py#L301-L344">remove_day_from_week</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove a day from a week (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.weeks.remove_day_from_week(
    id="id",
    day_id="dayId",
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

**id:** `str` — Week ID
    
</dd>
</dl>

<dl>
<dd>

**day_id:** `str` — Day ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[DeleteWeeksIdDaysDayIdRequestXAdmin]` — Set to "true" for admin privileges
    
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

## Cycles
<details><summary><code>client.cycles.<a href="src/fern/cycles/client.py#L33-L68">list_all_cycles</a>(...) -> PaginatedCycles</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.cycles.list_all_cycles()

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

**page:** `typing.Optional[int]` — Page number (1-indexed)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Items per page (max 100)
    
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

<details><summary><code>client.cycles.<a href="src/fern/cycles/client.py#L70-L114">create_a_cycle</a>(...) -> Cycle</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new cycle (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.cycles.create_a_cycle(
    name="name",
    length_weeks=1,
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

**length_weeks:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PostCyclesRequestXAdmin]` — Set to "true" for admin privileges
    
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

<details><summary><code>client.cycles.<a href="src/fern/cycles/client.py#L116-L144">get_a_cycle_by_id</a>(...) -> Cycle</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.cycles.get_a_cycle_by_id(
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

**id:** `str` — Cycle ID
    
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

<details><summary><code>client.cycles.<a href="src/fern/cycles/client.py#L146-L193">update_a_cycle</a>(...) -> Cycle</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a cycle (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.cycles.update_a_cycle(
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

**id:** `str` — Cycle ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PutCyclesIdRequestXAdmin]` — Set to "true" for admin privileges
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**length_weeks:** `typing.Optional[int]` 
    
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

<details><summary><code>client.cycles.<a href="src/fern/cycles/client.py#L195-L233">delete_a_cycle</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a cycle (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.cycles.delete_a_cycle(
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

**id:** `str` — Cycle ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[DeleteCyclesIdRequestXAdmin]` — Set to "true" for admin privileges
    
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

## WeeklyLookups
<details><summary><code>client.weekly_lookups.<a href="src/fern/weekly_lookups/client.py#L33-L70">list_all_weekly_lookups</a>(...) -> PaginatedWeeklyLookups</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.weekly_lookups.list_all_weekly_lookups()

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

**page:** `typing.Optional[int]` — Page number (1-indexed)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Items per page (max 100)
    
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

<details><summary><code>client.weekly_lookups.<a href="src/fern/weekly_lookups/client.py#L72-L116">create_a_weekly_lookup</a>(...) -> WeeklyLookup</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new weekly lookup (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.weekly_lookups.create_a_weekly_lookup(
    name="name",
    entries={
        "key": 1.1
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

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**entries:** `typing.Dict[str, float]` 
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PostWeeklyLookupsRequestXAdmin]` — Set to "true" for admin privileges
    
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

<details><summary><code>client.weekly_lookups.<a href="src/fern/weekly_lookups/client.py#L118-L148">get_a_weekly_lookup_by_id</a>(...) -> WeeklyLookup</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.weekly_lookups.get_a_weekly_lookup_by_id(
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

**id:** `str` — Weekly lookup ID
    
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

<details><summary><code>client.weekly_lookups.<a href="src/fern/weekly_lookups/client.py#L150-L197">update_a_weekly_lookup</a>(...) -> WeeklyLookup</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a weekly lookup (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.weekly_lookups.update_a_weekly_lookup(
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

**id:** `str` — Weekly lookup ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PutWeeklyLookupsIdRequestXAdmin]` — Set to "true" for admin privileges
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**entries:** `typing.Optional[typing.Dict[str, float]]` 
    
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

<details><summary><code>client.weekly_lookups.<a href="src/fern/weekly_lookups/client.py#L199-L237">delete_a_weekly_lookup</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a weekly lookup (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.weekly_lookups.delete_a_weekly_lookup(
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

**id:** `str` — Weekly lookup ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[DeleteWeeklyLookupsIdRequestXAdmin]` — Set to "true" for admin privileges
    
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

## DailyLookups
<details><summary><code>client.daily_lookups.<a href="src/fern/daily_lookups/client.py#L33-L70">list_all_daily_lookups</a>(...) -> PaginatedDailyLookups</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.daily_lookups.list_all_daily_lookups()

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

**page:** `typing.Optional[int]` — Page number (1-indexed)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Items per page (max 100)
    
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

<details><summary><code>client.daily_lookups.<a href="src/fern/daily_lookups/client.py#L72-L116">create_a_daily_lookup</a>(...) -> DailyLookup</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new daily lookup (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.daily_lookups.create_a_daily_lookup(
    name="name",
    entries={
        "key": 1.1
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

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**entries:** `typing.Dict[str, float]` 
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PostDailyLookupsRequestXAdmin]` — Set to "true" for admin privileges
    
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

<details><summary><code>client.daily_lookups.<a href="src/fern/daily_lookups/client.py#L118-L148">get_a_daily_lookup_by_id</a>(...) -> DailyLookup</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.daily_lookups.get_a_daily_lookup_by_id(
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

**id:** `str` — Daily lookup ID
    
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

<details><summary><code>client.daily_lookups.<a href="src/fern/daily_lookups/client.py#L150-L197">update_a_daily_lookup</a>(...) -> DailyLookup</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a daily lookup (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.daily_lookups.update_a_daily_lookup(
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

**id:** `str` — Daily lookup ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PutDailyLookupsIdRequestXAdmin]` — Set to "true" for admin privileges
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**entries:** `typing.Optional[typing.Dict[str, float]]` 
    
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

<details><summary><code>client.daily_lookups.<a href="src/fern/daily_lookups/client.py#L199-L237">delete_a_daily_lookup</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a daily lookup (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.daily_lookups.delete_a_daily_lookup(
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

**id:** `str` — Daily lookup ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[DeleteDailyLookupsIdRequestXAdmin]` — Set to "true" for admin privileges
    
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

## Programs
<details><summary><code>client.programs.<a href="src/fern/programs/client.py#L36-L79">list_all_programs</a>(...) -> PaginatedPrograms</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.programs.list_all_programs()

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

**page:** `typing.Optional[int]` — Page number (1-indexed)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Items per page (max 100)
    
</dd>
</dl>

<dl>
<dd>

**sort_by:** `typing.Optional[GetProgramsRequestSortBy]` 
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[GetProgramsRequestSortOrder]` 
    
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

<details><summary><code>client.programs.<a href="src/fern/programs/client.py#L81-L151">create_a_program</a>(...) -> ProgramListItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new program (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.programs.create_a_program(
    name="name",
    slug="slug",
    cycle_id="cycleId",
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

**slug:** `str` — URL-friendly identifier (must be unique)
    
</dd>
</dl>

<dl>
<dd>

**cycle_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PostProgramsRequestXAdmin]` — Set to "true" for admin privileges
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**weekly_lookup_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**daily_lookup_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**default_rounding:** `typing.Optional[float]` — Default weight rounding (e.g., 5.0 for 5lb plates)
    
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

<details><summary><code>client.programs.<a href="src/fern/programs/client.py#L153-L183">get_a_program_by_id</a>(...) -> ProgramDetail</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a program by ID with embedded cycle details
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.programs.get_a_program_by_id(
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

**id:** `str` — Program ID
    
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

<details><summary><code>client.programs.<a href="src/fern/programs/client.py#L185-L256">update_a_program</a>(...) -> ProgramListItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a program (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.programs.update_a_program(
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

**id:** `str` — Program ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PutProgramsIdRequestXAdmin]` — Set to "true" for admin privileges
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**cycle_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**weekly_lookup_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**daily_lookup_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**default_rounding:** `typing.Optional[float]` 
    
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

<details><summary><code>client.programs.<a href="src/fern/programs/client.py#L258-L296">delete_a_program</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a program (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.programs.delete_a_program(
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

**id:** `str` — Program ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[DeleteProgramsIdRequestXAdmin]` — Set to "true" for admin privileges
    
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

## Progressions
<details><summary><code>client.progressions.<a href="src/fern/progressions/client.py#L36-L77">list_all_progressions</a>(...) -> PaginatedProgressions</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.progressions.list_all_progressions()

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

**page:** `typing.Optional[int]` — Page number (1-indexed)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Items per page (max 100)
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[GetProgressionsRequestType]` — Filter by progression type
    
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

<details><summary><code>client.progressions.<a href="src/fern/progressions/client.py#L79-L129">create_a_progression</a>(...) -> Progression</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new progression (admin only)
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
from fern.progressions import CreateProgressionRequestType

client = FernApi(
    token="<token>",
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.progressions.create_a_progression(
    name="name",
    type=CreateProgressionRequestType.LINEAR,
    parameters={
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

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `CreateProgressionRequestType` 
    
</dd>
</dl>

<dl>
<dd>

**parameters:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PostProgressionsRequestXAdmin]` — Set to "true" for admin privileges
    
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

<details><summary><code>client.progressions.<a href="src/fern/progressions/client.py#L131-L161">get_a_progression_by_id</a>(...) -> Progression</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.progressions.get_a_progression_by_id(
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

**id:** `str` — Progression ID
    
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

<details><summary><code>client.progressions.<a href="src/fern/progressions/client.py#L163-L213">update_a_progression</a>(...) -> Progression</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a progression (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.progressions.update_a_progression(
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

**id:** `str` — Progression ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PutProgressionsIdRequestXAdmin]` — Set to "true" for admin privileges
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[UpdateProgressionRequestType]` 
    
</dd>
</dl>

<dl>
<dd>

**parameters:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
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

<details><summary><code>client.progressions.<a href="src/fern/progressions/client.py#L215-L253">delete_a_progression</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a progression (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.progressions.delete_a_progression(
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

**id:** `str` — Progression ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[DeleteProgressionsIdRequestXAdmin]` — Set to "true" for admin privileges
    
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

## ProgramProgressions
<details><summary><code>client.program_progressions.<a href="src/fern/program_progressions/client.py#L36-L68">list_progression_configurations_for_a_program</a>(...) -> typing.List[ProgramProgression]</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.program_progressions.list_progression_configurations_for_a_program(
    program_id="programId",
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

**program_id:** `str` — Program ID
    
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

<details><summary><code>client.program_progressions.<a href="src/fern/program_progressions/client.py#L70-L128">create_a_progression_configuration</a>(...) -> ProgramProgression</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new progression configuration for a program (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.program_progressions.create_a_progression_configuration(
    program_id="programId",
    progression_id="progressionId",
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

**program_id:** `str` — Program ID
    
</dd>
</dl>

<dl>
<dd>

**progression_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PostProgramsProgramIdProgressionsRequestXAdmin]` — Set to "true" for admin privileges
    
</dd>
</dl>

<dl>
<dd>

**lift_id:** `typing.Optional[str]` — Specific lift (null = all lifts)
    
</dd>
</dl>

<dl>
<dd>

**priority:** `typing.Optional[int]` — Priority when multiple progressions apply
    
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

<details><summary><code>client.program_progressions.<a href="src/fern/program_progressions/client.py#L130-L166">get_a_progression_configuration</a>(...) -> ProgramProgression</code></summary>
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.program_progressions.get_a_progression_configuration(
    program_id="programId",
    config_id="configId",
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

**program_id:** `str` — Program ID
    
</dd>
</dl>

<dl>
<dd>

**config_id:** `str` — Configuration ID
    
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

<details><summary><code>client.program_progressions.<a href="src/fern/program_progressions/client.py#L168-L229">update_a_progression_configuration</a>(...) -> ProgramProgression</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a progression configuration (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.program_progressions.update_a_progression_configuration(
    program_id="programId",
    config_id="configId",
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

**program_id:** `str` — Program ID
    
</dd>
</dl>

<dl>
<dd>

**config_id:** `str` — Configuration ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[PutProgramsProgramIdProgressionsConfigIdRequestXAdmin]` — Set to "true" for admin privileges
    
</dd>
</dl>

<dl>
<dd>

**progression_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**lift_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**priority:** `typing.Optional[int]` 
    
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

<details><summary><code>client.program_progressions.<a href="src/fern/program_progressions/client.py#L231-L276">delete_a_progression_configuration</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a progression configuration (admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.program_progressions.delete_a_progression_configuration(
    program_id="programId",
    config_id="configId",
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

**program_id:** `str` — Program ID
    
</dd>
</dl>

<dl>
<dd>

**config_id:** `str` — Configuration ID
    
</dd>
</dl>

<dl>
<dd>

**admin:** `typing.Optional[DeleteProgramsProgramIdProgressionsConfigIdRequestXAdmin]` — Set to "true" for admin privileges
    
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

## Enrollment
<details><summary><code>client.enrollment.<a href="src/fern/enrollment/client.py#L29-L61">get_users_current_program_enrollment</a>(...) -> Enrollment</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a user's current program enrollment (owner/admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.enrollment.get_users_current_program_enrollment(
    user_id="userId",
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

**user_id:** `str` — User ID
    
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

<details><summary><code>client.enrollment.<a href="src/fern/enrollment/client.py#L63-L100">enroll_user_in_program</a>(...) -> Enrollment</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Enroll a user in a program (owner/admin only). If already enrolled, replaces the existing enrollment.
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.enrollment.enroll_user_in_program(
    user_id="userId",
    program_id="programId",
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

**user_id:** `str` — User ID
    
</dd>
</dl>

<dl>
<dd>

**program_id:** `str` 
    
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

<details><summary><code>client.enrollment.<a href="src/fern/enrollment/client.py#L102-L133">unenroll_user_from_program</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Unenroll a user from their current program (owner/admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.enrollment.unenroll_user_from_program(
    user_id="userId",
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

**user_id:** `str` — User ID
    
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

## StateAdvancement
<details><summary><code>client.state_advancement.<a href="src/fern/state_advancement/client.py#L30-L73">advance_users_program_state</a>(...) -> Enrollment</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Advance the user's program state (owner/admin only)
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
from fern.state_advancement import AdvanceStateRequestAdvanceType

client = FernApi(
    token="<token>",
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.state_advancement.advance_users_program_state(
    user_id="userId",
    advance_type=AdvanceStateRequestAdvanceType.DAY,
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

**user_id:** `str` — User ID
    
</dd>
</dl>

<dl>
<dd>

**advance_type:** `AdvanceStateRequestAdvanceType` 
    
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

## EnrollmentState
<details><summary><code>client.enrollment_state.<a href="src/fern/enrollment_state/client.py#L26-L58">start_next_cycle</a>(...) -> EnrollmentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Start a new cycle when the enrollment is in BETWEEN_CYCLES state (owner/admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.enrollment_state.start_next_cycle(
    user_id="userId",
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

**user_id:** `str` — User ID
    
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

<details><summary><code>client.enrollment_state.<a href="src/fern/enrollment_state/client.py#L60-L92">advance_to_next_week</a>(...) -> EnrollmentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Advance to the next week in the cycle. If at the final week, transitions to BETWEEN_CYCLES (owner/admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.enrollment_state.advance_to_next_week(
    user_id="userId",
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

**user_id:** `str` — User ID
    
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

## WorkoutSessions
<details><summary><code>client.workout_sessions.<a href="src/fern/workout_sessions/client.py#L28-L77">list_users_workout_history</a>(...) -> WorkoutSessionListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List a user's workout sessions with pagination (owner/admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workout_sessions.list_users_workout_history(
    user_id="userId",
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

**user_id:** `str` — User ID
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Number of items to return
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of items to skip
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[GetUsersUserIdWorkoutsRequestStatus]` — Filter by workout session status
    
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

<details><summary><code>client.workout_sessions.<a href="src/fern/workout_sessions/client.py#L79-L111">get_current_in_progress_workout</a>(...) -> WorkoutSessionDataResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the user's current in-progress workout session if any (owner/admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workout_sessions.get_current_in_progress_workout(
    user_id="userId",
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

**user_id:** `str` — User ID
    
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

<details><summary><code>client.workout_sessions.<a href="src/fern/workout_sessions/client.py#L113-L140">start_a_workout_session</a>() -> WorkoutSessionDataResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Start a new workout session for the authenticated user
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workout_sessions.start_a_workout_session()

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

<details><summary><code>client.workout_sessions.<a href="src/fern/workout_sessions/client.py#L142-L174">get_workout_session</a>(...) -> WorkoutSessionDataResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a workout session by ID (owner/admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workout_sessions.get_workout_session(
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

**id:** `str` — Workout session ID
    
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

<details><summary><code>client.workout_sessions.<a href="src/fern/workout_sessions/client.py#L176-L208">finish_workout_session</a>(...) -> WorkoutSessionDataResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Complete a workout session (owner/admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workout_sessions.finish_workout_session(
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

**id:** `str` — Workout session ID
    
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

<details><summary><code>client.workout_sessions.<a href="src/fern/workout_sessions/client.py#L210-L242">abandon_workout_session</a>(...) -> WorkoutSessionDataResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Abandon a workout session (owner/admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workout_sessions.abandon_workout_session(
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

**id:** `str` — Workout session ID
    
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

## Workouts
<details><summary><code>client.workouts.<a href="src/fern/workouts/client.py#L27-L76">generate_current_workout</a>(...) -> Workout</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generate the current workout for a user (owner/admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workouts.generate_current_workout(
    user_id="userId",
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

**user_id:** `str` — User ID
    
</dd>
</dl>

<dl>
<dd>

**date:** `typing.Optional[datetime.date]` — Override workout date (YYYY-MM-DD)
    
</dd>
</dl>

<dl>
<dd>

**week_number:** `typing.Optional[int]` — Override week number
    
</dd>
</dl>

<dl>
<dd>

**day_slug:** `typing.Optional[str]` — Override day slug
    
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

<details><summary><code>client.workouts.<a href="src/fern/workouts/client.py#L78-L118">preview_a_workout</a>(...) -> Workout</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Preview a workout for a specific week/day without state advancement (owner/admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workouts.preview_a_workout(
    user_id="userId",
    week=1,
    day="day",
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

**user_id:** `str` — User ID
    
</dd>
</dl>

<dl>
<dd>

**week:** `int` — Week number to preview
    
</dd>
</dl>

<dl>
<dd>

**day:** `str` — Day slug to preview
    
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

## ProgressionHistory
<details><summary><code>client.progression_history.<a href="src/fern/progression_history/client.py#L26-L84">list_progression_history</a>(...) -> PaginatedProgressionHistory</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List progression history entries for a user (owner/admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.progression_history.list_progression_history(
    user_id="userId",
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

**user_id:** `str` — User ID
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page number (1-indexed)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Items per page (max 100)
    
</dd>
</dl>

<dl>
<dd>

**lift_id:** `typing.Optional[str]` — Filter by lift ID
    
</dd>
</dl>

<dl>
<dd>

**progression_id:** `typing.Optional[str]` — Filter by progression ID
    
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

## ManualProgression
<details><summary><code>client.manual_progression.<a href="src/fern/manual_progression/client.py#L29-L78">manually_trigger_progression</a>(...) -> ManualTriggerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Manually apply a progression for a user (owner/admin only)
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
    user_id="<X-User-ID>",
    environment=FernApiEnvironment.DEFAULT,
)

client.manual_progression.manually_trigger_progression(
    user_id="userId",
    progression_id="progressionId",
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

**user_id:** `str` — User ID
    
</dd>
</dl>

<dl>
<dd>

**progression_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**lift_id:** `typing.Optional[str]` — Specific lift (null = all configured lifts)
    
</dd>
</dl>

<dl>
<dd>

**force:** `typing.Optional[bool]` — Force apply even if already applied this period
    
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

