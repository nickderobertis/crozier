# Reference
## Mcp
<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L80-L116">api_v1environments_list</a>(...) -> PaginatedEnvironmentSerializerWithMetadataList</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1environments_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` — A page number within the paginated result set.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[int]` — ID of the project to filter by.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L118-L222">api_v1environments_create_change_request_create</a>(...) -> ChangeRequestCreate</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CreateChangeRequestFeatureState
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1environments_create_change_request_create(
    environment_api_key="environment_api_key",
    title="title",
    feature_states=[
        CreateChangeRequestFeatureState(
            feature=1,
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

**environment_api_key:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `ChangeRequestCreate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L224-L293">api_v1environments_list_change_requests_retrieve</a>(...) -> ChangeRequestList</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1environments_list_change_requests_retrieve(
    environment_api_key="environment_api_key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**environment_api_key:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**committed:** `typing.Optional[bool]` — Filter on the committed status of a change request.
    
</dd>
</dl>

<dl>
<dd>

**feature_id:** `typing.Optional[int]` — Filter for a particular feature.
    
</dd>
</dl>

<dl>
<dd>

**live_from_after:** `typing.Optional[datetime.datetime]` — Filter change requests due to go live after this datetime.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — A page number within the paginated result set.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of results to return per page.
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Fuzzy search across Change Request titles.
    
</dd>
</dl>

<dl>
<dd>

**segment_id:** `typing.Optional[int]` — Filter change requests which match a specific segment id.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L295-L340">api_v1environments_features_versions_list</a>(...) -> PaginatedEnvironmentFeatureVersionList</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1environments_features_versions_list(
    environment_pk=1,
    feature_pk=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**environment_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**feature_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — A page number within the paginated result set.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of results to return per page.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L342-L437">api_v1environments_features_versions_create</a>(...) -> EnvironmentFeatureVersionCreate</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1environments_features_versions_create(
    environment_pk=1,
    feature_pk=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**environment_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**feature_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `EnvironmentFeatureVersionCreate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L439-L480">api_v1environments_features_versions_featurestates_list</a>(...) -> typing.List[CustomEnvironmentFeatureVersionFeatureState]</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1environments_features_versions_featurestates_list(
    environment_pk=1,
    feature_pk=1,
    environment_feature_version_pk="environment_feature_version_pk",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**environment_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**feature_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**environment_feature_version_pk:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L482-L583">api_v1environments_features_versions_featurestates_create</a>(...) -> CustomEnvironmentFeatureVersionFeatureState</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, FeatureStateValue
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1environments_features_versions_featurestates_create(
    environment_pk=1,
    feature_pk=1,
    environment_feature_version_pk="environment_feature_version_pk",
    feature_state_value=FeatureStateValue(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**environment_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**feature_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `CustomEnvironmentFeatureVersionFeatureState` 
    
</dd>
</dl>

<dl>
<dd>

**environment_feature_version_pk:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L585-L692">api_v1environments_features_versions_featurestates_update</a>(...) -> CustomEnvironmentFeatureVersionFeatureState</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, FeatureStateValue
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1environments_features_versions_featurestates_update(
    environment_pk=1,
    feature_pk=1,
    environment_feature_version_pk="environment_feature_version_pk",
    id_=1,
    feature_state_value=FeatureStateValue(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**environment_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**feature_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `int` — A unique integer value identifying this feature state.
    
</dd>
</dl>

<dl>
<dd>

**request:** `CustomEnvironmentFeatureVersionFeatureState` 
    
</dd>
</dl>

<dl>
<dd>

**environment_feature_version_pk:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L694-L721">api_v1organisations_list</a>(...) -> PaginatedOrganisationSerializerFullList</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1organisations_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` — A page number within the paginated result set.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L723-L760">api_v1organisations_groups_list</a>(...) -> PaginatedListUserPermissionGroupList</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1organisations_groups_list(
    organisation_pk=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organisation_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — A page number within the paginated result set.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L762-L799">api_v1organisations_invites_list</a>(...) -> PaginatedInviteListList</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1organisations_invites_list(
    organisation_pk=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organisation_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — A page number within the paginated result set.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L801-L856">api_v1organisations_invites_create</a>(...) -> Invite</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1organisations_invites_create(
    organisation_pk=1,
    email="email",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organisation_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `Invite` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L858-L895">api_v1organisations_roles_list</a>(...) -> PaginatedRoleList</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1organisations_roles_list(
    organisation_pk="organisation_pk",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organisation_pk:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — A page number within the paginated result set.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L897-L926">api_v1organisations_projects_retrieve</a>(...) -> OrganisationSerializerFull</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1organisations_projects_retrieve(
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

**id:** `int` — A unique integer value identifying this organisation.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L928-L957">api_v1projects_retrieve</a>(...) -> ProjectRetrieve</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_retrieve(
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

**id:** `int` — A unique integer value identifying this project.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L959-L1073">api_v1projects_update</a>(...) -> ProjectUpdate</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_update(
    id_=1,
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

**id:** `int` — A unique integer value identifying this project.
    
</dd>
</dl>

<dl>
<dd>

**request:** `ProjectUpdate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L1075-L1104">api_v1projects_environments_retrieve</a>(...) -> ProjectList</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_environments_retrieve(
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

**id:** `int` — A unique integer value identifying this project.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L1106-L1165">api_v1projects_change_requests_list</a>(...) -> PaginatedProjectChangeRequestListList</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_change_requests_list(
    project_pk="project_pk",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_pk:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**committed:** `typing.Optional[bool]` — Filter on the committed status of a change request.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — A page number within the paginated result set.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of results to return per page.
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Fuzzy search across Change Request titles.
    
</dd>
</dl>

<dl>
<dd>

**segment_id:** `typing.Optional[int]` — Filter change requests which match a specific segment id.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L1167-L1197">api_v1projects_feature_health_events_list</a>(...) -> typing.List[FeatureHealthEvent]</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_feature_health_events_list(
    project_pk="project_pk",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_pk:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L1199-L1310">api_v1projects_features_list</a>(...) -> PaginatedListFeatureList</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_features_list(
    project_pk=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_pk:** `int` — Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined
    
</dd>
</dl>

<dl>
<dd>

**environment:** `typing.Optional[int]` — Integer ID of the environment to view features in the context of.
    
</dd>
</dl>

<dl>
<dd>

**group_owners:** `typing.Optional[str]` — Comma separated list of group owner ids to filter on
    
</dd>
</dl>

<dl>
<dd>

**identity:** `typing.Optional[str]` — ID of the identity to sort features with identity overrides first.
    
</dd>
</dl>

<dl>
<dd>

**is_archived:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**is_enabled:** `typing.Optional[bool]` — Boolean value to filter features as enabled or disabled.
    
</dd>
</dl>

<dl>
<dd>

**owners:** `typing.Optional[str]` — Comma separated list of owner ids to filter on
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — A page number within the paginated result set.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of results to return per page.
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**segment:** `typing.Optional[int]` — Integer ID of the segment to retrieve segment overrides for.
    
</dd>
</dl>

<dl>
<dd>

**sort_direction:** `typing.Optional[ApiV1ProjectsFeaturesListRequestSortDirection]` 

* `ASC` - ASC
* `DESC` - DESC
    
</dd>
</dl>

<dl>
<dd>

**sort_field:** `typing.Optional[ApiV1ProjectsFeaturesListRequestSortField]` 

* `created_date` - created_date
* `name` - name
    
</dd>
</dl>

<dl>
<dd>

**tag_strategy:** `typing.Optional[ApiV1ProjectsFeaturesListRequestTagStrategy]` 

* `UNION` - UNION
* `INTERSECTION` - INTERSECTION
    
</dd>
</dl>

<dl>
<dd>

**tags:** `typing.Optional[str]` — Comma separated list of tag ids to filter on (AND with INTERSECTION, and OR with UNION via tag_strategy)
    
</dd>
</dl>

<dl>
<dd>

**value_search:** `typing.Optional[str]` — Value of type int, string, or boolean to filter features based on their values
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L1312-L1449">api_v1projects_features_create</a>(...) -> ListFeature</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_features_create(
    project_pk=1,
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

**project_pk:** `int` — Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined
    
</dd>
</dl>

<dl>
<dd>

**request:** `ListFeature` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L1451-L1486">api_v1projects_features_code_references_retrieve</a>(...) -> FeatureFlagCodeReferencesRepositorySummary</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

API view to retrieve code references for a specific feature in a project
</dd>
</dl>
</dd>
</dl>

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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_features_code_references_retrieve(
    project_pk=1,
    feature_pk=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**feature_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L1488-L1529">api_v1projects_features_feature_external_resources_list</a>(...) -> PaginatedFeatureExternalResourceList</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_features_feature_external_resources_list(
    project_pk="project_pk",
    feature_pk=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_pk:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**feature_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — A page number within the paginated result set.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L1531-L1572">api_v1projects_features_mv_options_list</a>(...) -> PaginatedMultivariateFeatureOptionList</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_features_mv_options_list(
    project_pk="project_pk",
    feature_pk=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_pk:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**feature_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — A page number within the paginated result set.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L1574-L1646">api_v1projects_features_mv_options_create</a>(...) -> MultivariateFeatureOption</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_features_mv_options_create(
    project_pk="project_pk",
    feature_pk=1,
    feature=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_pk:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**feature_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `MultivariateFeatureOption` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L1648-L1726">api_v1projects_features_mv_options_update</a>(...) -> MultivariateFeatureOption</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_features_mv_options_update(
    project_pk="project_pk",
    feature_pk=1,
    id_=1,
    feature=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_pk:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**feature_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `int` — A unique integer value identifying this multivariate feature option.
    
</dd>
</dl>

<dl>
<dd>

**request:** `MultivariateFeatureOption` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L1728-L1764">api_v1projects_features_mv_options_destroy</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_features_mv_options_destroy(
    project_pk="project_pk",
    feature_pk=1,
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

**project_pk:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**feature_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `int` — A unique integer value identifying this multivariate feature option.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L1766-L1799">api_v1projects_features_retrieve</a>(...) -> ListFeature</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_features_retrieve(
    project_pk=1,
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

**project_pk:** `int` — Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined
    
</dd>
</dl>

<dl>
<dd>

**id:** `int` — A unique integer value identifying this feature.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L1801-L1943">api_v1projects_features_update</a>(...) -> UpdateFeature</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_features_update(
    project_pk=1,
    id_=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_pk:** `int` — Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined
    
</dd>
</dl>

<dl>
<dd>

**id:** `int` — A unique integer value identifying this feature.
    
</dd>
</dl>

<dl>
<dd>

**request:** `UpdateFeature` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L1945-L2008">api_v1projects_features_evaluation_data_retrieve</a>(...) -> FeatureEvaluationData</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_features_evaluation_data_retrieve(
    project_pk=1,
    id=1,
    environment_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_pk:** `int` — Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined
    
</dd>
</dl>

<dl>
<dd>

**id:** `int` — A unique integer value identifying this feature.
    
</dd>
</dl>

<dl>
<dd>

**environment_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**client_application_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**client_application_version:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**period:** `typing.Optional[int]` — number of days
    
</dd>
</dl>

<dl>
<dd>

**user_agent:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L2010-L2055">api_v1projects_release_pipelines_list</a>(...) -> PaginatedReleasePipelineList</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_release_pipelines_list(
    project_pk="project_pk",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_pk:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**ordering:** `typing.Optional[str]` — Which field to use when ordering the results.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — A page number within the paginated result set.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of results to return per page.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L2057-L2090">api_v1projects_release_pipelines_retrieve</a>(...) -> ReleasePipelineDetail</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_release_pipelines_retrieve(
    project_pk="project_pk",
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

**project_pk:** `str` 
    
</dd>
</dl>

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

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L2092-L2164">api_v1projects_release_pipelines_add_feature_create</a>(...) -> ReleasePipeline</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_release_pipelines_add_feature_create(
    project_pk="project_pk",
    id_="id",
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

**project_pk:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `ReleasePipeline` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L2166-L2224">api_v1projects_segments_list</a>(...) -> PaginatedSegmentList</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_segments_list(
    project_pk=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**identity:** `typing.Optional[str]` — Optionally provide the id of an identity to get only the segments they match
    
</dd>
</dl>

<dl>
<dd>

**include_feature_specific:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — A page number within the paginated result set.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of results to return per page.
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Search term to find segment with given term in their name
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L2226-L2311">api_v1projects_segments_create</a>(...) -> Segment</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SegmentRule, SegmentRuleTypeEnum
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_segments_create(
    project_pk=1,
    name="name",
    project=1,
    rules=[
        SegmentRule(
            type=SegmentRuleTypeEnum.ALL,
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

**project_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `Segment` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L2313-L2345">api_v1projects_segments_retrieve</a>(...) -> Segment</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_segments_retrieve(
    project_pk=1,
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

**project_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `int` — A unique integer value identifying this segment.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mcp.<a href="src/fern/mcp/client.py#L2347-L2438">api_v1projects_segments_update</a>(...) -> Segment</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SegmentRule, SegmentRuleTypeEnum
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.mcp.api_v1projects_segments_update(
    project_pk=1,
    id_=1,
    name="name",
    project=1,
    rules=[
        SegmentRule(
            type=SegmentRuleTypeEnum.ALL,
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

**project_pk:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `int` — A unique integer value identifying this segment.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Segment` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

