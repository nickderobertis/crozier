# Reference
## Application Lists
<details><summary><code>client.application_lists.<a href="src/fern/application_lists/client.py#L33-L57">get_application_lists</a>() -> ApplicationLists</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the application lists and the number of application lists for the organization.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.application_lists.get_application_lists()

```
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

<details><summary><code>client.application_lists.<a href="src/fern/application_lists/client.py#L59-L114">create_application_list</a>(...) -> ApplicationList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create an application list for the organization.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.application_lists.create_application_list(
    application_list_name="New Application List-5-24-24",
    is_default=False,
    application_ids=[
        40,
        43
    ],
    application_category_ids=[
        353546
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

**request:** `ApplicationListRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.application_lists.<a href="src/fern/application_lists/client.py#L116-L147">get_application_list</a>(...) -> ApplicationList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the properties of an application list.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.application_lists.get_application_list(
    application_list_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**application_list_id:** `int` — The ID of the application list.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.application_lists.<a href="src/fern/application_lists/client.py#L149-L210">put_application_list</a>(...) -> ApplicationList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the properties on the application list.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.application_lists.put_application_list(
    application_list_id=1,
    application_list_name="New Application List- empty",
    is_default=False,
    application_ids=[
        40,
        43
    ],
    application_category_ids=[
        353546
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

**application_list_id:** `int` — The ID of the application list.
    
</dd>
</dl>

<dl>
<dd>

**request:** `ApplicationListRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.application_lists.<a href="src/fern/application_lists/client.py#L212-L243">delete_application_list</a>(...) -> ApplicationLists</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the application list from the organization.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.application_lists.delete_application_list(
    application_list_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**application_list_id:** `int` — The ID of the application list.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.application_lists.<a href="src/fern/application_lists/client.py#L245-L286">update_usage_applications</a>(...) -> ApplicationUsageResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the list of application information for the application lists.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AttributeNameInQuery
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.application_lists.update_usage_applications(
    attribute_name=AttributeNameInQuery.UMBRELLA_DESTINATION_APPLICATION_IDS,
    attribute_value=[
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

**attribute_name:** `AttributeNameInQuery` — Filter on the name of the rule attribute.
    
</dd>
</dl>

<dl>
<dd>

**attribute_value:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` — Filter on the value of the rule attribute.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Rule Settings and Defaults
<details><summary><code>client.rule_settings_and_defaults.<a href="src/fern/rule_settings_and_defaults/client.py#L35-L59">get_policy_settings</a>() -> SettingsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the global policy settings and rule defaults for the organization.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.rule_settings_and_defaults.get_policy_settings()

```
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

<details><summary><code>client.rule_settings_and_defaults.<a href="src/fern/rule_settings_and_defaults/client.py#L61-L96">put_policy_settings</a>(...) -> SettingResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the rule defaults and global policy settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SettingsRequestInner, SettingName
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.rule_settings_and_defaults.put_policy_settings(
    request=[
        SettingsRequestInner(
            setting_name=SettingName.SSE_DECRYPTION_LOG_PRIVATE,
            setting_value=True,
        )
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

**request:** `SettingsRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rule_settings_and_defaults.<a href="src/fern/rule_settings_and_defaults/client.py#L98-L129">get_policy_setting</a>(...) -> SettingsResponseObject</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the policy setting identified by the setting name.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.rule_settings_and_defaults.get_policy_setting(
    setting_name="sse.decryption.logPrivate",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**setting_name:** `str` — The name of the global setting on the policy.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rule_settings_and_defaults.<a href="src/fern/rule_settings_and_defaults/client.py#L131-L178">put_policy_setting</a>(...) -> SettingsResponseObject</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the policy setting.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SettingName
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.rule_settings_and_defaults.put_policy_setting(
    setting_name_path_param="sse.decryption.logPrivate",
    setting_name=SettingName.SSE_DECRYPTION_LOG_PRIVATE,
    setting_value=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**setting_name_path_param:** `str` — The name of the global setting on the policy.
    
</dd>
</dl>

<dl>
<dd>

**setting_name:** `typing.Optional[SettingName]` 
    
</dd>
</dl>

<dl>
<dd>

**setting_value:** `typing.Optional[SettingValue]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rule_settings_and_defaults.<a href="src/fern/rule_settings_and_defaults/client.py#L180-L206">get_policy_setting_types</a>() -> SettingTypesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List the policy setting types.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.rule_settings_and_defaults.get_policy_setting_types()

```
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

<details><summary><code>client.rule_settings_and_defaults.<a href="src/fern/rule_settings_and_defaults/client.py#L208-L239">get_setting_types_by_name</a>(...) -> SettingTypesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the type of the policy setting.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.rule_settings_and_defaults.get_setting_types_by_name(
    setting_name="sse.decryption.logPrivate",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**setting_name:** `str` — The name of the global setting on the policy.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Access Rules
<details><summary><code>client.access_rules.<a href="src/fern/access_rules/client.py#L38-L106">list_rules</a>(...) -> Rules</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List the rules in the policy for the organization.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.access_rules.list_rules(
    rule_name="Allow all rule",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**offset:** `typing.Optional[int]` 

The place to start reading in the collection. The default value is `0`.
For example, the offset of the first page in the collection is `0`.
If the limit is 10, the offset for next page is `10`.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Set the number of items on a page. The maximum items that are allowed on a page in the response are 1000.
    
</dd>
</dl>

<dl>
<dd>

**rule_name:** `typing.Optional[str]` — Filter the rules using the name of the rule or a sequence of characters found in the rule name.
    
</dd>
</dl>

<dl>
<dd>

**filters:** `typing.Optional[RuleFilters]` 

Filter the rules by one or more properties.
Filter on: `ruleName`, `ruleDescription`, `ruleIsEnabled`, `ruleIsDefault`, `ruleAction`, `attributeName` and `attributeValue`, `settingName` and `settingValue`,
`rulePriority`, `destinations`, `sources`, `ruleConditions`.
Specify the properties in the JSON format.
**Note:** Filter on either `ruleConditions` or the `sources` and `destinations` properties, but not both sets of properties.

Example:

```
{
  "destinations": [
    "umbrella.destination.destination_list_ids": "*"
  ],
  "sources": [
    "umbrella.source.identity_ids": "*"
  ],
  "rulePriority": "1,2,3"
}
```
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access_rules.<a href="src/fern/access_rules/client.py#L108-L205">add_rule</a>(...) -> Rule</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a rule on the policy for the organization.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RuleAction, RuleConditionsInner, AttributeNameDestination, AttributeOperator, AttributeNameSource, RuleSettingsInner, SettingName
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.access_rules.add_rule(
    rule_name="Test rule",
    rule_description="The description for the rule.",
    rule_action=RuleAction.ALLOW,
    rule_conditions=[
        RuleConditionsInner(
            attribute_name=AttributeNameDestination.UMBRELLA_DESTINATION_ALL,
            attribute_value=True,
            attribute_operator=AttributeOperator.EQUAL_TO,
        ),
        RuleConditionsInner(
            attribute_name=AttributeNameSource.UMBRELLA_SOURCE_ALL,
            attribute_value=True,
            attribute_operator=AttributeOperator.EQUAL_TO,
        )
    ],
    rule_settings=[
        RuleSettingsInner(
            setting_name=SettingName.UMBRELLA_DEFAULT_TRAFFIC,
            setting_value="PUBLIC_INTERNET",
        )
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

**rule_name:** `str` 

The name of the rule. The name must be unique across all rules for the organization's policy.
The name can have no more than 256 characters.
    
</dd>
</dl>

<dl>
<dd>

**rule_action:** `RuleAction` 
    
</dd>
</dl>

<dl>
<dd>

**rule_conditions:** `typing.List[RuleConditionsInner]` — The list of conditions that are set on the rule. Updates to "ReadOnly" attributes are ignored.
    
</dd>
</dl>

<dl>
<dd>

**rule_settings:** `typing.List[RuleSettingsInner]` — The list of settings on a rule.
    
</dd>
</dl>

<dl>
<dd>

**rule_description:** `typing.Optional[str]` — The meaningful information about the rule. The description can have no more than 256 characters.
    
</dd>
</dl>

<dl>
<dd>

**rule_priority:** `typing.Optional[int]` 

The positive integer that represents the priority of the rule.
The priority is unique across all rules on the policy for the organization.
    
</dd>
</dl>

<dl>
<dd>

**rule_is_enabled:** `typing.Optional[bool]` — Specifies whether the rule is enabled.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access_rules.<a href="src/fern/access_rules/client.py#L207-L257">put_rules</a>(...) -> RulesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Enable or disable the rules on the policy.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.access_rules import PutRulesRequestPropertiesItem

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.access_rules.put_rules(
    rule_ids=[
        591713,
        591710
    ],
    properties=[
        PutRulesRequestPropertiesItem(
            rule_is_enabled=True,
        ),
        PutRulesRequestPropertiesItem(
            rule_is_enabled=False,
        )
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

**rule_ids:** `typing.List[RuleId]` — The list of rule IDs for the rules. Set the `rulesIsEnabled` property on these rules.
    
</dd>
</dl>

<dl>
<dd>

**properties:** `typing.List[PutRulesRequestPropertiesItem]` — The list of the `ruleIsEnabled` setting for the rules.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access_rules.<a href="src/fern/access_rules/client.py#L259-L288">get_rule</a>(...) -> Rule</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the details about the rule.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.access_rules.get_rule(
    rule_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**rule_id:** `int` — The ID of the rule.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access_rules.<a href="src/fern/access_rules/client.py#L290-L394">put_rule</a>(...) -> Rule</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the properties on the rule.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RuleAction, RuleConditionsInner, AttributeNameDestination, AttributeOperator, AttributeNameSource, RuleSettingsInner, SettingName
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.access_rules.put_rule(
    rule_id=1,
    rule_name="Test rule",
    rule_description="The description for the rule.",
    rule_action=RuleAction.ALLOW,
    rule_priority=25,
    rule_conditions=[
        RuleConditionsInner(
            attribute_name=AttributeNameDestination.UMBRELLA_DESTINATION_ALL,
            attribute_value=True,
            attribute_operator=AttributeOperator.EQUAL_TO,
        ),
        RuleConditionsInner(
            attribute_name=AttributeNameSource.UMBRELLA_SOURCE_ALL,
            attribute_value=True,
            attribute_operator=AttributeOperator.EQUAL_TO,
        )
    ],
    rule_settings=[
        RuleSettingsInner(
            setting_name=SettingName.UMBRELLA_DEFAULT_TRAFFIC,
            setting_value="PUBLIC_INTERNET",
        )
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

**rule_id:** `int` — The ID of the rule.
    
</dd>
</dl>

<dl>
<dd>

**rule_name:** `str` 

The name of the rule. The name must be unique across all rules for the organization's policy.
The name can have no more than 256 characters.
    
</dd>
</dl>

<dl>
<dd>

**rule_action:** `RuleAction` 
    
</dd>
</dl>

<dl>
<dd>

**rule_priority:** `int` 

The positive integer that represents the priority of the rule.
The priority is unique across all rules on the policy for the organization.
    
</dd>
</dl>

<dl>
<dd>

**rule_conditions:** `typing.List[RuleConditionsInner]` — The list of conditions that are set on the rule. Updates to "ReadOnly" attributes are ignored.
    
</dd>
</dl>

<dl>
<dd>

**rule_settings:** `typing.List[RuleSettingsInner]` — The list of settings on a rule.
    
</dd>
</dl>

<dl>
<dd>

**rule_description:** `typing.Optional[str]` — The meaningful information about the rule. The description can have no more than 256 characters.
    
</dd>
</dl>

<dl>
<dd>

**rule_is_enabled:** `typing.Optional[bool]` — Specifies whether the rule is enabled.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access_rules.<a href="src/fern/access_rules/client.py#L396-L424">delete_rule</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a rule on the policy for the organization.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.access_rules.delete_rule(
    rule_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**rule_id:** `int` — The ID of the rule.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access_rules.<a href="src/fern/access_rules/client.py#L426-L451">get_regional_locations</a>() -> Regions</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List the regional information for the continents and countries.
You can use the country code to create a block on the traffic defined in an internet access rule.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.access_rules.get_regional_locations()

```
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

