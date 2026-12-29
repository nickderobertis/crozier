# Reference
## tb-resource-controller
<details><summary><code>client.tb_resource_controller.<a href="src/fern/tb_resource_controller/client.py#L56-L160">update_resource_info</a>(...) -> TbResourceInfo</code></summary>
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

client.tb_resource_controller.update_resource_info(
    id_="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier of the Resource to update
    
</dd>
</dl>

<dl>
<dd>

**request:** `TbResourceInfo` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tb_resource_controller.<a href="src/fern/tb_resource_controller/client.py#L162-L194">update_resource_data</a>(...) -> TbResourceInfo</code></summary>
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

client.tb_resource_controller.update_resource_data(
    id="id",
    file="example_file",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier of the Resource to update
    
</dd>
</dl>

<dl>
<dd>

**file:** `core.File` — Resource file.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tb_resource_controller.<a href="src/fern/tb_resource_controller/client.py#L196-L272">get_resources</a>(...) -> GetResourcesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a page of Resource Info objects owned by tenant or sysadmin. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details. Resource Info is a lightweight object that includes main information about the Resource excluding the heavyweight data. 

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.tb_resource_controller.get_resources(
    page_size=1,
    page=1,
    resource_ids=[
        "resourceIds"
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

**page_size:** `int` — Maximum amount of entities in a one page
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Sequence number of page starting from 0
    
</dd>
</dl>

<dl>
<dd>

**resource_type:** `typing.Optional[GetResourcesRequestResourceType]` — A string value representing the resource type.
    
</dd>
</dl>

<dl>
<dd>

**resource_sub_type:** `typing.Optional[GetResourcesRequestResourceSubType]` — A string value representing the resource sub-type.
    
</dd>
</dl>

<dl>
<dd>

**text_search:** `typing.Optional[str]` — The case insensitive 'substring' filter based on the resource title.
    
</dd>
</dl>

<dl>
<dd>

**sort_property:** `typing.Optional[GetResourcesRequestSortProperty]` — Property of entity to sort by
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[GetResourcesRequestSortOrder]` — Sort order. ASC (ASCENDING) or DESC (DESCENDING)
    
</dd>
</dl>

<dl>
<dd>

**resource_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — A list of resource ids, separated by comma ','
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tb_resource_controller.<a href="src/fern/tb_resource_controller/client.py#L274-L386">save_resource</a>(...) -> TbResourceInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create or update the Resource. When creating the Resource, platform generates Resource id as [time-based UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier#Version_1_(date-time_and_MAC_address)). The newly created Resource id will be present in the response. Specify existing Resource id to update the Resource. Referencing non-existing Resource Id will cause 'Not Found' error. 

Resource combination of the title with the key is unique in the scope of tenant. Remove 'id', 'tenantId' from the request body example (below) to create new Resource entity.

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.tb_resource_controller.save_resource()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `TbResource` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tb_resource_controller.<a href="src/fern/tb_resource_controller/client.py#L388-L449">upload_resource</a>(...) -> TbResourceInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create the Resource using multipart file upload. 

Resource combination of the title with the key is unique in the scope of tenant. 

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.tb_resource_controller.upload_resource(
    file="example_file",
    resource_type="resourceType",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resource_type:** `str` — Resource type.
    
</dd>
</dl>

<dl>
<dd>

**file:** `core.File` — Resource file.
    
</dd>
</dl>

<dl>
<dd>

**title:** `typing.Optional[str]` — Resource title.
    
</dd>
</dl>

<dl>
<dd>

**descriptor:** `typing.Optional[str]` — Resource descriptor (JSON).
    
</dd>
</dl>

<dl>
<dd>

**resource_sub_type:** `typing.Optional[str]` — Resource sub type.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tb_resource_controller.<a href="src/fern/tb_resource_controller/client.py#L451-L489">download_resource_if_changed</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Download resource with a given type and key for the given scope

Available for any authorized user. 
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.tb_resource_controller.download_resource_if_changed(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resource_type:** `DownloadResourceIfChangedRequestResourceType` — Type of the resource
    
</dd>
</dl>

<dl>
<dd>

**scope:** `DownloadResourceIfChangedRequestScope` — Scope of the resource
    
</dd>
</dl>

<dl>
<dd>

**key:** `str` — Key of the resource, e.g. 'extension.js'
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tb_resource_controller.<a href="src/fern/tb_resource_controller/client.py#L491-L542">get_resource_info</a>(...) -> TbResourceInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get info for the resource with the given type, scope and key. Resource Info is a lightweight object that includes main information about the Resource excluding the heavyweight data. 

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.tb_resource_controller import GetResourceInfoRequestResourceType, GetResourceInfoRequestScope

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tb_resource_controller.get_resource_info(
    resource_type=GetResourceInfoRequestResourceType.LWM2M_MODEL,
    scope=GetResourceInfoRequestScope.SYSTEM,
    key="key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resource_type:** `GetResourceInfoRequestResourceType` — Type of the resource
    
</dd>
</dl>

<dl>
<dd>

**scope:** `GetResourceInfoRequestScope` — Scope of the resource
    
</dd>
</dl>

<dl>
<dd>

**key:** `str` — Key of the resource, e.g. 'extension.js'
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tb_resource_controller.<a href="src/fern/tb_resource_controller/client.py#L544-L577">get_resource_by_id</a>(...) -> TbResource</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetch the Resource object based on the provided Resource Id. Resource is a heavyweight object that includes main information about the Resource and also data. 

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.tb_resource_controller.get_resource_by_id(
    resource_id="resourceId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resource_id:** `str` — A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tb_resource_controller.<a href="src/fern/tb_resource_controller/client.py#L579-L618">delete_resource</a>(...) -> TbResourceDeleteResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the Resource. Referencing non-existing Resource Id will cause an error.

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.tb_resource_controller.delete_resource(
    resource_id="resourceId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resource_id:** `str` — A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**force:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tb_resource_controller.<a href="src/fern/tb_resource_controller/client.py#L620-L642">download_resource</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Download Resource based on the provided Resource Id.

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.tb_resource_controller.download_resource(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resource_id:** `str` — A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tb_resource_controller.<a href="src/fern/tb_resource_controller/client.py#L644-L704">get_tenant_resources</a>(...) -> PageDataTbResourceInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a page of Resource Info objects owned by tenant. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details. Resource Info is a lightweight object that includes main information about the Resource excluding the heavyweight data. 

Available for users with 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.tb_resource_controller.get_tenant_resources(
    page_size=1,
    page=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page_size:** `int` — Maximum amount of entities in a one page
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Sequence number of page starting from 0
    
</dd>
</dl>

<dl>
<dd>

**text_search:** `typing.Optional[str]` — The case insensitive 'substring' filter based on the resource title.
    
</dd>
</dl>

<dl>
<dd>

**sort_property:** `typing.Optional[GetTenantResourcesRequestSortProperty]` — Property of entity to sort by
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[GetTenantResourcesRequestSortOrder]` — Sort order. ASC (ASCENDING) or DESC (DESCENDING)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tb_resource_controller.<a href="src/fern/tb_resource_controller/client.py#L706-L736">download_pkcs12resource_if_changed</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Download Resource based on the provided Resource Id or return 304 status code if resource was not changed.

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.tb_resource_controller.download_pkcs12resource_if_changed(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resource_id:** `str` — A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tb_resource_controller.<a href="src/fern/tb_resource_controller/client.py#L738-L791">get_lwm2m_list_objects</a>(...) -> typing.List[LwM2MObject]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a page of LwM2M objects parsed from Resources with type 'LWM2M_MODEL' owned by tenant or sysadmin. You can specify parameters to filter the results. LwM2M Object is a object that includes information about the LwM2M model which can be used in transport configuration for the LwM2M device profile. 

Available for users with 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.tb_resource_controller import GetLwm2MListObjectsRequestSortOrder, GetLwm2MListObjectsRequestSortProperty

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tb_resource_controller.get_lwm2m_list_objects(
    sort_order=GetLwm2MListObjectsRequestSortOrder.ASC,
    sort_property=GetLwm2MListObjectsRequestSortProperty.ID,
    object_ids=[
        "objectIds"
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

**sort_order:** `GetLwm2MListObjectsRequestSortOrder` — Sort order. ASC (ASCENDING) or DESC (DESCENDING)
    
</dd>
</dl>

<dl>
<dd>

**sort_property:** `GetLwm2MListObjectsRequestSortProperty` — Property of entity to sort by
    
</dd>
</dl>

<dl>
<dd>

**object_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — LwM2M Object ids.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tb_resource_controller.<a href="src/fern/tb_resource_controller/client.py#L793-L823">download_lwm2m_resource_if_changed</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Download Resource based on the provided Resource Id or return 304 status code if resource was not changed.

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.tb_resource_controller.download_lwm2m_resource_if_changed(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resource_id:** `str` — A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tb_resource_controller.<a href="src/fern/tb_resource_controller/client.py#L825-L885">get_lwm2m_list_objects_page</a>(...) -> typing.List[LwM2MObject]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a page of LwM2M objects parsed from Resources with type 'LWM2M_MODEL' owned by tenant or sysadmin. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details. LwM2M Object is a object that includes information about the LwM2M model which can be used in transport configuration for the LwM2M device profile. 

Available for users with 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.tb_resource_controller.get_lwm2m_list_objects_page(
    page_size=1,
    page=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page_size:** `int` — Maximum amount of entities in a one page
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Sequence number of page starting from 0
    
</dd>
</dl>

<dl>
<dd>

**text_search:** `typing.Optional[str]` — The case insensitive 'substring' filter based on the resource title.
    
</dd>
</dl>

<dl>
<dd>

**sort_property:** `typing.Optional[GetLwm2MListObjectsPageRequestSortProperty]` — Property of entity to sort by
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[GetLwm2MListObjectsPageRequestSortOrder]` — Sort order. ASC (ASCENDING) or DESC (DESCENDING)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tb_resource_controller.<a href="src/fern/tb_resource_controller/client.py#L887-L917">download_js_resource_if_changed</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Download Resource based on the provided Resource Id or return 304 status code if resource was not changed.

Available for any authorized user. 
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.tb_resource_controller.download_js_resource_if_changed(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resource_id:** `str` — A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tb_resource_controller.<a href="src/fern/tb_resource_controller/client.py#L919-L949">download_jks_resource_if_changed</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Download Resource based on the provided Resource Id or return 304 status code if resource was not changed.

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.tb_resource_controller.download_jks_resource_if_changed(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resource_id:** `str` — A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tb_resource_controller.<a href="src/fern/tb_resource_controller/client.py#L951-L984">get_resource_info_by_id</a>(...) -> TbResourceInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetch the Resource Info object based on the provided Resource Id. Resource Info is a lightweight object that includes main information about the Resource excluding the heavyweight data. 

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.tb_resource_controller.get_resource_info_by_id(
    resource_id="resourceId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resource_id:** `str` — A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## image-controller
<details><summary><code>client.image_controller.<a href="src/fern/image_controller/client.py#L51-L84">download_image</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.image_controller.download_image(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `DownloadImageRequestType` — Type of the image: tenant or system
    
</dd>
</dl>

<dl>
<dd>

**key:** `str` — Image resource key, for example thermostats_dashboard_background.jpeg
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**accept_encoding:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.image_controller.<a href="src/fern/image_controller/client.py#L86-L129">update_image</a>(...) -> TbResourceInfo</code></summary>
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
from fern.image_controller import UpdateImageRequestType

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.image_controller.update_image(
    type=UpdateImageRequestType.TENANT,
    key="key",
    file="example_file",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `UpdateImageRequestType` — Type of the image: tenant or system
    
</dd>
</dl>

<dl>
<dd>

**key:** `str` — Image resource key, for example thermostats_dashboard_background.jpeg
    
</dd>
</dl>

<dl>
<dd>

**file:** `core.File` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.image_controller.<a href="src/fern/image_controller/client.py#L131-L173">delete_image</a>(...) -> TbImageDeleteResult</code></summary>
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
from fern.image_controller import DeleteImageRequestType

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.image_controller.delete_image(
    type=DeleteImageRequestType.TENANT,
    key="key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `DeleteImageRequestType` — Type of the image: tenant or system
    
</dd>
</dl>

<dl>
<dd>

**key:** `str` — Image resource key, for example thermostats_dashboard_background.jpeg
    
</dd>
</dl>

<dl>
<dd>

**force:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.image_controller.<a href="src/fern/image_controller/client.py#L175-L218">update_image_public_status</a>(...) -> TbResourceInfo</code></summary>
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
from fern.image_controller import UpdateImagePublicStatusRequestType

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.image_controller.update_image_public_status(
    type=UpdateImagePublicStatusRequestType.TENANT,
    key="key",
    is_public=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `UpdateImagePublicStatusRequestType` — Type of the image: tenant or system
    
</dd>
</dl>

<dl>
<dd>

**key:** `str` — Image resource key, for example thermostats_dashboard_background.jpeg
    
</dd>
</dl>

<dl>
<dd>

**is_public:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.image_controller.<a href="src/fern/image_controller/client.py#L220-L255">get_image_info</a>(...) -> TbResourceInfo</code></summary>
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
from fern.image_controller import GetImageInfoRequestType

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.image_controller.get_image_info(
    type=GetImageInfoRequestType.TENANT,
    key="key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `GetImageInfoRequestType` — Type of the image: tenant or system
    
</dd>
</dl>

<dl>
<dd>

**key:** `str` — Image resource key, for example thermostats_dashboard_background.jpeg
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.image_controller.<a href="src/fern/image_controller/client.py#L257-L369">update_image_info</a>(...) -> TbResourceInfo</code></summary>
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
from fern.image_controller import UpdateImageInfoRequestType

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.image_controller.update_image_info(
    type=UpdateImageInfoRequestType.TENANT,
    key="key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `UpdateImageInfoRequestType` — Type of the image: tenant or system
    
</dd>
</dl>

<dl>
<dd>

**key:** `str` — Image resource key, for example thermostats_dashboard_background.jpeg
    
</dd>
</dl>

<dl>
<dd>

**request:** `TbResourceInfo` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.image_controller.<a href="src/fern/image_controller/client.py#L371-L443">import_image</a>(...) -> TbResourceInfo</code></summary>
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

client.image_controller.import_image()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `ResourceExportData` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.image_controller.<a href="src/fern/image_controller/client.py#L445-L483">upload_image</a>(...) -> TbResourceInfo</code></summary>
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

client.image_controller.upload_image(
    file="example_file",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**file:** `core.File` 
    
</dd>
</dl>

<dl>
<dd>

**title:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**image_sub_type:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.image_controller.<a href="src/fern/image_controller/client.py#L485-L551">get_images</a>(...) -> PageDataTbResourceInfo</code></summary>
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

client.image_controller.get_images(
    page_size=1,
    page=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page_size:** `int` — Maximum amount of entities in a one page
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Sequence number of page starting from 0
    
</dd>
</dl>

<dl>
<dd>

**image_sub_type:** `typing.Optional[GetImagesRequestImageSubType]` — A string value representing resource sub-type.
    
</dd>
</dl>

<dl>
<dd>

**include_system_images:** `typing.Optional[bool]` — Use 'true' to include system images. Disabled by default. Ignored for requests by users with system administrator authority.
    
</dd>
</dl>

<dl>
<dd>

**text_search:** `typing.Optional[str]` — The case insensitive 'substring' filter based on the resource title.
    
</dd>
</dl>

<dl>
<dd>

**sort_property:** `typing.Optional[GetImagesRequestSortProperty]` — Property of entity to sort by
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[GetImagesRequestSortOrder]` — Sort order. ASC (ASCENDING) or DESC (DESCENDING)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.image_controller.<a href="src/fern/image_controller/client.py#L553-L586">download_image_preview</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.image_controller.download_image_preview(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `DownloadImagePreviewRequestType` — Type of the image: tenant or system
    
</dd>
</dl>

<dl>
<dd>

**key:** `str` — Image resource key, for example thermostats_dashboard_background.jpeg
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**accept_encoding:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.image_controller.<a href="src/fern/image_controller/client.py#L588-L623">export_image</a>(...) -> ResourceExportData</code></summary>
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
from fern.image_controller import ExportImageRequestType

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.image_controller.export_image(
    type=ExportImageRequestType.TENANT,
    key="key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `ExportImageRequestType` — Type of the image: tenant or system
    
</dd>
</dl>

<dl>
<dd>

**key:** `str` — Image resource key, for example thermostats_dashboard_background.jpeg
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.image_controller.<a href="src/fern/image_controller/client.py#L625-L656">download_public_image</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.image_controller.download_public_image(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**public_resource_key:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**accept_encoding:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## widgets-bundle-controller
<details><summary><code>client.widgets_bundle_controller.<a href="src/fern/widgets_bundle_controller/client.py#L34-L122">save_widgets_bundle</a>(...) -> WidgetsBundle</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create or update the Widget Bundle. Widget Bundle represents a group(bundle) of widgets. Widgets are grouped into bundle by type or use case.  When creating the bundle, platform generates Widget Bundle Id as [time-based UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier#Version_1_(date-time_and_MAC_address)). The newly created Widget Bundle Id will be present in the response. Specify existing Widget Bundle id to update the Widget Bundle. Referencing non-existing Widget Bundle Id will cause 'Not Found' error.

Widget Bundle alias is unique in the scope of tenant. Special Tenant Id '13814000-1dd2-11b2-8080-808080808080' is automatically used if the create bundle request is sent by user with 'SYS_ADMIN' authority.Remove 'id', 'tenantId' from the request body example (below) to create new Widgets Bundle entity.

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.widgets_bundle_controller.save_widgets_bundle()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `WidgetsBundle` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.widgets_bundle_controller.<a href="src/fern/widgets_bundle_controller/client.py#L124-L165">update_widgets_bundle_widget_types</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates widgets bundle widgets list.

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.widgets_bundle_controller.update_widgets_bundle_widget_types(
    widgets_bundle_id="widgetsBundleId",
    request=[
        "string"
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

**widgets_bundle_id:** `str` — A string value representing the widget bundle id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[str]` — Ordered list of widget type Ids to be included by widgets bundle
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.widgets_bundle_controller.<a href="src/fern/widgets_bundle_controller/client.py#L167-L208">update_widgets_bundle_widget_fqns</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates widgets bundle widgets list from widget type FQNs list.

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.widgets_bundle_controller.update_widgets_bundle_widget_fqns(
    widgets_bundle_id="widgetsBundleId",
    request=[
        "string"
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

**widgets_bundle_id:** `str` — A string value representing the widget bundle id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[str]` — Ordered list of widget type FQNs to be included by widgets bundle
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.widgets_bundle_controller.<a href="src/fern/widgets_bundle_controller/client.py#L210-L291">get_widgets_bundles</a>(...) -> GetWidgetsBundlesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a page of Widget Bundle objects available for current user. Widget Bundle represents a group(bundle) of widgets. Widgets are grouped into bundle by type or use case.  You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details. 

Available for any authorized user. 
</dd>
</dl>
</dd>
</dl>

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

client.widgets_bundle_controller.get_widgets_bundles(
    widgets_bundle_ids=[
        "widgetsBundleIds"
    ],
    page_size=1,
    page=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page_size:** `int` — Maximum amount of entities in a one page
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Sequence number of page starting from 0
    
</dd>
</dl>

<dl>
<dd>

**widgets_bundle_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — A list of widgets bundle ids, separated by comma ','
    
</dd>
</dl>

<dl>
<dd>

**text_search:** `typing.Optional[str]` — The case insensitive 'substring' filter based on the widget bundle title.
    
</dd>
</dl>

<dl>
<dd>

**sort_property:** `typing.Optional[GetWidgetsBundlesRequestSortProperty]` — Property of entity to sort by
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[GetWidgetsBundlesRequestSortOrder]` — Sort order. ASC (ASCENDING) or DESC (DESCENDING)
    
</dd>
</dl>

<dl>
<dd>

**tenant_only:** `typing.Optional[bool]` — Optional boolean parameter to include only tenant-level bundles without system
    
</dd>
</dl>

<dl>
<dd>

**full_search:** `typing.Optional[bool]` — Optional boolean parameter indicating extended search of widget bundles by description and by name / description of related widget types
    
</dd>
</dl>

<dl>
<dd>

**scada_first:** `typing.Optional[bool]` — Optional boolean parameter indicating whether to fetch widgets bundles with SCADA symbols first. Works only when fullSearch parameter is enabled
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.widgets_bundle_controller.<a href="src/fern/widgets_bundle_controller/client.py#L293-L335">get_widgets_bundle_by_id</a>(...) -> WidgetsBundle</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the Widget Bundle based on the provided Widget Bundle Id. Widget Bundle represents a group(bundle) of widgets. Widgets are grouped into bundle by type or use case. 

Available for any authorized user. 
</dd>
</dl>
</dd>
</dl>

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

client.widgets_bundle_controller.get_widgets_bundle_by_id(
    widgets_bundle_id="widgetsBundleId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**widgets_bundle_id:** `str` — A string value representing the widget bundle id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**inline_images:** `typing.Optional[bool]` — Inline images as a data URL (Base64)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.widgets_bundle_controller.<a href="src/fern/widgets_bundle_controller/client.py#L337-L369">delete_widgets_bundle</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the widget bundle. Referencing non-existing Widget Bundle Id will cause an error.

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.widgets_bundle_controller.delete_widgets_bundle(
    widgets_bundle_id="widgetsBundleId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**widgets_bundle_id:** `str` — A string value representing the widget bundle id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## widget-type-controller
<details><summary><code>client.widget_type_controller.<a href="src/fern/widget_type_controller/client.py#L49-L102">get_widget_type_by_bundle_alias_and_type_alias</a>(...) -> WidgetType</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the Widget Type by FQN. Widget Type represents the template for widget creation. Widget Type and Widget are similar to class and object in OOP theory.

Available for any authorized user. 
</dd>
</dl>
</dd>
</dl>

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

client.widget_type_controller.get_widget_type_by_bundle_alias_and_type_alias(
    is_system=True,
    bundle_alias="bundleAlias",
    alias="alias",
    fqn="fqn",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**is_system:** `bool` — System or Tenant
    
</dd>
</dl>

<dl>
<dd>

**bundle_alias:** `str` — Widget Bundle alias
    
</dd>
</dl>

<dl>
<dd>

**alias:** `str` — Widget Type alias
    
</dd>
</dl>

<dl>
<dd>

**fqn:** `str` — Widget Type fqn
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.widget_type_controller.<a href="src/fern/widget_type_controller/client.py#L104-L206">save_widget_type</a>(...) -> WidgetTypeDetails</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create or update the Widget Type. Widget Type represents the template for widget creation. Widget Type and Widget are similar to class and object in OOP theory. When creating the Widget Type, platform generates Widget Type Id as [time-based UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier#Version_1_(date-time_and_MAC_address)). The newly created Widget Type Id will be present in the response. Specify existing Widget Type id to update the Widget Type. Referencing non-existing Widget Type Id will cause 'Not Found' error.

Widget Type fqn is unique in the scope of System or Tenant. Special Tenant Id '13814000-1dd2-11b2-8080-808080808080' is automatically used if the create request is sent by user with 'SYS_ADMIN' authority.Remove 'id', 'tenantId' rom the request body example (below) to create new Widget Type entity.

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.widget_type_controller.save_widget_type()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `WidgetTypeDetails` 
    
</dd>
</dl>

<dl>
<dd>

**update_existing_by_fqn:** `typing.Optional[bool]` — Optional boolean parameter indicating whether to update existing widget type by FQN if present instead of creating new one
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.widget_type_controller.<a href="src/fern/widget_type_controller/client.py#L208-L316">get_bundle_widget_types</a>(...) -> GetBundleWidgetTypesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an array of Widget Type objects that belong to specified Widget Bundle.Widget Type represents the template for widget creation. Widget Type and Widget are similar to class and object in OOP theory. 

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.widget_type_controller.get_bundle_widget_types(
    widgets_bundle_id="widgetsBundleId",
    page_size=1,
    page=1,
    is_system=True,
    bundle_alias="bundleAlias",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**widgets_bundle_id:** `str` — Widget Bundle Id
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `int` — Maximum amount of entities in a one page
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Sequence number of page starting from 0
    
</dd>
</dl>

<dl>
<dd>

**is_system:** `bool` — System or Tenant
    
</dd>
</dl>

<dl>
<dd>

**bundle_alias:** `str` — Widget Bundle alias
    
</dd>
</dl>

<dl>
<dd>

**text_search:** `typing.Optional[str]` — The case insensitive 'substring' filter based on the widget type name.
    
</dd>
</dl>

<dl>
<dd>

**sort_property:** `typing.Optional[GetBundleWidgetTypesRequestSortProperty]` — Property of entity to sort by
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[GetBundleWidgetTypesRequestSortOrder]` — Sort order. ASC (ASCENDING) or DESC (DESCENDING)
    
</dd>
</dl>

<dl>
<dd>

**tenant_only:** `typing.Optional[bool]` — Optional boolean parameter indicating whether only tenant widget types should be returned
    
</dd>
</dl>

<dl>
<dd>

**full_search:** `typing.Optional[bool]` — Optional boolean parameter indicating whether search widgets by description not only by name
    
</dd>
</dl>

<dl>
<dd>

**deprecated_filter:** `typing.Optional[GetBundleWidgetTypesRequestDeprecatedFilter]` — Optional string parameter indicating whether to include deprecated widgets
    
</dd>
</dl>

<dl>
<dd>

**widget_type_list:** `typing.Optional[typing.Union[GetBundleWidgetTypesRequestWidgetTypeListItem, typing.Sequence[GetBundleWidgetTypesRequestWidgetTypeListItem]]]` — A list of string values separated by comma ',' representing one of the widget type value
    
</dd>
</dl>

<dl>
<dd>

**scada_first:** `typing.Optional[bool]` — Optional boolean parameter indicating whether to fetch SCADA symbol widgets first
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.widget_type_controller.<a href="src/fern/widget_type_controller/client.py#L318-L416">get_bundle_widget_types_infos</a>(...) -> GetBundleWidgetTypesInfosResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the Widget Type Info objects based on the provided parameters. Widget Type Info is a lightweight object that represents Widget Type but does not contain the heavyweight widget descriptor JSON

Available for any authorized user. 
</dd>
</dl>
</dd>
</dl>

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

client.widget_type_controller.get_bundle_widget_types_infos(
    widgets_bundle_id="widgetsBundleId",
    page_size=1,
    page=1,
    is_system=True,
    bundle_alias="bundleAlias",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**widgets_bundle_id:** `str` — Widget Bundle Id
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `int` — Maximum amount of entities in a one page
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Sequence number of page starting from 0
    
</dd>
</dl>

<dl>
<dd>

**is_system:** `bool` — System or Tenant
    
</dd>
</dl>

<dl>
<dd>

**bundle_alias:** `str` — Widget Bundle alias
    
</dd>
</dl>

<dl>
<dd>

**text_search:** `typing.Optional[str]` — The case insensitive 'substring' filter based on the widget type name.
    
</dd>
</dl>

<dl>
<dd>

**sort_property:** `typing.Optional[GetBundleWidgetTypesInfosRequestSortProperty]` — Property of entity to sort by
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[GetBundleWidgetTypesInfosRequestSortOrder]` — Sort order. ASC (ASCENDING) or DESC (DESCENDING)
    
</dd>
</dl>

<dl>
<dd>

**full_search:** `typing.Optional[bool]` — Optional boolean parameter indicating whether search widgets by description not only by name
    
</dd>
</dl>

<dl>
<dd>

**deprecated_filter:** `typing.Optional[GetBundleWidgetTypesInfosRequestDeprecatedFilter]` — Optional string parameter indicating whether to include deprecated widgets
    
</dd>
</dl>

<dl>
<dd>

**widget_type_list:** `typing.Optional[typing.Union[GetBundleWidgetTypesInfosRequestWidgetTypeListItem, typing.Sequence[GetBundleWidgetTypesInfosRequestWidgetTypeListItem]]]` — A list of string values separated by comma ',' representing one of the widget type value
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.widget_type_controller.<a href="src/fern/widget_type_controller/client.py#L418-L474">get_bundle_widget_types_details</a>(...) -> typing.List[WidgetTypeDetails]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an array of Widget Type Details objects that belong to specified Widget Bundle.Widget Type Details extend Widget Type and add image and description properties. Those properties are useful to edit the Widget Type but they are not required for Dashboard rendering.  

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.widget_type_controller.get_bundle_widget_types_details(
    widgets_bundle_id="widgetsBundleId",
    is_system=True,
    bundle_alias="bundleAlias",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**widgets_bundle_id:** `str` — Widget Bundle Id
    
</dd>
</dl>

<dl>
<dd>

**is_system:** `bool` — System or Tenant
    
</dd>
</dl>

<dl>
<dd>

**bundle_alias:** `str` — Widget Bundle alias
    
</dd>
</dl>

<dl>
<dd>

**include_resources:** `typing.Optional[bool]` — Export used resources and replace resource links with resource metadata
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.widget_type_controller.<a href="src/fern/widget_type_controller/client.py#L476-L509">get_widget_type_info_by_id</a>(...) -> WidgetTypeInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the Widget Type Info based on the provided Widget Type Id. Widget Type Details extend Widget Type and add image and description properties. Those properties are useful to edit the Widget Type but they are not required for Dashboard rendering. 

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.widget_type_controller.get_widget_type_info_by_id(
    widget_type_id="widgetTypeId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**widget_type_id:** `str` — A string value representing the widget type id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.widget_type_controller.<a href="src/fern/widget_type_controller/client.py#L511-L546">get_bundle_widget_type_fqns</a>(...) -> typing.List[str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an array of Widget Type fqns that belong to specified Widget Bundle.

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.widget_type_controller.get_bundle_widget_type_fqns(
    widgets_bundle_id="widgetsBundleId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**widgets_bundle_id:** `str` — Widget Bundle Id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.widget_type_controller.<a href="src/fern/widget_type_controller/client.py#L548-L590">get_widget_type_by_id</a>(...) -> WidgetTypeDetails</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the Widget Type Details based on the provided Widget Type Id. Widget Type Details extend Widget Type and add image and description properties. Those properties are useful to edit the Widget Type but they are not required for Dashboard rendering. 

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.widget_type_controller.get_widget_type_by_id(
    widget_type_id="widgetTypeId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**widget_type_id:** `str` — A string value representing the widget type id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**include_resources:** `typing.Optional[bool]` — Export used resources and replace resource links with resource metadata
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.widget_type_controller.<a href="src/fern/widget_type_controller/client.py#L592-L624">delete_widget_type</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the  Widget Type. Referencing non-existing Widget Type Id will cause an error.

Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.widget_type_controller.delete_widget_type(
    widget_type_id="widgetTypeId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**widget_type_id:** `str` — A string value representing the widget type id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## dashboard-controller
<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L45-L73">get_tenant_home_dashboard_info</a>() -> HomeDashboardInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the home dashboard info object that is configured as 'homeDashboardId' parameter in the 'additionalInfo' of the corresponding tenant. 

Available for users with 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.get_tenant_home_dashboard_info()

```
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

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L75-L114">set_tenant_home_dashboard_info</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the home dashboard assignment for the current tenant. 

Available for users with 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.set_tenant_home_dashboard_info()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `HomeDashboardInfo` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L116-L151">assign_dashboard_to_edge</a>(...) -> Dashboard</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates assignment of an existing dashboard to an instance of The Edge. Assignment works in async way - first, notification event pushed to edge service queue on platform. Second, remote edge service will receive a copy of assignment dashboard (Edge will receive this instantly, if it's currently connected, or once it's going to be connected to platform). Third, once dashboard will be delivered to edge service, it's going to be available for usage on remote edge instance.

Available for users with 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.assign_dashboard_to_edge(
    edge_id="edgeId",
    dashboard_id="dashboardId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**edge_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**dashboard_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L153-L190">unassign_dashboard_from_edge</a>(...) -> Dashboard</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Clears assignment of the dashboard to the edge. Unassignment works in async way - first, 'unassign' notification event pushed to edge queue on platform. Second, remote edge service will receive an 'unassign' command to remove dashboard (Edge will receive this instantly, if it's currently connected, or once it's going to be connected to platform). Third, once 'unassign' command will be delivered to edge service, it's going to remove dashboard locally.

Available for users with 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.unassign_dashboard_from_edge(
    edge_id="edgeId",
    dashboard_id="dashboardId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**edge_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**dashboard_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L192-L287">save_dashboard</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create or update the Dashboard. When creating dashboard, platform generates Dashboard Id as [time-based UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier#Version_1_(date-time_and_MAC_address)). The newly created Dashboard id will be present in the response. Specify existing Dashboard id to update the dashboard. Referencing non-existing dashboard Id will cause 'Not Found' error. Remove 'id', 'tenantId' and optionally 'customerId' from the request body example (below) to create new Dashboard entity. 

Available for users with 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.save_dashboard(
    title="title",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `Dashboard` 
    
</dd>
</dl>

<dl>
<dd>

**accept_encoding:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L289-L331">update_dashboard_customers</a>(...) -> Dashboard</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the list of Customers that this Dashboard is assigned to. Removes previous assignments to customers that are not in the provided list. Returns the Dashboard object. 

Available for users with 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.update_dashboard_customers(
    dashboard_id="dashboardId",
    request=[
        "string"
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

**dashboard_id:** `str` — A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[str]` — JSON array with the list of customer ids, or empty to remove all customers
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L333-L375">remove_dashboard_customers</a>(...) -> Dashboard</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes the list of Customers from the existing list of assignments for the Dashboard. Keeps other assignments to customers that are not in the provided list. Returns the Dashboard object.

Available for users with 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.remove_dashboard_customers(
    dashboard_id="dashboardId",
    request=[
        "string"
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

**dashboard_id:** `str` — A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[str]` — JSON array with the list of customer ids
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L377-L419">add_dashboard_customers</a>(...) -> Dashboard</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds the list of Customers to the existing list of assignments for the Dashboard. Keeps previous assignments to customers that are not in the provided list. Returns the Dashboard object.

Available for users with 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.add_dashboard_customers(
    dashboard_id="dashboardId",
    request=[
        "string"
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

**dashboard_id:** `str` — A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[str]` — JSON array with the list of customer ids
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L421-L460">assign_dashboard_to_customer</a>(...) -> Dashboard</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Assign the Dashboard to specified Customer or do nothing if the Dashboard is already assigned to that Customer. Returns the Dashboard object.

Available for users with 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.assign_dashboard_to_customer(
    customer_id="customerId",
    dashboard_id="dashboardId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**customer_id:** `str` — A string value representing the customer id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**dashboard_id:** `str` — A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L462-L501">unassign_dashboard_from_customer</a>(...) -> Dashboard</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Unassign the Dashboard from specified Customer or do nothing if the Dashboard is already assigned to that Customer. Returns the Dashboard object.

Available for users with 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.unassign_dashboard_from_customer(
    customer_id="customerId",
    dashboard_id="dashboardId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**customer_id:** `str` — A string value representing the customer id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**dashboard_id:** `str` — A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L503-L536">assign_dashboard_to_public_customer</a>(...) -> Dashboard</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Assigns the dashboard to a special, auto-generated 'Public' Customer. Once assigned, unauthenticated users may browse the dashboard. This method is useful if you like to embed the dashboard on public web pages to be available for users that are not logged in. Be aware that making the dashboard public does not mean that it automatically makes all devices and assets you use in the dashboard to be public.Use [assign Asset to Public Customer](#!/asset-controller/assignAssetToPublicCustomerUsingPOST) and [assign Device to Public Customer](#!/device-controller/assignDeviceToPublicCustomerUsingPOST) for this purpose. Returns the Dashboard object.

Available for users with 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.assign_dashboard_to_public_customer(
    dashboard_id="dashboardId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dashboard_id:** `str` — A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L538-L573">unassign_dashboard_from_public_customer</a>(...) -> Dashboard</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Unassigns the dashboard from a special, auto-generated 'Public' Customer. Once unassigned, unauthenticated users may no longer browse the dashboard. Returns the Dashboard object.

Available for users with 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.unassign_dashboard_from_public_customer(
    dashboard_id="dashboardId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dashboard_id:** `str` — A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L575-L641">get_tenant_dashboards</a>(...) -> PageDataDashboardInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a page of dashboard info objects owned by tenant. The Dashboard Info object contains lightweight information about the dashboard (e.g. title, image, assigned customers) but does not contain the heavyweight configuration JSON. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details. 

Available for users with 'SYS_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.get_tenant_dashboards(
    tenant_id="tenantId",
    page_size=1,
    page=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tenant_id:** `str` — A string value representing the tenant id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `int` — Maximum amount of entities in a one page
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Sequence number of page starting from 0
    
</dd>
</dl>

<dl>
<dd>

**text_search:** `typing.Optional[str]` — The case insensitive 'substring' filter based on the dashboard title.
    
</dd>
</dl>

<dl>
<dd>

**sort_property:** `typing.Optional[GetTenantDashboardsRequestSortProperty]` — Property of entity to sort by
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[GetTenantDashboardsRequestSortOrder]` — Sort order. ASC (ASCENDING) or DESC (DESCENDING)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L643-L708">get_tenant_dashboards1</a>(...) -> PageDataDashboardInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a page of dashboard info objects owned by the tenant of a current user. The Dashboard Info object contains lightweight information about the dashboard (e.g. title, image, assigned customers) but does not contain the heavyweight configuration JSON. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details. 

Available for users with 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.get_tenant_dashboards1(
    page_size=1,
    page=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page_size:** `int` — Maximum amount of entities in a one page
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Sequence number of page starting from 0
    
</dd>
</dl>

<dl>
<dd>

**mobile:** `typing.Optional[bool]` — Exclude dashboards that are hidden for mobile
    
</dd>
</dl>

<dl>
<dd>

**text_search:** `typing.Optional[str]` — The case insensitive 'substring' filter based on the dashboard title.
    
</dd>
</dl>

<dl>
<dd>

**sort_property:** `typing.Optional[GetTenantDashboards1RequestSortProperty]` — Property of entity to sort by
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[GetTenantDashboards1RequestSortOrder]` — Sort order. ASC (ASCENDING) or DESC (DESCENDING)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L710-L776">get_edge_dashboards</a>(...) -> PageDataDashboardInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a page of dashboard info objects assigned to the specified edge. The Dashboard Info object contains lightweight information about the dashboard (e.g. title, image, assigned customers) but does not contain the heavyweight configuration JSON. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details. 

Available for users with 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.get_edge_dashboards(
    edge_id="edgeId",
    page_size=1,
    page=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**edge_id:** `str` — A string value representing the edge id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `int` — Maximum amount of entities in a one page
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Sequence number of page starting from 0
    
</dd>
</dl>

<dl>
<dd>

**text_search:** `typing.Optional[str]` — The case insensitive 'substring' filter based on the dashboard title.
    
</dd>
</dl>

<dl>
<dd>

**sort_property:** `typing.Optional[GetEdgeDashboardsRequestSortProperty]` — Property of entity to sort by
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[GetEdgeDashboardsRequestSortOrder]` — Sort order. ASC (ASCENDING) or DESC (DESCENDING)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L778-L814">get_dashboards_by_ids</a>(...) -> typing.List[DashboardInfo]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a list of DashboardInfo objects based on the provided ids. 

Available for users with 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.get_dashboards_by_ids(
    dashboard_ids=[
        "dashboardIds"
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

**dashboard_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — A list of dashboard ids, separated by comma ','
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L816-L863">get_dashboard_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the dashboard based on 'dashboardId' parameter. The Dashboard object is a heavyweight object that contains information about the dashboard (e.g. title, image, assigned customers) and also configuration JSON (e.g. layouts, widgets, entity aliases).

Available for users with 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.get_dashboard_by_id(
    dashboard_id="dashboardId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dashboard_id:** `str` — A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**include_resources:** `typing.Optional[bool]` — Export used resources and replace resource links with resource metadata
    
</dd>
</dl>

<dl>
<dd>

**accept_encoding:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L865-L895">delete_dashboard</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the Dashboard.

Available for users with 'TENANT_ADMIN' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.delete_dashboard(
    dashboard_id="dashboardId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dashboard_id:** `str` — A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L897-L921">get_server_time</a>() -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the server time (milliseconds since January 1, 1970 UTC). Used to adjust view of the dashboards according to the difference between browser and server time.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.get_server_time()

```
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

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L923-L947">get_max_datapoints_limit</a>() -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the maximum number of data points that dashboard may request from the server per in a single subscription command. This value impacts the time window behavior. It impacts 'Max values' parameter in case user selects 'None' as 'Data aggregation function'. It also impacts the 'Grouping interval' in case of any other 'Data aggregation function' is selected. The actual value of the limit is configurable in the system configuration file.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.get_max_datapoints_limit()

```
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

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L949-L980">get_dashboard_info_by_id</a>(...) -> DashboardInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the information about the dashboard based on 'dashboardId' parameter. The Dashboard Info object contains lightweight information about the dashboard (e.g. title, image, assigned customers) but does not contain the heavyweight configuration JSON.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.get_dashboard_info_by_id(
    dashboard_id="dashboardId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dashboard_id:** `str` — A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L982-L1013">get_home_dashboard</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the home dashboard object that is configured as 'homeDashboardId' parameter in the 'additionalInfo' of the User. If 'homeDashboardId' parameter is not set on the User level and the User has authority 'CUSTOMER_USER', check the same parameter for the corresponding Customer. If 'homeDashboardId' parameter is not set on the User and Customer levels then checks the same parameter for the Tenant that owns the user. The Dashboard object is a heavyweight object that contains information about the dashboard (e.g. title, image, assigned customers) and also configuration JSON (e.g. layouts, widgets, entity aliases).

Available for users with 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.get_home_dashboard()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**accept_encoding:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L1015-L1041">get_home_dashboard_info</a>() -> HomeDashboardInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the home dashboard info object that is configured as 'homeDashboardId' parameter in the 'additionalInfo' of the User. If 'homeDashboardId' parameter is not set on the User level and the User has authority 'CUSTOMER_USER', check the same parameter for the corresponding Customer. If 'homeDashboardId' parameter is not set on the User and Customer levels then checks the same parameter for the Tenant that owns the user. 

Available for users with 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.get_home_dashboard_info()

```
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

<details><summary><code>client.dashboard_controller.<a href="src/fern/dashboard_controller/client.py#L1043-L1114">get_customer_dashboards</a>(...) -> PageDataDashboardInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a page of dashboard info objects owned by the specified customer. The Dashboard Info object contains lightweight information about the dashboard (e.g. title, image, assigned customers) but does not contain the heavyweight configuration JSON. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details. 

Available for users with 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.
</dd>
</dl>
</dd>
</dl>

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

client.dashboard_controller.get_customer_dashboards(
    customer_id="customerId",
    page_size=1,
    page=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**customer_id:** `str` — A string value representing the customer id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `int` — Maximum amount of entities in a one page
    
</dd>
</dl>

<dl>
<dd>

**page:** `int` — Sequence number of page starting from 0
    
</dd>
</dl>

<dl>
<dd>

**mobile:** `typing.Optional[bool]` — Exclude dashboards that are hidden for mobile
    
</dd>
</dl>

<dl>
<dd>

**text_search:** `typing.Optional[str]` — The case insensitive 'substring' filter based on the dashboard title.
    
</dd>
</dl>

<dl>
<dd>

**sort_property:** `typing.Optional[GetCustomerDashboardsRequestSortProperty]` — Property of entity to sort by
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[GetCustomerDashboardsRequestSortOrder]` — Sort order. ASC (ASCENDING) or DESC (DESCENDING)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ui-settings-controller
<details><summary><code>client.ui_settings_controller.<a href="src/fern/ui_settings_controller/client.py#L25-L49">get_help_base_url</a>() -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get UI help base url used to fetch help assets. The actual value of the base url is configurable in the system configuration file.
</dd>
</dl>
</dd>
</dl>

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

client.ui_settings_controller.get_help_base_url()

```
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

