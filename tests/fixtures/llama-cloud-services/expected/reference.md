# Reference
## DataSinks
<details><summary><code>client.data_sinks.<a href="src/fern/data_sinks/client.py#L32-L69">list_data_sinks</a>(...) -> typing.List[DataSink]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List data sinks for a given project.
</dd>
</dl>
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

client.data_sinks.list_data_sinks()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.data_sinks.<a href="src/fern/data_sinks/client.py#L71-L128">create_data_sink</a>(...) -> DataSink</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new data sink.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ConfigurableDataSinkNames

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.data_sinks.create_data_sink(
    name="name",
    sink_type=ConfigurableDataSinkNames.PINECONE,
    component={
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

**request:** `DataSinkCreate` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.data_sinks.<a href="src/fern/data_sinks/client.py#L130-L159">get_data_sink</a>(...) -> DataSink</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a data sink by ID.
</dd>
</dl>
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

client.data_sinks.get_data_sink(
    data_sink_id="data_sink_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data_sink_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.data_sinks.<a href="src/fern/data_sinks/client.py#L161-L209">update_data_sink</a>(...) -> DataSink</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a data sink by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ConfigurableDataSinkNames

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.data_sinks.update_data_sink(
    data_sink_id="data_sink_id",
    sink_type=ConfigurableDataSinkNames.PINECONE,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data_sink_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**sink_type:** `ConfigurableDataSinkNames` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The name of the data sink.
    
</dd>
</dl>

<dl>
<dd>

**component:** `typing.Optional[DataSinkUpdateComponent]` — Component that implements the data sink
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.data_sinks.<a href="src/fern/data_sinks/client.py#L211-L239">delete_data_sink</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a data sink by ID.
</dd>
</dl>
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

client.data_sinks.delete_data_sink(
    data_sink_id="data_sink_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data_sink_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## DataSources
<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L34-L72">list_data_sources</a>(...) -> typing.List[DataSource]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List data sources for a given project.
If project_id is not provided, uses the default project.
</dd>
</dl>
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

client.data_sources.list_data_sources()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L74-L136">create_data_source</a>(...) -> DataSource</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new data source.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ConfigurableDataSourceNames

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.data_sources.create_data_source(
    name="name",
    source_type=ConfigurableDataSourceNames.S3,
    component={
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

**name:** `str` — The name of the data source.
    
</dd>
</dl>

<dl>
<dd>

**source_type:** `ConfigurableDataSourceNames` 
    
</dd>
</dl>

<dl>
<dd>

**component:** `DataSourceCreateComponent` — Component that implements the data source
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**custom_metadata:** `typing.Optional[typing.Dict[str, typing.Optional[DataSourceCreateCustomMetadataValue]]]` — Custom metadata that will be present on all data loaded from the data source
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L138-L169">get_data_source</a>(...) -> DataSource</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a data source by ID.
</dd>
</dl>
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

client.data_sources.get_data_source(
    data_source_id="data_source_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data_source_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L171-L228">update_data_source</a>(...) -> DataSource</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a data source by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ConfigurableDataSourceNames

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.data_sources.update_data_source(
    data_source_id="data_source_id",
    source_type=ConfigurableDataSourceNames.S3,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data_source_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**source_type:** `ConfigurableDataSourceNames` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The name of the data source.
    
</dd>
</dl>

<dl>
<dd>

**custom_metadata:** `typing.Optional[typing.Dict[str, typing.Optional[DataSourceUpdateCustomMetadataValue]]]` — Custom metadata that will be present on all data loaded from the data source
    
</dd>
</dl>

<dl>
<dd>

**component:** `typing.Optional[DataSourceUpdateComponent]` — Component that implements the data source
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.data_sources.<a href="src/fern/data_sources/client.py#L230-L260">delete_data_source</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a data source by ID.
</dd>
</dl>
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

client.data_sources.delete_data_source(
    data_source_id="data_source_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data_source_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## EmbeddingModelConfigs
<details><summary><code>client.embedding_model_configs.<a href="src/fern/embedding_model_configs/client.py#L31-L66">list_embedding_model_configs</a>(...) -> typing.List[EmbeddingModelConfig]</code></summary>
<dl>
<dd>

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

client.embedding_model_configs.list_embedding_model_configs()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.embedding_model_configs.<a href="src/fern/embedding_model_configs/client.py#L68-L124">create_embedding_model_config</a>(...) -> EmbeddingModelConfig</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new embedding model configuration within a specified project.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.embedding_model_configs import EmbeddingModelConfigCreateEmbeddingConfig_AzureEmbedding

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.embedding_model_configs.create_embedding_model_config(
    name="name",
    embedding_config=EmbeddingModelConfigCreateEmbeddingConfig_AzureEmbedding(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — The name of the embedding model config.
    
</dd>
</dl>

<dl>
<dd>

**embedding_config:** `EmbeddingModelConfigCreateEmbeddingConfig` — The embedding configuration for the embedding model config.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.embedding_model_configs.<a href="src/fern/embedding_model_configs/client.py#L126-L181">update_embedding_model_config</a>(...) -> EmbeddingModelConfig</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an embedding model config by ID.
</dd>
</dl>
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

client.embedding_model_configs.update_embedding_model_config(
    embedding_model_config_id="embedding_model_config_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**embedding_model_config_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The name of the embedding model config.
    
</dd>
</dl>

<dl>
<dd>

**embedding_config:** `typing.Optional[EmbeddingModelConfigUpdateEmbeddingConfig]` — The embedding configuration for the embedding model config.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.embedding_model_configs.<a href="src/fern/embedding_model_configs/client.py#L183-L227">delete_embedding_model_config</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete an embedding model config by ID.
</dd>
</dl>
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

client.embedding_model_configs.delete_embedding_model_config(
    embedding_model_config_id="embedding_model_config_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**embedding_model_config_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Organizations
<details><summary><code>client.organizations.<a href="src/fern/organizations/client.py#L26-L53">list_organizations</a>() -> typing.List[Organization]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List organizations for a user.
</dd>
</dl>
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

client.organizations.list_organizations()

```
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

<details><summary><code>client.organizations.<a href="src/fern/organizations/client.py#L55-L86">get_organization</a>(...) -> Organization</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get an organization by ID.
</dd>
</dl>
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

client.organizations.get_organization(
    organization_id="organization_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Projects
<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L26-L63">list_projects</a>(...) -> typing.List[Project]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List projects or get one by name
</dd>
</dl>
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

client.projects.list_projects()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**project_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L65-L104">get_project</a>(...) -> Project</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a project by ID.
</dd>
</dl>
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

client.projects.get_project(
    project_id="project_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## PageScreenshots
<details><summary><code>client.page_screenshots.<a href="src/fern/page_screenshots/client.py#L27-L69">list_file_page_screenshots</a>(...) -> typing.List[PageScreenshotMetadata]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List metadata for all screenshots of pages from a file.
</dd>
</dl>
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

client.page_screenshots.list_file_page_screenshots(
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.page_screenshots.<a href="src/fern/page_screenshots/client.py#L71-L117">get_file_page_screenshot</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get screenshot of a page from a file.
</dd>
</dl>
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

client.page_screenshots.get_file_page_screenshot(
    id="id",
    page_index=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**page_index:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.page_screenshots.<a href="src/fern/page_screenshots/client.py#L119-L168">generate_file_page_screenshot_presigned_url</a>(...) -> PresignedUrl</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a presigned url to read a page screenshot.

The presigned url is valid for a limited time period, after which it will expire.
Be careful on accidental exposure of the presigned url, as it may allow unauthorized access to the file before the expiration.
</dd>
</dl>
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

client.page_screenshots.generate_file_page_screenshot_presigned_url(
    id="id",
    page_index=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**page_index:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## PageFigures
<details><summary><code>client.page_figures.<a href="src/fern/page_figures/client.py#L27-L69">list_file_pages_figures</a>(...) -> typing.List[PageFigureMetadata]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List metadata for all figures from all pages of a file.
</dd>
</dl>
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

client.page_figures.list_file_pages_figures(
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.page_figures.<a href="src/fern/page_figures/client.py#L71-L117">list_file_page_figures</a>(...) -> typing.List[PageFigureMetadata]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List metadata for figures from a specific page of a file.
</dd>
</dl>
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

client.page_figures.list_file_page_figures(
    id="id",
    page_index=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**page_index:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.page_figures.<a href="src/fern/page_figures/client.py#L119-L174">get_file_page_figure</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a specific figure from a page of a file.
</dd>
</dl>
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

client.page_figures.get_file_page_figure(
    id="id",
    page_index=1,
    figure_name="figure_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**page_index:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**figure_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.page_figures.<a href="src/fern/page_figures/client.py#L176-L234">generate_file_page_figure_presigned_url</a>(...) -> PresignedUrl</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a presigned url to read a page figure.

The presigned url is valid for a limited time period, after which it will expire.
Be careful on accidental exposure of the presigned url, as it may allow unauthorized access to the file before the expiration.
</dd>
</dl>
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

client.page_figures.generate_file_page_figure_presigned_url(
    id="id",
    page_index=1,
    figure_name="figure_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**page_index:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**figure_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Files
<details><summary><code>client.files.<a href="src/fern/files/client.py#L36-L78">get_file</a>(...) -> File</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Read File metadata objects.
</dd>
</dl>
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

client.files.get_file(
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.files.<a href="src/fern/files/client.py#L80-L121">delete_file</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the file from S3.
</dd>
</dl>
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

client.files.delete_file(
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.files.<a href="src/fern/files/client.py#L123-L171">upload_file</a>(...) -> File</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upload a file to S3.
</dd>
</dl>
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

client.files.upload_file(
    upload_file="example_upload_file",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**upload_file:** `core.File` 
    
</dd>
</dl>

<dl>
<dd>

**external_file_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.files.<a href="src/fern/files/client.py#L173-L256">generate_presigned_url</a>(...) -> FileIdPresignedUrl</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a presigned url for uploading a file.

The presigned url is valid for a limited time period, after which it will expire.
Be careful on accidental exposure of the presigned url, as it may allow unauthorized access to the file before the expiration.
</dd>
</dl>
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

client.files.generate_presigned_url(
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

**request:** `FileCreate` 
    
</dd>
</dl>

<dl>
<dd>

**expires_at_seconds:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.files.<a href="src/fern/files/client.py#L258-L341">upload_file_from_url</a>(...) -> File</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upload a file to the project from a URL.

If name is ommitted in the request payload, the file name will be
extracted from the response Content-Disposition header if available
or otherwise it will be derived from the URL path.

If providing the name in the request payload, always suffix the
file extension in the name if available.
</dd>
</dl>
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

client.files.upload_file_from_url(
    url="url",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**url:** `str` — URL of the file to download
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — Name that will be used for created file. If possible, always include the file extension in the name.
    
</dd>
</dl>

<dl>
<dd>

**proxy_url:** `typing.Optional[str]` — URL of the proxy server to use for downloading the file
    
</dd>
</dl>

<dl>
<dd>

**request_headers:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Headers to include in the request when downloading the file
    
</dd>
</dl>

<dl>
<dd>

**verify_ssl:** `typing.Optional[bool]` — Whether to verify the SSL certificate when downloading the file
    
</dd>
</dl>

<dl>
<dd>

**follow_redirects:** `typing.Optional[bool]` — Whether to follow redirects when downloading the file
    
</dd>
</dl>

<dl>
<dd>

**resource_info:** `typing.Optional[typing.Dict[str, typing.Optional[FileCreateFromUrlResourceInfoValue]]]` — Resource information for the file
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.files.<a href="src/fern/files/client.py#L343-L392">read_file_content</a>(...) -> PresignedUrl</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a presigned url to read the file content.
</dd>
</dl>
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

client.files.read_file_content(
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**expires_at_seconds:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Pipelines
<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L59-L110">search_pipelines</a>(...) -> typing.List[Pipeline]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Search for pipelines by various parameters.
</dd>
</dl>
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

client.pipelines.search_pipelines()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**project_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**pipeline_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**pipeline_type:** `typing.Optional[PipelineType]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L112-L215">create_pipeline</a>(...) -> Pipeline</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new pipeline for a project.
</dd>
</dl>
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

client.pipelines.create_pipeline(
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

**request:** `PipelineCreate` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L217-L321">upsert_pipeline</a>(...) -> Pipeline</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upsert a pipeline for a project.
Updates if a pipeline with the same name and project_id already exists. Otherwise, creates a new pipeline.
</dd>
</dl>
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

client.pipelines.upsert_pipeline(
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

**request:** `PipelineCreate` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L323-L352">get_pipeline</a>(...) -> Pipeline</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a pipeline by ID for a given project.
</dd>
</dl>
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

client.pipelines.get_pipeline(
    pipeline_id="pipeline_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L354-L449">update_existing_pipeline</a>(...) -> Pipeline</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an existing pipeline for a project.
</dd>
</dl>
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

client.pipelines.update_existing_pipeline(
    pipeline_id="pipeline_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**embedding_config:** `typing.Optional[PipelineUpdateEmbeddingConfig]` 
    
</dd>
</dl>

<dl>
<dd>

**transform_config:** `typing.Optional[PipelineUpdateTransformConfig]` — Configuration for the transformation.
    
</dd>
</dl>

<dl>
<dd>

**sparse_model_config:** `typing.Optional[SparseModelConfig]` — Configuration for the sparse model used in hybrid search.
    
</dd>
</dl>

<dl>
<dd>

**data_sink_id:** `typing.Optional[str]` — Data sink ID. When provided instead of data_sink, the data sink will be looked up by ID.
    
</dd>
</dl>

<dl>
<dd>

**embedding_model_config_id:** `typing.Optional[str]` — Embedding model config ID. When provided instead of embedding_config, the embedding model config will be looked up by ID.
    
</dd>
</dl>

<dl>
<dd>

**data_sink:** `typing.Optional[DataSinkCreate]` — Data sink. When provided instead of data_sink_id, the data sink will be created.
    
</dd>
</dl>

<dl>
<dd>

**preset_retrieval_parameters:** `typing.Optional[PresetRetrievalParams]` — Preset retrieval parameters for the pipeline.
    
</dd>
</dl>

<dl>
<dd>

**llama_parse_parameters:** `typing.Optional[LlamaParseParameters]` — Settings that can be configured for how to use LlamaParse to parse files within a LlamaCloud pipeline.
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[str]` — Status of the pipeline deployment.
    
</dd>
</dl>

<dl>
<dd>

**metadata_config:** `typing.Optional[PipelineMetadataConfig]` — Metadata configuration for the pipeline.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**managed_pipeline_id:** `typing.Optional[str]` — The ID of the ManagedPipeline this playground pipeline is linked to.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L451-L479">delete_pipeline</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a pipeline by ID.
</dd>
</dl>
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

client.pipelines.delete_pipeline(
    pipeline_id="pipeline_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L481-L520">get_pipeline_status</a>(...) -> ManagedIngestionStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the status of a pipeline by ID.
</dd>
</dl>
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

client.pipelines.get_pipeline_status(
    pipeline_id="pipeline_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**full_details:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L522-L551">sync_pipeline</a>(...) -> Pipeline</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Run ingestion for the pipeline by incrementally updating the data-sink with upstream changes from data-sources & files.
</dd>
</dl>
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

client.pipelines.sync_pipeline(
    pipeline_id="pipeline_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L553-L582">cancel_pipeline_sync</a>(...) -> Pipeline</code></summary>
<dl>
<dd>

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

client.pipelines.cancel_pipeline_sync(
    pipeline_id="pipeline_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L584-L612">force_delete_pipeline</a>(...)</code></summary>
<dl>
<dd>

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

client.pipelines.force_delete_pipeline(
    pipeline_id="pipeline_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L614-L643">copy_pipeline</a>(...) -> Pipeline</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Copy a pipeline by ID.
</dd>
</dl>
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

client.pipelines.copy_pipeline(
    pipeline_id="pipeline_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L645-L767">run_search</a>(...) -> RetrieveResults</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get retrieval results for a managed pipeline and a query
</dd>
</dl>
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

client.pipelines.run_search(
    pipeline_id="pipeline_id",
    query="query",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**query:** `str` — The query to retrieve against.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**dense_similarity_top_k:** `typing.Optional[int]` — Number of nodes for dense retrieval.
    
</dd>
</dl>

<dl>
<dd>

**dense_similarity_cutoff:** `typing.Optional[float]` — Minimum similarity score wrt query for retrieval
    
</dd>
</dl>

<dl>
<dd>

**sparse_similarity_top_k:** `typing.Optional[int]` — Number of nodes for sparse retrieval.
    
</dd>
</dl>

<dl>
<dd>

**enable_reranking:** `typing.Optional[bool]` — Enable reranking for retrieval
    
</dd>
</dl>

<dl>
<dd>

**rerank_top_n:** `typing.Optional[int]` — Number of reranked nodes for returning.
    
</dd>
</dl>

<dl>
<dd>

**alpha:** `typing.Optional[float]` — Alpha value for hybrid retrieval to determine the weights between dense and sparse retrieval. 0 is sparse retrieval and 1 is dense retrieval.
    
</dd>
</dl>

<dl>
<dd>

**search_filters:** `typing.Optional[MetadataFilters]` — Search filters for retrieval.
    
</dd>
</dl>

<dl>
<dd>

**search_filters_inference_schema:** `typing.Optional[typing.Dict[str, typing.Optional[RetrievalParamsSearchFiltersInferenceSchemaValue]]]` — JSON Schema that will be used to infer search_filters. Omit or leave as null to skip inference.
    
</dd>
</dl>

<dl>
<dd>

**files_top_k:** `typing.Optional[int]` — Number of files to retrieve (only for retrieval mode files_via_metadata and files_via_content).
    
</dd>
</dl>

<dl>
<dd>

**retrieval_mode:** `typing.Optional[RetrievalMode]` — The retrieval mode for the query.
    
</dd>
</dl>

<dl>
<dd>

**retrieve_image_nodes:** `typing.Optional[bool]` — Whether to retrieve image nodes.
    
</dd>
</dl>

<dl>
<dd>

**retrieve_page_screenshot_nodes:** `typing.Optional[bool]` — Whether to retrieve page screenshot nodes.
    
</dd>
</dl>

<dl>
<dd>

**retrieve_page_figure_nodes:** `typing.Optional[bool]` — Whether to retrieve page figure nodes.
    
</dd>
</dl>

<dl>
<dd>

**class_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L769-L800">get_playground_session</a>(...) -> PlaygroundSession</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a playground session for a user and pipeline.
</dd>
</dl>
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

client.pipelines.get_playground_session(
    pipeline_id="pipeline_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L802-L847">chat</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Make a retrieval query + chat completion for a managed pipeline.
</dd>
</dl>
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

client.pipelines.chat(
    pipeline_id="pipeline_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**messages:** `typing.Optional[typing.List[InputMessage]]` 
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Optional[ChatData]` 
    
</dd>
</dl>

<dl>
<dd>

**class_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L849-L912">list_pipeline_documents</a>(...) -> typing.List[CloudDocument]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return a list of documents for a pipeline.
</dd>
</dl>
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

client.pipelines.list_pipeline_documents(
    pipeline_id="pipeline_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**file_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**only_direct_upload:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**only_api_data_source_documents:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**status_refresh_policy:** `typing.Optional[ListPipelineDocumentsApiV1PipelinesPipelineIdDocumentsGetRequestStatusRefreshPolicy]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L914-L959">create_batch_pipeline_documents</a>(...) -> typing.List[CloudDocument]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Batch create documents for a pipeline.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CloudDocumentCreate

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pipelines.create_batch_pipeline_documents(
    pipeline_id="pipeline_id",
    request=[
        CloudDocumentCreate(
            text="text",
            metadata={
                "key": "value"
            },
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

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[CloudDocumentCreate]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L961-L1006">upsert_batch_pipeline_documents</a>(...) -> typing.List[CloudDocument]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Batch create or update a document for a pipeline.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CloudDocumentCreate

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pipelines.upsert_batch_pipeline_documents(
    pipeline_id="pipeline_id",
    request=[
        CloudDocumentCreate(
            text="text",
            metadata={
                "key": "value"
            },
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

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[CloudDocumentCreate]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L1008-L1071">paginated_list_pipeline_documents</a>(...) -> PaginatedListCloudDocumentsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return a list of documents for a pipeline.
</dd>
</dl>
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

client.pipelines.paginated_list_pipeline_documents(
    pipeline_id="pipeline_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**file_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**only_direct_upload:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**only_api_data_source_documents:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**status_refresh_policy:** `typing.Optional[PaginatedListPipelineDocumentsApiV1PipelinesPipelineIdDocumentsPaginatedGetRequestStatusRefreshPolicy]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L1073-L1107">get_pipeline_document</a>(...) -> CloudDocument</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return a single document for a pipeline.
</dd>
</dl>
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

client.pipelines.get_pipeline_document(
    pipeline_id="pipeline_id",
    document_id="document_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**document_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L1109-L1145">delete_pipeline_document</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a document from a pipeline.
Initiates an async job that will:
1. Delete vectors from the vector store
2. Delete the document from MongoDB after vectors are successfully deleted
</dd>
</dl>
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

client.pipelines.delete_pipeline_document(
    pipeline_id="pipeline_id",
    document_id="document_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**document_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L1147-L1183">get_pipeline_document_status</a>(...) -> ManagedIngestionStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return a single document for a pipeline.
</dd>
</dl>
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

client.pipelines.get_pipeline_document_status(
    pipeline_id="pipeline_id",
    document_id="document_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**document_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L1185-L1219">sync_pipeline_document</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sync a specific document for a pipeline.
</dd>
</dl>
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

client.pipelines.sync_pipeline_document(
    pipeline_id="pipeline_id",
    document_id="document_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**document_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L1221-L1257">list_pipeline_document_chunks</a>(...) -> typing.List[TextNode]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return a list of chunks for a pipeline document.
</dd>
</dl>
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

client.pipelines.list_pipeline_document_chunks(
    pipeline_id="pipeline_id",
    document_id="document_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**document_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipelines.<a href="src/fern/pipelines/client.py#L1259-L1305">force_sync_all_pipeline_documents</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Force sync all documents in a pipeline by batching document ingestion jobs.

- Iterates all document refs for the pipeline
- Enqueues document ingestion jobs in batches of `batch_size`
</dd>
</dl>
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

client.pipelines.force_sync_all_pipeline_documents(
    pipeline_id="pipeline_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**batch_size:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**only_failed:** `typing.Optional[bool]` — Only sync retriable documents (failed/cancelled/not-started/stalled-in-progress)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## PipelineDataSources
<details><summary><code>client.pipeline_data_sources.<a href="src/fern/pipeline_data_sources/client.py#L33-L64">list_pipeline_data_sources</a>(...) -> typing.List[PipelineDataSource]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get data sources for a pipeline.
</dd>
</dl>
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

client.pipeline_data_sources.list_pipeline_data_sources(
    pipeline_id="pipeline_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipeline_data_sources.<a href="src/fern/pipeline_data_sources/client.py#L66-L110">add_data_sources_to_pipeline</a>(...) -> typing.List[PipelineDataSource]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add data sources to a pipeline.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, PipelineDataSourceCreate

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pipeline_data_sources.add_data_sources_to_pipeline(
    pipeline_id="pipeline_id",
    request=[
        PipelineDataSourceCreate(
            data_source_id="data_source_id",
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

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[PipelineDataSourceCreate]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipeline_data_sources.<a href="src/fern/pipeline_data_sources/client.py#L112-L156">update_pipeline_data_source</a>(...) -> PipelineDataSource</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the configuration of a data source in a pipeline.
</dd>
</dl>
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

client.pipeline_data_sources.update_pipeline_data_source(
    pipeline_id="pipeline_id",
    data_source_id="data_source_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**data_source_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**sync_interval:** `typing.Optional[float]` — The interval at which the data source should be synced.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipeline_data_sources.<a href="src/fern/pipeline_data_sources/client.py#L158-L202">sync_pipeline_data_source</a>(...) -> Pipeline</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Run ingestion for the pipeline data source by incrementally updating the data-sink with upstream changes from data-source.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, DataSourceSyncRequest

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pipeline_data_sources.sync_pipeline_data_source(
    pipeline_id="pipeline_id",
    data_source_id="data_source_id",
    request=DataSourceSyncRequest(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**data_source_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Optional[DataSourceSyncRequest]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipeline_data_sources.<a href="src/fern/pipeline_data_sources/client.py#L204-L240">get_pipeline_data_source_status</a>(...) -> ManagedIngestionStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the status of a data source for a pipeline.
</dd>
</dl>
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

client.pipeline_data_sources.get_pipeline_data_source_status(
    pipeline_id="pipeline_id",
    data_source_id="data_source_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**data_source_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## PipelineFiles
<details><summary><code>client.pipeline_files.<a href="src/fern/pipeline_files/client.py#L35-L105">list_pipeline_files2</a>(...) -> PaginatedListPipelineFilesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get files for a pipeline.

Args:
    pipeline_id: ID of the pipeline
    data_source_id: Optional filter by data source ID
    only_manually_uploaded: Filter for only manually uploaded files
    file_name_contains: Optional filter by file name (substring match)
    limit: Limit number of results
    offset: Offset for pagination
    order_by: Field to order by
</dd>
</dl>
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

client.pipeline_files.list_pipeline_files2(
    pipeline_id="pipeline_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**data_source_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**only_manually_uploaded:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**file_name_contains:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipeline_files.<a href="src/fern/pipeline_files/client.py#L107-L152">get_pipeline_file_status_counts</a>(...) -> FileCountByStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get files for a pipeline.
</dd>
</dl>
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

client.pipeline_files.get_pipeline_file_status_counts(
    pipeline_id="pipeline_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**data_source_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**only_manually_uploaded:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipeline_files.<a href="src/fern/pipeline_files/client.py#L154-L188">get_pipeline_file_status</a>(...) -> ManagedIngestionStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get status of a file for a pipeline.
</dd>
</dl>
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

client.pipeline_files.get_pipeline_file_status(
    pipeline_id="pipeline_id",
    file_id="file_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**file_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipeline_files.<a href="src/fern/pipeline_files/client.py#L190-L234">add_files_to_pipeline_api</a>(...) -> typing.List[PipelineFile]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add files to a pipeline.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, PipelineFileCreate

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pipeline_files.add_files_to_pipeline_api(
    pipeline_id="pipeline_id",
    request=[
        PipelineFileCreate(
            file_id="file_id",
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

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[PipelineFileCreate]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipeline_files.<a href="src/fern/pipeline_files/client.py#L236-L282">update_pipeline_file</a>(...) -> PipelineFile</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a file for a pipeline.
</dd>
</dl>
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

client.pipeline_files.update_pipeline_file(
    pipeline_id="pipeline_id",
    file_id="file_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**file_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**custom_metadata:** `typing.Optional[typing.Dict[str, typing.Optional[PipelineFileUpdateCustomMetadataValue]]]` — Custom metadata for the file
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipeline_files.<a href="src/fern/pipeline_files/client.py#L284-L317">delete_pipeline_file</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a file from a pipeline.
</dd>
</dl>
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

client.pipeline_files.delete_pipeline_file(
    pipeline_id="pipeline_id",
    file_id="file_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**file_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipeline_files.<a href="src/fern/pipeline_files/client.py#L319-L355">import_pipeline_metadata</a>(...) -> typing.Dict[str, str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Import metadata for a pipeline.
</dd>
</dl>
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

client.pipeline_files.import_pipeline_metadata(
    pipeline_id="pipeline_id",
    upload_file="example_upload_file",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**upload_file:** `core.File` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pipeline_files.<a href="src/fern/pipeline_files/client.py#L357-L387">delete_pipeline_files_metadata</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete metadata for all files in a pipeline.
</dd>
</dl>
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

client.pipeline_files.delete_pipeline_files_metadata(
    pipeline_id="pipeline_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pipeline_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Retrievers
<details><summary><code>client.retrievers.<a href="src/fern/retrievers/client.py#L33-L73">list_retrievers</a>(...) -> typing.List[Retriever]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List Retrievers for a project.
</dd>
</dl>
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

client.retrievers.list_retrievers()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.retrievers.<a href="src/fern/retrievers/client.py#L75-L126">create_retriever</a>(...) -> Retriever</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new Retriever.
</dd>
</dl>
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

client.retrievers.create_retriever(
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

**request:** `RetrieverCreate` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.retrievers.<a href="src/fern/retrievers/client.py#L128-L179">upsert_retriever</a>(...) -> Retriever</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upsert a new Retriever.
</dd>
</dl>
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

client.retrievers.upsert_retriever(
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

**request:** `RetrieverCreate` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.retrievers.<a href="src/fern/retrievers/client.py#L181-L223">get_retriever</a>(...) -> Retriever</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a Retriever by ID.
</dd>
</dl>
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

client.retrievers.get_retriever(
    retriever_id="retriever_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**retriever_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.retrievers.<a href="src/fern/retrievers/client.py#L225-L269">update_retriever</a>(...) -> Retriever</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an existing Retriever.
</dd>
</dl>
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

client.retrievers.update_retriever(
    retriever_id="retriever_id",
    pipelines=None,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**retriever_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — A name for the retriever.
    
</dd>
</dl>

<dl>
<dd>

**pipelines:** `typing.Optional[typing.List[RetrieverPipeline]]` — The pipelines this retriever uses.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.retrievers.<a href="src/fern/retrievers/client.py#L271-L299">delete_retriever</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a Retriever by ID.
</dd>
</dl>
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

client.retrievers.delete_retriever(
    retriever_id="retriever_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**retriever_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.retrievers.<a href="src/fern/retrievers/client.py#L301-L367">retrieve</a>(...) -> CompositeRetrievalResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve data using a Retriever.
</dd>
</dl>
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

client.retrievers.retrieve(
    retriever_id="retriever_id",
    query="query",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**retriever_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**query:** `str` — The query to retrieve against.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**mode:** `typing.Optional[CompositeRetrievalMode]` — The mode of composite retrieval.
    
</dd>
</dl>

<dl>
<dd>

**rerank_top_n:** `typing.Optional[int]` — (use rerank_config.top_n instead) The number of nodes to retrieve after reranking over retrieved nodes from all retrieval tools.
    
</dd>
</dl>

<dl>
<dd>

**rerank_config:** `typing.Optional[ReRankConfig]` — The rerank configuration for composite retrieval.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.retrievers.<a href="src/fern/retrievers/client.py#L369-L435">direct_retrieve</a>(...) -> CompositeRetrievalResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve data using specified pipelines without creating a persistent retriever.
</dd>
</dl>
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

client.retrievers.direct_retrieve(
    query="query",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**query:** `str` — The query to retrieve against.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**mode:** `typing.Optional[CompositeRetrievalMode]` — The mode of composite retrieval.
    
</dd>
</dl>

<dl>
<dd>

**rerank_top_n:** `typing.Optional[int]` — (use rerank_config.top_n instead) The number of nodes to retrieve after reranking over retrieved nodes from all retrieval tools.
    
</dd>
</dl>

<dl>
<dd>

**rerank_config:** `typing.Optional[ReRankConfig]` — The rerank configuration for composite retrieval.
    
</dd>
</dl>

<dl>
<dd>

**pipelines:** `typing.Optional[typing.List[RetrieverPipeline]]` — The pipelines to use for retrieval.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Parsing
<details><summary><code>client.parsing.<a href="src/fern/parsing/client.py#L39-L73">get_job_image_result</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a job by id
</dd>
</dl>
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

client.parsing.get_job_image_result(
    job_id="job_id",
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

**job_id:** `str` 
    
</dd>
</dl>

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

<details><summary><code>client.parsing.<a href="src/fern/parsing/client.py#L75-L102">get_supported_file_extensions</a>() -> typing.List[LlamaParseSupportedFileExtensions]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a list of supported file extensions
</dd>
</dl>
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

client.parsing.get_supported_file_extensions()

```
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

<details><summary><code>client.parsing.<a href="src/fern/parsing/client.py#L104-L202">screenshot</a>(...) -> ParsingJob</code></summary>
<dl>
<dd>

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

client.parsing.screenshot(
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

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**file:** `typing.Optional[core.File]` 
    
</dd>
</dl>

<dl>
<dd>

**do_not_cache:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**http_proxy:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**input_s3path:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**input_s3region:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**input_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**invalidate_cache:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**max_pages:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**output_s3path_prefix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**output_s3region:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**target_pages:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**webhook_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**webhook_configurations:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**job_timeout_in_seconds:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**job_timeout_extra_time_per_page_in_seconds:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.parsing.<a href="src/fern/parsing/client.py#L204-L690">upload_file</a>(...) -> ParsingJob</code></summary>
<dl>
<dd>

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

client.parsing.upload_file(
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

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**file:** `typing.Optional[core.File]` 
    
</dd>
</dl>

<dl>
<dd>

**adaptive_long_table:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**annotate_links:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**auto_mode:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**auto_mode_trigger_on_image_in_page:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**auto_mode_trigger_on_table_in_page:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**auto_mode_trigger_on_text_in_page:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**auto_mode_trigger_on_regexp_in_page:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**auto_mode_configuration_json:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**azure_openai_api_version:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**azure_openai_deployment_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**azure_openai_endpoint:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**azure_openai_key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**bbox_bottom:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**bbox_left:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**bbox_right:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**bbox_top:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**compact_markdown_table:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**disable_ocr:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**disable_reconstruction:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**disable_image_extraction:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**do_not_cache:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**do_not_unroll_columns:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**extract_charts:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**guess_xlsx_sheet_name:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**high_res_ocr:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**html_make_all_elements_visible:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**layout_aware:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**specialized_chart_parsing_agentic:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**specialized_chart_parsing_plus:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**specialized_chart_parsing_efficient:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**specialized_image_parsing:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**precise_bounding_box:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**line_level_bounding_box:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**html_remove_fixed_elements:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**html_remove_navigation_elements:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**http_proxy:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**input_s3path:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**input_s3region:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**input_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**invalidate_cache:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**language:** `typing.Optional[typing.List[ParserLanguages]]` 
    
</dd>
</dl>

<dl>
<dd>

**extract_layout:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**max_pages:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**merge_tables_across_pages_in_markdown:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**outlined_table_extraction:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**aggressive_table_extraction:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**output_pdf_of_document:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**output_s3path_prefix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**output_s3region:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**page_prefix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**page_separator:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**page_suffix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**preserve_layout_alignment_across_pages:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**preserve_very_small_text:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**skip_diagonal_text:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**spreadsheet_extract_sub_tables:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**spreadsheet_force_formula_computation:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**inline_images_in_markdown:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**structured_output:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**structured_output_json_schema:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**structured_output_json_schema_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**take_screenshot:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**target_pages:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**vendor_multimodal_api_key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**vendor_multimodal_model_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**webhook_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**webhook_configurations:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**preset:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**parse_mode:** `typing.Optional[ParsingMode]` 
    
</dd>
</dl>

<dl>
<dd>

**page_error_tolerance:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**replace_failed_page_mode:** `typing.Optional[FailPageMode]` 
    
</dd>
</dl>

<dl>
<dd>

**replace_failed_page_with_error_message_prefix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**replace_failed_page_with_error_message_suffix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**system_prompt:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**system_prompt_append:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**user_prompt:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**job_timeout_in_seconds:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**job_timeout_extra_time_per_page_in_seconds:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**strict_mode_image_extraction:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**strict_mode_image_ocr:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**strict_mode_reconstruction:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**strict_mode_buggy_font:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**save_images:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**ignore_document_elements_for_layout_detection:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**keep_page_separator_when_merging_tables:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**output_tables_as_html:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**markdown_table_multiline_header_separator:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**use_vendor_multimodal_model:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**bounding_box:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**gpt4o_mode:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**gpt4o_api_key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**complemental_formatting_instruction:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**content_guideline_instruction:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**premium_mode:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**is_formatting_instruction:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**continuous_mode:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**parsing_instruction:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**fast_mode:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**formatting_instruction:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_headers:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**hide_footers:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**page_header_prefix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**page_header_suffix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**page_footer_prefix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**page_footer_suffix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**remove_hidden_text:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**presentation_out_of_bounds_content:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**extract_printed_page_number:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**tier:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.parsing.<a href="src/fern/parsing/client.py#L692-L721">get_job</a>(...) -> ParsingJob</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a job by id
</dd>
</dl>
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

client.parsing.get_job(
    job_id="job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.parsing.<a href="src/fern/parsing/client.py#L723-L752">get_job_parameters</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a job by id
</dd>
</dl>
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

client.parsing.get_job_parameters(
    job_id="job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.parsing.<a href="src/fern/parsing/client.py#L754-L785">get_parsing_job_details</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a job by id
</dd>
</dl>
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

client.parsing.get_parsing_job_details(
    job_id="job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.parsing.<a href="src/fern/parsing/client.py#L787-L829">get_job_text_result</a>(...) -> ParsingJobTextResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a job by id

Note: The 'credits_used' and 'job_credits_usage' fields in the response metadata are deprecated
and will be removed in a future release.
</dd>
</dl>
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

client.parsing.get_job_text_result(
    job_id="job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.parsing.<a href="src/fern/parsing/client.py#L831-L862">get_job_raw_text_result</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a job by id
</dd>
</dl>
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

client.parsing.get_job_raw_text_result(
    job_id="job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.parsing.<a href="src/fern/parsing/client.py#L864-L906">get_job_structured_result</a>(...) -> ParsingJobStructuredResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a job by id

Note: The 'credits_used' and 'job_credits_usage' fields in the response metadata are deprecated
and will be removed in a future release.
</dd>
</dl>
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

client.parsing.get_job_structured_result(
    job_id="job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.parsing.<a href="src/fern/parsing/client.py#L908-L939">get_job_raw_xlsx_result</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a job by id
</dd>
</dl>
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

client.parsing.get_job_raw_xlsx_result(
    job_id="job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.parsing.<a href="src/fern/parsing/client.py#L941-L983">get_job_result</a>(...) -> ParsingJobMarkdownResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a job by id

Note: The 'credits_used' and 'job_credits_usage' fields in the response metadata are deprecated
and will be removed in a future release.
</dd>
</dl>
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

client.parsing.get_job_result(
    job_id="job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.parsing.<a href="src/fern/parsing/client.py#L985-L1027">get_job_json_result</a>(...) -> ParsingJobJsonResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a job by id

Note: The 'credits_used' and 'job_credits_usage' fields in the response metadata are deprecated
and will be removed in a future release.
</dd>
</dl>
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

client.parsing.get_job_json_result(
    job_id="job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.parsing.<a href="src/fern/parsing/client.py#L1029-L1063">generate_presigned_url</a>(...) -> PresignedUrl</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generate a presigned URL for a job
</dd>
</dl>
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

client.parsing.generate_presigned_url(
    job_id="job_id",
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

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**filename:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Classifier
<details><summary><code>client.classifier.<a href="src/fern/classifier/client.py#L33-L81">list_classify_jobs</a>(...) -> PaginatedResponseClassifyJob</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List classify jobs.
Experimental: This endpoint is not yet ready for production use and is subject to change at any time.
</dd>
</dl>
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

client.classifier.list_classify_jobs()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.classifier.<a href="src/fern/classifier/client.py#L83-L146">create_classify_job</a>(...) -> ClassifyJob</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a classify job.
Experimental: This endpoint is not yet ready for production use and is subject to change at any time.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ClassifierRule

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.classifier.create_classify_job(
    rules=[
        ClassifierRule(
            type="invoice",
            description="contains invoice number, line items, and total amount",
        )
    ],
    file_ids=[
        "file_ids"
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

**rules:** `typing.List[ClassifierRule]` — The rules to classify the files
    
</dd>
</dl>

<dl>
<dd>

**file_ids:** `typing.List[str]` — The IDs of the files to classify
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**parsing_configuration:** `typing.Optional[ClassifyParsingConfiguration]` — The configuration for the parsing job
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.classifier.<a href="src/fern/classifier/client.py#L148-L191">get_classify_job</a>(...) -> ClassifyJob</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a classify job.
Experimental: This endpoint is not yet ready for production use and is subject to change at any time.
</dd>
</dl>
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

client.classifier.get_classify_job(
    classify_job_id="classify_job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**classify_job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.classifier.<a href="src/fern/classifier/client.py#L193-L236">get_classification_job_results</a>(...) -> ClassifyJobResults</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the results of a classify job.
Experimental: This endpoint is not yet ready for production use and is subject to change at any time.
</dd>
</dl>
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

client.classifier.get_classification_job_results(
    classify_job_id="classify_job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**classify_job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## LlamaExtract
<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L47-L76">list_jobs</a>(...) -> typing.List[ExtractJob]</code></summary>
<dl>
<dd>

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

client.llama_extract.list_jobs(
    extraction_agent_id="extraction_agent_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**extraction_agent_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L78-L144">run_job</a>(...) -> ExtractJob</code></summary>
<dl>
<dd>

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

client.llama_extract.run_job(
    extraction_agent_id="extraction_agent_id",
    file_id="file_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**extraction_agent_id:** `str` — The id of the extraction agent
    
</dd>
</dl>

<dl>
<dd>

**file_id:** `str` — The id of the file
    
</dd>
</dl>

<dl>
<dd>

**from_ui:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**priority:** `typing.Optional[ExtractJobCreatePriority]` — The priority for the request. This field may be ignored or overwritten depending on the organization tier.
    
</dd>
</dl>

<dl>
<dd>

**webhook_configurations:** `typing.Optional[typing.List[WebhookConfiguration]]` — The outbound webhook configurations
    
</dd>
</dl>

<dl>
<dd>

**data_schema_override:** `typing.Optional[ExtractJobCreateDataSchemaOverride]` — The data schema to override the extraction agent's data schema with
    
</dd>
</dl>

<dl>
<dd>

**config_override:** `typing.Optional[ExtractConfig]` — The config to override the extraction agent's config with
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L146-L173">get_job</a>(...) -> ExtractJob</code></summary>
<dl>
<dd>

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

client.llama_extract.get_job(
    job_id="job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L175-L230">run_job_on_file</a>(...) -> ExtractJob</code></summary>
<dl>
<dd>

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

client.llama_extract.run_job_on_file(
    file="example_file",
    extraction_agent_id="extraction_agent_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**extraction_agent_id:** `str` — The id of the extraction agent
    
</dd>
</dl>

<dl>
<dd>

**file:** `core.File` — The file to run the job on
    
</dd>
</dl>

<dl>
<dd>

**from_ui:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**data_schema_override:** `typing.Optional[str]` — The data schema to override the extraction agent's data schema with as a JSON string
    
</dd>
</dl>

<dl>
<dd>

**config_override:** `typing.Optional[str]` — The config to override the extraction agent's config with as a JSON string
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L232-L293">run_batch_jobs</a>(...) -> typing.List[ExtractJob]</code></summary>
<dl>
<dd>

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

client.llama_extract.run_batch_jobs(
    extraction_agent_id="extraction_agent_id",
    file_ids=[
        "file_ids"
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

**extraction_agent_id:** `str` — The id of the extraction agent
    
</dd>
</dl>

<dl>
<dd>

**file_ids:** `typing.List[str]` — The ids of the files
    
</dd>
</dl>

<dl>
<dd>

**from_ui:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**webhook_configurations:** `typing.Optional[typing.List[WebhookConfiguration]]` — The outbound webhook configurations
    
</dd>
</dl>

<dl>
<dd>

**data_schema_override:** `typing.Optional[ExtractJobCreateBatchDataSchemaOverride]` — The data schema to override the extraction agent's data schema with
    
</dd>
</dl>

<dl>
<dd>

**config_override:** `typing.Optional[ExtractConfig]` — The config to override the extraction agent's config with
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L295-L335">get_job_result</a>(...) -> ExtractResultset</code></summary>
<dl>
<dd>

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

client.llama_extract.get_job_result(
    job_id="job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L337-L377">list_extract_runs</a>(...) -> PaginatedExtractRunsResponse</code></summary>
<dl>
<dd>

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

client.llama_extract.list_extract_runs(
    extraction_agent_id="extraction_agent_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**extraction_agent_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**skip:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L379-L410">get_latest_run_from_ui</a>(...) -> typing.Optional[ExtractRun]</code></summary>
<dl>
<dd>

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

client.llama_extract.get_latest_run_from_ui(
    extraction_agent_id="extraction_agent_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**extraction_agent_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L412-L452">get_run_by_job_id</a>(...) -> ExtractRun</code></summary>
<dl>
<dd>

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

client.llama_extract.get_run_by_job_id(
    job_id="job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L454-L494">get_run</a>(...) -> ExtractRun</code></summary>
<dl>
<dd>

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

client.llama_extract.get_run(
    run_id="run_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**run_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L496-L536">delete_extraction_run</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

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

client.llama_extract.delete_extraction_run(
    run_id="run_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**run_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L538-L611">extract_stateless</a>(...) -> ExtractJob</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Stateless extraction endpoint that uses a default extraction agent in the user's default project.
Requires data_schema, config, and either file_id, text, or base64 encoded file data.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ExtractConfig

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.llama_extract.extract_stateless(
    data_schema={},
    config=ExtractConfig(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data_schema:** `ExtractStatelessRequestDataSchema` — The schema of the data to extract
    
</dd>
</dl>

<dl>
<dd>

**config:** `ExtractConfig` — The configuration parameters for the extraction
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**webhook_configurations:** `typing.Optional[typing.List[WebhookConfiguration]]` — The outbound webhook configurations
    
</dd>
</dl>

<dl>
<dd>

**file_id:** `typing.Optional[str]` — The ID of the file to extract from
    
</dd>
</dl>

<dl>
<dd>

**text:** `typing.Optional[str]` — The text content to extract from
    
</dd>
</dl>

<dl>
<dd>

**file:** `typing.Optional[FileData]` — The file data with base64 content and MIME type
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L613-L655">list_extraction_agents</a>(...) -> typing.List[ExtractAgent]</code></summary>
<dl>
<dd>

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

client.llama_extract.list_extraction_agents()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**include_default:** `typing.Optional[bool]` — Whether to include default agents in the results
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L657-L713">create_extraction_agent</a>(...) -> ExtractAgent</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ExtractConfig

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.llama_extract.create_extraction_agent(
    name="name",
    data_schema={},
    config=ExtractConfig(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — The name of the extraction schema
    
</dd>
</dl>

<dl>
<dd>

**data_schema:** `ExtractAgentCreateDataSchema` — The schema of the data.
    
</dd>
</dl>

<dl>
<dd>

**config:** `ExtractConfig` — The configuration parameters for the extraction agent.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L715-L752">validate_extraction_schema</a>(...) -> ExtractSchemaValidateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Validates an extraction agent's schema definition.
Returns the normalized and validated schema if valid, otherwise raises an HTTP 400.
</dd>
</dl>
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

client.llama_extract.validate_extraction_schema(
    data_schema={},
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data_schema:** `ExtractSchemaValidateRequestDataSchema` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L754-L809">generate_extraction_schema</a>(...) -> ExtractSchemaGenerateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generates or refines an extraction agent's schema definition from a file, natural language prompt,
or existing schema.
</dd>
</dl>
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

client.llama_extract.generate_extraction_schema()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**prompt:** `typing.Optional[str]` — Natural language description of the data structure to extract
    
</dd>
</dl>

<dl>
<dd>

**file_id:** `typing.Optional[str]` — Optional file ID to analyze for schema generation
    
</dd>
</dl>

<dl>
<dd>

**data_schema:** `typing.Optional[ExtractSchemaGenerateRequestDataSchema]` — Optional schema to validate, refine, or extend during generation
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L811-L851">get_extraction_agent_by_name</a>(...) -> ExtractAgent</code></summary>
<dl>
<dd>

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

client.llama_extract.get_extraction_agent_by_name(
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

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L853-L891">get_or_create_default_extraction_agent</a>(...) -> ExtractAgent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get or create a default extraction agent for the current project.
The default agent has an empty schema and default configuration.
</dd>
</dl>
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

client.llama_extract.get_or_create_default_extraction_agent()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L893-L922">get_extraction_agent</a>(...) -> ExtractAgent</code></summary>
<dl>
<dd>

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

client.llama_extract.get_extraction_agent(
    extraction_agent_id="extraction_agent_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**extraction_agent_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L924-L968">update_extraction_agent</a>(...) -> ExtractAgent</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ExtractConfig

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.llama_extract.update_extraction_agent(
    extraction_agent_id="extraction_agent_id",
    data_schema={},
    config=ExtractConfig(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**extraction_agent_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**data_schema:** `ExtractAgentUpdateDataSchema` — The schema of the data
    
</dd>
</dl>

<dl>
<dd>

**config:** `ExtractConfig` — The configuration parameters for the extraction agent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.llama_extract.<a href="src/fern/llama_extract/client.py#L970-L999">delete_extraction_agent</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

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

client.llama_extract.delete_extraction_agent(
    extraction_agent_id="extraction_agent_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**extraction_agent_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Beta
<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L69-L161">list_usage_metrics</a>(...) -> UsageMetricQueryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List usage metrics with filtering and pagination.
</dd>
</dl>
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

client.beta.list_usage_metrics(
    organization_id="organization_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of items per page
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — Token for pagination
    
</dd>
</dl>

<dl>
<dd>

**include_total:** `typing.Optional[bool]` — Include total count in response
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` — Filter by project ID
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `typing.Optional[str]` — Filter by user ID
    
</dd>
</dl>

<dl>
<dd>

**event_types:** `typing.Optional[typing.List[str]]` — Filter by event types
    
</dd>
</dl>

<dl>
<dd>

**days:** `typing.Optional[typing.List[str]]` — Filter by specific days (YYYY-MM-DD)
    
</dd>
</dl>

<dl>
<dd>

**day_on_or_before:** `typing.Optional[str]` — Filter by days on or before this date (YYYY-MM-DD)
    
</dd>
</dl>

<dl>
<dd>

**day_on_or_after:** `typing.Optional[str]` — Filter by days on or after this date (YYYY-MM-DD)
    
</dd>
</dl>

<dl>
<dd>

**event_aggregation_type:** `typing.Optional[str]` — Filter by event aggregation type
    
</dd>
</dl>

<dl>
<dd>

**event_aggregation_key:** `typing.Optional[str]` — Filter by event aggregation key
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L163-L205">get_agent_data</a>(...) -> AgentData</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get agent data by ID.
</dd>
</dl>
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

client.beta.get_agent_data(
    item_id="item_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**item_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L207-L253">update_agent_data</a>(...) -> AgentData</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update agent data by ID (overwrites).
</dd>
</dl>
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

client.beta.update_agent_data(
    item_id="item_id",
    data={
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

**item_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L255-L297">delete_agent_data</a>(...) -> typing.Dict[str, str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete agent data by ID.
</dd>
</dl>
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

client.beta.delete_agent_data(
    item_id="item_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**item_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L299-L353">create_agent_data</a>(...) -> AgentData</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create new agent data.
</dd>
</dl>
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

client.beta.create_agent_data(
    deployment_name="deployment_name",
    data={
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

**deployment_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**collection:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L355-L436">search_agent_data_api_v1beta_agent_data_search_post</a>(...) -> PaginatedResponseAgentData</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Search agent data with filtering, sorting, and pagination.
</dd>
</dl>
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

client.beta.search_agent_data_api_v1beta_agent_data_search_post(
    deployment_name="deployment_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**deployment_name:** `str` — The agent deployment's name to search within
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — The maximum number of items to return. The service may return fewer than this value. If unspecified, a default page size will be used. The maximum value is typically 1000; values above this will be coerced to the maximum.
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — A page token, received from a previous list call. Provide this to retrieve the subsequent page.
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]]` — A filter object or expression that filters resources listed in the response.
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` — A comma-separated list of fields to order by, sorted in ascending order. Use 'field_name desc' to specify descending order.
    
</dd>
</dl>

<dl>
<dd>

**collection:** `typing.Optional[str]` — The logical agent data collection to search within
    
</dd>
</dl>

<dl>
<dd>

**include_total:** `typing.Optional[bool]` — Whether to include the total number of items in the response
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — The offset to start from. If not provided, the first page is returned
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L438-L529">aggregate_agent_data_api_v1beta_agent_data_aggregate_post</a>(...) -> PaginatedResponseAggregateGroup</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Aggregate agent data with grouping and optional counting/first item retrieval.
</dd>
</dl>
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

client.beta.aggregate_agent_data_api_v1beta_agent_data_aggregate_post(
    deployment_name="deployment_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**deployment_name:** `str` — The agent deployment's name to aggregate data for
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — The maximum number of items to return. The service may return fewer than this value. If unspecified, a default page size will be used. The maximum value is typically 1000; values above this will be coerced to the maximum.
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — A page token, received from a previous list call. Provide this to retrieve the subsequent page.
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]]` — A filter object or expression that filters resources listed in the response.
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` — A comma-separated list of fields to order by, sorted in ascending order. Use 'field_name desc' to specify descending order.
    
</dd>
</dl>

<dl>
<dd>

**collection:** `typing.Optional[str]` — The logical agent data collection to aggregate data for
    
</dd>
</dl>

<dl>
<dd>

**group_by:** `typing.Optional[typing.List[str]]` — The fields to group by. If empty, the entire dataset is grouped on. e.g. if left out, can be used for simple count operations
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Whether to count the number of items in each group
    
</dd>
</dl>

<dl>
<dd>

**first:** `typing.Optional[bool]` — Whether to return the first item in each group (Sorted by created_at)
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — The offset to start from. If not provided, the first page is returned
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L531-L587">delete_agent_data_by_query_api_v1beta_agent_data_delete_post</a>(...) -> DeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Bulk delete agent data by query (deployment_name, collection, optional filters).
</dd>
</dl>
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

client.beta.delete_agent_data_by_query_api_v1beta_agent_data_delete_post(
    deployment_name="deployment_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**deployment_name:** `str` — The agent deployment's name to delete data for
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**collection:** `typing.Optional[str]` — The logical agent data collection to delete from
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[typing.Dict[str, typing.Optional[FilterOperation]]]` — Optional filters to select which items to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L589-L673">create_file</a>(...) -> File</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new file in the project.

Args:
    file_create: File creation data
    project: Validated project from dependency
    db: Database session

Returns:
    The created file
</dd>
</dl>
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

client.beta.create_file(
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

**request:** `FileCreate` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L675-L759">upsert_file</a>(...) -> File</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upsert a file (create or update if exists) in the project.

Args:
    file_create: File creation/update data
    project: Validated project from dependency
    db: Database session

Returns:
    The upserted file
</dd>
</dl>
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

client.beta.upsert_file(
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

**request:** `FileCreate` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L761-L828">query_files</a>(...) -> FileQueryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Query files with flexible filtering and pagination.

Args:
    request: The query request with filters and pagination
    project: Validated project from dependency
    db: Database session

Returns:
    Paginated response with files
</dd>
</dl>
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

client.beta.query_files()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — The maximum number of items to return. The service may return fewer than this value. If unspecified, a default page size will be used. The maximum value is typically 1000; values above this will be coerced to the maximum.
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — A page token, received from a previous list call. Provide this to retrieve the subsequent page.
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[FileFilter]` — A filter object or expression that filters resources listed in the response.
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` — A comma-separated list of fields to order by, sorted in ascending order. Use 'field_name desc' to specify descending order.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L830-L879">delete_file</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a single file from the project.

Args:
    file_id: The ID of the file to delete
    project: Validated project from dependency
    db: Database session

Returns:
    None (204 No Content on success)
</dd>
</dl>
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

client.beta.delete_file(
    file_id="file_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**file_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L881-L953">list_parse_configurations</a>(...) -> ParseConfigurationQueryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List parse configurations for the current project.

Args:
    project: Validated project from dependency
    user: Current user
    db: Database session
    page_size: Number of items per page
    page_token: Token for pagination
    name: Filter by configuration name
    creator: Filter by creator
    version: Filter by version

Returns:
    Paginated response with parse configurations
</dd>
</dl>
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

client.beta.list_parse_configurations()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page_size:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**creator:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L955-L1037">create_parse_configuration</a>(...) -> ParseConfiguration</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new parse configuration.

Args:
    config_create: Parse configuration creation data
    project: Validated project from dependency
    user: Current user
    db: Database session

Returns:
    The created parse configuration
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, LlamaParseParameters

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.beta.create_parse_configuration(
    name="name",
    version="version",
    parameters=LlamaParseParameters(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — Name of the parse configuration
    
</dd>
</dl>

<dl>
<dd>

**version:** `str` — Version of the configuration
    
</dd>
</dl>

<dl>
<dd>

**parameters:** `LlamaParseParameters` — LlamaParseParameters configuration
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**source_type:** `typing.Optional[str]` — Type of the source (e.g., 'project')
    
</dd>
</dl>

<dl>
<dd>

**source_id:** `typing.Optional[str]` — ID of the source
    
</dd>
</dl>

<dl>
<dd>

**creator:** `typing.Optional[str]` — Creator of the configuration
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L1039-L1090">get_parse_configuration</a>(...) -> ParseConfiguration</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a parse configuration by ID.

Args:
    config_id: The ID of the parse configuration
    project: Validated project from dependency
    user: Current user
    db: Database session

Returns:
    The parse configuration
</dd>
</dl>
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

client.beta.get_parse_configuration(
    config_id="config_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**config_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L1092-L1152">update_parse_configuration</a>(...) -> ParseConfiguration</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a parse configuration.

Args:
    config_id: The ID of the parse configuration to update
    config_update: Update data
    project: Validated project from dependency
    user: Current user
    db: Database session

Returns:
    The updated parse configuration
</dd>
</dl>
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

client.beta.update_parse_configuration(
    config_id="config_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**config_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**parameters:** `typing.Optional[LlamaParseParameters]` — Updated LlamaParseParameters configuration
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L1154-L1201">delete_parse_configuration</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a parse configuration.

Args:
    config_id: The ID of the parse configuration to delete
    project: Validated project from dependency
    user: Current user
    db: Database session
</dd>
</dl>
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

client.beta.delete_parse_configuration(
    config_id="config_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**config_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L1203-L1255">list_spreadsheet_jobs</a>(...) -> PaginatedResponseSpreadsheetJob</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List spreadsheet parsing jobs.
Experimental: This endpoint is not yet ready for production use and is subject to change at any time.
</dd>
</dl>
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

client.beta.list_spreadsheet_jobs()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**include_results:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L1257-L1309">create_spreadsheet_job</a>(...) -> SpreadsheetJob</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a spreadsheet parsing job.
Experimental: This endpoint is not yet ready for production use and is subject to change at any time.
</dd>
</dl>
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

client.beta.create_spreadsheet_job(
    file_id="file_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**file_id:** `str` — The ID of the file to parse
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**config:** `typing.Optional[SpreadsheetParsingConfig]` — Configuration for the parsing job
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L1311-L1365">get_spreadsheet_job</a>(...) -> SpreadsheetJob</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a spreadsheet parsing job.

When include_results=True (default), the response will include extracted regions and results
if the job is complete, eliminating the need for a separate /results call.

Experimental: This endpoint is not yet ready for production use and is subject to change at any time.
</dd>
</dl>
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

client.beta.get_spreadsheet_job(
    spreadsheet_job_id="spreadsheet_job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**spreadsheet_job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**include_results:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L1367-L1410">delete_spreadsheet_job</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a spreadsheet parsing job and its associated data.
Experimental: This endpoint is not yet ready for production use and is subject to change at any time.
</dd>
</dl>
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

client.beta.delete_spreadsheet_job(
    spreadsheet_job_id="spreadsheet_job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**spreadsheet_job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L1412-L1472">get_result_region</a>(...) -> PresignedUrl</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generate a presigned URL to download a specific extracted region.
Experimental: This endpoint is not yet ready for production use and is subject to change at any time.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpreadsheetResultType

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.beta.get_result_region(
    spreadsheet_job_id="spreadsheet_job_id",
    region_id="region_id",
    region_type=SpreadsheetResultType.TABLE,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**spreadsheet_job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**region_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**region_type:** `SpreadsheetResultType` 
    
</dd>
</dl>

<dl>
<dd>

**expires_at_seconds:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L1474-L1531">list_directories</a>(...) -> DirectoryQueryResponse</code></summary>
<dl>
<dd>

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

client.beta.list_directories()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**data_source_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**include_deleted:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L1533-L1592">create_directory</a>(...) -> DirectoryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new directory within the specified project.

If data_source_id is provided, validates that the data source exists
and belongs to the same project.
</dd>
</dl>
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

client.beta.create_directory(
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

**name:** `str` — Human-readable name for the directory.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Optional description shown to users.
    
</dd>
</dl>

<dl>
<dd>

**data_source_id:** `typing.Optional[str]` — Optional data source id the directory syncs from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L1594-L1636">get_directory</a>(...) -> DirectoryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a directory by its identifier.
</dd>
</dl>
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

client.beta.get_directory(
    directory_id="directory_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**directory_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L1638-L1679">delete_directory</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Permanently delete a directory.
</dd>
</dl>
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

client.beta.delete_directory(
    directory_id="directory_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**directory_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L1681-L1736">update_directory</a>(...) -> DirectoryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update directory metadata.
</dd>
</dl>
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

client.beta.update_directory(
    directory_id="directory_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**directory_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — Updated name for the directory.
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Updated description for the directory.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L1738-L1784">create_directory_sync_job</a>(...) -> DirectorySyncJobResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new directory sync job.
</dd>
</dl>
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

client.beta.create_directory_sync_job(
    directory_id="directory_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**directory_id:** `str` — Directory being processed
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L1786-L1828">get_directory_sync_job</a>(...) -> DirectorySyncJobResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a directory sync job by ID.
</dd>
</dl>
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

client.beta.get_directory_sync_job(
    job_id="job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L1830-L1903">list_directory_files</a>(...) -> DirectoryFileQueryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all files within the specified directory with optional filtering and pagination.
</dd>
</dl>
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

client.beta.list_directory_files(
    directory_id="directory_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**directory_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**display_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**display_name_contains:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**unique_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**file_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**include_deleted:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L1905-L1969">add_directory_file</a>(...) -> DirectoryFileResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new file within the specified directory.

The directory must exist and belong to the project passed in.
The file_id must be provided and exist in the project.
</dd>
</dl>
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

client.beta.add_directory_file(
    directory_id="directory_id",
    file_id="file_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**directory_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**file_id:** `str` — File ID for the storage location (required).
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**unique_id:** `typing.Optional[str]` — Unique identifier for the file in the directory. If not provided, will use the file's external_file_id or name.
    
</dd>
</dl>

<dl>
<dd>

**display_name:** `typing.Optional[str]` — Display name for the file. If not provided, will use the file's name.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L1971-L2036">upload_file_to_directory</a>(...) -> DirectoryFileResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upload a file directly to a directory.

Uploads a file and creates a directory file entry in a single operation.
If unique_id or display_name are not provided, they will be derived from the file metadata.
</dd>
</dl>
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

client.beta.upload_file_to_directory(
    directory_id="directory_id",
    upload_file="example_upload_file",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**directory_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**upload_file:** `core.File` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**unique_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**display_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**external_file_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L2038-L2088">get_directory_file</a>(...) -> DirectoryFileResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a file by its directory_file_id within the specified directory. If you're trying to get a file by its unique_id, use the list endpoint with a filter instead.
</dd>
</dl>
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

client.beta.get_directory_file(
    directory_id="directory_id",
    directory_file_id="directory_file_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**directory_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**directory_file_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L2090-L2141">delete_directory_file</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a file from the specified directory.

Note: This endpoint uses directory_file_id (the internal ID). If you're trying to delete a file by its unique_id, use the list endpoint with a filter to find the directory_file_id first.
</dd>
</dl>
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

client.beta.delete_directory_file(
    directory_id="directory_id",
    directory_file_id="directory_file_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**directory_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**directory_file_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L2143-L2205">update_directory_file</a>(...) -> DirectoryFileResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update file metadata within the specified directory.

Note: This endpoint uses directory_file_id (the internal ID). If you're trying to update a file by its unique_id, use the list endpoint with a filter to find the directory_file_id first.
</dd>
</dl>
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

client.beta.update_directory_file(
    directory_id="directory_id",
    directory_file_id="directory_file_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**directory_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**directory_file_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**unique_id:** `typing.Optional[str]` — Updated unique identifier.
    
</dd>
</dl>

<dl>
<dd>

**display_name:** `typing.Optional[str]` — Updated display name.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L2207-L2255">list_split_jobs</a>(...) -> SplitJobQueryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List document split jobs.
Experimental: This endpoint is not yet ready for production use and is subject to change at any time.
</dd>
</dl>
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

client.beta.list_split_jobs()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L2257-L2322">create_split_job</a>(...) -> SplitJobResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a document split job.
Experimental: This endpoint is not yet ready for production use and is subject to change at any time.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SplitDocumentInput, SplitCategory

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.beta.create_split_job(
    document_input=SplitDocumentInput(
        type="type",
        value="value",
    ),
    categories=[
        SplitCategory(
            name="name",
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

**document_input:** `SplitDocumentInput` — Document to be split.
    
</dd>
</dl>

<dl>
<dd>

**categories:** `typing.List[SplitCategory]` — Categories to split the document into.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**splitting_strategy:** `typing.Optional[SplitStrategy]` — Strategy for splitting the document.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L2324-L2368">get_split_job</a>(...) -> SplitJobResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a document split job.

Experimental: This endpoint is not yet ready for production use and is subject to change at any time.
</dd>
</dl>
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

client.beta.get_split_job(
    split_job_id="split_job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**split_job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L2370-L2437">list_batch_jobs</a>(...) -> BatchJobQueryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all batch processing jobs for a project with optional filtering.

Returns a paginated list of batch jobs with filters for directory, job type, and status.
Useful for viewing job history, monitoring progress, and finding specific jobs.
</dd>
</dl>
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

client.beta.list_batch_jobs()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**directory_id:** `typing.Optional[str]` — Filter by directory ID
    
</dd>
</dl>

<dl>
<dd>

**job_type:** `typing.Optional[BatchJobType]` — Filter by job type (PARSE, EXTRACT, CLASSIFY)
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[BatchJobStatus]` — Filter by job status (PENDING, RUNNING, COMPLETED, FAILED, CANCELLED)
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of jobs to return
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of jobs to skip for pagination
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L2439-L2512">create_batch_job</a>(...) -> BatchJobResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new batch processing job for a directory.

Processes all files in the specified directory according to the job configuration.
The job runs asynchronously and you can monitor progress using the job status endpoint.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, BatchParseJobRecordCreate

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.beta.create_batch_job(
    job_config=BatchParseJobRecordCreate(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_config:** `BatchJobCreateRequestJobConfig` — Job configuration for batch processing. Can be BatchParseJobRecordCreate or ClassifyJob.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**temporal_namespace:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**directory_id:** `typing.Optional[str]` — ID of the directory containing files to process
    
</dd>
</dl>

<dl>
<dd>

**item_ids:** `typing.Optional[typing.List[str]]` — List of specific item IDs to process. Either this or directory_id must be provided.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of files to fetch per batch from the directory (only used in directory mode)
    
</dd>
</dl>

<dl>
<dd>

**continue_as_new_threshold:** `typing.Optional[int]` — Maximum number of files to process before calling continue-as-new. If None, continue-as-new is called after every batch. (only used in directory mode)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L2514-L2558">get_batch_job_status</a>(...) -> BatchJobStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get detailed status of a batch processing job.

Returns current progress, file counts, and estimated completion time.
</dd>
</dl>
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

client.beta.get_batch_job_status(
    job_id="job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L2560-L2623">list_batch_job_items</a>(...) -> BatchItemListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List items in a batch job with optional status filtering.

Useful for finding failed items, viewing completed items, or debugging issues.
Results are paginated for performance with configurable limit and offset parameters.
</dd>
</dl>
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

client.beta.list_batch_job_items(
    job_id="job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[BatchFileStatus]` — Filter items by status
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of items to return
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of items to skip
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L2625-L2682">cancel_batch_job</a>(...) -> BatchJobCancelResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Cancel a running batch processing job.

Stops processing and marks all pending items as cancelled. Items currently
being processed may complete depending on their state.
</dd>
</dl>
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

client.beta.cancel_batch_job(
    job_id="job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**temporal_namespace:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**reason:** `typing.Optional[str]` — Optional reason for cancelling the job
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta.<a href="src/fern/beta/client.py#L2684-L2739">get_item_processing_results</a>(...) -> ItemProcessingResultsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all processing results for a specific item (lineage query).

Shows complete processing history including what operations have been performed,
with what parameters, and where outputs are stored. Useful for understanding
what processing has already been done to avoid redundant work. Optionally filter
by job type to see only specific processing operations.
</dd>
</dl>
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

client.beta.get_item_processing_results(
    item_id="item_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**item_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**job_type:** `typing.Optional[BatchJobType]` — Filter results by job type
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Alpha
<details><summary><code>client.alpha.<a href="src/fern/alpha/client.py#L39-L74">upload_file_multipart</a>(...) -> ParsingJob</code></summary>
<dl>
<dd>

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

client.alpha.upload_file_multipart()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alpha.<a href="src/fern/alpha/client.py#L76-L170">upload_file_by_id</a>(...) -> ParsingJob</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Parse an already uploaded file by file ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, LlamaParseTierOptions, TierName

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.alpha.upload_file_by_id(
    parse_options=LlamaParseTierOptions(
        tier=TierName.FAST,
    ),
    file_id="file_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**parse_options:** `LlamaParseTierOptions` — Parsing tier and related configuration options
    
</dd>
</dl>

<dl>
<dd>

**file_id:** `str` — ID of an existing file in the project to parse
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**client_name:** `typing.Optional[str]` — Name of the client making the parsing request
    
</dd>
</dl>

<dl>
<dd>

**webhook_configurations:** `typing.Optional[typing.List[LlamaParseWebhookConfiguration]]` — List of webhook configurations for notifications
    
</dd>
</dl>

<dl>
<dd>

**input_options:** `typing.Optional[LlamaParseInputOptions]` — Input format-specific parsing options
    
</dd>
</dl>

<dl>
<dd>

**crop_box:** `typing.Optional[LlamaParseCropBox]` — Document crop box boundaries
    
</dd>
</dl>

<dl>
<dd>

**page_ranges:** `typing.Optional[LlamaParsePageRanges]` — Page range selection options
    
</dd>
</dl>

<dl>
<dd>

**disable_cache:** `typing.Optional[bool]` — Whether to disable caching for this parsing job
    
</dd>
</dl>

<dl>
<dd>

**output_options:** `typing.Optional[LlamaParseOutputOptions]` — Output format and styling options
    
</dd>
</dl>

<dl>
<dd>

**processing_control:** `typing.Optional[LlamaParseProcessingControl]` — Job processing control and failure handling
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alpha.<a href="src/fern/alpha/client.py#L172-L271">upload_file_by_url</a>(...) -> ParsingJob</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Parse a document from a URL.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, LlamaParseTierOptions, TierName

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.alpha.upload_file_by_url(
    parse_options=LlamaParseTierOptions(
        tier=TierName.FAST,
    ),
    source_url="source_url",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**parse_options:** `LlamaParseTierOptions` — Parsing tier and related configuration options
    
</dd>
</dl>

<dl>
<dd>

**source_url:** `str` — Source URL to fetch document from
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**client_name:** `typing.Optional[str]` — Name of the client making the parsing request
    
</dd>
</dl>

<dl>
<dd>

**webhook_configurations:** `typing.Optional[typing.List[LlamaParseWebhookConfiguration]]` — List of webhook configurations for notifications
    
</dd>
</dl>

<dl>
<dd>

**input_options:** `typing.Optional[LlamaParseInputOptions]` — Input format-specific parsing options
    
</dd>
</dl>

<dl>
<dd>

**crop_box:** `typing.Optional[LlamaParseCropBox]` — Document crop box boundaries
    
</dd>
</dl>

<dl>
<dd>

**page_ranges:** `typing.Optional[LlamaParsePageRanges]` — Page range selection options
    
</dd>
</dl>

<dl>
<dd>

**disable_cache:** `typing.Optional[bool]` — Whether to disable caching for this parsing job
    
</dd>
</dl>

<dl>
<dd>

**output_options:** `typing.Optional[LlamaParseOutputOptions]` — Output format and styling options
    
</dd>
</dl>

<dl>
<dd>

**processing_control:** `typing.Optional[LlamaParseProcessingControl]` — Job processing control and failure handling
    
</dd>
</dl>

<dl>
<dd>

**http_proxy:** `typing.Optional[str]` — HTTP proxy URL for network requests
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alpha.<a href="src/fern/alpha/client.py#L273-L312">get_markdown_template</a>(...) -> MarkdownResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a job's markdown result by id
</dd>
</dl>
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

client.alpha.get_markdown_template(
    job_id="job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alpha.<a href="src/fern/alpha/client.py#L314-L353">get_text_template</a>(...) -> TextResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a job's text result by id
</dd>
</dl>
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

client.alpha.get_text_template(
    job_id="job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alpha.<a href="src/fern/alpha/client.py#L355-L394">get_structured_template</a>(...) -> StructuredResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a job's structured result by id
</dd>
</dl>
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

client.alpha.get_structured_template(
    job_id="job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

