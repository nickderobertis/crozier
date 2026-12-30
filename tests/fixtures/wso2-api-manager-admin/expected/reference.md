# Reference
## ApiCollection
<details><summary><code>client.api_collection.<a href="src/fern/api_collection/client.py#L26-L90">retrieve_search_ap_is</a>(...) -> MediationList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation provides you a list of available APIs qualifying under a given search condition.

Each retrieved API is represented with a minimal amount of attributes. If you want to get complete details of an API, you need to use **Get details of an API** operation.
</dd>
</dl>
</dd>
</dl>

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

client.api_collection.retrieve_search_ap_is()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**accept:** `typing.Literal` — Media types acceptable for the response. Default is JSON.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum size of resource array to return.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Starting point within the complete list of items qualified.
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` 

**Search condition**.

You can search in attributes by using an **"<attribute>:"** modifier.

Eg.
"provider:wso2" will match an API if the provider of the API is exactly "wso2".

Additionally you can use wildcards.

Eg.
"provider:wso2*" will match an API if the provider of the API starts with "wso2".

Supported attribute modifiers are [**version, context, status,
description, subcontext, doc, provider**]

If no advanced attribute modifier has been specified, search will match the
given query string against API Name.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## MediationPolicy
<details><summary><code>client.mediation_policy.<a href="src/fern/mediation_policy/client.py#L30-L89">upload_a_global_mediation_policy</a>(...) -> Mediation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to upload a global mediatoin policy to the registry. The file to be uploaded should be given as a form data parameter `file`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, MediationType
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.mediation_policy.upload_a_global_mediation_policy(
    config="<sequence xmlns=\"http://ws.apache.org/ns/synapse\" name=\"log_in_message\"> <log level=\"full\"> <property name=\"IN_MESSAGE\" value=\"IN_MESSAGE_21133232\"/> </log> </sequence>",
    name="json_fault.xml",
    type=MediationType.IN,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `Mediation` 
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**if_unmodified_since:** `typing.Optional[str]` — Validator for conditional requests; based on Last Modified header.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## MediationIndividual
<details><summary><code>client.mediation_individual.<a href="src/fern/mediation_individual/client.py#L30-L78">get_a_global_mediation_squence</a>(...) -> Mediation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to retrieve a particular global mediation policy.
</dd>
</dl>
</dd>
</dl>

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

client.mediation_individual.get_a_global_mediation_squence(
    mediation_policy_id="mediationPolicyId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**mediation_policy_id:** `str` — Mediation policy Id
    
</dd>
</dl>

<dl>
<dd>

**accept:** `typing.Literal` — Media types acceptable for the response. Default is JSON.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**if_modified_since:** `typing.Optional[str]` 

Validator for conditional requests; based on Last Modified header of the
formerly retrieved variant of the resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mediation_individual.<a href="src/fern/mediation_individual/client.py#L80-L146">update_an_mediation_policy</a>(...) -> Mediation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to update an existing API.
But the properties `name`, `version`, `context`, `provider`, `state` will not be changed by this operation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, MediationType
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.mediation_individual.update_an_mediation_policy(
    mediation_policy_id="mediationPolicyId",
    config="<sequence xmlns=\"http://ws.apache.org/ns/synapse\" name=\"log_in_message\"> <log level=\"full\"> <property name=\"IN_MESSAGE\" value=\"IN_MESSAGE_21133232\"/> </log> </sequence>",
    name="json_fault.xml",
    type=MediationType.IN,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**mediation_policy_id:** `str` — Mediation policy Id
    
</dd>
</dl>

<dl>
<dd>

**request:** `Mediation` 
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**if_unmodified_since:** `typing.Optional[str]` — Validator for conditional requests; based on Last Modified header.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mediation_individual.<a href="src/fern/mediation_individual/client.py#L148-L192">delete_an_api</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to delete an existing API proving the Id of the API.
</dd>
</dl>
</dd>
</dl>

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

client.mediation_individual.delete_an_api(
    mediation_policy_id="mediationPolicyId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**mediation_policy_id:** `str` — Mediation policy Id
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**if_unmodified_since:** `typing.Optional[str]` — Validator for conditional requests; based on Last Modified header.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Blacklist
<details><summary><code>client.blacklist.<a href="src/fern/blacklist/client.py#L30-L69">get_all_blocking_condtions</a>(...) -> BlockingConditionList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all blocking condtions
</dd>
</dl>
</dd>
</dl>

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

client.blacklist.get_all_blocking_condtions()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**accept:** `typing.Literal` — Media types acceptable for the response. Default is JSON.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**if_modified_since:** `typing.Optional[str]` 

Validator for conditional requests; based on Last Modified header of the
formerly retrieved variant of the resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blacklist.<a href="src/fern/blacklist/client.py#L71-L116">add_a_blocking_condition</a>(...) -> BlockingCondition</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add a Blocking condition
</dd>
</dl>
</dd>
</dl>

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

client.blacklist.add_a_blocking_condition(
    condition_type="conditionType",
    condition_value="conditionValue",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `BlockingCondition` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blacklist.<a href="src/fern/blacklist/client.py#L118-L166">retrieve_a_blocking_condition</a>(...) -> BlockingCondition</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a Blocking Condition providing the condition Id
</dd>
</dl>
</dd>
</dl>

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

client.blacklist.retrieve_a_blocking_condition(
    condition_id="conditionId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**condition_id:** `str` — Blocking condition identifier 
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**if_modified_since:** `typing.Optional[str]` 

Validator for conditional requests; based on Last Modified header of the
formerly retrieved variant of the resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blacklist.<a href="src/fern/blacklist/client.py#L168-L209">delete_a_blocking_condition</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a Blocking condition
</dd>
</dl>
</dd>
</dl>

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

client.blacklist.delete_a_blocking_condition(
    condition_id="conditionId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**condition_id:** `str` — Blocking condition identifier 
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**if_unmodified_since:** `typing.Optional[str]` — Validator for conditional requests; based on Last Modified header.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AdvancedPolicies
<details><summary><code>client.advanced_policies.<a href="src/fern/advanced_policies/client.py#L32-L71">get_all_advanced_level_throttle_policies</a>(...) -> AdvancedThrottlePolicyList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all Advanced level throttle policies
</dd>
</dl>
</dd>
</dl>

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

client.advanced_policies.get_all_advanced_level_throttle_policies()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**accept:** `typing.Literal` — Media types acceptable for the response. Default is JSON.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**if_modified_since:** `typing.Optional[str]` 

Validator for conditional requests; based on Last Modified header of the
formerly retrieved variant of the resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.advanced_policies.<a href="src/fern/advanced_policies/client.py#L73-L138">add_an_advanced_level_throttle_policy</a>(...) -> AdvancedThrottlePolicy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add an Advanced level throttle policy
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ThrottleLimit, ThrottleLimitType
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.advanced_policies.add_an_advanced_level_throttle_policy(
    policy_name="policyName",
    default_limit=ThrottleLimit(
        time_unit="timeUnit",
        type=ThrottleLimitType.REQUEST_COUNT_LIMIT,
        unit_time=1,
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

**request:** `AdvancedThrottlePolicy` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.advanced_policies.<a href="src/fern/advanced_policies/client.py#L140-L185">retrieve_an_advanced_policy</a>(...) -> AdvancedThrottlePolicy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a Advanced Policy providing the policy name.
</dd>
</dl>
</dd>
</dl>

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

client.advanced_policies.retrieve_an_advanced_policy(
    policy_id="policyId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**policy_id:** `str` — Thorttle policy UUID
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**if_modified_since:** `typing.Optional[str]` 

Validator for conditional requests; based on Last Modified header of the
formerly retrieved variant of the resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.advanced_policies.<a href="src/fern/advanced_policies/client.py#L187-L267">update_an_advanced_level_throttle_policy</a>(...) -> AdvancedThrottlePolicy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an Advanced level throttle policy
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ThrottleLimit, ThrottleLimitType
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.advanced_policies.update_an_advanced_level_throttle_policy(
    policy_id_="policyId",
    policy_name="policyName",
    default_limit=ThrottleLimit(
        time_unit="timeUnit",
        type=ThrottleLimitType.REQUEST_COUNT_LIMIT,
        unit_time=1,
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

**policy_id:** `str` — Thorttle policy UUID
    
</dd>
</dl>

<dl>
<dd>

**request:** `AdvancedThrottlePolicy` 
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**if_unmodified_since:** `typing.Optional[str]` — Validator for conditional requests; based on Last Modified header.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.advanced_policies.<a href="src/fern/advanced_policies/client.py#L269-L310">delete_an_advanced_level_throttle_policy</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete an Advanced level throttle policy
</dd>
</dl>
</dd>
</dl>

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

client.advanced_policies.delete_an_advanced_level_throttle_policy(
    policy_id="policyId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**policy_id:** `str` — Thorttle policy UUID
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**if_unmodified_since:** `typing.Optional[str]` — Validator for conditional requests; based on Last Modified header.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ApplicationPolicies
<details><summary><code>client.application_policies.<a href="src/fern/application_policies/client.py#L31-L70">get_all_application_level_throttle_policies</a>(...) -> ApplicationThrottlePolicyList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all Application level throttle policies
</dd>
</dl>
</dd>
</dl>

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

client.application_policies.get_all_application_level_throttle_policies()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**accept:** `typing.Literal` — Media types acceptable for the response. Default is JSON.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**if_modified_since:** `typing.Optional[str]` 

Validator for conditional requests; based on Last Modified header of the
formerly retrieved variant of the resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.application_policies.<a href="src/fern/application_policies/client.py#L72-L133">add_an_application_level_throttle_policy</a>(...) -> ApplicationThrottlePolicy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add an Application level throttle policy
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ThrottleLimit, ThrottleLimitType
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.application_policies.add_an_application_level_throttle_policy(
    policy_name="policyName",
    default_limit=ThrottleLimit(
        time_unit="timeUnit",
        type=ThrottleLimitType.REQUEST_COUNT_LIMIT,
        unit_time=1,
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

**request:** `ApplicationThrottlePolicy` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.application_policies.<a href="src/fern/application_policies/client.py#L135-L180">retrieve_an_application_policy</a>(...) -> ApplicationThrottlePolicy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve an Application Policy providing the policy name.
</dd>
</dl>
</dd>
</dl>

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

client.application_policies.retrieve_an_application_policy(
    policy_id="policyId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**policy_id:** `str` — Thorttle policy UUID
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**if_modified_since:** `typing.Optional[str]` 

Validator for conditional requests; based on Last Modified header of the
formerly retrieved variant of the resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.application_policies.<a href="src/fern/application_policies/client.py#L182-L258">update_an_application_level_throttle_policy</a>(...) -> ApplicationThrottlePolicy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an Application level throttle policy
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ThrottleLimit, ThrottleLimitType
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.application_policies.update_an_application_level_throttle_policy(
    policy_id_="policyId",
    policy_name="policyName",
    default_limit=ThrottleLimit(
        time_unit="timeUnit",
        type=ThrottleLimitType.REQUEST_COUNT_LIMIT,
        unit_time=1,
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

**policy_id:** `str` — Thorttle policy UUID
    
</dd>
</dl>

<dl>
<dd>

**request:** `ApplicationThrottlePolicy` 
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**if_unmodified_since:** `typing.Optional[str]` — Validator for conditional requests; based on Last Modified header.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.application_policies.<a href="src/fern/application_policies/client.py#L260-L301">delete_an_application_level_throttle_policy</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete an Application level throttle policy
</dd>
</dl>
</dd>
</dl>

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

client.application_policies.delete_an_application_level_throttle_policy(
    policy_id="policyId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**policy_id:** `str` — Thorttle policy UUID
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**if_unmodified_since:** `typing.Optional[str]` — Validator for conditional requests; based on Last Modified header.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## CustomRules
<details><summary><code>client.custom_rules.<a href="src/fern/custom_rules/client.py#L30-L69">get_all_custom_rules</a>(...) -> CustomRuleList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all Custom Rules
</dd>
</dl>
</dd>
</dl>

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

client.custom_rules.get_all_custom_rules()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**accept:** `typing.Literal` — Media types acceptable for the response. Default is JSON.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**if_modified_since:** `typing.Optional[str]` 

Validator for conditional requests; based on Last Modified header of the
formerly retrieved variant of the resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.custom_rules.<a href="src/fern/custom_rules/client.py#L71-L133">add_a_custom_rule</a>(...) -> CustomRule</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add a Custom Rule
</dd>
</dl>
</dd>
</dl>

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

client.custom_rules.add_a_custom_rule(
    policy_name="policyName",
    key_template="keyTemplate",
    siddhi_query="siddhiQuery",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `CustomRule` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.custom_rules.<a href="src/fern/custom_rules/client.py#L135-L180">retrieve_a_custom_rule</a>(...) -> CustomRule</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a Custom Rule providing the policy name.
</dd>
</dl>
</dd>
</dl>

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

client.custom_rules.retrieve_a_custom_rule(
    rule_id="ruleId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**rule_id:** `str` — Custom rule UUID
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**if_modified_since:** `typing.Optional[str]` 

Validator for conditional requests; based on Last Modified header of the
formerly retrieved variant of the resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.custom_rules.<a href="src/fern/custom_rules/client.py#L182-L259">update_a_custom_rule</a>(...) -> CustomRule</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a Custom Rule
</dd>
</dl>
</dd>
</dl>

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

client.custom_rules.update_a_custom_rule(
    rule_id="ruleId",
    policy_name="policyName",
    key_template="keyTemplate",
    siddhi_query="siddhiQuery",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**rule_id:** `str` — Custom rule UUID
    
</dd>
</dl>

<dl>
<dd>

**request:** `CustomRule` 
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**if_unmodified_since:** `typing.Optional[str]` — Validator for conditional requests; based on Last Modified header.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.custom_rules.<a href="src/fern/custom_rules/client.py#L261-L302">delete_a_custom_rule</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a Custom Rule
</dd>
</dl>
</dd>
</dl>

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

client.custom_rules.delete_a_custom_rule(
    rule_id="ruleId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**rule_id:** `str` — Custom rule UUID
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**if_unmodified_since:** `typing.Optional[str]` — Validator for conditional requests; based on Last Modified header.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## SubscriptionPolicies
<details><summary><code>client.subscription_policies.<a href="src/fern/subscription_policies/client.py#L32-L71">get_all_subscription_level_throttle_policies</a>(...) -> SubscriptionThrottlePolicyList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all Subscription level throttle policies
</dd>
</dl>
</dd>
</dl>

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

client.subscription_policies.get_all_subscription_level_throttle_policies()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**accept:** `typing.Literal` — Media types acceptable for the response. Default is JSON.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**if_modified_since:** `typing.Optional[str]` 

Validator for conditional requests; based on Last Modified header of the
formerly retrieved variant of the resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.subscription_policies.<a href="src/fern/subscription_policies/client.py#L73-L155">add_a_subscription_level_throttle_policy</a>(...) -> SubscriptionThrottlePolicy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add a Subscription level throttle policy
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ThrottleLimit, ThrottleLimitType
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.subscription_policies.add_a_subscription_level_throttle_policy(
    policy_name="policyName",
    default_limit=ThrottleLimit(
        time_unit="timeUnit",
        type=ThrottleLimitType.REQUEST_COUNT_LIMIT,
        unit_time=1,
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

**request:** `SubscriptionThrottlePolicy` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.subscription_policies.<a href="src/fern/subscription_policies/client.py#L157-L202">retrieve_a_subscription_policy</a>(...) -> SubscriptionThrottlePolicy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a Subscription Policy providing the policy name.
</dd>
</dl>
</dd>
</dl>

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

client.subscription_policies.retrieve_a_subscription_policy(
    policy_id="policyId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**policy_id:** `str` — Thorttle policy UUID
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**if_modified_since:** `typing.Optional[str]` 

Validator for conditional requests; based on Last Modified header of the
formerly retrieved variant of the resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.subscription_policies.<a href="src/fern/subscription_policies/client.py#L204-L301">update_a_subscription_level_throttle_policy</a>(...) -> SubscriptionThrottlePolicy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a Subscription level throttle policy
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ThrottleLimit, ThrottleLimitType
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.subscription_policies.update_a_subscription_level_throttle_policy(
    policy_id_="policyId",
    policy_name="policyName",
    default_limit=ThrottleLimit(
        time_unit="timeUnit",
        type=ThrottleLimitType.REQUEST_COUNT_LIMIT,
        unit_time=1,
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

**policy_id:** `str` — Thorttle policy UUID
    
</dd>
</dl>

<dl>
<dd>

**request:** `SubscriptionThrottlePolicy` 
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**if_unmodified_since:** `typing.Optional[str]` — Validator for conditional requests; based on Last Modified header.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.subscription_policies.<a href="src/fern/subscription_policies/client.py#L303-L344">delete_a_subscription_level_throttle_policy</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a Subscription level throttle policy
</dd>
</dl>
</dd>
</dl>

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

client.subscription_policies.delete_a_subscription_level_throttle_policy(
    policy_id="policyId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**policy_id:** `str` — Thorttle policy UUID
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**if_unmodified_since:** `typing.Optional[str]` — Validator for conditional requests; based on Last Modified header.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

