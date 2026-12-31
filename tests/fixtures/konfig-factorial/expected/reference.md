# Reference
## CoreEmployeesV1
<details><summary><code>client.core_employees_v1.<a href="src/fern/core_employees_v1/client.py#L31-L58">get_employees_from_a_company</a>() -> typing.List[Employee]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Only `admins` can see all the employees' information, `regular users` will get a restricted version of the payload as a response based on the permission set by the admin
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_employees_v1.get_employees_from_a_company()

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

<details><summary><code>client.core_employees_v1.<a href="src/fern/core_employees_v1/client.py#L60-L147">create_employee</a>(...) -> Employee</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create employee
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_employees_v1.create_employee(
    email="bob_stone@factorial.co",
    first_name="Bob",
    last_name="Stone",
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

**first_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**last_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**birthday_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**start_date:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**regular_access_starts_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**manager_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**role:** `typing.Optional[PostV1EmployeesRequestRole]` 
    
</dd>
</dl>

<dl>
<dd>

**timeoff_manager_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**terminated_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**termination_reason:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**company_identifier:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**phone_number:** `typing.Optional[str]` 
    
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

<details><summary><code>client.core_employees_v1.<a href="src/fern/core_employees_v1/client.py#L149-L179">get_employee</a>(...) -> Employee</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Only admins can see all the employees' information, regular users will get a restricted version of the payload as a response based on the permission set by the admin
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_employees_v1.get_employee(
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

**id:** `str` — (Required)
    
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

<details><summary><code>client.core_employees_v1.<a href="src/fern/core_employees_v1/client.py#L181-L243">update_employee</a>(...) -> Employee</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update employee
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_employees_v1.update_employee(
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

**id:** `str` — (Required)
    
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

**manager_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**role:** `typing.Optional[PutV1EmployeesIdRequestRole]` 
    
</dd>
</dl>

<dl>
<dd>

**timeoff_manager_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**company_identifier:** `typing.Optional[str]` 
    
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

<details><summary><code>client.core_employees_v1.<a href="src/fern/core_employees_v1/client.py#L245-L295">terminate_employee</a>(...) -> Employee</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminate employee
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_employees_v1.terminate_employee(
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**terminated_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**termination_reason:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**termination_assigned_manager_id:** `typing.Optional[int]` 
    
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

<details><summary><code>client.core_employees_v1.<a href="src/fern/core_employees_v1/client.py#L297-L327">unterminate_employee</a>(...) -> Employee</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Unterminate employee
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_employees_v1.unterminate_employee(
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

**id:** `str` — (Required)
    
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

## CoreEmployeesV2
<details><summary><code>client.core_employees_v2.<a href="src/fern/core_employees_v2/client.py#L38-L72">get_employees_from_a_company</a>(...) -> typing.List[EmployeeV2]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Only `admins` can see all the employees' information, `regular users` will get a restricted version of the payload as a response based on the permission set by the admin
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_employees_v2.get_employees_from_a_company(
    full_text_name="Bob Stone",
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

**full_text_name:** `typing.Optional[str]` — Retrieves the list of employees by full names
    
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

<details><summary><code>client.core_employees_v2.<a href="src/fern/core_employees_v2/client.py#L74-L213">create_employee</a>(...) -> EmployeeV2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create employee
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_employees_v2.create_employee(
    email="bob_stone@factorial.co",
    first_name="Bob",
    last_name="Stone",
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

**first_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**last_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**birthday_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**role:** `typing.Optional[PostV2CoreEmployeesRequestRole]` 
    
</dd>
</dl>

<dl>
<dd>

**gender:** `typing.Optional[PostV2CoreEmployeesRequestGender]` 
    
</dd>
</dl>

<dl>
<dd>

**identifier:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**identifier_type:** `typing.Optional[PostV2CoreEmployeesRequestIdentifierType]` 
    
</dd>
</dl>

<dl>
<dd>

**nationality:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**bank_number:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**country:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**city:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**postal_code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**address_line1:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**address_line2:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**swift_bic:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**company_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**manager_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**location_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**timeoff_manager_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**legal_entity_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**company_identifier:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**phone_number:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**social_security_number:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**tax_id:** `typing.Optional[str]` 
    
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

<details><summary><code>client.core_employees_v2.<a href="src/fern/core_employees_v2/client.py#L215-L245">get_employee</a>(...) -> EmployeeV2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Only admins can see all the employees' information, regular users will get a restricted version of the payload as a response based on the permission set by the admin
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_employees_v2.get_employee(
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

**id:** `str` — (Required)
    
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

<details><summary><code>client.core_employees_v2.<a href="src/fern/core_employees_v2/client.py#L247-L393">update_employee</a>(...) -> EmployeeV2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update employee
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_employees_v2.update_employee(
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[str]` 
    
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

**birthday_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**role:** `typing.Optional[PutV2CoreEmployeesIdRequestRole]` 
    
</dd>
</dl>

<dl>
<dd>

**gender:** `typing.Optional[PutV2CoreEmployeesIdRequestGender]` 
    
</dd>
</dl>

<dl>
<dd>

**identifier:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**identifier_type:** `typing.Optional[PutV2CoreEmployeesIdRequestIdentifierType]` 
    
</dd>
</dl>

<dl>
<dd>

**nationality:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**bank_number:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**country:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**city:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**postal_code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**address_line1:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**address_line2:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**swift_bic:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**manager_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**location_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**timeoff_manager_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**phone_number:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**social_security_number:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**legal_entity_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**company_identifier:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**contact_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**contact_number:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**tax_id:** `typing.Optional[str]` 
    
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

<details><summary><code>client.core_employees_v2.<a href="src/fern/core_employees_v2/client.py#L395-L425">invite_employee</a>(...) -> EmployeeV2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

When inviting an employee an email is sent to their email. You can resend the email as long as the employee has not accepted the invitation yet.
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_employees_v2.invite_employee(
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

**id:** `str` — (Required)
    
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

<details><summary><code>client.core_employees_v2.<a href="src/fern/core_employees_v2/client.py#L427-L462">change_employee_email</a>(...) -> EmployeeV2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes the email only if the employee has not been confirmed and it does not exist another employee with the requested email.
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_employees_v2.change_employee_email(
    id="id",
    email="bob_stone1@factorial.co",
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**email:** `str` 
    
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

<details><summary><code>client.core_employees_v2.<a href="src/fern/core_employees_v2/client.py#L464-L519">terminate_employee</a>(...) -> EmployeeV2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Set the termination date and other termination related parameters for an employee. The employee will finally terminate on the date provided.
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_employees_v2.terminate_employee(
    id="id",
    terminated_on="2023-02-08",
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**terminated_on:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**termination_reason:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**termination_reason_type:** `typing.Optional[PostV2CoreEmployeesIdTerminateRequestTerminationReasonType]` 
    
</dd>
</dl>

<dl>
<dd>

**termination_assigned_manager_id:** `typing.Optional[int]` 
    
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

<details><summary><code>client.core_employees_v2.<a href="src/fern/core_employees_v2/client.py#L521-L551">unterminate_employee</a>(...) -> EmployeeV2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Unterminate the employee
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_employees_v2.unterminate_employee(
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

**id:** `str` — (Required)
    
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

## CoreWebhooksV2
<details><summary><code>client.core_webhooks_v2.<a href="src/fern/core_webhooks_v2/client.py#L29-L58">get_a_list_of_all_subscribed_webhooks_for_current_user</a>() -> typing.List[WebhookV2]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a list of all subscribed webhooks for current user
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_webhooks_v2.get_a_list_of_all_subscribed_webhooks_for_current_user()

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

<details><summary><code>client.core_webhooks_v2.<a href="src/fern/core_webhooks_v2/client.py#L60-L141">create_a_webhook</a>(...) -> typing.List[WebhookV2]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

> Creates a subscription for a determined webhook type. If webhook already exists, it just changes the target_url.

 ## Webhooks Types

| **Subscription Type** | **Information** |
| --- | --- |
| Authentication::Events::AccessInvited | When creating a new employee, optionally you can send an invitation to create an account in Factorial. If you send an invitation, this event gets triggered. |
| Employees::Events::EmployeeCreated | When creating a new employee, after submitting the form, this event gets triggered. |
| Employees::Events::EmployeeUpdated| When updating personal protected employee information such has birthday, this event gets triggered. |
| Employees::Events::EmployeeTerminated | When terminating an employee, after submitting the form, this event gets triggered |
| Employees::Events::EmployeeUnterminated | When un terminating an employee, after submitting the form, this event gets triggered |
| Attendance::Events::ClockIn | When the user clocks in and starts the timer, this event is triggered. |
| Attendance::Events::ClockOut | When the user clocks out and stops the timer, this event is triggered |
| Attendance::Events::AttendanceShiftCreated | When the user creates a shift, this event is triggered |
| Attendance::Events::AttendanceShiftUpdated | When the user edits a shift, this event is triggered |
| Attendance::Events::AttendanceShiftDeleted | When the user deletes a shift, this event is triggered |
| Ats::Events::ApplicationCreated | When a candidate applies for a posting. |
| Ats::Events::ApplicationUpdated | When a candidates application for a posting suffers changes. |
| Ats::Events::JobPostingCreated | When a job posting is created. |
| Ats::Events::JobPostingUpdated | When a job posting is updated. |
| Ats::Events::JobPostingDeleted | When a job posting is deleted. |
| Timeoff::Events::LeaveCreated | When a Timeoff Leave is created. |
| Timeoff::Events::LeaveDestroyed | When a Timeoff Leave is destroyed. |
| Timeoff::Events::LeaveUpdated | When a Timeoff Leave suffers any changes. |
| Timeoff::Events::LeaveApproved | When a Timeoff Leave is explicitly approved. |
| Timeoff::Events::LeaveRejected | When a Timeoff Leave is rejected. |
| Documents::Events::Created | When a document is created. |
| Tasks::Events::Created | When a task is created. |
| Contracts::Events::ContractVersionCreated | When a contract version is created. |
| Payroll::Events::SupplementCreated | When a payroll supplement is created. |
| Payroll::Events::SupplementUpdated | When a payroll supplement is updated. |
| Payroll::Events::SupplementDeleted | When a payroll supplement is deleted. |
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_webhooks_v2.create_a_webhook(
    subscription_type="Employees::Events::EmployeeCreated",
    target_url="https://webhook.site/48103127-b1f6-3215-8f18-60fdbc013e3f",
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

**subscription_type:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**target_url:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**challenge:** `typing.Optional[str]` 
    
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

<details><summary><code>client.core_webhooks_v2.<a href="src/fern/core_webhooks_v2/client.py#L143-L189">update_a_webhook</a>(...) -> WebhookV2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a Webook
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_webhooks_v2.update_a_webhook(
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**target_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**challenge:** `typing.Optional[str]` 
    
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

<details><summary><code>client.core_webhooks_v2.<a href="src/fern/core_webhooks_v2/client.py#L191-L221">delete_a_webhook</a>(...) -> WebhookV2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a Webook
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_webhooks_v2.delete_a_webhook(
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

**id:** `str` — (Required)
    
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

## CoreMe
<details><summary><code>client.core_me.<a href="src/fern/core_me/client.py#L25-L49">get_information_about_current_user</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

After token grant, get information of the token holder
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_me.get_information_about_current_user()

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

## CoreLocations
<details><summary><code>client.core_locations.<a href="src/fern/core_locations/client.py#L26-L51">get_all_locations</a>() -> typing.List[Location]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all locations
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_locations.get_all_locations()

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

<details><summary><code>client.core_locations.<a href="src/fern/core_locations/client.py#L53-L83">get_a_location_by_id</a>(...) -> Location</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a Location by ID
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_locations.get_a_location_by_id(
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

**id:** `str` — (Required)
    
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

## CoreHolidays
<details><summary><code>client.core_holidays.<a href="src/fern/core_holidays/client.py#L26-L53">get_all_company_holidays</a>() -> typing.List[CompanyHoliday]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all company holidays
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_holidays.get_all_company_holidays()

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

<details><summary><code>client.core_holidays.<a href="src/fern/core_holidays/client.py#L55-L87">get_a_company_holiday_by_id</a>(...) -> CompanyHoliday</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a company holiday by ID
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_holidays.get_a_company_holiday_by_id(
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

**id:** `str` — (Required)
    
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

## CoreTeams
<details><summary><code>client.core_teams.<a href="src/fern/core_teams/client.py#L29-L54">get_teams</a>() -> typing.List[Team]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get teams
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_teams.get_teams()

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

<details><summary><code>client.core_teams.<a href="src/fern/core_teams/client.py#L56-L93">create_a_team</a>(...) -> Team</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a team with a given name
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_teams.create_a_team(
    name="Management",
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

**description:** `typing.Optional[str]` 
    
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

<details><summary><code>client.core_teams.<a href="src/fern/core_teams/client.py#L95-L127">get_a_team_by_id</a>(...) -> typing.List[Team]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a team by ID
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_teams.get_a_team_by_id(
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

**id:** `str` — (Required)
    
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

<details><summary><code>client.core_teams.<a href="src/fern/core_teams/client.py#L129-L175">update_a_team</a>(...) -> Team</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a team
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_teams.update_a_team(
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**avatar:** `typing.Optional[str]` 
    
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

<details><summary><code>client.core_teams.<a href="src/fern/core_teams/client.py#L177-L207">delete_a_team</a>(...) -> Team</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a team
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_teams.delete_a_team(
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

**id:** `str` — (Required)
    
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

<details><summary><code>client.core_teams.<a href="src/fern/core_teams/client.py#L209-L245">assign_an_employee_to_a_team</a>(...) -> Team</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Assign an employee to a team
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_teams.assign_an_employee_to_a_team(
    id="id",
    employee_id="employee_id",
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**employee_id:** `str` — (Required)
    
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

<details><summary><code>client.core_teams.<a href="src/fern/core_teams/client.py#L247-L292">update_an_employee_in_a_team</a>(...) -> Team</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an employee in a team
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_teams.update_an_employee_in_a_team(
    id="id",
    employee_id="employee_id",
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**employee_id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**lead:** `typing.Optional[bool]` 
    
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

<details><summary><code>client.core_teams.<a href="src/fern/core_teams/client.py#L294-L330">unassign_employee_to_team</a>(...) -> Team</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Unassign employee to team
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_teams.unassign_employee_to_team(
    id="id",
    employee_id="employee_id",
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**employee_id:** `str` — (Required)
    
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

## CoreFilesFolders
<details><summary><code>client.core_files_folders.<a href="src/fern/core_files_folders/client.py#L29-L68">get_folders</a>(...) -> typing.List[Folder]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get Folders by given name and active status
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_files_folders.get_folders(
    name="payment",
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

**name:** `typing.Optional[str]` — Retrieves the list of folder by name
    
</dd>
</dl>

<dl>
<dd>

**active:** `typing.Optional[bool]` — Retrieves the list of employees by active status
    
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

<details><summary><code>client.core_files_folders.<a href="src/fern/core_files_folders/client.py#L70-L107">create_a_folder</a>(...) -> typing.List[Folder]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a Folders with a given name and active status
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_files_folders.create_a_folder(
    name="payment",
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

**active:** `typing.Optional[bool]` 
    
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

<details><summary><code>client.core_files_folders.<a href="src/fern/core_files_folders/client.py#L109-L139">get_a_folder_by_id</a>(...) -> Folder</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a Folder by ID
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_files_folders.get_a_folder_by_id(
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

**id:** `str` — (Required)
    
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

<details><summary><code>client.core_files_folders.<a href="src/fern/core_files_folders/client.py#L141-L182">update_a_folder</a>(...) -> Folder</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a folder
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_files_folders.update_a_folder(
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**active:** `typing.Optional[bool]` 
    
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

## CoreFilesDocuments
<details><summary><code>client.core_files_documents.<a href="src/fern/core_files_documents/client.py#L30-L69">get_a_collection_of_documents</a>(...) -> typing.List[Document]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a collection of Documents given an employee or a folder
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_files_documents.get_a_collection_of_documents()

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

**employee_id:** `typing.Optional[int]` — Retrieves the list of documents by employee id
    
</dd>
</dl>

<dl>
<dd>

**folder_id:** `typing.Optional[int]` — Retrieves the list of documents by folder id
    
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

<details><summary><code>client.core_files_documents.<a href="src/fern/core_files_documents/client.py#L71-L137">create_a_document</a>(...) -> Document</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a Document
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_files_documents.create_a_document(
    file="example_file",
    filename="filename",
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

**filename:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**file:** `core.File` 
    
</dd>
</dl>

<dl>
<dd>

**employee_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**folder_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_esignature:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**public:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**signees:** `typing.Optional[typing.List[int]]` 
    
</dd>
</dl>

<dl>
<dd>

**is_pending_assignment:** `typing.Optional[bool]` 
    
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

<details><summary><code>client.core_files_documents.<a href="src/fern/core_files_documents/client.py#L139-L169">get_a_document_by_id</a>(...) -> Document</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a Document by ID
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_files_documents.get_a_document_by_id(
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

**id:** `str` — (Required)
    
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

<details><summary><code>client.core_files_documents.<a href="src/fern/core_files_documents/client.py#L171-L229">update_a_document_by_id</a>(...) -> Document</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a Document by ID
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_files_documents.update_a_document_by_id(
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**public:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**employee_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**folder_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_esignature:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**signees:** `typing.Optional[typing.List[int]]` 
    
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

<details><summary><code>client.core_files_documents.<a href="src/fern/core_files_documents/client.py#L231-L261">delete_a_document_by_id</a>(...) -> Document</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a Document by ID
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_files_documents.delete_a_document_by_id(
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

**id:** `str` — (Required)
    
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

## CoreLegalEntities
<details><summary><code>client.core_legal_entities.<a href="src/fern/core_legal_entities/client.py#L26-L53">get_a_collection_of_legal_entities</a>() -> typing.List[LegalEntity]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a collection of Legal Entities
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_legal_entities.get_a_collection_of_legal_entities()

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

<details><summary><code>client.core_legal_entities.<a href="src/fern/core_legal_entities/client.py#L55-L87">get_a_legal_entity_by_id</a>(...) -> LegalEntity</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a Legal Entity by ID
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_legal_entities.get_a_legal_entity_by_id(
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

**id:** `str` — (Required)
    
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

## CoreKeys
<details><summary><code>client.core_keys.<a href="src/fern/core_keys/client.py#L30-L57">get_a_collection_of_keys</a>() -> typing.List[ApiKey]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a collection of Keys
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_keys.get_a_collection_of_keys()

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

<details><summary><code>client.core_keys.<a href="src/fern/core_keys/client.py#L59-L88">create_a_key</a>(...) -> ApiKeyCreate</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a Key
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_keys.create_a_key(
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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.core_keys.<a href="src/fern/core_keys/client.py#L90-L120">delete_an_api_key_by_id</a>(...) -> ApiKey</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete an API Key by ID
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_keys.delete_an_api_key_by_id(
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

**id:** `str` — (Required)
    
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

## CoreTasks
<details><summary><code>client.core_tasks.<a href="src/fern/core_tasks/client.py#L30-L60">get_tasks</a>(...) -> typing.List[Task]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get Tasks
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_tasks.get_tasks()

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

**assignee_id:** `typing.Optional[int]` — Retrieves the list of tasks by assignee
    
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

<details><summary><code>client.core_tasks.<a href="src/fern/core_tasks/client.py#L62-L107">create_a_task</a>(...) -> Task</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a Task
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_tasks.create_a_task(
    name="Upload information task",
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

**due_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**content:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**assignee_ids:** `typing.Optional[typing.List[int]]` 
    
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

<details><summary><code>client.core_tasks.<a href="src/fern/core_tasks/client.py#L109-L139">get_a_task_by_id</a>(...) -> Task</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a Task by ID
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_tasks.get_a_task_by_id(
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

**id:** `str` — (Required)
    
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

<details><summary><code>client.core_tasks.<a href="src/fern/core_tasks/client.py#L141-L190">update_a_task_by_id</a>(...) -> Task</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a Task by ID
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_tasks.update_a_task_by_id(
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**due_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**content:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**assignee_ids:** `typing.Optional[typing.List[int]]` 
    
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

<details><summary><code>client.core_tasks.<a href="src/fern/core_tasks/client.py#L192-L222">delete_a_task_by_id</a>(...) -> Task</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a Task by ID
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_tasks.delete_a_task_by_id(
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

**id:** `str` — (Required)
    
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

<details><summary><code>client.core_tasks.<a href="src/fern/core_tasks/client.py#L224-L258">resolve_task_by_id</a>(...) -> Task</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Resolve Task by ID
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_tasks.resolve_task_by_id(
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**done:** `typing.Optional[bool]` 
    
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

<details><summary><code>client.core_tasks.<a href="src/fern/core_tasks/client.py#L260-L294">copy_task_by_id</a>(...) -> Task</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Copy Task by ID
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_tasks.copy_task_by_id(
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

**id:** `str` — (Required)
    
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

<details><summary><code>client.core_tasks.<a href="src/fern/core_tasks/client.py#L296-L326">get_files_from_a_task</a>(...) -> TaskFile</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get files from a Task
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_tasks.get_files_from_a_task(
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

**id:** `str` — (Required)
    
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

<details><summary><code>client.core_tasks.<a href="src/fern/core_tasks/client.py#L328-L362">create_a_file_in_a_task</a>(...) -> Task</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a File in a Task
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_tasks.create_a_file_in_a_task(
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**file:** `typing.Optional[bytes]` 
    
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

<details><summary><code>client.core_tasks.<a href="src/fern/core_tasks/client.py#L364-L400">get_a_file_from_one_task</a>(...) -> TaskFile</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get files from one Task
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_tasks.get_a_file_from_one_task(
    task_id="task_id",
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

**task_id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — (Required)
    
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

<details><summary><code>client.core_tasks.<a href="src/fern/core_tasks/client.py#L402-L438">delete_a_file_in_a_task</a>(...) -> TaskFile</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a File in a Task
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_tasks.delete_a_file_in_a_task(
    task_id="task_id",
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

**task_id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — (Required)
    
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

## TimeAttendanceV1
<details><summary><code>client.time_attendance_v1.<a href="src/fern/time_attendance_v1/client.py#L30-L72">get_shifts_time_registries_from_a_company</a>(...) -> typing.List[Shift]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get shifts (time registries) from a company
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_attendance_v1.get_shifts_time_registries_from_a_company(
    year="2022",
    month="11",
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

**year:** `typing.Optional[str]` — It should be valid year in the format `YYYY`
    
</dd>
</dl>

<dl>
<dd>

**month:** `typing.Optional[str]` — It should be valid month in the calendar ranging rom `01 to 12`. The month format is `MM`
    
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

<details><summary><code>client.time_attendance_v1.<a href="src/fern/time_attendance_v1/client.py#L74-L124">clock_in</a>(...) -> Shift</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a shift (time registry) for the current user with the clock_in time of the request and nil clock_out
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_attendance_v1.clock_in(
    employee_id=5,
    now="2019-01-01T12:12:01-02:00",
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

**employee_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**now:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**observations:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**location_type:** `typing.Optional[PostV1TimeShiftsClockInRequestLocationType]` 
    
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

<details><summary><code>client.time_attendance_v1.<a href="src/fern/time_attendance_v1/client.py#L126-L169">clock_out</a>(...) -> Shift</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a shift (time registry) for the current user with the clock_out time of the request. It will fail if the user wasn't previously clocked in.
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_attendance_v1.clock_out(
    employee_id=5,
    now="2019-01-01T12:12:01-02:00",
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

**employee_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**now:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**observations:** `typing.Optional[str]` 
    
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

<details><summary><code>client.time_attendance_v1.<a href="src/fern/time_attendance_v1/client.py#L171-L203">toggle</a>(...) -> Shift</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a shift (time registry) for the current user with the time of the request. It will clock out if the user wasn't previously clocked in. Else it will clock in.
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_attendance_v1.toggle(
    employee_id=5,
    now="2019-01-01T12:12:01-02:00",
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

**employee_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**now:** `str` 
    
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

<details><summary><code>client.time_attendance_v1.<a href="src/fern/time_attendance_v1/client.py#L205-L251">update_shift_time_registry</a>(...) -> Shift</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a shift (time registry).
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_attendance_v1.update_shift_time_registry(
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**clock_in:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**clock_out:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**observations:** `typing.Optional[str]` 
    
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

<details><summary><code>client.time_attendance_v1.<a href="src/fern/time_attendance_v1/client.py#L253-L283">delete_shift_time_registry</a>(...) -> Shift</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete Shift (time registry)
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_attendance_v1.delete_shift_time_registry(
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

**id:** `str` — (Required)
    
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

## TimeAttendanceV2
<details><summary><code>client.time_attendance_v2.<a href="src/fern/time_attendance_v2/client.py#L30-L76">get_attendance_from_a_company</a>(...) -> typing.List[Attendance]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get attendance from a company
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_attendance_v2.get_attendance_from_a_company(
    date_from="2023-01-03",
    date_to="2023-01-04",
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

**employee_ids_array:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` — Employees id array
    
</dd>
</dl>

<dl>
<dd>

**date_from:** `typing.Optional[str]` — It should be a valid date following the format YYYY-MM-DD
    
</dd>
</dl>

<dl>
<dd>

**date_to:** `typing.Optional[str]` — It should be a valid date following the format YYYY-MM-DD
    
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

<details><summary><code>client.time_attendance_v2.<a href="src/fern/time_attendance_v2/client.py#L78-L133">create_attendance</a>(...) -> Attendance</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates Attendance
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_attendance_v2.create_attendance(
    employee_id=5,
    clock_in="2019-01-01T12:12:01-02:00",
    clock_out="2019-01-01T14:12:01-02:00",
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

**employee_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**clock_in:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**clock_out:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**observations:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**location_type:** `typing.Optional[PostV2TimeAttendanceRequestLocationType]` 
    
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

## TimeLeaveTypes
<details><summary><code>client.time_leave_types.<a href="src/fern/time_leave_types/client.py#L29-L54">get_leave_types</a>() -> typing.List[LeaveType]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get Leave types from a company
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_leave_types.get_leave_types()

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

<details><summary><code>client.time_leave_types.<a href="src/fern/time_leave_types/client.py#L56-L122">create_a_leave_type</a>(...) -> LeaveType</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a Leave Type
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_leave_types.create_a_leave_type(
    name="holiday",
    color="07A2AD",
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

**color:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**accrues:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**active:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**approval_required:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**attachment:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**workable:** `typing.Optional[bool]` 
    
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

<details><summary><code>client.time_leave_types.<a href="src/fern/time_leave_types/client.py#L124-L196">update_a_leave_type</a>(...) -> LeaveType</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a Leave Type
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_leave_types.update_a_leave_type(
    id="id",
    name="Special appointment",
    color="FFFFFF",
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**color:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**accrues:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**active:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**approval_required:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**attachment:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**workable:** `typing.Optional[bool]` 
    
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

## TimeLeavesV1
<details><summary><code>client.time_leaves_v1.<a href="src/fern/time_leaves_v1/client.py#L31-L90">get_leaves</a>(...) -> typing.List[Leave]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get Leaves from a company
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_leaves_v1.get_leaves(
    from_="2023-01-03",
    to="2023-01-04",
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

**employee_ids_array:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` — Employees id array
    
</dd>
</dl>

<dl>
<dd>

**leave_type_ids_array:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` — Leave type id array
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — It should be a valid date following the format YYYY-MM-DD
    
</dd>
</dl>

<dl>
<dd>

**to:** `typing.Optional[str]` — It should be a valid date following the format YYYY-MM-DD
    
</dd>
</dl>

<dl>
<dd>

**include_leave_type:** `typing.Optional[bool]` — Include leave type name
    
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

<details><summary><code>client.time_leaves_v1.<a href="src/fern/time_leaves_v1/client.py#L92-L151">create_a_leave</a>(...) -> Leave</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a Leave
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_leaves_v1.create_a_leave(
    start_on="2022-03-03",
    finish_on="2022-03-03",
    employee_id=5,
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

**start_on:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**finish_on:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**employee_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**leave_type_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**half_day:** `typing.Optional[PostV1TimeLeavesRequestHalfDay]` 
    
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

<details><summary><code>client.time_leaves_v1.<a href="src/fern/time_leaves_v1/client.py#L153-L183">get_a_leave_by_id</a>(...) -> Leave</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a Leave by ID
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_leaves_v1.get_a_leave_by_id(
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

**id:** `str` — (Required)
    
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

<details><summary><code>client.time_leaves_v1.<a href="src/fern/time_leaves_v1/client.py#L185-L247">update_a_leave</a>(...) -> Leave</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a Leave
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_leaves_v1.update_a_leave(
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**employee_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**finish_on:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**start_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**half_day:** `typing.Optional[PutV1TimeLeavesIdRequestHalfDay]` 
    
</dd>
</dl>

<dl>
<dd>

**leave_type_id:** `typing.Optional[int]` 
    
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

<details><summary><code>client.time_leaves_v1.<a href="src/fern/time_leaves_v1/client.py#L249-L279">delete_a_leave_by_id</a>(...) -> Leave</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a Leave by ID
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_leaves_v1.delete_a_leave_by_id(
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

**id:** `str` — (Required)
    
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

## TimeLeavesV2
<details><summary><code>client.time_leaves_v2.<a href="src/fern/time_leaves_v2/client.py#L31-L90">get_leaves</a>(...) -> typing.List[LeaveV2]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get Leaves from a company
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_leaves_v2.get_leaves(
    from_="2023-01-03",
    to="2023-01-04",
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

**employee_ids_array:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` — Employees id array
    
</dd>
</dl>

<dl>
<dd>

**leave_type_ids_array:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` — Leave type id array
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — It should be a valid date following the format YYYY-MM-DD
    
</dd>
</dl>

<dl>
<dd>

**to:** `typing.Optional[str]` — It should be a valid date following the format YYYY-MM-DD
    
</dd>
</dl>

<dl>
<dd>

**include_leave_type:** `typing.Optional[bool]` — Include leave type name
    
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

<details><summary><code>client.time_leaves_v2.<a href="src/fern/time_leaves_v2/client.py#L92-L195">create_a_leave</a>(...) -> Leave</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a Leave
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_leaves_v2.create_a_leave(
    start_on="2022-03-03",
    finish_on="2022-03-03",
    employee_id=5,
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

**start_on:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**finish_on:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**employee_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**leave_type_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**half_day:** `typing.Optional[PostV2TimeLeavesRequestHalfDay]` 
    
</dd>
</dl>

<dl>
<dd>

**start_time:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**hours_amount_in_cents:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**medical_leave_type:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**effective_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**medical_discharge_reason:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**colegiate_number:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**has_previous_relapse:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**relapse_leave_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**relapse_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**accident_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**paternity_birth_on:** `typing.Optional[str]` 
    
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

<details><summary><code>client.time_leaves_v2.<a href="src/fern/time_leaves_v2/client.py#L197-L227">get_a_leave_by_id</a>(...) -> LeaveV2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a Leave by ID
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_leaves_v2.get_a_leave_by_id(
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

**id:** `str` — (Required)
    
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

<details><summary><code>client.time_leaves_v2.<a href="src/fern/time_leaves_v2/client.py#L229-L291">update_a_leave</a>(...) -> LeaveV2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a Leave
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_leaves_v2.update_a_leave(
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**employee_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**finish_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**start_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**start_time:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**hour_amount_in_cents:** `typing.Optional[int]` 
    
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

<details><summary><code>client.time_leaves_v2.<a href="src/fern/time_leaves_v2/client.py#L293-L323">delete_a_leave_by_id</a>(...) -> LeaveV2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a Leave by ID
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_leaves_v2.delete_a_leave_by_id(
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

**id:** `str` — (Required)
    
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

## PayrollFamilySituations
<details><summary><code>client.payroll_family_situations.<a href="src/fern/payroll_family_situations/client.py#L33-L65">get_all_family_situations_only_fr_employees</a>(...) -> typing.List[FamilySituation]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all family situations - only FR employees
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_family_situations.get_all_family_situations_only_fr_employees()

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

**employee_id:** `typing.Optional[str]` — Get all family situations given an employee
    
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

<details><summary><code>client.payroll_family_situations.<a href="src/fern/payroll_family_situations/client.py#L67-L117">create_a_family_situation</a>(...) -> FamilySituation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a Family Situation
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
from fern.payroll_family_situations import PostV1PayrollFamilySituationRequestCivilStatus

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_family_situations.create_a_family_situation(
    employee_id=3,
    civil_status=PostV1PayrollFamilySituationRequestCivilStatus.SINGLE,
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

**employee_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**civil_status:** `PostV1PayrollFamilySituationRequestCivilStatus` 
    
</dd>
</dl>

<dl>
<dd>

**number_of_dependants:** `typing.Optional[int]` 
    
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

<details><summary><code>client.payroll_family_situations.<a href="src/fern/payroll_family_situations/client.py#L119-L169">update_a_family_situation</a>(...) -> FamilySituation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a Family Situation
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_family_situations.update_a_family_situation(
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**employee_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**civil_status:** `typing.Optional[PutV1PayrollFamilySituationIdRequestCivilStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**number_of_dependants:** `typing.Optional[int]` 
    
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

## CoreCustomFields
<details><summary><code>client.core_custom_fields.<a href="src/fern/core_custom_fields/client.py#L30-L69">get_custom_fields</a>(...) -> typing.List[CustomField]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to fetch a collection of custom fields. The fields you receive in the response are governed by the `field_group` you supply in the body of your request.
For now, there are 2 acceptable field groups:

 - `employees-questions` which refers to fields relating to an employee

 - `time-tracking-projects` which refers to fields relating to time tracking data

 - `contract-versions` which refers to fields relating to employee contract versions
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_custom_fields.get_custom_fields(
    field_group="employees-questions",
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

**field_group:** `str` — Available options: employees-questions (Employee's fields) time-tracking-projects (Shift's project)' contract-versions (Contract versions)'
    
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

<details><summary><code>client.core_custom_fields.<a href="src/fern/core_custom_fields/client.py#L71-L109">given_a_custom_field_get_the_value_for_a_specific_instance</a>(...) -> CustomValue</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Given a custom field, get the value for a specific instance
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_custom_fields.given_a_custom_field_get_the_value_for_a_specific_instance(
    field_id=1,
    instance_id=1,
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

**field_id:** `int` — Field Id
    
</dd>
</dl>

<dl>
<dd>

**instance_id:** `int` — Id of the model instance associated to the field
    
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

<details><summary><code>client.core_custom_fields.<a href="src/fern/core_custom_fields/client.py#L111-L154">create_a_value_for_a_custom_field</a>(...) -> CustomValue</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

As described, a `Custom Field Value` can be thought of as an answer/response to a `Custom Field` these answers/responses belong to the entity that inputed the values e.g. an employee who answered the t-shirt size question by filling it out in their factorial dashboard.
This endpoint allows you to create values for custom fields. It requires an `instance_id` which refers to the `id` of the entity that owns this `Custom Value` e.g. an Employee for which the `employee_id` will correspond to the `instance_id`. It also requires a `field_id` to reference the `Custom Field` which this value is related to.
You can think of `Custom Fields` and `Custom Values` as questions and answers.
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_custom_fields.create_a_value_for_a_custom_field(
    field_id=1,
    instance_id=1,
    value="somelinktomyportfolio.com",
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

**field_id:** `int` — The id of the field this value belongs to
    
</dd>
</dl>

<dl>
<dd>

**instance_id:** `int` — The id of the entity that 'created' this value e.g. an employee who fills out the answer to a question
    
</dd>
</dl>

<dl>
<dd>

**value:** `str` 
    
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

## CorePosts
<details><summary><code>client.core_posts.<a href="src/fern/core_posts/client.py#L29-L54">get_posts</a>() -> typing.List[Post]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to fetch a collection of posts.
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_posts.get_posts()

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

<details><summary><code>client.core_posts.<a href="src/fern/core_posts/client.py#L56-L139">create_a_post</a>(...) -> typing.List[Post]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a Post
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_posts.create_a_post(
    id_path_param="id",
    id=1,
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

**id_path_param:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**title:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**stars_at:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**location:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**send_notifications:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**delete_cover_image:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**image:** `typing.Optional[bytes]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_comments_and_reactions:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**attachments:** `typing.Optional[bytes]` 
    
</dd>
</dl>

<dl>
<dd>

**deleted_attachments:** `typing.Optional[typing.List[int]]` 
    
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

<details><summary><code>client.core_posts.<a href="src/fern/core_posts/client.py#L141-L169">get_post</a>(...) -> Post</code></summary>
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_posts.get_post(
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

**id:** `str` — (Required)
    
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

<details><summary><code>client.core_posts.<a href="src/fern/core_posts/client.py#L171-L199">delete_post</a>(...) -> Post</code></summary>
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_posts.delete_post(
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

**id:** `str` — (Required)
    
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

## AtsJobPostings
<details><summary><code>client.ats_job_postings.<a href="src/fern/ats_job_postings/client.py#L50-L101">get_all_job_postings</a>(...) -> typing.List[AtsJobPosting]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows fetching all available Ats Job Postings, scoped to the user credentials and company of that user.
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ats_job_postings.get_all_job_postings()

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

**status:** `typing.Optional[GetV1AtsJobPostingsRequestStatus]` — Job posting status
    
</dd>
</dl>

<dl>
<dd>

**team_id:** `typing.Optional[int]` — An id of any teams that the ats company has in Factorial
    
</dd>
</dl>

<dl>
<dd>

**location_id:** `typing.Optional[str]` — An id of any location associated with the ats company in Factorial
    
</dd>
</dl>

<dl>
<dd>

**legal_entity_id:** `typing.Optional[int]` — An id of any legal entity associated with the company in Factorial
    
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

<details><summary><code>client.ats_job_postings.<a href="src/fern/ats_job_postings/client.py#L103-L199">create_a_job_posting</a>(...) -> AtsJobPosting</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you create and store Ats Job Postings in Factorial.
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
from fern.ats_job_postings import PostV1AtsJobPostingsRequestStatus

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ats_job_postings.create_a_job_posting(
    title="Jr Software Developer",
    status=PostV1AtsJobPostingsRequestStatus.DRAFT,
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

**title:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**status:** `PostV1AtsJobPostingsRequestStatus` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**contract_type:** `typing.Optional[PostV1AtsJobPostingsRequestContractType]` 
    
</dd>
</dl>

<dl>
<dd>

**remote:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**schedule_type:** `typing.Optional[PostV1AtsJobPostingsRequestScheduleType]` 
    
</dd>
</dl>

<dl>
<dd>

**team_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**location_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**salary_format:** `typing.Optional[PostV1AtsJobPostingsRequestSalaryFormat]` 
    
</dd>
</dl>

<dl>
<dd>

**salary_from_amount_in_cents:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**salary_to_amount_in_cents:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**cv_requirement:** `typing.Optional[PostV1AtsJobPostingsRequestCvRequirement]` 
    
</dd>
</dl>

<dl>
<dd>

**cover_letter_requirement:** `typing.Optional[PostV1AtsJobPostingsRequestCoverLetterRequirement]` 
    
</dd>
</dl>

<dl>
<dd>

**phone_requirement:** `typing.Optional[PostV1AtsJobPostingsRequestPhoneRequirement]` 
    
</dd>
</dl>

<dl>
<dd>

**photo_requirement:** `typing.Optional[PostV1AtsJobPostingsRequestPhotoRequirement]` 
    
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

<details><summary><code>client.ats_job_postings.<a href="src/fern/ats_job_postings/client.py#L201-L299">update_a_job_posting</a>(...) -> AtsJobPosting</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a Job Posting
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ats_job_postings.update_a_job_posting(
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**title:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**contract_type:** `typing.Optional[PutV1AtsJobPostingsIdRequestContractType]` 
    
</dd>
</dl>

<dl>
<dd>

**remote:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[PutV1AtsJobPostingsIdRequestStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**schedule_type:** `typing.Optional[PutV1AtsJobPostingsIdRequestScheduleType]` 
    
</dd>
</dl>

<dl>
<dd>

**team_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**location_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**salary_format:** `typing.Optional[PutV1AtsJobPostingsIdRequestSalaryFormat]` 
    
</dd>
</dl>

<dl>
<dd>

**salary_from_amount_in_cents:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**salary_to_amount_in_cents:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**cv_requirement:** `typing.Optional[PutV1AtsJobPostingsIdRequestCvRequirement]` 
    
</dd>
</dl>

<dl>
<dd>

**cover_letter_requirement:** `typing.Optional[PutV1AtsJobPostingsIdRequestCoverLetterRequirement]` 
    
</dd>
</dl>

<dl>
<dd>

**phone_requirement:** `typing.Optional[PutV1AtsJobPostingsIdRequestPhoneRequirement]` 
    
</dd>
</dl>

<dl>
<dd>

**photo_requirement:** `typing.Optional[PutV1AtsJobPostingsIdRequestPhotoRequirement]` 
    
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

<details><summary><code>client.ats_job_postings.<a href="src/fern/ats_job_postings/client.py#L301-L333">delete_a_job_posting</a>(...) -> AtsJobPosting</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an existing job posting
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ats_job_postings.delete_a_job_posting(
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

**id:** `str` — (Required)
    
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

<details><summary><code>client.ats_job_postings.<a href="src/fern/ats_job_postings/client.py#L335-L368">duplicate_a_job_posting</a>(...) -> AtsJobPosting</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Make a duplicate of a job posting. The only parameter required for this operation is the id of the posting you wish to duplicate.
One thing to note about this operation is that the id of the resulting posting will be different from the original, the title will have Copy appended to it, so if your origin title was Don't buy a the title of the duplicate will be Don't buy a Copy in addition to this, the status of the duplicate will default to draft. All this being said, kindly inspect the duplicate and ensure you get it into your desired state.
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ats_job_postings.duplicate_a_job_posting(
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

**id:** `str` — (Required)
    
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

## AtsCandidates
<details><summary><code>client.ats_candidates.<a href="src/fern/ats_candidates/client.py#L30-L57">get_all_candidates</a>() -> typing.List[AtsCandidate]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetch candidates data from Factorial. When using administrator-level API Credentials, all candidates associated with a company will be returned. When using non-admin level API credentials, only candidates that applied to a job for which the user is a hiring manager will be returned.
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ats_candidates.get_all_candidates()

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

<details><summary><code>client.ats_candidates.<a href="src/fern/ats_candidates/client.py#L59-L114">create_a_candidate</a>(...) -> AtsCandidate</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create candidates related to a particular company in an ATS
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ats_candidates.create_a_candidate(
    first_name="Bob",
    last_name="Stone",
    email="bob_stone@factorial.co",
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

**first_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**last_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**email:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**source:** `typing.Optional[PostV1AtsCandidatesRequestSource]` 
    
</dd>
</dl>

<dl>
<dd>

**medium:** `typing.Optional[str]` 
    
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

<details><summary><code>client.ats_candidates.<a href="src/fern/ats_candidates/client.py#L116-L174">update_candidate</a>(...) -> AtsCandidate</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update ATS Candidates data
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ats_candidates.update_candidate(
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

**id:** `str` — (Required)
    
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

**email:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**talent_pool:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**consent_to_talent_pool:** `typing.Optional[bool]` 
    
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

<details><summary><code>client.ats_candidates.<a href="src/fern/ats_candidates/client.py#L176-L206">delete_a_candidate</a>(...) -> AtsCandidate</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an existing candidate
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ats_candidates.delete_a_candidate(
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

**id:** `str` — (Required)
    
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

## PayrollContracts
<details><summary><code>client.payroll_contracts.<a href="src/fern/payroll_contracts/client.py#L41-L68">get_all_contract_versions</a>() -> typing.List[ContractVersion]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all contract Versions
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_contracts.get_all_contract_versions()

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

<details><summary><code>client.payroll_contracts.<a href="src/fern/payroll_contracts/client.py#L70-L141">create_contract_versions</a>(...) -> ContractVersion</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create contract Versions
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_contracts.create_contract_versions()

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

**effective_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**employee_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**starts_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**ends_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**working_hours_frequency:** `typing.Optional[PostV1PayrollContractVersionsRequestWorkingHoursFrequency]` 
    
</dd>
</dl>

<dl>
<dd>

**working_week_days:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**working_hours:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**salary_frequency:** `typing.Optional[PostV1PayrollContractVersionsRequestSalaryFrequency]` 
    
</dd>
</dl>

<dl>
<dd>

**salary_amount:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**job_title:** `typing.Optional[str]` 
    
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

<details><summary><code>client.payroll_contracts.<a href="src/fern/payroll_contracts/client.py#L143-L242">update_contract_version</a>(...) -> ContractVersion</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update contract Version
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_contracts.update_contract_version(
    id="id",
    effective_on="2022-04-22",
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**effective_on:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**employee_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**starts_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**ends_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**working_hours_frequency:** `typing.Optional[PutV1PayrollContractVersionsIdRequestWorkingHoursFrequency]` 
    
</dd>
</dl>

<dl>
<dd>

**working_week_days:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**working_hours:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**salary_frequency:** `typing.Optional[PutV1PayrollContractVersionsIdRequestSalaryFrequency]` 
    
</dd>
</dl>

<dl>
<dd>

**salary_amount:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**job_title:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**es_cotization_group:** `typing.Optional[int]` — the cotization group id for Spain contracts
    
</dd>
</dl>

<dl>
<dd>

**es_professional_category_id:** `typing.Optional[int]` — the professional category id for Spain contracts
    
</dd>
</dl>

<dl>
<dd>

**es_education_level_id:** `typing.Optional[int]` — the education level id for Spain contracts
    
</dd>
</dl>

<dl>
<dd>

**es_contract_type_id:** `typing.Optional[int]` — the contract type id for Spain contracts
    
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

<details><summary><code>client.payroll_contracts.<a href="src/fern/payroll_contracts/client.py#L244-L276">delete_contract_version</a>(...) -> ContractVersion</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete contract Version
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_contracts.delete_contract_version(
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

**id:** `str` — (Required)
    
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

<details><summary><code>client.payroll_contracts.<a href="src/fern/payroll_contracts/client.py#L278-L313">get_all_reference_contracts</a>(...) -> typing.List[ContractVersion]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The reference contract is the contract that applies today. If no contract applies today, we will return the nearest upcoming contract. If there are no upcoming contracts, we will provide the most recent past contract.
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_contracts.get_all_reference_contracts()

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

**employee_ids_array:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` — Employees id array
    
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

## PayrollSupplements
<details><summary><code>client.payroll_supplements.<a href="src/fern/payroll_supplements/client.py#L29-L56">get_all_supplements</a>() -> typing.List[Supplement]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all supplements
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_supplements.get_all_supplements()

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

<details><summary><code>client.payroll_supplements.<a href="src/fern/payroll_supplements/client.py#L58-L117">create_supplements</a>(...) -> Supplement</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create supplements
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_supplements.create_supplements()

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

**employee_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**amount_in_cents:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**effective_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**contracts_taxonomy_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**payroll_policy_period_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**unit:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**contracts_compensation_id:** `typing.Optional[int]` 
    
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

<details><summary><code>client.payroll_supplements.<a href="src/fern/payroll_supplements/client.py#L119-L185">update_supplements</a>(...) -> Supplement</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update supplements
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_supplements.update_supplements(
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**employee_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**amount_in_cents:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**effective_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**contracts_taxonomy_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**payroll_policy_period_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**unit:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**contracts_compensation_id:** `typing.Optional[int]` 
    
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

<details><summary><code>client.payroll_supplements.<a href="src/fern/payroll_supplements/client.py#L187-L217">delete_supplements</a>(...) -> Supplement</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete supplements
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_supplements.delete_supplements(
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

**id:** `str` — (Required)
    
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

## PayrollIntegrationsCodes
<details><summary><code>client.payroll_integrations_codes.<a href="src/fern/payroll_integrations_codes/client.py#L40-L81">get_all_codes_for_a_specific_integration</a>(...) -> typing.List[Code]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows fetching all available Codes, scoped to the integration name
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_integrations_codes.get_all_codes_for_a_specific_integration(
    code="TEST_CODE",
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

**integration:** `typing.Optional[GetV2PayrollIntegrationsCodesRequestIntegration]` — Payroll Integration name
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` — Unique identifier to relate Factorial with different payroll softwares
    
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

<details><summary><code>client.payroll_integrations_codes.<a href="src/fern/payroll_integrations_codes/client.py#L83-L144">create_a_payroll_integration_code</a>(...) -> Code</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you create and store Payroll Integrations Codes in Factorial.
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
from fern.payroll_integrations_codes import PostV2PayrollIntegrationsCodesRequestCodeableType, PostV2PayrollIntegrationsCodesRequestIntegration

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_integrations_codes.create_a_payroll_integration_code(
    code="TEST_CODE",
    codeable_id=12,
    codeable_type=PostV2PayrollIntegrationsCodesRequestCodeableType.COMPANY,
    integration=PostV2PayrollIntegrationsCodesRequestIntegration.A3INNUVA,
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

**code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**codeable_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**codeable_type:** `PostV2PayrollIntegrationsCodesRequestCodeableType` 
    
</dd>
</dl>

<dl>
<dd>

**integration:** `PostV2PayrollIntegrationsCodesRequestIntegration` 
    
</dd>
</dl>

<dl>
<dd>

**forfait_jours:** `typing.Optional[bool]` 
    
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

<details><summary><code>client.payroll_integrations_codes.<a href="src/fern/payroll_integrations_codes/client.py#L146-L178">delete_a_payroll_integration_code</a>(...) -> Code</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an existing payroll code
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_integrations_codes.delete_a_payroll_integration_code(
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

**id:** `str` — (Required)
    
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

<details><summary><code>client.payroll_integrations_codes.<a href="src/fern/payroll_integrations_codes/client.py#L180-L223">update_a_payroll_integration_code</a>(...) -> Code</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a Payroll Integration Code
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_integrations_codes.update_a_payroll_integration_code(
    id_path_param="id",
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

**id_path_param:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` 
    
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

<details><summary><code>client.payroll_integrations_codes.<a href="src/fern/payroll_integrations_codes/client.py#L225-L266">find_employee_assigned_to_a_payroll_integration_code</a>(...) -> typing.List[EmployeeV2]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows fetching an Employee through a Payroll Integration Code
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_integrations_codes.find_employee_assigned_to_a_payroll_integration_code(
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**integration:** `typing.Optional[GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration]` — Payroll Integration name
    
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

## TimeShiftManagement
<details><summary><code>client.time_shift_management.<a href="src/fern/time_shift_management/client.py#L29-L88">get_all_shifts_from_a_company</a>(...) -> typing.List[ShiftManagement]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

By default, it returns all the shifts for the current week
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_shift_management.get_all_shifts_from_a_company(
    start_at="2023-07-24",
    end_at="2023-07-30",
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

**employee_id:** `typing.Optional[int]` — Employee ID to find shifts from
    
</dd>
</dl>

<dl>
<dd>

**employee_ids5b5d:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` — Employee IDs to find shifts from
    
</dd>
</dl>

<dl>
<dd>

**start_at:** `typing.Optional[str]` — Start date to find shifts from
    
</dd>
</dl>

<dl>
<dd>

**end_at:** `typing.Optional[str]` — End date to find shifts to
    
</dd>
</dl>

<dl>
<dd>

**only_published:** `typing.Optional[bool]` — To return only published shifts
    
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

<details><summary><code>client.time_shift_management.<a href="src/fern/time_shift_management/client.py#L90-L149">create_a_shift</a>(...) -> ShiftManagement</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a shift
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_shift_management.create_a_shift(
    start_at="2022-06-23T11:00:00.000+00:00",
    end_at="2022-06-23T17:00:00.000+00:00",
    employee_id=3,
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

**start_at:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**end_at:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**employee_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**notes:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**location_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**work_area_id:** `typing.Optional[int]` 
    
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

<details><summary><code>client.time_shift_management.<a href="src/fern/time_shift_management/client.py#L151-L197">publish_shifts_inside_time_range</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Publish shifts inside time range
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_shift_management.publish_shifts_inside_time_range()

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

**start_at:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**end_at:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**employee_ids:** `typing.Optional[typing.List[int]]` 
    
</dd>
</dl>

<dl>
<dd>

**send_notification:** `typing.Optional[bool]` 
    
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

<details><summary><code>client.time_shift_management.<a href="src/fern/time_shift_management/client.py#L199-L242">update_shift_location</a>(...) -> ShiftManagement</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update shift location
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_shift_management.update_shift_location(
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**location_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**work_area_id:** `typing.Optional[int]` 
    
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

<details><summary><code>client.time_shift_management.<a href="src/fern/time_shift_management/client.py#L244-L278">update_shift_notes</a>(...) -> ShiftManagement</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update shift notes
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_shift_management.update_shift_notes(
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**notes:** `typing.Optional[str]` 
    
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

<details><summary><code>client.time_shift_management.<a href="src/fern/time_shift_management/client.py#L280-L310">get_shift</a>(...) -> ShiftManagement</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get Shift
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_shift_management.get_shift(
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

**id:** `str` — (Required)
    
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

<details><summary><code>client.time_shift_management.<a href="src/fern/time_shift_management/client.py#L312-L342">delete_shift</a>(...) -> ShiftManagement</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete Shift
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_shift_management.delete_shift(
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

**id:** `str` — (Required)
    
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

## TimeBreaks
<details><summary><code>client.time_breaks.<a href="src/fern/time_breaks/client.py#L29-L79">start_a_break</a>(...) -> Attendance</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Start a break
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_breaks.start_a_break(
    now="2022-06-23T11:00:00.000+00:00",
    employee_id=3,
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

**now:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**employee_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**observations:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**time_settings_break_configuration_id:** `typing.Optional[int]` 
    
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

<details><summary><code>client.time_breaks.<a href="src/fern/time_breaks/client.py#L81-L124">end_a_break</a>(...) -> Attendance</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

End a break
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_breaks.end_a_break(
    now="2022-06-23T11:00:00.000+00:00",
    employee_id=3,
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

**now:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**employee_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**observations:** `typing.Optional[str]` 
    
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

<details><summary><code>client.time_breaks.<a href="src/fern/time_breaks/client.py#L126-L177">create_a_break</a>(...) -> Attendance</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a break with the break_start and break_end time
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_breaks.create_a_break(
    employee_id=5,
    break_start="2022-06-23T12:12:01-02:00",
    break_end="2022-06-23T13:12:01-02:00",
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

**employee_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**break_start:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**break_end:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**observations:** `typing.Optional[str]` 
    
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

## TimeBreaksConfigurationsForDates
<details><summary><code>client.time_breaks_configurations_for_dates.<a href="src/fern/time_breaks_configurations_for_dates/client.py#L26-L69">get_break_configurations_from_a_employee_in_a_date_range</a>(...) -> typing.List[BreakConfigurationsForDate]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all the posible break configurations to be used optionally in the break start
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_breaks_configurations_for_dates.get_break_configurations_from_a_employee_in_a_date_range(
    start_at="2023-09-30",
    end_at="2023-09-30",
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

**start_at:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**end_at:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**employee_id:** `typing.Optional[int]` 
    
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

## AtsApplications
<details><summary><code>client.ats_applications.<a href="src/fern/ats_applications/client.py#L33-L119">creates_an_application</a>(...) -> AtsApplication</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows a consumer to create and store Ats Applications in Factorial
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
from fern.ats_applications import PostV1AtsApplicationsRequestSource

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ats_applications.creates_an_application(
    cv="example_cv",
    photo="example_photo",
    ats_job_posting_id=1,
    source=PostV1AtsApplicationsRequestSource.INDEED,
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

**ats_job_posting_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**source:** `PostV1AtsApplicationsRequestSource` 
    
</dd>
</dl>

<dl>
<dd>

**medium:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**ats_candidate_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**cover_letter:** `typing.Optional[str]` 
    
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

**phone:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**cv:** `typing.Optional[core.File]` 
    
</dd>
</dl>

<dl>
<dd>

**photo:** `typing.Optional[core.File]` 
    
</dd>
</dl>

<dl>
<dd>

**answers:** `typing.Optional[typing.List[PostV1AtsApplicationsRequestAnswersItem]]` 
    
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

<details><summary><code>client.ats_applications.<a href="src/fern/ats_applications/client.py#L121-L199">update_application</a>(...) -> AtsApplication</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update ATS Application data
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ats_applications.update_application(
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

**id:** `str` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**ats_application_phase_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**qualified:** `typing.Optional[bool]` 
    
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

**phone:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**personal_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**disqualified_reason:** `typing.Optional[PutV1AtsApplicationsIdRequestDisqualifiedReason]` 
    
</dd>
</dl>

<dl>
<dd>

**cv:** `typing.Optional[bytes]` 
    
</dd>
</dl>

<dl>
<dd>

**photo:** `typing.Optional[bytes]` 
    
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

## AtsMessages
<details><summary><code>client.ats_messages.<a href="src/fern/ats_messages/client.py#L29-L63">get_all_ats_messages</a>(...) -> typing.List[AtsMessage]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all ATS Messages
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ats_messages.get_all_ats_messages(
    conversation_id="conversation_id",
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

**conversation_id:** `str` — (Required)
    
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

<details><summary><code>client.ats_messages.<a href="src/fern/ats_messages/client.py#L65-L101">creates_an_ats_messsage</a>(...) -> AtsMessage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you create and store Ats Messages in Factorial, while using your own user interface to display them.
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ats_messages.creates_an_ats_messsage(
    job_application_id=1,
    content="Message 1",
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

**job_application_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**content:** `str` 
    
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

## CoreBulk
<details><summary><code>client.core_bulk.<a href="src/fern/core_bulk/client.py#L28-L53">get_bulk_employees</a>() -> typing.List[EmployeeV2]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you retrieve bulk employees V2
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_bulk.get_bulk_employees()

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

<details><summary><code>client.core_bulk.<a href="src/fern/core_bulk/client.py#L55-L82">get_bulk_attendance</a>() -> typing.List[Attendance]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you retrieve bulk attendance V2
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_bulk.get_bulk_attendance()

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

<details><summary><code>client.core_bulk.<a href="src/fern/core_bulk/client.py#L84-L111">get_bulk_contract_versions</a>() -> typing.List[ContractVersion]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you retrieve bulk contract versions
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_bulk.get_bulk_contract_versions()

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

## CoreCustomTables
<details><summary><code>client.core_custom_tables.<a href="src/fern/core_custom_tables/client.py#L37-L69">get_custom_tables</a>(...) -> typing.List[CustomResource]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to retrieve Custom Tables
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_custom_tables.get_custom_tables(
    topic_name="employee",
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

**topic_name:** `typing.Optional[str]` — Filters by topic_name
    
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

<details><summary><code>client.core_custom_tables.<a href="src/fern/core_custom_tables/client.py#L71-L102">creates_a_custom_table</a>(...) -> CustomResource</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint is used to create and store custom table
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_custom_tables.creates_a_custom_table(
    name="Kudos",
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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.core_custom_tables.<a href="src/fern/core_custom_tables/client.py#L104-L134">get_custom_table</a>(...) -> CustomResource</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you retrieve a Custom Table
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_custom_tables.get_custom_table(
    id=1,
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

**id:** `int` — (Required)
    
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

<details><summary><code>client.core_custom_tables.<a href="src/fern/core_custom_tables/client.py#L136-L172">get_custom_table_fields</a>(...) -> typing.List[CustomResourceValue]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you retrieve Custom Table Values for an employee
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_custom_tables.get_custom_table_fields(
    id=1,
    employee_id=1,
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

**id:** `int` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**employee_id:** `int` — (Required)
    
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

<details><summary><code>client.core_custom_tables.<a href="src/fern/core_custom_tables/client.py#L174-L219">creates_a_custom_table_field</a>(...) -> CustomFieldV2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint is used to create and store custom fields on custom tables. See custom fields v2 for more information.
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_custom_tables.creates_a_custom_table_field(
    id_path_param=1,
    id=86,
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

**id_path_param:** `int` — Custom Table ID (Required)
    
</dd>
</dl>

<dl>
<dd>

**id:** `int` — The id of the custom table
    
</dd>
</dl>

<dl>
<dd>

**custom_field:** `typing.Optional[PostV1CoreCustomTablesIdFieldsRequestCustomField]` 
    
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

<details><summary><code>client.core_custom_tables.<a href="src/fern/core_custom_tables/client.py#L221-L283">creates_a_custom_table_value</a>(...) -> CustomResourceValue</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint is used to create and store custom values on custom fields used in custom tables. See custom values for more information.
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_custom_tables.creates_a_custom_table_value(
    id_path_param=1,
    employee_id=1,
    id=86,
    emloyee_id=10,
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

**id_path_param:** `int` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**employee_id:** `int` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**id:** `int` — The id of the custom table
    
</dd>
</dl>

<dl>
<dd>

**emloyee_id:** `int` — The id of the employee whos custom value we are creating for custom resource
    
</dd>
</dl>

<dl>
<dd>

**table_values:** `typing.Optional[typing.List[PostV1CoreCustomTablesIdValuesEmployeeIdRequestTableValuesItem]]` 
    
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

## CoreEvents
<details><summary><code>client.core_events.<a href="src/fern/core_events/client.py#L26-L51">get_triggered_events</a>() -> typing.List[Event]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get triggered events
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_events.get_triggered_events()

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

## CoreWebhooks
<details><summary><code>client.core_webhooks.<a href="src/fern/core_webhooks/client.py#L29-L58">get_a_list_of_all_subscribed_webhooks_for_current_user</a>() -> typing.List[Webhook]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a list of all subscribed webhooks for current user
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_webhooks.get_a_list_of_all_subscribed_webhooks_for_current_user()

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

<details><summary><code>client.core_webhooks.<a href="src/fern/core_webhooks/client.py#L60-L124">create_a_webhook</a>(...) -> typing.List[Webhook]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

> Creates a subscription for a determined webhook type. If webhook already exists, it just changes the target_url.

 ## Webhooks Types

| **Type** | **Information** |
| --- | --- |
| employee_invited | When creating a new employee, optionally you can send an invitation to create an account in Factorial. If you send an invitation, this event gets triggered. |
| employee_created | When creating a new employee, after submitting the form, this event gets triggered. |
| employee_updated| When updating personal protected employee information such has birthday, this event gets triggered. |
| employee_terminated | When terminating an employee, after submitting the form, this event gets triggered |
| employee_unterminated | When un terminating an employee, after submitting the form, this event gets triggered |
| attendance_clockin | When the user clocks in and starts the timer, this event is triggered. |
| attendance_clockout | When the user clocks out and stops the timer, this event is triggered |
| attendance_shift_created | When the user creates a shift, this event is triggered |
| attendance_shift_updated | When the user edits a shift, this event is triggered |
| attendance_shift_deleted | When the user deletes a shift, this event is triggered |
| ats_application_created | When a candidate applies for a posting. |
| ats_application_updated | When a candidates application for a posting suffers changes. |
| ats_job_posting_created | When a job posting is created. |
| ats_job_posting_updated | When a job posting is updated. |
| ats_job_posting_deleted | When a job posting is deleted. |
| timeoff_leave_created | When a Timeoff Leave is created. |
| timeoff_leave_destroyed | When a Timeoff Leave is destroyed. |
| timeoff_leave_updated | When a Timeoff Leave suffers any changes. |
| timeoff_leave_approved | When a Timeoff Leave is explicitly approved. |
| timeoff_leave_rejected | When a Timeoff Leave is rejected. |
| shift_management_shift_destroyed | When a single Shift Management Shift is destroyed. |
| shift_management_shift_bulk_destroyed | When Shift Management Shifts are destroyed in bulk. |
| document_created | When a document is created. |
| task_created | When a task is created. |
| contract_version_created | When a contract version is created. |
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_webhooks.create_a_webhook(
    type="employee_created",
    target_url="https://webhook.site/48103127-b1f6-3215-8f18-60fdbc013e3f",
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

**type:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**target_url:** `str` 
    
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

<details><summary><code>client.core_webhooks.<a href="src/fern/core_webhooks/client.py#L126-L158">delete_a_webhook</a>(...) -> typing.List[Webhook]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a Webhook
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_webhooks.delete_a_webhook(
    id=1,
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

**id:** `int` — (Required)
    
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

## TimeTimeoffPolicies
<details><summary><code>client.time_timeoff_policies.<a href="src/fern/time_timeoff_policies/client.py#L26-L51">get_time_off_policies</a>() -> typing.List[Policy]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to retrieve time off policies for a company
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_timeoff_policies.get_time_off_policies()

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

<details><summary><code>client.time_timeoff_policies.<a href="src/fern/time_timeoff_policies/client.py#L53-L83">get_a_time_off_policy</a>(...) -> Policy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to retrieve a time off policy for a company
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.time_timeoff_policies.get_a_time_off_policy(
    id=1,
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

**id:** `int` — (Required)
    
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

## FinanceExpenses
<details><summary><code>client.finance_expenses.<a href="src/fern/finance_expenses/client.py#L26-L51">get_expenses</a>() -> typing.List[Expense]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to retrieve expenses for a company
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.finance_expenses.get_expenses()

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

<details><summary><code>client.finance_expenses.<a href="src/fern/finance_expenses/client.py#L53-L83">get_an_expense</a>(...) -> Expense</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to retrieve an expense by id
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.finance_expenses.get_an_expense(
    id=1,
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

**id:** `int` — (Required)
    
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

## PayrollAdditionalCompensations
<details><summary><code>client.payroll_additional_compensations.<a href="src/fern/payroll_additional_compensations/client.py#L41-L80">get_compensations</a>(...) -> typing.List[Compensation]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to retrieve compensations for a company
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_additional_compensations.get_compensations()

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

**ids:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` — Compensations id array
    
</dd>
</dl>

<dl>
<dd>

**contract_version_ids:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` — Contract versions id array
    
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

<details><summary><code>client.payroll_additional_compensations.<a href="src/fern/payroll_additional_compensations/client.py#L82-L167">create_a_compensation</a>(...) -> Compensation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a compensation for a contract.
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_additional_compensations.create_a_compensation(
    contract_version_id=2,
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

**contract_version_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**contracts_taxonomy_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**compensation_type:** `typing.Optional[PostV1PayrollCompensationsRequestCompensationType]` 
    
</dd>
</dl>

<dl>
<dd>

**amount:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**unit:** `typing.Optional[PostV1PayrollCompensationsRequestUnit]` 
    
</dd>
</dl>

<dl>
<dd>

**sync_with_supplements:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**payroll_policy_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**recurrence_count:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**starts_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**recurrence:** `typing.Optional[PostV1PayrollCompensationsRequestRecurrence]` 
    
</dd>
</dl>

<dl>
<dd>

**first_payment_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**calculation:** `typing.Optional[PostV1PayrollCompensationsRequestCalculation]` 
    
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

<details><summary><code>client.payroll_additional_compensations.<a href="src/fern/payroll_additional_compensations/client.py#L169-L198">get_a_compensation</a>(...) -> Compensation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to retrieve a compensation by id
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_additional_compensations.get_a_compensation(
    id=1,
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

**id:** `int` 
    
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

<details><summary><code>client.payroll_additional_compensations.<a href="src/fern/payroll_additional_compensations/client.py#L200-L285">updates_a_compensation</a>(...) -> Compensation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a compensation for a contract.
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_additional_compensations.updates_a_compensation(
    id=1,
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

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**contracts_taxonomy_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**compensation_type:** `typing.Optional[PutV1PayrollCompensationsIdRequestCompensationType]` 
    
</dd>
</dl>

<dl>
<dd>

**amount:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**unit:** `typing.Optional[PutV1PayrollCompensationsIdRequestUnit]` 
    
</dd>
</dl>

<dl>
<dd>

**sync_with_supplements:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**payroll_policy_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**recurrence_count:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**starts_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**recurrence:** `typing.Optional[PutV1PayrollCompensationsIdRequestRecurrence]` 
    
</dd>
</dl>

<dl>
<dd>

**first_payment_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**calculation:** `typing.Optional[PutV1PayrollCompensationsIdRequestCalculation]` 
    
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

<details><summary><code>client.payroll_additional_compensations.<a href="src/fern/payroll_additional_compensations/client.py#L287-L319">delete_a_compensation</a>(...) -> typing.List[Compensation]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a compensation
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_additional_compensations.delete_a_compensation(
    id=1,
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

**id:** `int` — (Required)
    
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

## PayrollTaxonomies
<details><summary><code>client.payroll_taxonomies.<a href="src/fern/payroll_taxonomies/client.py#L26-L65">get_taxonomies</a>(...) -> typing.List[Taxonomy]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to retrieve taxonomies for a company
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_taxonomies.get_taxonomies()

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

**ids:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` — Taxonomies id array
    
</dd>
</dl>

<dl>
<dd>

**legal_entity_ids:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` — Legal Entities id array
    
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

<details><summary><code>client.payroll_taxonomies.<a href="src/fern/payroll_taxonomies/client.py#L67-L96">get_a_taxonomy</a>(...) -> Taxonomy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to retrieve a taxonomy by id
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.payroll_taxonomies.get_a_taxonomy(
    id=1,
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

**id:** `int` 
    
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

## CoreWorkplacesV2
<details><summary><code>client.core_workplaces_v2.<a href="src/fern/core_workplaces_v2/client.py#L29-L71">get_all_workplaces</a>(...) -> typing.List[Workplace]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to retrieve all workplaces for a company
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_workplaces_v2.get_all_workplaces(
    ids="1,2",
    employee_ids="1,2",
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

**ids:** `typing.Optional[str]` — Workplaces id comma separated values
    
</dd>
</dl>

<dl>
<dd>

**employee_ids:** `typing.Optional[str]` — Employees id comma separated values
    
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

<details><summary><code>client.core_workplaces_v2.<a href="src/fern/core_workplaces_v2/client.py#L73-L164">create_a_workplace</a>(...) -> Workplace</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a workplace for a company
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_workplaces_v2.create_a_workplace(
    name="First Workspace",
    country="es",
    timezone="etc/UTC",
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

**country:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**timezone:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**city:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**address_line1:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**address_line2:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**postal_code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**phone_number:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**company_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**legal_entity_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**main:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**latitude:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**longitude:** `typing.Optional[float]` 
    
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

<details><summary><code>client.core_workplaces_v2.<a href="src/fern/core_workplaces_v2/client.py#L166-L195">get_a_workplace</a>(...) -> Workplace</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to retrieve a workplace by id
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_workplaces_v2.get_a_workplace(
    id=1,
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

**id:** `int` 
    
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

<details><summary><code>client.core_workplaces_v2.<a href="src/fern/core_workplaces_v2/client.py#L197-L278">updates_a_workplace</a>(...) -> Workplace</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a workplace of a company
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_workplaces_v2.updates_a_workplace(
    id=1,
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

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**country:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**city:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**address_line1:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**address_line2:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**postal_code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**phone_number:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**payroll_policy_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**main:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**timezone:** `typing.Optional[str]` 
    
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

<details><summary><code>client.core_workplaces_v2.<a href="src/fern/core_workplaces_v2/client.py#L280-L312">delete_a_workplace</a>(...) -> typing.List[Workplace]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a workplace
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.core_workplaces_v2.delete_a_workplace(
    id=1,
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

**id:** `int` — (Required)
    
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

## CustomFieldsV2
<details><summary><code>client.custom_fields_v2.<a href="src/fern/custom_fields_v2/client.py#L36-L92">get_custom_fields</a>(...) -> typing.List[CustomFieldV2]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to retrieve custom fields by id, label, slug name, slug name. You receive fields tagged in the response by a slug.
For now, there is one acceptable slug name:

 - `employees-questions` which refers to fields relating to an employee

 You can filter by:

 - id: You can query a field by its id. For example `T-shirt size` identifier is 4. you can search the custom field by the id 4.
 - label: you can query a field by its label for example `T shirt size`
 - slug_name: You can use the available slug `employees-questions` in the `slug_name` field to filter fields that belong to this slug.
 - slug_id: It is the identifier of the slug_name. You can use the id of a slug to query custom fields by its id instead of its name.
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.custom_fields_v2.get_custom_fields(
    label="tshirt size",
    slug_name="employees-questions",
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

**id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**label:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**slug_name:** `typing.Optional[str]` 
    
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

<details><summary><code>client.custom_fields_v2.<a href="src/fern/custom_fields_v2/client.py#L94-L175">create_a_custom_field</a>(...) -> CustomFieldV2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to create custom fields you must provide these parameters
- label: custom field visible name for example `T shirt size` - slug_name: the resource that you want to save the custom field, for example to save `t-shirt size` field in employee you must use `employees-questions` value - field_type: the kind of field value you want to store: text (input), long text (text area), number (input number) or single choice (select input) - required: You can set if the field is mandatory - visible: You can set the roles can see the field (own, reportees, team leader or everybody) - editable: You can set the roles can edit the field (own, reportees, team leader or everybody) - choice_options: You can provide an array of choices to set the options of a single choice field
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
from fern.custom_fields_v2 import PostV2CustomFieldsFieldsRequestFieldType, PostV2CustomFieldsFieldsRequestEditable, PostV2CustomFieldsFieldsRequestVisible

client = FernApi(
    token="<token>",
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.custom_fields_v2.create_a_custom_field(
    label="t shirt",
    slug_name="employees-questions",
    field_type=PostV2CustomFieldsFieldsRequestFieldType.TEXT,
    required=True,
    editable=PostV2CustomFieldsFieldsRequestEditable.OWNED,
    visible=PostV2CustomFieldsFieldsRequestVisible.OWNED,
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

**label:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**slug_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**field_type:** `PostV2CustomFieldsFieldsRequestFieldType` 
    
</dd>
</dl>

<dl>
<dd>

**required:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**editable:** `PostV2CustomFieldsFieldsRequestEditable` 
    
</dd>
</dl>

<dl>
<dd>

**visible:** `PostV2CustomFieldsFieldsRequestVisible` 
    
</dd>
</dl>

<dl>
<dd>

**min_value:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_value:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**choice_options:** `typing.Optional[typing.List[PostV2CustomFieldsFieldsRequestChoiceOptionsItem]]` 
    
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

<details><summary><code>client.custom_fields_v2.<a href="src/fern/custom_fields_v2/client.py#L177-L209">delete_a_custom_field</a>(...) -> typing.List[CustomFieldV2]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a custom field by its id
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.custom_fields_v2.delete_a_custom_field(
    id=1,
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

**id:** `int` — (Required)
    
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

<details><summary><code>client.custom_fields_v2.<a href="src/fern/custom_fields_v2/client.py#L211-L282">get_custom_field_values</a>(...) -> typing.List[CustomValueV2]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to retrieve custom fields by id, label, slug name, slug name. You receive fields tagged in the response by a slug.
For now, there is one acceptable slug name:

 - `employees-questions` which refers to fields relating to an employee

 You can filter by:

 - id: You can query a field value by its id. For example identity card value `12345678Z` identifier is 4. you can search the custom field by the id 4.
 - value: You can query a field by value. For example an employee have a custom field which is "Computer" and it's value is "PC" you can search it by this value.
 - slug_name: You can use the available slug `employees-questions` in the `slug_name` field to filter custom field values that belong to this slug.
 - slug_id: It is the identifier of the slug_name. You can use the id of a slug to query custom fields values by its slug id instead of its slug name.
 - field_id: You can use the available field id to filter custom field values that belong to this field.
 - employee_ids: You can use the available employee ids to filter custom field values that belong to these employees.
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.custom_fields_v2.get_custom_field_values(
    slug_name="employees-questions",
    field_value="red",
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

**id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**slug_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**field_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**slug_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**field_value:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**employee_ids_array:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` — Employees id array
    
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

<details><summary><code>client.custom_fields_v2.<a href="src/fern/custom_fields_v2/client.py#L284-L318">update_custom_field_value</a>(...) -> CustomFieldV2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to update custom fields values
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
    api_key="<x-api-key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.custom_fields_v2.update_custom_field_value(
    id=1,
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

**id:** `int` — (Required)
    
</dd>
</dl>

<dl>
<dd>

**value:** `typing.Optional[str]` 
    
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

