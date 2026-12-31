# Reference
## Status
<details><summary><code>client.status.<a href="src/fern/status/client.py#L26-L50">show</a>() -> StatusOk</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a public API status
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.status.show()

```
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

## Clouds
<details><summary><code>client.clouds.<a href="src/fern/clouds/client.py#L27-L71">list</a>(...) -> ListCloudsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a paginated list of clouds created by the tenant
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clouds.list(
    sort_by="name.desc",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` — Sets how many results you would like to have on each page
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — Sets what page you would like to view
    
</dd>
</dl>

<dl>
<dd>

**sort_by:** `typing.Optional[str]` — Sets order of how you would like to sort results and also the key you would like to order by
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clouds.<a href="src/fern/clouds/client.py#L73-L102">show</a>(...) -> Cloud</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a single cloud by the ID
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clouds.show(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cloud IDA
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Users
<details><summary><code>client.users.<a href="src/fern/users/client.py#L26-L70">list</a>(...) -> ListUsersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return a paginated list of organization Users.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.users.list(
    sort_by="name.desc",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` — Sets how many results you would like to have on each page
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — Sets what page you would like to view
    
</dd>
</dl>

<dl>
<dd>

**sort_by:** `typing.Optional[str]` — Sets order of how you would like to sort results and also the key you would like to order by
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L30-L74">list</a>(...) -> ListProjectsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a paginated list of projects created by the tenant
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.list(
    sort_by="name.desc",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` — Sets how many results you would like to have on each page
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — Sets what page you would like to view
    
</dd>
</dl>

<dl>
<dd>

**sort_by:** `typing.Optional[str]` — Sets order of how you would like to sort results and also the key you would like to order by
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L76-L104">create</a>(...) -> Project</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates project in tenant, returns id of project on success
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.create(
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

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L106-L135">show</a>(...) -> Project</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the project with the ID
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.show(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Project ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L137-L165">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes endpoint with specified ID if exists, returns true on success and error if not
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.delete(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Project ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Clusters
<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L47-L106">list</a>(...) -> ListClustersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return a paginated list of organization Clusters.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters.list(
    sort_by="name.desc",
    cloud_id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
    project_id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` — Sets how many results you would like to have on each page
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — Sets what page you would like to view
    
</dd>
</dl>

<dl>
<dd>

**sort_by:** `typing.Optional[str]` — Sets order of how you would like to sort results and also the key you would like to order by
    
</dd>
</dl>

<dl>
<dd>

**cloud_id:** `typing.Optional[str]` — Cloud ID for filtering cloud clusters.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` — Project ID for filtering project clusters.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L108-L207">create</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates cluster in cloud, returns id of the cluster on success
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Server, CouchbaseServices, ServerAws, AwsInstances, ServerAzure, AzureInstances, AzureVolumeTypes, CreateClusterRequestSupportPackage, SupportPackageType, SupportTimezones
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.clusters.create(
    name="name",
    cloud_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
    project_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
    servers=[
        Server(
            size=3,
            services=[
                CouchbaseServices.DATA,
                CouchbaseServices.DATA
            ],
            aws=ServerAws(
                instance_size=AwsInstances.M5LARGE,
                ebs_size_gib=9895,
            ),
            azure=ServerAzure(
                instance_size=AzureInstances.STANDARD_F4S_V2,
                volume_type=AzureVolumeTypes.P4,
            ),
        ),
        Server(
            size=3,
            services=[
                CouchbaseServices.DATA,
                CouchbaseServices.DATA
            ],
            aws=ServerAws(
                instance_size=AwsInstances.M5LARGE,
                ebs_size_gib=9895,
            ),
            azure=ServerAzure(
                instance_size=AzureInstances.STANDARD_F4S_V2,
                volume_type=AzureVolumeTypes.P4,
            ),
        )
    ],
    support_package=CreateClusterRequestSupportPackage(
        type=SupportPackageType.ENTERPRISE,
        timezone=SupportTimezones.ET,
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

**cloud_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**servers:** `typing.Optional[typing.List[Server]]` 
    
</dd>
</dl>

<dl>
<dd>

**support_package:** `typing.Optional[CreateClusterRequestSupportPackage]` 
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[ClusterVersions]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L209-L238">show</a>(...) -> Cluster</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a cluster by ID
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters.show(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L240-L268">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Start a delete cluster job
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters.delete(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L270-L299">list_buckets</a>(...) -> ListBucketsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a list of existing cluster buckets
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters.list_buckets(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L301-L357">create_bucket</a>(...) -> CouchbaseBucketSpec</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates bucket in cluster specified with cluster id parameter
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters.create_bucket(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
    name="name",
    memory_quota=100,
    replicas=6,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**request:** `CouchbaseBucketSpec` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L359-L399">update_bucket</a>(...) -> CouchbaseBucketSpec</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates bucket in cluster specified with cluster id parameter
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CouchbaseBucketSpec
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.clusters.update_bucket(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
    request=[
        CouchbaseBucketSpec(
            name="name",
            memory_quota=100,
            replicas=6,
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

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**request:** `UpdateBucketSpec` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L401-L433">delete_bucket</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes bucket in cluster specified with cluster id parameter
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters.delete_bucket(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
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

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The name of the bucket to be deleted
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L435-L474">update_single_bucket</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the configuration of an existing bucket in a cluster
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters.update_single_bucket(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
    bucket_id="Y291Y2hiYXNlY2xvdWRidWNrZXQ=",
    memory_quota=100,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**bucket_id:** `str` — Bucket ID
    
</dd>
</dl>

<dl>
<dd>

**memory_quota:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L476-L510">delete_single_bucket</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a single bucket from the cluster
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters.delete_single_bucket(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
    bucket_id="Y291Y2hiYXNlY2xvdWRidWNrZXQ=",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**bucket_id:** `str` — Bucket ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L512-L541">health</a>(...) -> ClusterHealthResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve Cluster health and status. Health stats of the cluster are returned only for clusters with `ready` status.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters.health(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L543-L574">get_allowlist</a>(...) -> ListAllowListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a list with all the allowed IP ranges/addresses
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters.get_allowlist(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L576-L633">create_allowlist_entry</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Appends entry sent to the allowlist
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AllowListRules
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.clusters.create_allowlist_entry(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
    cidr_block="0.0.0.0/32",
    rule_type=AllowListRules.TEMPORARY,
    comment="comment",
    duration="1h0m0s",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**cidr_block:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**rule_type:** `AllowListRules` 
    
</dd>
</dl>

<dl>
<dd>

**comment:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**duration:** `typing.Optional[str]` — The duration you would like the temporary cidr block to be active
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L635-L686">update_allowlist</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates allow list to received payload
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AllowListEntry, AllowListRules
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.clusters.update_allowlist(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
    request=[
        AllowListEntry(
            cidr_block="0.0.0.0/32",
            rule_type=AllowListRules.TEMPORARY,
            duration="duration",
            created_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            expires_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            updated_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            comment="comment",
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

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**request:** `UpdateAllowListRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L688-L721">delete_allowlist_entry</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes entry from allowlist, will use CIDR block as key
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters.delete_allowlist_entry(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
    cidr_block="0.0.0.0/32",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**cidr_block:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L723-L754">get_certificate</a>(...) -> GetCertificateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a self-signed certificate to securely connect to the cluster. Required for both public and private connections.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters.get_certificate(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L756-L785">status</a>(...) -> ClusterStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns Cluster Status
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters.status(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L787-L870">update_user</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a Cluster's Database User
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, BucketRole, BucketRoleTypes
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.clusters.update_user(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
    username_path_param="username",
    user_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
    username="username",
    password="password",
    buckets=[
        BucketRole(
            bucket_name="bucketName",
            bucket_access=[
                BucketRoleTypes.DATA_WRITER,
                BucketRoleTypes.DATA_WRITER
            ],
        ),
        BucketRole(
            bucket_name="bucketName",
            bucket_access=[
                BucketRoleTypes.DATA_WRITER,
                BucketRoleTypes.DATA_WRITER
            ],
        )
    ],
    all_buckets_access=BucketRoleTypes.DATA_WRITER,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**username_path_param:** `DbUserUsername` — Database User username
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `typing.Optional[str]` — Organization user to update which is assigned to the database user.
    
</dd>
</dl>

<dl>
<dd>

**username:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**password:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**buckets:** `typing.Optional[typing.List[BucketRole]]` 
    
</dd>
</dl>

<dl>
<dd>

**all_buckets_access:** `typing.Optional[BucketRoleTypes]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L872-L906">delete_user</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete Cluster's Database User and revoke its access to the bucket(s)
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters.delete_user(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
    username="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**username:** `DbUserUsername` — Database User username
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L908-L939">list_users</a>(...) -> ListDatabaseUsersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a list of Cluster's Database Users.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters.list_users(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters.<a href="src/fern/clusters/client.py#L941-L1018">create_user</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates Database user. A database user entity is required for applications to remotely authenticate on a cluster and access bucket data
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, BucketRole, BucketRoleTypes
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.clusters.create_user(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
    user_id="046b6c7f-0b8a-43b9-b35d-6489e6daee91",
    username="username",
    password="password",
    buckets=[
        BucketRole(
            bucket_name="bucketName",
            bucket_access=[
                BucketRoleTypes.DATA_WRITER,
                BucketRoleTypes.DATA_WRITER
            ],
        ),
        BucketRole(
            bucket_name="bucketName",
            bucket_access=[
                BucketRoleTypes.DATA_WRITER,
                BucketRoleTypes.DATA_WRITER
            ],
        )
    ],
    all_buckets_access=BucketRoleTypes.DATA_WRITER,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**username:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**password:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `typing.Optional[str]` — Organization user which is assigned to the database user.
    
</dd>
</dl>

<dl>
<dd>

**buckets:** `typing.Optional[typing.List[BucketRole]]` 
    
</dd>
</dl>

<dl>
<dd>

**all_buckets_access:** `typing.Optional[BucketRoleTypes]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ClustersV3
<details><summary><code>client.clusters_v3.<a href="src/fern/clusters_v3/client.py#L38-L87">clusters_v3list</a>(...) -> V3ClusterList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a paginated list of all clusters
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters_v3.clusters_v3list(
    cloud_id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
    project_id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` — Sets how many results you would like to have on each page
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — Sets what page you would like to view
    
</dd>
</dl>

<dl>
<dd>

**cloud_id:** `typing.Optional[str]` — Cloud ID for filtering cloud clusters.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` — Project ID for filtering project clusters.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters_v3.<a href="src/fern/clusters_v3/client.py#L89-L202">clusters_v3create</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a cluster with the given specifications and returns the id of the cluster on success
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, V3Environment, V3Place, V3PlaceHosted, V3Provider, V3Servers, V3CouchbaseServices, V3ServersStorage, V3StorageType, V3SupportPackage, V3SupportPackageTimezones, V3SupportPackageType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.clusters_v3.clusters_v3create(
    environment=V3Environment.HOSTED,
    cluster_name="Demo G2 Cluster",
    project_id="99d9487a-235b-4b5f-b610-577a60edb911",
    description="Example description of a G2 cluster",
    place=V3Place(
        single_az=True,
        hosted=V3PlaceHosted(
            provider=V3Provider.AWS,
            region="us-west-2",
            cidr="10.21.0.0/16",
        ),
    ),
    servers=[
        V3Servers(
            size=4,
            compute="m5.xlarge",
            services=[
                V3CouchbaseServices.DATA,
                V3CouchbaseServices.INDEX
            ],
            storage=V3ServersStorage(
                type=V3StorageType.GP3,
                iops=3000,
                size=50,
            ),
        ),
        V3Servers(
            size=4,
            compute="m5.xlarge",
            services=[
                V3CouchbaseServices.DATA,
                V3CouchbaseServices.INDEX
            ],
            storage=V3ServersStorage(
                type=V3StorageType.GP3,
                iops=3000,
                size=50,
            ),
        )
    ],
    support_package=V3SupportPackage(
        timezone=V3SupportPackageTimezones.IST,
        type=V3SupportPackageType.DEVELOPER_PRO,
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

**environment:** `V3Environment` 
    
</dd>
</dl>

<dl>
<dd>

**cluster_name:** `str` — Name of the cluster
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `str` — Uniquely identifiable projectId
    
</dd>
</dl>

<dl>
<dd>

**place:** `V3Place` 
    
</dd>
</dl>

<dl>
<dd>

**servers:** `typing.List[V3Servers]` — Server specifications for creating the cluster
    
</dd>
</dl>

<dl>
<dd>

**support_package:** `V3SupportPackage` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — A short description that describes the cluster
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters_v3.<a href="src/fern/clusters_v3/client.py#L204-L233">clusters_v3show</a>(...) -> V3Cluster</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves cluster information using the provided cluster ID
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters_v3.clusters_v3show(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters_v3.<a href="src/fern/clusters_v3/client.py#L235-L263">clusters_v3delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Starts the deletion process for the cluster
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters_v3.clusters_v3delete(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters_v3.<a href="src/fern/clusters_v3/client.py#L265-L296">clusters_v3status</a>(...) -> V3ClusterStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets cluster status
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters_v3.clusters_v3status(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters_v3.<a href="src/fern/clusters_v3/client.py#L298-L341">clusters_v3update_meta</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the cluster metadata
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.clusters_v3.clusters_v3update_meta(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
    name="name",
    description="description",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Cluster ID
    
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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters_v3.<a href="src/fern/clusters_v3/client.py#L343-L403">clusters_v3update_servers</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the cluster server group to scale in / out, up / down
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, V3Servers, V3CouchbaseServices, V3ServersStorage, V3StorageType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.clusters_v3.clusters_v3update_servers(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
    servers=[
        V3Servers(
            size=4,
            compute="m5.xlarge",
            services=[
                V3CouchbaseServices.DATA,
                V3CouchbaseServices.INDEX
            ],
            storage=V3ServersStorage(
                type=V3StorageType.GP3,
                iops=3000,
                size=50,
            ),
        ),
        V3Servers(
            size=4,
            compute="m5.xlarge",
            services=[
                V3CouchbaseServices.DATA,
                V3CouchbaseServices.INDEX
            ],
            storage=V3ServersStorage(
                type=V3StorageType.GP3,
                iops=3000,
                size=50,
            ),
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

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**servers:** `typing.List[V3Servers]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters_v3.<a href="src/fern/clusters_v3/client.py#L405-L452">clusters_v3update_support</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the cluster support package details
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, V3UpdateClusterSupportRequestSupportPackage, V3SupportPackageTimezones, V3SupportPackageType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.clusters_v3.clusters_v3update_support(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
    support_package=V3UpdateClusterSupportRequestSupportPackage(
        timezone=V3SupportPackageTimezones.IST,
        type=V3SupportPackageType.DEVELOPER_PRO,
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

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**support_package:** `V3UpdateClusterSupportRequestSupportPackage` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clusters_v3.<a href="src/fern/clusters_v3/client.py#L454-L520">clusters_v3create_user</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new user for a cluster with access to buckets/scopes
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, V3CreateClusterUserRequestBuckets, V3BucketRoles
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.clusters_v3.clusters_v3create_user(
    id="83143c02-a1b6-4bdf-ba4e-7a85aab633e6",
    username="user1",
    password="Password123!",
    buckets=[
        V3CreateClusterUserRequestBuckets(
            name="bucket1",
            scope="_default",
            access=V3BucketRoles.DATA_WRITER,
        ),
        V3CreateClusterUserRequestBuckets(
            name="bucket1",
            scope="_default",
            access=V3BucketRoles.DATA_WRITER,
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

**id:** `str` — Cluster ID
    
</dd>
</dl>

<dl>
<dd>

**username:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**password:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**all_buckets_access:** `typing.Optional[V3BucketRoles]` 
    
</dd>
</dl>

<dl>
<dd>

**buckets:** `typing.Optional[typing.List[V3CreateClusterUserRequestBuckets]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

