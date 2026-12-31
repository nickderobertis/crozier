# Reference
## Resources
<details><summary><code>client.resources.<a href="src/fern/resources/client.py#L44-L87">resources_read_api_list_dataspaces</a>(...) -> typing.List[ResourcesReadApiListDataspacesResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List the dataspaces available in a server. Output can be paginated.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.resources.resources_read_api_list_dataspaces()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**skip:** `typing.Optional[float]` — ODATA Pagination: Index of first item returned. [0..100000]
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[float]` — ODATA Pagination: Maximum number of items returned. [1..10000]
    
</dd>
</dl>

<dl>
<dd>

**store_last_write_filter:** `typing.Optional[datetime.datetime]` — If present, only the object modified after given date will be listed.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.resources.<a href="src/fern/resources/client.py#L89-L158">resources_read_api_graph_resources</a>(...) -> typing.List[ResourcesReadApiGraphResourcesResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a graph for all resources in a dataspaces.
    Output can be paginated and filtered by types, content, last update time.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.resources.resources_read_api_graph_resources(
    dataspace_id="demo/Volve",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dataspace_id:** `str` — Name of dataspace
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[float]` — ODATA Pagination: Index of first item returned. [0..100000]
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[float]` — ODATA Pagination: Maximum number of items returned. [1..10000]
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — ODATA filter using XPath syntax
    
</dd>
</dl>

<dl>
<dd>

**store_last_write_filter:** `typing.Optional[datetime.datetime]` — If present, only the object modified after given date will be listed.
    
</dd>
</dl>

<dl>
<dd>

**data_object_types:** `typing.Optional[str]` — If present, only objects with given types will be listed. Provided as comma separated list.
    
</dd>
</dl>

<dl>
<dd>

**count_objects:** `typing.Optional[bool]` — If true, the source and target count will be computed for each resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.resources.<a href="src/fern/resources/client.py#L160-L259">resources_read_api_graph_sources</a>(...) -> typing.List[ResourcesReadApiGraphSourcesResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Graph all resources referencing a given resource.
    Referencing can be recursive with a depth greater than 1.
    Includes the relationships between the resources.
    Output can be paginated and filtered by content, types and last update time.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.resources.resources_read_api_graph_sources(
    dataspace_id="demo/Volve",
    data_object_type="resqml20.obj_ContinuousProperty",
    guid="1615d8d2-2a2d-482c-885e-14225b89e90c",
    include_secondary_targets=False,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dataspace_id:** `str` — Name of dataspace
    
</dd>
</dl>

<dl>
<dd>

**data_object_type:** `str` — Energistics type of the object
    
</dd>
</dl>

<dl>
<dd>

**guid:** `str` — Unique Id of the object
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` — Optional version of the object
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[float]` — ODATA Pagination: Index of first item returned. [0..100000]
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[float]` — ODATA Pagination: Maximum number of items returned. [1..10000]
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — ODATA filter using XPath syntax
    
</dd>
</dl>

<dl>
<dd>

**store_last_write_filter:** `typing.Optional[datetime.datetime]` — If present, only the object modified after given date will be listed.
    
</dd>
</dl>

<dl>
<dd>

**data_object_types:** `typing.Optional[str]` — If present, only objects with given types will be listed. Provided as comma separated list.
    
</dd>
</dl>

<dl>
<dd>

**depth:** `typing.Optional[float]` — If present, indicate the number of recursive levels when looking for relations
    
</dd>
</dl>

<dl>
<dd>

**include_secondary_targets:** `typing.Optional[bool]` — If present, indicate that secondary targets should be included in the response
    
</dd>
</dl>

<dl>
<dd>

**count_objects:** `typing.Optional[bool]` — If true, the source and target count will be computed for each resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.resources.<a href="src/fern/resources/client.py#L261-L360">resources_read_api_graph_targets</a>(...) -> typing.List[ResourcesReadApiGraphTargetsResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Graph all resources referenced by a given resource.
    Referencing can be recursive with a depth greater than 1.
    Includes the relationships between the resources.
    Output can be paginated and filtered by content, types and last update time.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.resources.resources_read_api_graph_targets(
    dataspace_id="demo/Volve",
    data_object_type="resqml20.obj_ContinuousProperty",
    guid="1615d8d2-2a2d-482c-885e-14225b89e90c",
    include_secondary_sources=False,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dataspace_id:** `str` — Name of dataspace
    
</dd>
</dl>

<dl>
<dd>

**data_object_type:** `str` — Energistics type of the object
    
</dd>
</dl>

<dl>
<dd>

**guid:** `str` — Unique Id of the object
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` — Optional version of the object
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[float]` — ODATA Pagination: Index of first item returned. [0..100000]
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[float]` — ODATA Pagination: Maximum number of items returned. [1..10000]
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — ODATA filter using XPath syntax
    
</dd>
</dl>

<dl>
<dd>

**store_last_write_filter:** `typing.Optional[datetime.datetime]` — If present, only the object modified after given date will be listed.
    
</dd>
</dl>

<dl>
<dd>

**data_object_types:** `typing.Optional[str]` — If present, only objects with given types will be listed. Provided as comma separated list.
    
</dd>
</dl>

<dl>
<dd>

**depth:** `typing.Optional[float]` — If present, indicate the number of recursive levels when looking for relations
    
</dd>
</dl>

<dl>
<dd>

**include_secondary_sources:** `typing.Optional[bool]` — If present, indicate that secondary sources should be included in the response
    
</dd>
</dl>

<dl>
<dd>

**count_objects:** `typing.Optional[bool]` — If true, the source and target count will be computed for each resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.resources.<a href="src/fern/resources/client.py#L362-L396">resources_read_api_get_dataspace_info</a>(...) -> DataspaceDto</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all information bout explicit dataspace.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.resources.resources_read_api_get_dataspace_info(
    dataspace_id="demo/Volve",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dataspace_id:** `str` — Name of dataspace
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.resources.<a href="src/fern/resources/client.py#L398-L430">resources_read_api_lock_dataspace</a>(...) -> bool</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Set a dataspace read-only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.resources.resources_read_api_lock_dataspace(
    dataspace_id="demo/Volve",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dataspace_id:** `str` — Name of dataspace
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.resources.<a href="src/fern/resources/client.py#L432-L464">resources_read_api_unlock_dataspace</a>(...) -> bool</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Set a dataspace read-write.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.resources.resources_read_api_unlock_dataspace(
    dataspace_id="demo/Volve",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dataspace_id:** `str` — Name of dataspace
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.resources.<a href="src/fern/resources/client.py#L466-L511">resources_read_api_list_types</a>(...) -> typing.List[ResourcesReadApiListTypesResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List the types present in the dataspace, and the number of items for each type.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.resources.resources_read_api_list_types(
    dataspace_id="demo/Volve",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dataspace_id:** `str` — Name of dataspace
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[float]` — ODATA Pagination: Index of first item returned. [0..100000]
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[float]` — ODATA Pagination: Maximum number of items returned. [1..10000]
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.resources.<a href="src/fern/resources/client.py#L513-L582">resources_read_api_list_resources</a>(...) -> typing.List[ResourcesReadApiListResourcesResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all resources in a dataspaces.
    Output can be paginated and filtered by types, content, last update time.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.resources.resources_read_api_list_resources(
    dataspace_id="demo/Volve",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dataspace_id:** `str` — Name of dataspace
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[float]` — ODATA Pagination: Index of first item returned. [0..100000]
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[float]` — ODATA Pagination: Maximum number of items returned. [1..10000]
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — ODATA filter using XPath syntax
    
</dd>
</dl>

<dl>
<dd>

**store_last_write_filter:** `typing.Optional[datetime.datetime]` — If present, only the object modified after given date will be listed.
    
</dd>
</dl>

<dl>
<dd>

**data_object_types:** `typing.Optional[str]` — If present, only objects with given types will be listed. Provided as comma separated list.
    
</dd>
</dl>

<dl>
<dd>

**count_objects:** `typing.Optional[bool]` — If true, the source and target count will be computed for each resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.resources.<a href="src/fern/resources/client.py#L584-L654">resources_read_api_list_resources_by_types</a>(...) -> typing.List[ResourcesReadApiListResourcesByTypesResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all resources of a given type inside a dataspace.
    Output can be paginated and filtered by content, last update time.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.resources.resources_read_api_list_resources_by_types(
    dataspace_id="demo/Volve",
    data_object_type="resqml20.obj_ContinuousProperty",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dataspace_id:** `str` — Name of dataspace
    
</dd>
</dl>

<dl>
<dd>

**data_object_type:** `str` — Energistics type of the object
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[float]` — ODATA Pagination: Index of first item returned. [0..100000]
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[float]` — ODATA Pagination: Maximum number of items returned. [1..10000]
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — ODATA filter using XPath syntax
    
</dd>
</dl>

<dl>
<dd>

**store_last_write_filter:** `typing.Optional[datetime.datetime]` — If present, only the object modified after given date will be listed.
    
</dd>
</dl>

<dl>
<dd>

**count_objects:** `typing.Optional[bool]` — If true, the source and target count will be computed for each resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.resources.<a href="src/fern/resources/client.py#L656-L731">objects_read_api_get_data_object</a>(...) -> typing.List[ObjectsReadApiGetDataObjectResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the actual content of a data object formatted as xml or json.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.resources.objects_read_api_get_data_object(
    dataspace_id="demo/Volve",
    data_object_type="resqml20.obj_ContinuousProperty",
    guid="1615d8d2-2a2d-482c-885e-14225b89e90c",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dataspace_id:** `str` — Name of dataspace
    
</dd>
</dl>

<dl>
<dd>

**data_object_type:** `str` — Energistics type of the object
    
</dd>
</dl>

<dl>
<dd>

**guid:** `str` — Unique Id of the object
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` — Optional version of the object
    
</dd>
</dl>

<dl>
<dd>

**format:** `typing.Optional[ObjectsReadApiGetDataObjectRequestFormat]` — Expected return format
    
</dd>
</dl>

<dl>
<dd>

**array_metadata:** `typing.Optional[bool]` — If true, includes the content of referenced objects and includes the metadata of arrays such as size and type
    
</dd>
</dl>

<dl>
<dd>

**array_values:** `typing.Optional[bool]` — If true, includes the content of referenced objects and the content of array values
    
</dd>
</dl>

<dl>
<dd>

**referenced_content:** `typing.Optional[bool]` — If true, includes the content of referenced objects
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.resources.<a href="src/fern/resources/client.py#L733-L784">data_array_read_api_get_object_arrays</a>(...) -> typing.List[DataArrayReadApiGetObjectArraysResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the description of a all the arrays (Type and dimensions) referenced by a data object.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.resources.data_array_read_api_get_object_arrays(
    dataspace_id="demo/Volve",
    data_object_type="resqml20.obj_ContinuousProperty",
    guid="1615d8d2-2a2d-482c-885e-14225b89e90c",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dataspace_id:** `str` — Name of dataspace
    
</dd>
</dl>

<dl>
<dd>

**data_object_type:** `str` — Energistics type of the object
    
</dd>
</dl>

<dl>
<dd>

**guid:** `str` — Unique Id of the object
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` — Optional version of the object
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.resources.<a href="src/fern/resources/client.py#L786-L863">data_array_read_api_get_array</a>(...) -> DataArrayReadApiGetArrayResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

For large arrays, it is recommended to use starts and counts and get array by slices. 
      Note that starts and counts need to be used together or not at all.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.resources.data_array_read_api_get_array(
    dataspace_id="demo/Volve",
    data_object_type="eml20.obj_EpcExternalPartReference",
    guid="53395ada-6f93-4bac-b506-d45997ded2a2",
    path_in_resource="/RESQML/a3f31b20-c93a-4682-8f6c-71be087202a4/points_patch0",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dataspace_id:** `str` — Name of dataspace
    
</dd>
</dl>

<dl>
<dd>

**data_object_type:** `str` — Energistics type of the object
    
</dd>
</dl>

<dl>
<dd>

**guid:** `str` — Unique Id of the object
    
</dd>
</dl>

<dl>
<dd>

**path_in_resource:** `str` — Identifier of the array inside the container.
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` — Optional version of the object
    
</dd>
</dl>

<dl>
<dd>

**starts:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` — When selecting a subarray, start of the slice in each dimension
    
</dd>
</dl>

<dl>
<dd>

**counts:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` — When selecting a subarray, number of items in each dimension
    
</dd>
</dl>

<dl>
<dd>

**format:** `typing.Optional[DataArrayReadApiGetArrayRequestFormat]` — Representation of the array: JSON(default) or base64
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.resources.<a href="src/fern/resources/client.py#L865-L921">data_array_read_api_get_array_meta_data</a>(...) -> DataArrayReadApiGetArrayMetaDataResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns type and dimension of the array.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.resources.data_array_read_api_get_array_meta_data(
    dataspace_id="demo/Volve",
    data_object_type="eml20.obj_EpcExternalPartReference",
    guid="53395ada-6f93-4bac-b506-d45997ded2a2",
    path_in_resource="/RESQML/a3f31b20-c93a-4682-8f6c-71be087202a4/points_patch0",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dataspace_id:** `str` — Name of dataspace
    
</dd>
</dl>

<dl>
<dd>

**data_object_type:** `str` — Energistics type of the object
    
</dd>
</dl>

<dl>
<dd>

**guid:** `str` — Unique Id of the object
    
</dd>
</dl>

<dl>
<dd>

**path_in_resource:** `str` — Identifier of the array inside the container.
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` — Optional version of the object
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.resources.<a href="src/fern/resources/client.py#L923-L1021">resources_read_api_list_sources</a>(...) -> typing.List[ResourcesReadApiListSourcesResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all resources referencing a given resource.
    Referencing can be recursive with a depth greater than 1.
    Output can be paginated and filtered by content, types and last update time.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.resources.resources_read_api_list_sources(
    dataspace_id="demo/Volve",
    data_object_type="resqml20.obj_ContinuousProperty",
    guid="1615d8d2-2a2d-482c-885e-14225b89e90c",
    include_secondary_targets=False,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dataspace_id:** `str` — Name of dataspace
    
</dd>
</dl>

<dl>
<dd>

**data_object_type:** `str` — Energistics type of the object
    
</dd>
</dl>

<dl>
<dd>

**guid:** `str` — Unique Id of the object
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` — Optional version of the object
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[float]` — ODATA Pagination: Index of first item returned. [0..100000]
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[float]` — ODATA Pagination: Maximum number of items returned. [1..10000]
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — ODATA filter using XPath syntax
    
</dd>
</dl>

<dl>
<dd>

**store_last_write_filter:** `typing.Optional[datetime.datetime]` — If present, only the object modified after given date will be listed.
    
</dd>
</dl>

<dl>
<dd>

**data_object_types:** `typing.Optional[str]` — If present, only objects with given types will be listed. Provided as comma separated list.
    
</dd>
</dl>

<dl>
<dd>

**depth:** `typing.Optional[float]` — If present, indicate the number of recursive levels when looking for relations
    
</dd>
</dl>

<dl>
<dd>

**include_secondary_targets:** `typing.Optional[bool]` — If present, indicate that secondary targets should be included in the response
    
</dd>
</dl>

<dl>
<dd>

**count_objects:** `typing.Optional[bool]` — If true, the source and target count will be computed for each resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.resources.<a href="src/fern/resources/client.py#L1023-L1121">resources_read_api_list_targets</a>(...) -> typing.List[ResourcesReadApiListTargetsResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all resources referenced by a given resource.
    Referencing can be recursive with a depth greater than 1.
    Output can be paginated and filtered by content, types and last update time.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.resources.resources_read_api_list_targets(
    dataspace_id="demo/Volve",
    data_object_type="resqml20.obj_ContinuousProperty",
    guid="1615d8d2-2a2d-482c-885e-14225b89e90c",
    include_secondary_sources=False,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dataspace_id:** `str` — Name of dataspace
    
</dd>
</dl>

<dl>
<dd>

**data_object_type:** `str` — Energistics type of the object
    
</dd>
</dl>

<dl>
<dd>

**guid:** `str` — Unique Id of the object
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` — Optional version of the object
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[float]` — ODATA Pagination: Index of first item returned. [0..100000]
    
</dd>
</dl>

<dl>
<dd>

**top:** `typing.Optional[float]` — ODATA Pagination: Maximum number of items returned. [1..10000]
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — ODATA filter using XPath syntax
    
</dd>
</dl>

<dl>
<dd>

**store_last_write_filter:** `typing.Optional[datetime.datetime]` — If present, only the object modified after given date will be listed.
    
</dd>
</dl>

<dl>
<dd>

**data_object_types:** `typing.Optional[str]` — If present, only objects with given types will be listed. Provided as comma separated list.
    
</dd>
</dl>

<dl>
<dd>

**depth:** `typing.Optional[float]` — If present, indicate the number of recursive levels when looking for relations
    
</dd>
</dl>

<dl>
<dd>

**include_secondary_sources:** `typing.Optional[bool]` — If present, indicate that secondary sources should be included in the response
    
</dd>
</dl>

<dl>
<dd>

**count_objects:** `typing.Optional[bool]` — If true, the source and target count will be computed for each resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Health
<details><summary><code>client.health.<a href="src/fern/health/client.py#L26-L51">health_api_info</a>() -> HealthApiInfoResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Used by to check server availability. Can be used by orchestrator for services availability
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.health.health_api_info()

```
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

## Manifest
<details><summary><code>client.manifest.<a href="src/fern/manifest/client.py#L32-L108">objects_manifest_api_get_manifest</a>(...) -> typing.List[ObjectsManifestApiGetManifestResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create the OSDU manifest for several resources.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.manifest.objects_manifest_api_get_manifest(
    uris=[
        "eml:///dataspace(\'demo/Volve\')/resqml20.obj_TriangulatedSetRepresentation(a3f31b20-c93a-4682-8f6c-71be087202a4)",
        "eml:///dataspace(\'demo/Volve\')/resqml20.obj_ContinuousProperty(1615d8d2-2a2d-482c-885e-14225b89e90c)"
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

**uris:** `typing.List[str]` — Uris of resources or dataspaces to generate a manifest for.
    
</dd>
</dl>

<dl>
<dd>

**acl:** `typing.Optional[AclDto]` — OSDU access control list information to apply.
    
</dd>
</dl>

<dl>
<dd>

**create_missing_references:** `typing.Optional[bool]` — If true, an entry corresponding to all references not currently present in OSDU storage will be added, else missing references will be added to an error list.
    
</dd>
</dl>

<dl>
<dd>

**file_collection:** `typing.Optional[str]` — When resources also included in file, provide file information to be added to manifest resources.
    
</dd>
</dl>

<dl>
<dd>

**legal:** `typing.Optional[LegaltagsDto]` — OSDU legal information to apply.
    
</dd>
</dl>

<dl>
<dd>

**tags:** `typing.Optional[typing.Dict[str, typing.Any]]` — Additional tags to add to all resources.
    
</dd>
</dl>

<dl>
<dd>

**technical_assurances:** `typing.Optional[typing.List[TechnicalAssuranceDto]]` — Technical Assurance information.
    
</dd>
</dl>

<dl>
<dd>

**type_patterns:** `typing.Optional[typing.List[str]]` — Energistics types to restrict search against when indexing entire dataspaces, accept * and . wildcard.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

