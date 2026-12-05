# Reference
<details><summary><code>client.<a href="src/fern/client.py#L213-L279">create_batch_job_v1batch_jobs_post</a>(...) -> CreateBatchJobV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Runs a batch job.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, BatchJobSerializationFormat, CreateBatchJobResourceRequests

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.create_batch_job_v1batch_jobs_post(
    model_bundle_id="model_bundle_id",
    input_path="input_path",
    serialization_format=BatchJobSerializationFormat.JSON,
    labels={
        "key": "value"
    },
    resource_requests=CreateBatchJobResourceRequests(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_bundle_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**input_path:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**serialization_format:** `BatchJobSerializationFormat` 
    
</dd>
</dl>

<dl>
<dd>

**labels:** `typing.Dict[str, str]` 
    
</dd>
</dl>

<dl>
<dd>

**resource_requests:** `CreateBatchJobResourceRequests` 
    
</dd>
</dl>

<dl>
<dd>

**timeout_seconds:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L281-L315">get_batch_job_v1batch_jobs_batch_job_id_get</a>(...) -> GetBatchJobV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a batch job.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_batch_job_v1batch_jobs_batch_job_id_get(
    batch_job_id="batch_job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**batch_job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L317-L354">update_batch_job_v1batch_jobs_batch_job_id_put</a>(...) -> UpdateBatchJobV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a batch job.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.update_batch_job_v1batch_jobs_batch_job_id_put(
    batch_job_id="batch_job_id",
    cancel=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**batch_job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**cancel:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L356-L388">list_docker_image_batch_jobs_v1docker_image_batch_jobs_get</a>(...) -> ListDockerImageBatchJobsV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists docker image batch jobs spawned by trigger with given ID
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.list_docker_image_batch_jobs_v1docker_image_batch_jobs_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**trigger_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L390-L446">create_docker_image_batch_job_v1docker_image_batch_jobs_post</a>(...) -> CreateDockerImageBatchJobV1Response</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.create_docker_image_batch_job_v1docker_image_batch_jobs_post(
    labels={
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

**labels:** `typing.Dict[str, str]` 
    
</dd>
</dl>

<dl>
<dd>

**docker_image_batch_job_bundle_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**docker_image_batch_job_bundle_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**job_config:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**resource_requests:** `typing.Optional[CreateDockerImageBatchJobResourceRequests]` 
    
</dd>
</dl>

<dl>
<dd>

**override_job_max_runtime_s:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L448-L480">get_docker_image_batch_job_v1docker_image_batch_jobs_batch_job_id_get</a>(...) -> GetDockerImageBatchJobV1Response</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_docker_image_batch_job_v1docker_image_batch_jobs_batch_job_id_get(
    batch_job_id="batch_job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**batch_job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L482-L517">update_docker_image_batch_job_v1docker_image_batch_jobs_batch_job_id_put</a>(...) -> UpdateDockerImageBatchJobV1Response</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.update_docker_image_batch_job_v1docker_image_batch_jobs_batch_job_id_put(
    batch_job_id="batch_job_id",
    cancel=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**batch_job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**cancel:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L519-L585">create_async_inference_task_v1async_tasks_post</a>(...) -> CreateAsyncTaskV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Runs an async inference prediction.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.create_async_inference_task_v1async_tasks_post(
    model_endpoint_id="model_endpoint_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_endpoint_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**args:** `typing.Optional[RequestSchema]` 
    
</dd>
</dl>

<dl>
<dd>

**cloudpickle:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**callback_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**callback_auth:** `typing.Optional[CallbackAuth]` 
    
</dd>
</dl>

<dl>
<dd>

**return_pickled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**destination_path:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L587-L621">get_async_inference_task_v1async_tasks_task_id_get</a>(...) -> GetAsyncTaskV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the status of an async inference task.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_async_inference_task_v1async_tasks_task_id_get(
    task_id="task_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**task_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L623-L697">create_sync_inference_task_v1sync_tasks_post</a>(...) -> SyncEndpointPredictV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Runs a sync inference prediction.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.create_sync_inference_task_v1sync_tasks_post(
    model_endpoint_id="model_endpoint_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_endpoint_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `SyncEndpointPredictV1Request` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L699-L773">create_streaming_inference_task_v1streaming_tasks_post</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Runs a streaming inference prediction.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.create_streaming_inference_task_v1streaming_tasks_post(
    model_endpoint_id="model_endpoint_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_endpoint_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `SyncEndpointPredictV1Request` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L775-L813">list_model_bundles_v1model_bundles_get</a>(...) -> ListModelBundlesV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the ModelBundles owned by the current owner.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.list_model_bundles_v1model_bundles_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[ModelBundleOrderBy]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L815-L892">create_model_bundle_v1model_bundles_post</a>(...) -> CreateModelBundleV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a ModelBundle for the current user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ModelBundleEnvironmentParams, ModelBundleFrameworkType, ModelBundlePackagingType

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.create_model_bundle_v1model_bundles_post(
    name="name",
    location="location",
    requirements=[
        "requirements"
    ],
    env_params=ModelBundleEnvironmentParams(
        framework_type=ModelBundleFrameworkType.PYTORCH,
    ),
    packaging_type=ModelBundlePackagingType.CLOUDPICKLE,
)

```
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

**location:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**requirements:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**env_params:** `ModelBundleEnvironmentParams` 
    
</dd>
</dl>

<dl>
<dd>

**packaging_type:** `ModelBundlePackagingType` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**app_config:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**schema_location:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L894-L936">clone_model_bundle_with_changes_v1model_bundles_clone_with_changes_post</a>(...) -> CreateModelBundleV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a ModelBundle by cloning an existing one and then applying changes on top.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.clone_model_bundle_with_changes_v1model_bundles_clone_with_changes_post(
    original_model_bundle_id="original_model_bundle_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**original_model_bundle_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**new_app_config:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L938-L972">get_latest_model_bundle_v1model_bundles_latest_get</a>(...) -> ModelBundleV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the latest Model Bundle with the given name owned by the current owner.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_latest_model_bundle_v1model_bundles_latest_get(
    model_name="model_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L974-L1008">get_model_bundle_v1model_bundles_model_bundle_id_get</a>(...) -> ModelBundleV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the details for a given ModelBundle owned by the current owner.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_model_bundle_v1model_bundles_model_bundle_id_get(
    model_bundle_id="model_bundle_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_bundle_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1010-L1048">list_model_bundles_v2model_bundles_get</a>(...) -> ListModelBundlesV2Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the ModelBundles owned by the current owner.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.list_model_bundles_v2model_bundles_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[ModelBundleOrderBy]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1050-L1115">create_model_bundle_v2model_bundles_post</a>(...) -> CreateModelBundleV2Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a ModelBundle for the current user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CreateModelBundleV2RequestFlavor_CloudpickleArtifact, CloudpickleArtifactFlavorFramework_CustomBaseImage

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.create_model_bundle_v2model_bundles_post(
    name="name",
    schema_location="schema_location",
    flavor=CreateModelBundleV2RequestFlavor_CloudpickleArtifact(
        requirements=[
            "requirements"
        ],
        framework=CloudpickleArtifactFlavorFramework_CustomBaseImage(
            image_repository="image_repository",
            image_tag="image_tag",
        ),
        location="location",
        load_predict_fn="load_predict_fn",
        load_model_fn="load_model_fn",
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

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**schema_location:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**flavor:** `CreateModelBundleV2RequestFlavor` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1117-L1159">clone_model_bundle_with_changes_v2model_bundles_clone_with_changes_post</a>(...) -> CreateModelBundleV2Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a ModelBundle by cloning an existing one and then applying changes on top.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.clone_model_bundle_with_changes_v2model_bundles_clone_with_changes_post(
    original_model_bundle_id="original_model_bundle_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**original_model_bundle_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**new_app_config:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1161-L1195">get_latest_model_bundle_v2model_bundles_latest_get</a>(...) -> ModelBundleV2Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the latest Model Bundle with the given name owned by the current owner.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_latest_model_bundle_v2model_bundles_latest_get(
    model_name="model_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1197-L1231">get_model_bundle_v2model_bundles_model_bundle_id_get</a>(...) -> ModelBundleV2Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the details for a given ModelBundle owned by the current owner.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_model_bundle_v2model_bundles_model_bundle_id_get(
    model_bundle_id="model_bundle_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_bundle_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1233-L1271">list_model_endpoints_v1model_endpoints_get</a>(...) -> ListModelEndpointsV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the Models owned by the current owner.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.list_model_endpoints_v1model_endpoints_get()

```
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

**order_by:** `typing.Optional[ModelEndpointOrderBy]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1273-L1425">create_model_endpoint_v1model_endpoints_post</a>(...) -> CreateModelEndpointV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a Model for the current user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ModelEndpointType

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.create_model_endpoint_v1model_endpoints_post(
    name="name",
    model_bundle_id="model_bundle_id",
    endpoint_type=ModelEndpointType.ASYNC,
    metadata={
        "key": "value"
    },
    cpus="cpus",
    gpus=1,
    memory="memory",
    storage="storage",
    min_workers=1,
    max_workers=1,
    per_worker=1,
    labels={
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

**model_bundle_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**endpoint_type:** `ModelEndpointType` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**cpus:** `CreateModelEndpointV1RequestCpus` 
    
</dd>
</dl>

<dl>
<dd>

**gpus:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**memory:** `CreateModelEndpointV1RequestMemory` 
    
</dd>
</dl>

<dl>
<dd>

**storage:** `CreateModelEndpointV1RequestStorage` 
    
</dd>
</dl>

<dl>
<dd>

**min_workers:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**max_workers:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**per_worker:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**labels:** `typing.Dict[str, str]` 
    
</dd>
</dl>

<dl>
<dd>

**post_inference_hooks:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**gpu_type:** `typing.Optional[GpuType]` 
    
</dd>
</dl>

<dl>
<dd>

**nodes_per_worker:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**optimize_costs:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**concurrent_requests_per_worker:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**forwarder_max_concurrency:** `typing.Optional[int]` — Max in-flight requests admitted by the HTTP forwarder container, independent of `per_worker` / autoscaling. When None (default), the forwarder inherits its `--concurrency` flag from `per_worker` (current behavior). Upper bound matches LIRA's FORWARDER_MAX_CONCURRENCY_LIMIT.
    
</dd>
</dl>

<dl>
<dd>

**prewarm:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**high_priority:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**billing_tags:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**default_callback_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**default_callback_auth:** `typing.Optional[CallbackAuth]` 
    
</dd>
</dl>

<dl>
<dd>

**public_inference:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**queue_message_timeout_seconds:** `typing.Optional[int]` — For async endpoints, the queue message visibility/lock timeout in seconds. Controls how long a worker has to process a message before it becomes visible again (SQS VisibilityTimeout / ASB lock_duration). Note: Azure Service Bus has a maximum of 300 seconds; values above this will be clamped.
    
</dd>
</dl>

<dl>
<dd>

**task_expires_seconds:** `typing.Optional[int]` — For async endpoints, how long a task can wait in queue before expiring (in seconds). Default: 86400 (24 hours).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1427-L1461">get_model_endpoint_v1model_endpoints_model_endpoint_id_get</a>(...) -> GetModelEndpointV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Describe the Model endpoint with given ID.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_model_endpoint_v1model_endpoints_model_endpoint_id_get(
    model_endpoint_id="model_endpoint_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_endpoint_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1463-L1596">update_model_endpoint_v1model_endpoints_model_endpoint_id_put</a>(...) -> UpdateModelEndpointV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the Model endpoint.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.update_model_endpoint_v1model_endpoints_model_endpoint_id_put(
    model_endpoint_id="model_endpoint_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_endpoint_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**model_bundle_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**post_inference_hooks:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**cpus:** `typing.Optional[UpdateModelEndpointV1RequestCpus]` 
    
</dd>
</dl>

<dl>
<dd>

**gpus:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**memory:** `typing.Optional[UpdateModelEndpointV1RequestMemory]` 
    
</dd>
</dl>

<dl>
<dd>

**gpu_type:** `typing.Optional[GpuType]` 
    
</dd>
</dl>

<dl>
<dd>

**storage:** `typing.Optional[UpdateModelEndpointV1RequestStorage]` 
    
</dd>
</dl>

<dl>
<dd>

**optimize_costs:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**min_workers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_workers:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**per_worker:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**concurrent_requests_per_worker:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**forwarder_max_concurrency:** `typing.Optional[int]` — Max in-flight requests admitted by the HTTP forwarder container, independent of `per_worker` / autoscaling. When None (default), the forwarder inherits its `--concurrency` flag from `per_worker` (current behavior). Upper bound matches LIRA's FORWARDER_MAX_CONCURRENCY_LIMIT.
    
</dd>
</dl>

<dl>
<dd>

**labels:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**prewarm:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**high_priority:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**billing_tags:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**default_callback_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**default_callback_auth:** `typing.Optional[CallbackAuth]` 
    
</dd>
</dl>

<dl>
<dd>

**public_inference:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**queue_message_timeout_seconds:** `typing.Optional[int]` — For async endpoints, the queue message visibility/lock timeout in seconds. Controls how long a worker has to process a message before it becomes visible again (SQS VisibilityTimeout / ASB lock_duration). Note: Azure Service Bus has a maximum of 300 seconds; values above this will be clamped.
    
</dd>
</dl>

<dl>
<dd>

**task_expires_seconds:** `typing.Optional[int]` — For async endpoints, how long a task can wait in queue before expiring (in seconds). Default: 86400 (24 hours).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1598-L1632">delete_model_endpoint_v1model_endpoints_model_endpoint_id_delete</a>(...) -> DeleteModelEndpointV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the Models owned by the current owner.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.delete_model_endpoint_v1model_endpoints_model_endpoint_id_delete(
    model_endpoint_id="model_endpoint_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_endpoint_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1634-L1668">restart_model_endpoint_v1model_endpoints_model_endpoint_id_restart_post</a>(...) -> RestartModelEndpointV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Restarts the Model endpoint.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.restart_model_endpoint_v1model_endpoints_model_endpoint_id_restart_post(
    model_endpoint_id="model_endpoint_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_endpoint_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1670-L1700">get_model_endpoints_schema_v1model_endpoints_schema_json_get</a>() -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the schemas of the Model Endpoints owned by the current owner.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_model_endpoints_schema_v1model_endpoints_schema_json_get()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L1702-L1730">get_model_endpoints_api_v1model_endpoints_api_get</a>() -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Shows the API of the Model Endpoints owned by the current owner.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_model_endpoints_api_v1model_endpoints_api_get()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L1732-L1770">list_docker_image_batch_job_model_bundles_v1docker_image_batch_job_bundles_get</a>(...) -> ListDockerImageBatchJobBundleV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists docker image batch job bundles owned by current owner
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.list_docker_image_batch_job_model_bundles_v1docker_image_batch_job_bundles_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bundle_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[ModelBundleOrderBy]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1772-L1841">create_docker_image_batch_job_bundle_v1docker_image_batch_job_bundles_post</a>(...) -> CreateDockerImageBatchJobBundleV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a docker iamge batch job bundle
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.create_docker_image_batch_job_bundle_v1docker_image_batch_job_bundles_post(
    name="name",
    image_repository="image_repository",
    image_tag="image_tag",
    command=[
        "command"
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

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**image_repository:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**image_tag:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**command:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**env:** `typing.Optional[typing.Dict[str, str]]` 
    
</dd>
</dl>

<dl>
<dd>

**mount_location:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**resource_requests:** `typing.Optional[CreateDockerImageBatchJobResourceRequests]` 
    
</dd>
</dl>

<dl>
<dd>

**public:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1843-L1879">get_latest_docker_image_batch_job_bundle_v1docker_image_batch_job_bundles_latest_get</a>(...) -> DockerImageBatchJobBundleV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets latest Docker Image Batch Job Bundle with given name owned by the current owner
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_latest_docker_image_batch_job_bundle_v1docker_image_batch_job_bundles_latest_get(
    bundle_name="bundle_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bundle_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1881-L1915">get_docker_image_batch_job_model_bundle_v1docker_image_batch_job_bundles_docker_image_batch_job_bundle_id_get</a>(...) -> DockerImageBatchJobBundleV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get details for a given DockerImageBatchJobBundle owned by the current owner
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_docker_image_batch_job_model_bundle_v1docker_image_batch_job_bundles_docker_image_batch_job_bundle_id_get(
    docker_image_batch_job_bundle_id="docker_image_batch_job_bundle_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**docker_image_batch_job_bundle_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1917-L1955">list_model_endpoints_v1llm_model_endpoints_get</a>(...) -> ListLlmModelEndpointsV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the LLM model endpoints owned by the current owner, plus all public_inference LLMs.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.list_model_endpoints_v1llm_model_endpoints_get()

```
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

**order_by:** `typing.Optional[ModelEndpointOrderBy]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1957-L1997">create_model_endpoint_v1llm_model_endpoints_post</a>(...) -> CreateLlmModelEndpointV1Response</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CreateLlmModelEndpointV1Request_Vllm

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.create_model_endpoint_v1llm_model_endpoints_post(
    request=CreateLlmModelEndpointV1Request_Vllm(
        name="name",
        model_name="model_name",
        metadata={
            "key": "value"
        },
        min_workers=1,
        max_workers=1,
        per_worker=1,
        labels={
            "key": "value"
        },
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

**request:** `CreateLlmModelEndpointV1Request` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1999-L2033">get_model_endpoint_v1llm_model_endpoints_model_endpoint_name_get</a>(...) -> GetLlmModelEndpointV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Describe the LLM Model endpoint with given name.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_model_endpoint_v1llm_model_endpoints_model_endpoint_name_get(
    model_endpoint_name="model_endpoint_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_endpoint_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2035-L2076">update_model_endpoint_v1llm_model_endpoints_model_endpoint_name_put</a>(...) -> UpdateLlmModelEndpointV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates an LLM endpoint for the current user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, UpdateLlmModelEndpointV1Request_Vllm

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.update_model_endpoint_v1llm_model_endpoints_model_endpoint_name_put(
    model_endpoint_name="model_endpoint_name",
    request=UpdateLlmModelEndpointV1Request_Vllm(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_endpoint_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `UpdateLlmModelEndpointV1Request` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2078-L2110">delete_llm_model_endpoint_v1llm_model_endpoints_model_endpoint_name_delete</a>(...) -> DeleteLlmEndpointResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.delete_llm_model_endpoint_v1llm_model_endpoints_model_endpoint_name_delete(
    model_endpoint_name="model_endpoint_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_endpoint_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2112-L2213">create_completion_sync_task_v1llm_completions_sync_post</a>(...) -> CompletionSyncV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Runs a sync prompt completion on an LLM.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.create_completion_sync_task_v1llm_completions_sync_post(
    model_endpoint_name="model_endpoint_name",
    prompt="prompt",
    max_new_tokens=1,
    temperature=1.1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_endpoint_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**prompt:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**max_new_tokens:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**temperature:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**stop_sequences:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**return_token_log_probs:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**presence_penalty:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**frequency_penalty:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**top_k:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**top_p:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**include_stop_str_in_output:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**guided_json:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**guided_regex:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**guided_choice:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**guided_grammar:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**skip_special_tokens:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2215-L2316">create_completion_stream_task_v1llm_completions_stream_post</a>(...) -> CompletionStreamV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Runs a stream prompt completion on an LLM.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.create_completion_stream_task_v1llm_completions_stream_post(
    model_endpoint_name="model_endpoint_name",
    prompt="prompt",
    max_new_tokens=1,
    temperature=1.1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_endpoint_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**prompt:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**max_new_tokens:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**temperature:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**stop_sequences:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**return_token_log_probs:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**presence_penalty:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**frequency_penalty:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**top_k:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**top_p:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**include_stop_str_in_output:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**guided_json:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**guided_regex:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**guided_choice:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**guided_grammar:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**skip_special_tokens:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2318-L2344">list_fine_tunes_v1llm_fine_tunes_get</a>() -> ListFineTunesResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.list_fine_tunes_v1llm_fine_tunes_get()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L2346-L2404">create_fine_tune_v1llm_fine_tunes_post</a>(...) -> CreateFineTuneResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.create_fine_tune_v1llm_fine_tunes_post(
    model="model",
    training_file="training_file",
    hyperparameters={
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

**model:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**training_file:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**hyperparameters:** `typing.Dict[str, CreateFineTuneRequestHyperparametersValue]` 
    
</dd>
</dl>

<dl>
<dd>

**validation_file:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**suffix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**wandb_config:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2406-L2438">get_fine_tune_v1llm_fine_tunes_fine_tune_id_get</a>(...) -> GetFineTuneResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_fine_tune_v1llm_fine_tunes_fine_tune_id_get(
    fine_tune_id="fine_tune_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**fine_tune_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2440-L2472">cancel_fine_tune_v1llm_fine_tunes_fine_tune_id_cancel_put</a>(...) -> CancelFineTuneResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.cancel_fine_tune_v1llm_fine_tunes_fine_tune_id_cancel_put(
    fine_tune_id="fine_tune_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**fine_tune_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2474-L2506">get_fine_tune_events_v1llm_fine_tunes_fine_tune_id_events_get</a>(...) -> GetFineTuneEventsResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_fine_tune_events_v1llm_fine_tunes_fine_tune_id_events_get(
    fine_tune_id="fine_tune_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**fine_tune_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2508-L2548">download_model_endpoint_v1llm_model_endpoints_download_post</a>(...) -> ModelDownloadResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.download_model_endpoint_v1llm_model_endpoints_download_post(
    model_name="model_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_name:** `str` — Name of the fine tuned model
    
</dd>
</dl>

<dl>
<dd>

**download_format:** `typing.Optional[str]` — Format that you want the downloaded urls to be compatible with. Currently only supports hugging_face
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2550-L2660">create_batch_completions_v1llm_batch_completions_post</a>(...) -> CreateBatchCompletionsV1Response</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CreateBatchCompletionsV1ModelConfig

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.create_batch_completions_v1llm_batch_completions_post(
    output_data_path="output_data_path",
    model_config=CreateBatchCompletionsV1ModelConfig(
        model="mixtral-8x7b-instruct",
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

**output_data_path:** `str` — Path to the output file. The output file will be a JSON file of type List[CompletionOutput].
    
</dd>
</dl>

<dl>
<dd>

**model_config:** `CreateBatchCompletionsV1ModelConfig` 
    
</dd>
</dl>

<dl>
<dd>

**input_data_path:** `typing.Optional[str]` — Path to the input file. The input file should be a JSON file of type List[CreateBatchCompletionsRequestContent].
    
</dd>
</dl>

<dl>
<dd>

**labels:** `typing.Optional[typing.Dict[str, str]]` — Labels to attach to the batch inference job.
    
</dd>
</dl>

<dl>
<dd>

**data_parallelism:** `typing.Optional[int]` — Number of replicas to run the batch inference. More replicas are slower to schedule but faster to inference.
    
</dd>
</dl>

<dl>
<dd>

**max_runtime_sec:** `typing.Optional[int]` — Maximum runtime of the batch inference in seconds. Default to one day.
    
</dd>
</dl>

<dl>
<dd>

**priority:** `typing.Optional[str]` — Priority of the batch inference job. Default to None.
    
</dd>
</dl>

<dl>
<dd>

**tool_config:** `typing.Optional[ToolConfig]` 


Configuration for tool use.
NOTE: this config is highly experimental and signature will change significantly in future iterations.
    
</dd>
</dl>

<dl>
<dd>

**cpus:** `typing.Optional[CreateBatchCompletionsV1RequestCpus]` — CPUs to use for the batch inference.
    
</dd>
</dl>

<dl>
<dd>

**gpus:** `typing.Optional[int]` — Number of GPUs to use for the batch inference.
    
</dd>
</dl>

<dl>
<dd>

**memory:** `typing.Optional[CreateBatchCompletionsV1RequestMemory]` — Amount of memory to use for the batch inference.
    
</dd>
</dl>

<dl>
<dd>

**gpu_type:** `typing.Optional[GpuType]` — GPU type to use for the batch inference.
    
</dd>
</dl>

<dl>
<dd>

**storage:** `typing.Optional[CreateBatchCompletionsV1RequestStorage]` — Storage to use for the batch inference.
    
</dd>
</dl>

<dl>
<dd>

**nodes_per_worker:** `typing.Optional[int]` — Number of nodes per worker for the batch inference.
    
</dd>
</dl>

<dl>
<dd>

**content:** `typing.Optional[CreateBatchCompletionsV1RequestContent]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2662-L2686">list_files_v1files_get</a>() -> ListFilesResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.list_files_v1files_get()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L2688-L2717">upload_file_v1files_post</a>(...) -> UploadFileResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.upload_file_v1files_post(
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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2719-L2749">get_file_v1files_file_id_get</a>(...) -> GetFileResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_file_v1files_file_id_get(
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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2751-L2781">delete_file_v1files_file_id_delete</a>(...) -> DeleteFileResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.delete_file_v1files_file_id_delete(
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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2783-L2817">get_file_content_v1files_file_id_content_get</a>(...) -> GetFileContentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Describe the LLM Model endpoint with given name.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_file_content_v1files_file_id_content_get(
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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2819-L2847">list_triggers_v1triggers_get</a>() -> ListTriggersV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists descriptions of all triggers
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.list_triggers_v1triggers_get()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L2849-L2905">create_trigger_v1triggers_post</a>(...) -> CreateTriggerV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates and runs a trigger
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.create_trigger_v1triggers_post(
    name="name",
    cron_schedule="cron_schedule",
    bundle_id="bundle_id",
)

```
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

**cron_schedule:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**bundle_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**default_job_config:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**default_job_metadata:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2907-L2939">get_trigger_v1triggers_trigger_id_get</a>(...) -> GetTriggerV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Describes the trigger with the given ID
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_trigger_v1triggers_trigger_id_get(
    trigger_id="trigger_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**trigger_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2941-L2984">update_trigger_v1triggers_trigger_id_put</a>(...) -> UpdateTriggerV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the trigger with the given ID
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.update_trigger_v1triggers_trigger_id_put(
    trigger_id="trigger_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**trigger_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**cron_schedule:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**suspend:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2986-L3020">delete_trigger_v1triggers_trigger_id_delete</a>(...) -> DeleteTriggerV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the trigger with the given ID
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.delete_trigger_v1triggers_trigger_id_delete(
    trigger_id="trigger_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**trigger_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3022-L3136">batch_completions_v2batch_completions_post</a>(...) -> BatchCompletionsJob</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, BatchCompletionsModelConfig

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.batch_completions_v2batch_completions_post(
    output_data_path="output_data_path",
    model_config=BatchCompletionsModelConfig(
        model="mixtral-8x7b-instruct",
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

**output_data_path:** `str` — Path to the output file. The output file will be a JSON file of type List[CompletionOutput].
    
</dd>
</dl>

<dl>
<dd>

**model_config:** `BatchCompletionsModelConfig` — Model configuration for the batch inference. Hardware configurations are inferred.
    
</dd>
</dl>

<dl>
<dd>

**input_data_path:** `typing.Optional[str]` — Path to the input file. The input file should be a JSON file of type List[CreateBatchCompletionsRequestContent].
    
</dd>
</dl>

<dl>
<dd>

**labels:** `typing.Optional[typing.Dict[str, str]]` — Labels to attach to the batch inference job.
    
</dd>
</dl>

<dl>
<dd>

**data_parallelism:** `typing.Optional[int]` — Number of replicas to run the batch inference. More replicas are slower to schedule but faster to inference.
    
</dd>
</dl>

<dl>
<dd>

**max_runtime_sec:** `typing.Optional[int]` — Maximum runtime of the batch inference in seconds. Default to one day.
    
</dd>
</dl>

<dl>
<dd>

**priority:** `typing.Optional[str]` — Priority of the batch inference job. Default to None.
    
</dd>
</dl>

<dl>
<dd>

**tool_config:** `typing.Optional[ToolConfig]` 


Configuration for tool use.
NOTE: this config is highly experimental and signature will change significantly in future iterations.
    
</dd>
</dl>

<dl>
<dd>

**cpus:** `typing.Optional[CreateBatchCompletionsV2RequestCpus]` — CPUs to use for the batch inference.
    
</dd>
</dl>

<dl>
<dd>

**gpus:** `typing.Optional[int]` — Number of GPUs to use for the batch inference.
    
</dd>
</dl>

<dl>
<dd>

**memory:** `typing.Optional[CreateBatchCompletionsV2RequestMemory]` — Amount of memory to use for the batch inference.
    
</dd>
</dl>

<dl>
<dd>

**gpu_type:** `typing.Optional[GpuType]` — GPU type to use for the batch inference.
    
</dd>
</dl>

<dl>
<dd>

**storage:** `typing.Optional[CreateBatchCompletionsV2RequestStorage]` — Storage to use for the batch inference.
    
</dd>
</dl>

<dl>
<dd>

**nodes_per_worker:** `typing.Optional[int]` — Number of nodes per worker for the batch inference.
    
</dd>
</dl>

<dl>
<dd>

**content:** `typing.Optional[CreateBatchCompletionsV2RequestContent]` 


Either `input_data_path` or `content` needs to be provided.
When input_data_path is provided, the input file should be a JSON file of type List[CreateBatchCompletionsRequestContent].
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3138-L3170">get_batch_completion_v2batch_completions_batch_completion_id_get</a>(...) -> GetBatchCompletionV2Response</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.get_batch_completion_v2batch_completions_batch_completion_id_get(
    batch_completion_id="batch_completion_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**batch_completion_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3172-L3216">update_batch_completion_v2batch_completions_batch_completion_id_post</a>(...) -> UpdateBatchCompletionsV2Response</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.update_batch_completion_v2batch_completions_batch_completion_id_post(
    batch_completion_id="batch_completion_id",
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

**batch_completion_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**job_id:** `str` — ID of the batch completions job
    
</dd>
</dl>

<dl>
<dd>

**priority:** `typing.Optional[str]` — Priority of the batch inference job. Default to None.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3218-L3252">cancel_batch_completion_v2batch_completions_batch_completion_id_actions_cancel_post</a>(...) -> CancelBatchCompletionsV2Response</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.cancel_batch_completion_v2batch_completions_batch_completion_id_actions_cancel_post(
    batch_completion_id="batch_completion_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**batch_completion_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3254-L3657">chat_completion_v2chat_completions_post</a>(...) -> ChatCompletionV2ChatCompletionsPostResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ChatCompletionRequestMessage_Developer

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.chat_completion_v2chat_completions_post(
    messages=[
        ChatCompletionRequestMessage_Developer(
            content="content",
        )
    ],
    model="mixtral-8x7b-instruct",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**messages:** `typing.List[ChatCompletionRequestMessage]` 

A list of messages comprising the conversation so far. Depending on the
[model](/docs/models) you use, different message types (modalities) are
supported, like [text](/docs/guides/text-generation),
[images](/docs/guides/vision), and [audio](/docs/guides/audio).
    
</dd>
</dl>

<dl>
<dd>

**model:** `str` — ID of the model to use.
    
</dd>
</dl>

<dl>
<dd>

**best_of:** `typing.Optional[int]` 

Number of output sequences that are generated from the prompt.
            From these `best_of` sequences, the top `n` sequences are returned.
            `best_of` must be greater than or equal to `n`. This is treated as
            the beam width when `use_beam_search` is True. By default, `best_of`
            is set to `n`.
    
</dd>
</dl>

<dl>
<dd>

**top_k:** `typing.Optional[int]` — Controls the number of top tokens to consider. -1 means consider all tokens.
    
</dd>
</dl>

<dl>
<dd>

**min_p:** `typing.Optional[float]` 

Float that represents the minimum probability for a token to be
            considered, relative to the probability of the most likely token.
            Must be in [0, 1]. Set to 0 to disable this.
    
</dd>
</dl>

<dl>
<dd>

**use_beam_search:** `typing.Optional[bool]` — Whether to use beam search for sampling.
    
</dd>
</dl>

<dl>
<dd>

**length_penalty:** `typing.Optional[float]` 

Float that penalizes sequences based on their length.
            Used in beam search.
    
</dd>
</dl>

<dl>
<dd>

**repetition_penalty:** `typing.Optional[float]` 

Float that penalizes new tokens based on whether
            they appear in the prompt and the generated text so far. Values > 1
            encourage the model to use new tokens, while values < 1 encourage
            the model to repeat tokens.
    
</dd>
</dl>

<dl>
<dd>

**early_stopping:** `typing.Optional[bool]` 

Controls the stopping condition for beam search. It
            accepts the following values: `True`, where the generation stops as
            soon as there are `best_of` complete candidates; `False`, where an
            heuristic is applied and the generation stops when is it very
            unlikely to find better candidates; `"never"`, where the beam search
            procedure only stops when there cannot be better candidates
            (canonical beam search algorithm).
    
</dd>
</dl>

<dl>
<dd>

**stop_token_ids:** `typing.Optional[typing.List[int]]` 

List of tokens that stop the generation when they are
            generated. The returned output will contain the stop tokens unless
            the stop tokens are special tokens.
    
</dd>
</dl>

<dl>
<dd>

**include_stop_str_in_output:** `typing.Optional[bool]` 

Whether to include the stop strings in
            output text. Defaults to False.
    
</dd>
</dl>

<dl>
<dd>

**ignore_eos:** `typing.Optional[bool]` 

Whether to ignore the EOS token and continue generating
            tokens after the EOS token is generated.
    
</dd>
</dl>

<dl>
<dd>

**min_tokens:** `typing.Optional[int]` 

Minimum number of tokens to generate per output sequence
            before EOS or stop_token_ids can be generated
    
</dd>
</dl>

<dl>
<dd>

**skip_special_tokens:** `typing.Optional[bool]` — Whether to skip special tokens in the output. Only supported in vllm.
    
</dd>
</dl>

<dl>
<dd>

**spaces_between_special_tokens:** `typing.Optional[bool]` — Whether to add spaces between special tokens in the output. Only supported in vllm.
    
</dd>
</dl>

<dl>
<dd>

**echo:** `typing.Optional[bool]` — If true, the new message will be prepended with the last message if they belong to the same role.
    
</dd>
</dl>

<dl>
<dd>

**add_generation_prompt:** `typing.Optional[bool]` — If true, the generation prompt will be added to the chat template. This is a parameter used by chat template in tokenizer config of the model.
    
</dd>
</dl>

<dl>
<dd>

**continue_final_message:** `typing.Optional[bool]` — If this is set, the chat will be formatted so that the final message in the chat is open-ended, without any EOS tokens. The model will continue this message rather than starting a new one. This allows you to "prefill" part of the model's response for it. Cannot be used at the same time as `add_generation_prompt`.
    
</dd>
</dl>

<dl>
<dd>

**add_special_tokens:** `typing.Optional[bool]` — If true, special tokens (e.g. BOS) will be added to the prompt on top of what is added by the chat template. For most models, the chat template takes care of adding the special tokens so this should be set to false (as is the default).
    
</dd>
</dl>

<dl>
<dd>

**documents:** `typing.Optional[typing.List[typing.Dict[str, str]]]` — A list of dicts representing documents that will be accessible to the model if it is performing RAG (retrieval-augmented generation). If the template does not support RAG, this argument will have no effect. We recommend that each document should be a dict containing "title" and "text" keys.
    
</dd>
</dl>

<dl>
<dd>

**chat_template:** `typing.Optional[str]` — A Jinja template to use for this conversion. As of transformers v4.44, default chat template is no longer allowed, so you must provide a chat template if the model's tokenizer does not define one and no override template is given
    
</dd>
</dl>

<dl>
<dd>

**chat_template_kwargs:** `typing.Optional[typing.Dict[str, typing.Any]]` — Additional kwargs to pass to the template renderer. Will be accessible by the chat template.
    
</dd>
</dl>

<dl>
<dd>

**guided_json:** `typing.Optional[typing.Dict[str, typing.Any]]` — JSON schema for guided decoding. Only supported in vllm.
    
</dd>
</dl>

<dl>
<dd>

**guided_regex:** `typing.Optional[str]` — Regex for guided decoding. Only supported in vllm.
    
</dd>
</dl>

<dl>
<dd>

**guided_choice:** `typing.Optional[typing.List[str]]` — Choices for guided decoding. Only supported in vllm.
    
</dd>
</dl>

<dl>
<dd>

**guided_grammar:** `typing.Optional[str]` — Context-free grammar for guided decoding. Only supported in vllm.
    
</dd>
</dl>

<dl>
<dd>

**guided_decoding_backend:** `typing.Optional[str]` — If specified, will override the default guided decoding backend of the server for this specific request. If set, must be either 'outlines' / 'lm-format-enforcer'
    
</dd>
</dl>

<dl>
<dd>

**guided_whitespace_pattern:** `typing.Optional[str]` — If specified, will override the default whitespace pattern for guided json decoding.
    
</dd>
</dl>

<dl>
<dd>

**priority:** `typing.Optional[int]` — The priority of the request (lower means earlier handling; default: 0). Any priority other than 0 will raise an error if the served model does not use priority scheduling.
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[Metadata]` 
    
</dd>
</dl>

<dl>
<dd>

**temperature:** `typing.Optional[float]` 

What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.
We generally recommend altering this or `top_p` but not both.
    
</dd>
</dl>

<dl>
<dd>

**top_p:** `typing.Optional[float]` 

An alternative to sampling with temperature, called nucleus sampling,
where the model considers the results of the tokens with top_p probability
mass. So 0.1 means only the tokens comprising the top 10% probability mass
are considered.

We generally recommend altering this or `temperature` but not both.
    
</dd>
</dl>

<dl>
<dd>

**user:** `typing.Optional[str]` — A unique identifier representing your end-user, which can help OpenAI to monitor and detect abuse. [Learn more](/docs/guides/safety-best-practices#end-user-ids).
    
</dd>
</dl>

<dl>
<dd>

**service_tier:** `typing.Optional[ServiceTier]` 
    
</dd>
</dl>

<dl>
<dd>

**modalities:** `typing.Optional[ResponseModalities]` 
    
</dd>
</dl>

<dl>
<dd>

**reasoning_effort:** `typing.Optional[ReasoningEffort]` 
    
</dd>
</dl>

<dl>
<dd>

**max_completion_tokens:** `typing.Optional[int]` — An upper bound for the number of tokens that can be generated for a completion, including visible output tokens and [reasoning tokens](/docs/guides/reasoning).
    
</dd>
</dl>

<dl>
<dd>

**frequency_penalty:** `typing.Optional[float]` 

Number between -2.0 and 2.0. Positive values penalize new tokens based on
their existing frequency in the text so far, decreasing the model's
likelihood to repeat the same line verbatim.
    
</dd>
</dl>

<dl>
<dd>

**presence_penalty:** `typing.Optional[float]` 

Number between -2.0 and 2.0. Positive values penalize new tokens based on
whether they appear in the text so far, increasing the model's likelihood
to talk about new topics.
    
</dd>
</dl>

<dl>
<dd>

**web_search_options:** `typing.Optional[WebSearchOptions]` 

This tool searches the web for relevant results to use in a response.
Learn more about the [web search tool](/docs/guides/tools-web-search?api-mode=chat).
    
</dd>
</dl>

<dl>
<dd>

**top_logprobs:** `typing.Optional[int]` 

An integer between 0 and 20 specifying the number of most likely tokens to
return at each token position, each with an associated log probability.
`logprobs` must be set to `true` if this parameter is used.
    
</dd>
</dl>

<dl>
<dd>

**response_format:** `typing.Optional[ChatCompletionV2RequestResponseFormat]` 

An object specifying the format that the model must output.

Setting to `{ "type": "json_schema", "json_schema": {...} }` enables
Structured Outputs which ensures the model will match your supplied JSON
schema. Learn more in the [Structured Outputs
guide](/docs/guides/structured-outputs).

Setting to `{ "type": "json_object" }` enables the older JSON mode, which
ensures the message the model generates is valid JSON. Using `json_schema`
is preferred for models that support it.
    
</dd>
</dl>

<dl>
<dd>

**audio:** `typing.Optional[Audio2]` 

Parameters for audio output. Required when audio output is requested with
`modalities: ["audio"]`. [Learn more](/docs/guides/audio).
    
</dd>
</dl>

<dl>
<dd>

**store:** `typing.Optional[bool]` 

Whether or not to store the output of this chat completion request for 
use in our [model distillation](/docs/guides/distillation) or
[evals](/docs/guides/evals) products.
    
</dd>
</dl>

<dl>
<dd>

**stream:** `typing.Optional[bool]` — If set, partial message deltas will be sent. Tokens will be sent as data-only [server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events#Event_stream_format) as they become available, with the stream terminated by a `data: [DONE]` message. [Example Python code](https://cookbook.openai.com/examples/how_to_stream_completions).
    
</dd>
</dl>

<dl>
<dd>

**stop:** `typing.Optional[StopConfiguration]` 
    
</dd>
</dl>

<dl>
<dd>

**logit_bias:** `typing.Optional[typing.Dict[str, typing.Optional[int]]]` 

Modify the likelihood of specified tokens appearing in the completion.

Accepts a JSON object that maps tokens (specified by their token ID in the
tokenizer) to an associated bias value from -100 to 100. Mathematically,
the bias is added to the logits generated by the model prior to sampling.
The exact effect will vary per model, but values between -1 and 1 should
decrease or increase likelihood of selection; values like -100 or 100
should result in a ban or exclusive selection of the relevant token.
    
</dd>
</dl>

<dl>
<dd>

**logprobs:** `typing.Optional[bool]` 

Whether to return log probabilities of the output tokens or not. If true,
returns the log probabilities of each output token returned in the
`content` of `message`.
    
</dd>
</dl>

<dl>
<dd>

**max_tokens:** `typing.Optional[int]` 

The maximum number of [tokens](/tokenizer) that can be generated in the
chat completion. This value can be used to control
[costs](https://openai.com/api/pricing/) for text generated via API.

This value is now deprecated in favor of `max_completion_tokens`, and is
not compatible with [o-series models](/docs/guides/reasoning).
    
</dd>
</dl>

<dl>
<dd>

**n:** `typing.Optional[int]` — How many chat completion choices to generate for each input message. Note that you will be charged based on the number of generated tokens across all of the choices. Keep `n` as `1` to minimize costs.
    
</dd>
</dl>

<dl>
<dd>

**prediction:** `typing.Optional[PredictionContent]` 

Configuration for a [Predicted Output](/docs/guides/predicted-outputs),
which can greatly improve response times when large parts of the model
response are known ahead of time. This is most common when you are
regenerating a file with only minor changes to most of the content.
    
</dd>
</dl>

<dl>
<dd>

**seed:** `typing.Optional[int]` 

This feature is in Beta.
If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same `seed` and parameters should return the same result.
Determinism is not guaranteed, and you should refer to the `system_fingerprint` response parameter to monitor changes in the backend.
    
</dd>
</dl>

<dl>
<dd>

**stream_options:** `typing.Optional[ChatCompletionStreamOptions]` 
    
</dd>
</dl>

<dl>
<dd>

**tools:** `typing.Optional[typing.List[ChatCompletionTool]]` — A list of tools the model may call. Currently, only functions are supported as a tool. Use this to provide a list of functions the model may generate JSON inputs for. A max of 128 functions are supported.
    
</dd>
</dl>

<dl>
<dd>

**tool_choice:** `typing.Optional[ChatCompletionToolChoiceOption]` 
    
</dd>
</dl>

<dl>
<dd>

**parallel_tool_calls:** `typing.Optional[ParallelToolCalls]` 
    
</dd>
</dl>

<dl>
<dd>

**function_call:** `typing.Optional[ChatCompletionV2RequestFunctionCall]` 

Deprecated in favor of `tool_choice`.

Controls which (if any) function is called by the model.

`none` means the model will not call a function and instead generates a
message.

`auto` means the model can pick between generating a message or calling a
function.

Specifying a particular function via `{"name": "my_function"}` forces the
model to call that function.

`none` is the default when no functions are present. `auto` is the default
if functions are present.
    
</dd>
</dl>

<dl>
<dd>

**functions:** `typing.Optional[typing.List[ChatCompletionFunctions]]` 

Deprecated in favor of `tools`.

A list of functions the model may generate JSON inputs for.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3659-L3923">completion_v2completions_post</a>(...) -> CompletionV2CompletionsPostResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.completion_v2completions_post(
    model="mixtral-8x7b-instruct",
    prompt=None,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model:** `str` — ID of the model to use.
    
</dd>
</dl>

<dl>
<dd>

**best_of:** `typing.Optional[int]` 

Generates `best_of` completions server-side and returns the "best" (the one with the highest log probability per token). Results cannot be streamed.

When used with `n`, `best_of` controls the number of candidate completions and `n` specifies how many to return – `best_of` must be greater than `n`.

**Note:** Because this parameter generates many completions, it can quickly consume your token quota. Use carefully and ensure that you have reasonable settings for `max_tokens` and `stop`.
    
</dd>
</dl>

<dl>
<dd>

**top_k:** `typing.Optional[int]` — Controls the number of top tokens to consider. -1 means consider all tokens.
    
</dd>
</dl>

<dl>
<dd>

**min_p:** `typing.Optional[float]` 

Float that represents the minimum probability for a token to be
            considered, relative to the probability of the most likely token.
            Must be in [0, 1]. Set to 0 to disable this.
    
</dd>
</dl>

<dl>
<dd>

**use_beam_search:** `typing.Optional[bool]` — Whether to use beam search for sampling.
    
</dd>
</dl>

<dl>
<dd>

**length_penalty:** `typing.Optional[float]` 

Float that penalizes sequences based on their length.
            Used in beam search.
    
</dd>
</dl>

<dl>
<dd>

**repetition_penalty:** `typing.Optional[float]` 

Float that penalizes new tokens based on whether
            they appear in the prompt and the generated text so far. Values > 1
            encourage the model to use new tokens, while values < 1 encourage
            the model to repeat tokens.
    
</dd>
</dl>

<dl>
<dd>

**early_stopping:** `typing.Optional[bool]` 

Controls the stopping condition for beam search. It
            accepts the following values: `True`, where the generation stops as
            soon as there are `best_of` complete candidates; `False`, where an
            heuristic is applied and the generation stops when is it very
            unlikely to find better candidates; `"never"`, where the beam search
            procedure only stops when there cannot be better candidates
            (canonical beam search algorithm).
    
</dd>
</dl>

<dl>
<dd>

**stop_token_ids:** `typing.Optional[typing.List[int]]` 

List of tokens that stop the generation when they are
            generated. The returned output will contain the stop tokens unless
            the stop tokens are special tokens.
    
</dd>
</dl>

<dl>
<dd>

**include_stop_str_in_output:** `typing.Optional[bool]` — Whether to include the stop strings in output text.
    
</dd>
</dl>

<dl>
<dd>

**ignore_eos:** `typing.Optional[bool]` 

Whether to ignore the EOS token and continue generating
            tokens after the EOS token is generated.
    
</dd>
</dl>

<dl>
<dd>

**min_tokens:** `typing.Optional[int]` 

Minimum number of tokens to generate per output sequence
            before EOS or stop_token_ids can be generated
    
</dd>
</dl>

<dl>
<dd>

**skip_special_tokens:** `typing.Optional[bool]` — Whether to skip special tokens in the output. Only supported in vllm.
    
</dd>
</dl>

<dl>
<dd>

**spaces_between_special_tokens:** `typing.Optional[bool]` — Whether to add spaces between special tokens in the output. Only supported in vllm.
    
</dd>
</dl>

<dl>
<dd>

**add_special_tokens:** `typing.Optional[bool]` — If true (the default), special tokens (e.g. BOS) will be added to the prompt.
    
</dd>
</dl>

<dl>
<dd>

**response_format:** `typing.Optional[CompletionV2RequestResponseFormat]` — Similar to chat completion, this parameter specifies the format of output. Only {'type': 'json_object'} or {'type': 'text' } is supported.
    
</dd>
</dl>

<dl>
<dd>

**guided_json:** `typing.Optional[typing.Dict[str, typing.Any]]` — JSON schema for guided decoding. Only supported in vllm.
    
</dd>
</dl>

<dl>
<dd>

**guided_regex:** `typing.Optional[str]` — Regex for guided decoding. Only supported in vllm.
    
</dd>
</dl>

<dl>
<dd>

**guided_choice:** `typing.Optional[typing.List[str]]` — Choices for guided decoding. Only supported in vllm.
    
</dd>
</dl>

<dl>
<dd>

**guided_grammar:** `typing.Optional[str]` — Context-free grammar for guided decoding. Only supported in vllm.
    
</dd>
</dl>

<dl>
<dd>

**guided_decoding_backend:** `typing.Optional[str]` — If specified, will override the default guided decoding backend of the server for this specific request. If set, must be either 'outlines' / 'lm-format-enforcer'
    
</dd>
</dl>

<dl>
<dd>

**guided_whitespace_pattern:** `typing.Optional[str]` — If specified, will override the default whitespace pattern for guided json decoding.
    
</dd>
</dl>

<dl>
<dd>

**prompt:** `typing.Optional[CompletionV2RequestPrompt]` 

The prompt(s) to generate completions for, encoded as a string, array of strings, array of tokens, or array of token arrays.

Note that <|endoftext|> is the document separator that the model sees during training, so if a prompt is not specified the model will generate as if from the beginning of a new document.
    
</dd>
</dl>

<dl>
<dd>

**echo:** `typing.Optional[bool]` — Echo back the prompt in addition to the completion
    
</dd>
</dl>

<dl>
<dd>

**frequency_penalty:** `typing.Optional[float]` 

Number between -2.0 and 2.0. Positive values penalize new tokens based on their existing frequency in the text so far, decreasing the model's likelihood to repeat the same line verbatim.

[See more information about frequency and presence penalties.](/docs/guides/text-generation)
    
</dd>
</dl>

<dl>
<dd>

**logit_bias:** `typing.Optional[typing.Dict[str, typing.Optional[int]]]` 

Modify the likelihood of specified tokens appearing in the completion.

Accepts a JSON object that maps tokens (specified by their token ID in the GPT tokenizer) to an associated bias value from -100 to 100. You can use this [tokenizer tool](/tokenizer?view=bpe) to convert text to token IDs. Mathematically, the bias is added to the logits generated by the model prior to sampling. The exact effect will vary per model, but values between -1 and 1 should decrease or increase likelihood of selection; values like -100 or 100 should result in a ban or exclusive selection of the relevant token.

As an example, you can pass `{"50256": -100}` to prevent the <|endoftext|> token from being generated.
    
</dd>
</dl>

<dl>
<dd>

**logprobs:** `typing.Optional[int]` 

Include the log probabilities on the `logprobs` most likely output tokens, as well the chosen tokens. For example, if `logprobs` is 5, the API will return a list of the 5 most likely tokens. The API will always return the `logprob` of the sampled token, so there may be up to `logprobs+1` elements in the response.

The maximum value for `logprobs` is 5.
    
</dd>
</dl>

<dl>
<dd>

**max_tokens:** `typing.Optional[int]` 

The maximum number of [tokens](/tokenizer) that can be generated in the completion.

The token count of your prompt plus `max_tokens` cannot exceed the model's context length. [Example Python code](https://cookbook.openai.com/examples/how_to_count_tokens_with_tiktoken) for counting tokens.
    
</dd>
</dl>

<dl>
<dd>

**n:** `typing.Optional[int]` 

How many completions to generate for each prompt.

**Note:** Because this parameter generates many completions, it can quickly consume your token quota. Use carefully and ensure that you have reasonable settings for `max_tokens` and `stop`.
    
</dd>
</dl>

<dl>
<dd>

**presence_penalty:** `typing.Optional[float]` 

Number between -2.0 and 2.0. Positive values penalize new tokens based on whether they appear in the text so far, increasing the model's likelihood to talk about new topics.

[See more information about frequency and presence penalties.](/docs/guides/text-generation)
    
</dd>
</dl>

<dl>
<dd>

**seed:** `typing.Optional[int]` 

If specified, our system will make a best effort to sample deterministically, such that repeated requests with the same `seed` and parameters should return the same result.

Determinism is not guaranteed, and you should refer to the `system_fingerprint` response parameter to monitor changes in the backend.
    
</dd>
</dl>

<dl>
<dd>

**stop:** `typing.Optional[StopConfiguration]` 
    
</dd>
</dl>

<dl>
<dd>

**stream:** `typing.Optional[bool]` — If set, partial message deltas will be sent. Tokens will be sent as data-only [server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events#Event_stream_format) as they become available, with the stream terminated by a `data: [DONE]` message. [Example Python code](https://cookbook.openai.com/examples/how_to_stream_completions).
    
</dd>
</dl>

<dl>
<dd>

**stream_options:** `typing.Optional[ChatCompletionStreamOptions]` 
    
</dd>
</dl>

<dl>
<dd>

**suffix:** `typing.Optional[str]` 

The suffix that comes after a completion of inserted text.

This parameter is only supported for `gpt-3.5-turbo-instruct`.
    
</dd>
</dl>

<dl>
<dd>

**temperature:** `typing.Optional[float]` 

What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.

We generally recommend altering this or `top_p` but not both.
    
</dd>
</dl>

<dl>
<dd>

**top_p:** `typing.Optional[float]` 

An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.

We generally recommend altering this or `temperature` but not both.
    
</dd>
</dl>

<dl>
<dd>

**user:** `typing.Optional[str]` — A unique identifier representing your end-user, which can help OpenAI to monitor and detect abuse. [Learn more](/docs/guides/safety-best-practices#end-user-ids).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3925-L3951">healthcheck_healthcheck_get</a>() -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns 200 if the app is healthy.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.healthcheck_healthcheck_get()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L3953-L3979">healthcheck_healthz_get</a>() -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns 200 if the app is healthy.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.healthcheck_healthz_get()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L3981-L4007">healthcheck_readyz_get</a>() -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns 200 if the app is healthy.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.healthcheck_readyz_get()

```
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

