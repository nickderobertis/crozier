# Reference
## Jobs
<details><summary><code>client.jobs.<a href="src/fern/jobs/client.py#L35-L64">get_job</a>(...) -> Job</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the current status of a blueprint (export or import)
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.jobs.get_job(
    job_id="4854bb2a-94f9-424d-a968-3fb17fb0bf89",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `JobId` — ID of an import or export job
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.jobs.<a href="src/fern/jobs/client.py#L66-L92">list_blueprint_jobs</a>() -> ListBlueprintJobsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all blueprint jobs
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.jobs.list_blueprint_jobs()

```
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

<details><summary><code>client.jobs.<a href="src/fern/jobs/client.py#L94-L127">get_blueprint_job</a>(...) -> BlueprintJob</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Poll the current state of a job. Serves both Terraform (v2) and V3-engine jobs —
check `sync_engine` (`terraform` | `v3`) to tell them apart. V3 jobs additionally
expose live `resource_progress[]`. V3 single-install and bulk-install child jobs
are polled here.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.jobs.get_blueprint_job(
    job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `BlueprintJobId` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.jobs.<a href="src/fern/jobs/client.py#L129-L197">continue_installation_job</a>(...) -> BlueprintInstallationJob</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Resume an installation job that is paused at `status: "WAITING_USER_ACTION"` after
planning. Works for both Terraform and V3 jobs. Not needed for V3 installs created
with `auto_apply: true` (including all bulk-install child jobs), which apply
without pausing.

Also resumes a V3 install paused at `status: "REAUTH_REQUIRED"`, where the
caller's credentials could not safely cover another run. The job keeps its
`job_id`, so resuming continues from the operation-log checkpoint rather than
re-applying completed work. The request's bearer token becomes the destination
credential; for a cross-org install whose SOURCE credential also expired, send a
freshly scoped source token as `source_auth_token` — the destination bearer is not
a valid substitute for it.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.jobs.continue_installation_job(
    job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `BlueprintJobId` 
    
</dd>
</dl>

<dl>
<dd>

**resources_to_ignore:** `typing.Optional[typing.List[str]]` — List of resource addresses to ignore changes for. When a resource is marked as create, it will be ignored and not created.
    
</dd>
</dl>

<dl>
<dd>

**sync_notes:** `typing.Optional[bool]` 

When `true`, the source blueprint's `notes` overwrite the destination
blueprint's `notes`. Defaults to `false`, which leaves the
destination's notes untouched.
    
</dd>
</dl>

<dl>
<dd>

**source_auth_token:** `typing.Optional[str]` 

A freshly issued bearer for the SOURCE organization, used only when resuming a
job paused at `REAUTH_REQUIRED` whose source credential also expired. Applies to
cross-org installs: apply-time reads such as the authenticated File API fallback
for private source files run against the source org, so the destination bearer
cannot stand in for them. Omit it to keep the source token the job already has.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.jobs.<a href="src/fern/jobs/client.py#L199-L240">retry_installation_job</a>(...) -> RetryInstallationJobResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retry a finished V3 installation job whose status is `FAILED` or
`PARTIAL_SUCCESS`. Starts a fresh install job (new `job_id`) with the same
source/destination and `auto_apply: true` — no `:continue` call is needed.
The plan phase re-resolves every resource: already-synced resources no-op,
so effectively only the failed resources are re-applied.

Must be called by a user of the destination org (where the job lives); the
caller's bearer token is used as the destination token. The plan reuses the
manifest persisted by the original install, so no source-org access is
required. The original job's `options` (ignored resources, sync_notes) are
reused when present; older jobs without persisted options fall back to the
destination blueprint's `ignored_resource_addresses`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.jobs.retry_installation_job(
    job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `BlueprintJobId` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.jobs.<a href="src/fern/jobs/client.py#L242-L272">cancel_blueprint_job</a>(...) -> BlueprintJob</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Cancel a blueprint job if it is still running.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.jobs.cancel_blueprint_job(
    job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `BlueprintJobId` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Export
<details><summary><code>client.export.<a href="src/fern/export/client.py#L34-L98">create_export</a>(...) -> CreateExportResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new Export Job with a list of available resources to export from the passed root resource.

Multiple root resources can be added by calling this multiple times with the same jobId
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ResourceNodeType
from fern.environment import FernApiEnvironment
from fern.export import CreateExportRequestResourcesItem

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.export.create_export(
    resources=[
        CreateExportRequestResourcesItem(
            type=ResourceNodeType.DESIGNBUILDER,
            id="id",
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

**resources:** `typing.List[CreateExportRequestResourcesItem]` 
    
</dd>
</dl>

<dl>
<dd>

**job_id:** `typing.Optional[JobId]` 
    
</dd>
</dl>

<dl>
<dd>

**is_exporting_multiple_resources:** `typing.Optional[bool]` — Temporary flag to indicate if multiple resources are being exported
    
</dd>
</dl>

<dl>
<dd>

**pipeline_id:** `typing.Optional[str]` — Pipeline ID selected when doing the sandbox sync
    
</dd>
</dl>

<dl>
<dd>

**manifest_id:** `typing.Optional[str]` — ID of the installed manifest to load the resource addresses from
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.export.<a href="src/fern/export/client.py#L100-L165">manifest</a>(...) -> ExportManifestResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Triggers exporting a manifest file using selected resoruce ids for a job created with `createExportJob`
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.export.manifest(
    job_id="4854bb2a-94f9-424d-a968-3fb17fb0bf89",
    selected_resource_ids=[
        "selectedResourceIds"
    ],
    resource_name="journey_HouseConnectionJourney",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `JobId` — ID of an import or export job
    
</dd>
</dl>

<dl>
<dd>

**selected_resource_ids:** `typing.List[str]` — An array of resource IDs to export
    
</dd>
</dl>

<dl>
<dd>

**resource_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[ExportManifestRequestMetadata]` 
    
</dd>
</dl>

<dl>
<dd>

**is_exporting_multiple_resources:** `typing.Optional[bool]` — Temporary flag to indicate if multiple resources are being exported
    
</dd>
</dl>

<dl>
<dd>

**generate_ai_summary:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**language:** `typing.Optional[ExportManifestRequestLanguage]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Import
<details><summary><code>client.import_.<a href="src/fern/import_/client.py#L34-L64">upload_manifest</a>(...) -> UploadManifestResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create pre-signed S3 URL to upload a manifest file.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.import_.upload_manifest(
    filename="example.manifest.zip",
)

```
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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.import_.<a href="src/fern/import_/client.py#L66-L105">create_plan</a>(...) -> CreatePlanResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new import job from an uploaded manifest file and returns the plan.

Creates an updated plan for an installed manifest when `manifest_id` is passed
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.import_ import CreatePlanRequestS3Ref, CreatePlanRequestS3RefS3Ref

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.import_.create_plan(
    request=CreatePlanRequestS3Ref(
        s3ref=CreatePlanRequestS3RefS3Ref(
            bucket="blueprint-manifest-prod-blueprintsv2bucket-sybpsryropzw",
            key="templates/main.tf",
        ),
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

**request:** `CreatePlanRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.import_.<a href="src/fern/import_/client.py#L107-L154">apply_plan</a>(...) -> ApplyPlanResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Apply a plan returned by `createPlan`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.import_.apply_plan(
    job_id="4854bb2a-94f9-424d-a968-3fb17fb0bf89",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `JobId` — ID of an import or export job
    
</dd>
</dl>

<dl>
<dd>

**resources_to_ignore:** `typing.Optional[typing.List[str]]` — List of resources to ignore changes for
    
</dd>
</dl>

<dl>
<dd>

**resource_replacements:** `typing.Optional[typing.List[ResourceReplacement]]` — List of resource replacements to apply during import
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Manifests
<details><summary><code>client.manifests.<a href="src/fern/manifests/client.py#L32-L58">list_installed_manifests</a>() -> ListInstalledManifestsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List Blueprint Manifests installed to the organization
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.manifests.list_installed_manifests()

```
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

<details><summary><code>client.manifests.<a href="src/fern/manifests/client.py#L60-L90">get_manifest</a>(...) -> Manifest</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get installed Manifest by ID
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.manifests.get_manifest(
    manifest_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**manifest_id:** `ManifestId` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.manifests.<a href="src/fern/manifests/client.py#L92-L147">update_manifest</a>(...) -> Manifest</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an installed manifest
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.manifests.update_manifest(
    manifest_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**manifest_id:** `ManifestId` 
    
</dd>
</dl>

<dl>
<dd>

**source_blueprint_name:** `typing.Optional[str]` — Name of the source blueprint
    
</dd>
</dl>

<dl>
<dd>

**markdown:** `typing.Optional[str]` — Markdown content of the manifest
    
</dd>
</dl>

<dl>
<dd>

**ready_resources:** `typing.Optional[typing.List[str]]` — Array of ids of resources selected to be ready by the user
    
</dd>
</dl>

<dl>
<dd>

**deployed_to:** `typing.Optional[typing.List[PutManifestPayloadDeployedToItem]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.manifests.<a href="src/fern/manifests/client.py#L149-L181">delete_manifest</a>(...) -> Manifest</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove installed manifest from the org

Note that this does not delete the installed resources of the Manifest!
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.manifests.delete_manifest(
    manifest_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**manifest_id:** `ManifestId` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Blueprints
<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L74-L103">list_blueprints</a>(...) -> ListBlueprintsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List Custom and Installed Blueprints
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.list_blueprints()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**archived:** `typing.Optional[bool]` — Filter blueprints by archived status. If true, returns only archived blueprints. If false or not provided, returns only non-archived blueprints.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L105-L138">create_blueprint</a>(...) -> Blueprint</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a Blueprint
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CustomBlueprint, CustomBlueprintSourceType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.blueprints.create_blueprint(
    request=CustomBlueprint(
        title="title",
        source_type=CustomBlueprintSourceType.CUSTOM,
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

**request:** `Blueprint` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L140-L167">list_installed_marketplace_blueprints</a>() -> ListInstalledMarketplaceBlueprintsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List installed Marketplace Blueprints for the organization.
When multiple blueprints have the same slug, returns only the most recently created one.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.list_installed_marketplace_blueprints()

```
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

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L169-L213">pre_install_blueprint</a>(...) -> BlueprintPreview</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Pre-install a Blueprint based on a blueprint file. Format-agnostic: the engine is detected from the uploaded archive, so this endpoint accepts both Terraform exports and signed V3 packages. The returned preview's `sync_engine` says which install endpoint to call next. An archive that is neither a Terraform export nor a validly signed V3 package is rejected with 400.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.pre_install_blueprint()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_file:** `typing.Optional[str]` — URL to the blueprint zip file
    
</dd>
</dl>

<dl>
<dd>

**source_blueprint_type:** `typing.Optional[PreInstallBlueprintRequestSourceBlueprintType]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` — Slug to enforce in this blueprint. Used in marketplace blueprints to keep it consistent with webflow.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L215-L245">get_blueprint_preview</a>(...) -> BlueprintPreview</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get Blueprint Preview by ID
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.get_blueprint_preview(
    preview_id="preview_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**preview_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L247-L335">install_blueprint</a>(...) -> InstallBlueprintResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Kick off a new blueprint installation job. Returns 202 Accepted with Location header pointing to the job resource
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.blueprints import InstallBlueprintRequestMode

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.blueprints.install_blueprint(
    mode=InstallBlueprintRequestMode.SIMPLE,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**mode:** `InstallBlueprintRequestMode` — Installation mode
    
</dd>
</dl>

<dl>
<dd>

**source_org_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**source_blueprint_id:** `typing.Optional[BlueprintId]` 
    
</dd>
</dl>

<dl>
<dd>

**source_blueprint_file:** `typing.Optional[str]` — URL to the blueprint zip file
    
</dd>
</dl>

<dl>
<dd>

**destination_org_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**destination_blueprint_id:** `typing.Optional[BlueprintId]` 
    
</dd>
</dl>

<dl>
<dd>

**source_auth_token:** `typing.Optional[str]` — Auth token with access to the source org. Required for cross-org auto-verification when the caller's bearer token belongs to the destination org.
    
</dd>
</dl>

<dl>
<dd>

**destination_auth_token:** `typing.Optional[str]` — Auth token with access to the destination org. Defaults to the caller's bearer token.
    
</dd>
</dl>

<dl>
<dd>

**options:** `typing.Optional[BlueprintInstallationJobOptions]` 
    
</dd>
</dl>

<dl>
<dd>

**source_blueprint_type:** `typing.Optional[InstallBlueprintRequestSourceBlueprintType]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` — Slug to enforce in this blueprint. Used in marketplace blueprints to keep it consistent with webflow.
    
</dd>
</dl>

<dl>
<dd>

**auto_enable_features:** `typing.Optional[bool]` — If true, automatically enable required features in the destination org before installing
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L337-L367">get_blueprint</a>(...) -> Blueprint</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get Blueprint by ID
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.get_blueprint(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L369-L405">update_blueprint</a>(...) -> Blueprint</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a Blueprint
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CustomBlueprint, CustomBlueprintSourceType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.blueprints.update_blueprint(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    request=CustomBlueprint(
        title="title",
        source_type=CustomBlueprintSourceType.CUSTOM,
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

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `Blueprint` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L407-L437">delete_blueprint</a>(...) -> Blueprint</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a Blueprint
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.delete_blueprint(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L439-L475">add_blueprint_note</a>(...) -> BlueprintNote</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Append an internal note to a blueprint. `id`, `created_at` and `created_by`
are stamped server-side from the caller, so notes cannot be backdated or
attributed to someone else. Existing notes are never modified.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.add_blueprint_note(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    text="text",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**text:** `str` — Plain-text note body. Must not be blank.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L477-L510">delete_blueprint_note</a>(...) -> DeleteBlueprintNoteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove a single internal note from a blueprint.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.delete_blueprint_note(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    note_id="note_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**note_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L512-L558">update_blueprint_note</a>(...) -> BlueprintNote</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Rewrite the text of an existing internal note. The note keeps its position in
the list along with `created_at` and `created_by`, so an edit cannot reassign
authorship; `updated_at` is stamped server-side.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.update_blueprint_note(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    note_id="note_id",
    text="text",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**note_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**text:** `str` — Plain-text note body. Must not be blank.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L560-L591">validate_blueprint</a>(...) -> ValidateBlueprintResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Start a blueprint validation job. Validates Terraform for the blueprint (all types).
Returns 202 Accepted with job_id. Poll GET /jobs/{job_id} for status, valid, and errors.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.validate_blueprint(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L593-L673">verify_blueprint</a>(...) -> VerifyBlueprintResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Start a blueprint verification job. Compares resource configurations between a source org
and a destination org to verify that a sync/install was successful.
Returns 202 Accepted with job_id. Poll GET /jobs/{job_id} for status, summary, and resource_results.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.verify_blueprint(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    source_org_id="source_org_id",
    source_blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    destination_org_id="destination_org_id",
    destination_blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**source_org_id:** `str` — Organization ID of the source org
    
</dd>
</dl>

<dl>
<dd>

**source_blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**destination_org_id:** `str` — Organization ID of the destination org
    
</dd>
</dl>

<dl>
<dd>

**destination_blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**source_auth_token:** `typing.Optional[str]` — Auth token with access to the source org (e.g. pipeline token). If not provided, the caller's bearer token is used for both orgs.
    
</dd>
</dl>

<dl>
<dd>

**destination_auth_token:** `typing.Optional[str]` — Auth token with access to the destination org. Required for cross-org verification when the caller token only has access to the source org. If not provided, the caller's bearer token is used for both orgs.
    
</dd>
</dl>

<dl>
<dd>

**installation_job_id:** `typing.Optional[BlueprintJobId]` — Optional install job this verification is checking. If omitted, the latest destination blueprint installation job is used when available.
    
</dd>
</dl>

<dl>
<dd>

**sync_engine:** `typing.Optional[VerifyBlueprintRequestSyncEngine]` — Optional install engine hint. Usually inferred from installation_job_id.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L675-L724">export_blueprint</a>(...) -> ExportBlueprintResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Kick off a new blueprint export job. Returns 202 Accepted with Location header pointing to the job resource.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.export_blueprint(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**destination_org_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**destination_blueprint_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**validate:** `typing.Optional[bool]` — When true, run terraform validate before creating the export zip. If validation fails, the job will be marked as FAILED with errors.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L726-L753">list_marketplace_slugs</a>() -> ListMarketplaceSlugsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all available marketplace blueprint slugs from Webflow CMS.
Returns cached results when available.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.list_marketplace_slugs()

```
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

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L755-L803">publish_blueprint</a>(...) -> PublishBlueprintResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Publish a blueprint to the marketplace. Exports the blueprint, uploads it to file-api with public access, and updates the Webflow CMS listing.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.publish_blueprint(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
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

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `str` — The marketplace installation slug for the Webflow CMS item
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` — The version string to set on the marketplace CMS item (e.g. "1.0.0")
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The display name for the blueprint on the marketplace CMS item
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L805-L841">format_blueprint_description</a>(...) -> FormatBlueprintDescriptionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Format a blueprint description as markdown using AI.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.format_blueprint_description(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    text="text",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**text:** `str` — Plain text to format as markdown
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L843-L895">suggest_blueprint_resources</a>(...) -> SuggestBlueprintResourcesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Suggest resources to add to a blueprint based on a natural-language prompt.

Walks anchor resource types in priority order (journey > workflow_definition >
automation_flow > schema > entity-backed types) and returns matches per
anchor using each upstream API's text search. Suggestions are marked
`is_root: true` so callers can pass `add_dependencies=true` to
bulkAddBlueprintResources and have transitive dependencies resolved
server-side — which means a single matched journey can stand in for its
full product/schema/template bundle.

No side effects on the blueprint — the caller persists the chosen resources
via the existing create/bulk-add endpoints.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.suggest_blueprint_resources(
    prompt="everything for the hausanschluss use case",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**prompt:** `str` — Natural-language description of what to include.
    
</dd>
</dl>

<dl>
<dd>

**blueprint_id:** `typing.Optional[BlueprintId]` 

When provided, suggestions are scoped as additions to this existing
blueprint — resources already in it are excluded from the response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L897-L999">add_blueprint_resource</a>(...) -> AddBlueprintResourceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add a resource to a Blueprint
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ResourceNodeType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.blueprints.add_blueprint_resource(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    type=ResourceNodeType.DESIGNBUILDER,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `BlueprintResource` 
    
</dd>
</dl>

<dl>
<dd>

**add_dependencies:** `typing.Optional[bool]` — Whether to add this resource dependencies to the blueprint automatically
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L1001-L1041">sync_dependencies</a>(...) -> SyncDependenciesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sync dependencies of all root resources in a Blueprint
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.sync_dependencies(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**trigger:** `typing.Optional[SyncDependenciesRequestTrigger]` 

What initiated the sync. Automated triggers (`pre_sync`,
`post_revert`) are side effects of an operation the activity
feed already shows on its own row, so they are excluded from
the audit log — same policy as validate/verify.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L1043-L1091">bulk_add_blueprint_resources</a>(...) -> BulkAddBlueprintResourcesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Bulk Add resources in a Blueprint
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, BlueprintResource, ResourceNodeType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.blueprints.bulk_add_blueprint_resources(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    request=[
        BlueprintResource(
            id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            type=ResourceNodeType.DESIGNBUILDER,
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

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[BlueprintResource]` 
    
</dd>
</dl>

<dl>
<dd>

**add_dependencies:** `typing.Optional[bool]` — Whether to add this resource dependencies to the blueprint automatically
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L1093-L1137">bulk_update_blueprint_resources</a>(...) -> BulkUpdateBlueprintResourcesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Bulk update resources in a Blueprint
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, BlueprintResource, ResourceNodeType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.blueprints.bulk_update_blueprint_resources(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    request=[
        BlueprintResource(
            id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
            type=ResourceNodeType.DESIGNBUILDER,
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

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[BlueprintResource]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L1139-L1178">bulk_delete_blueprint_resources</a>(...) -> BulkDeleteBlueprintResourcesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Bulk delete resources in a Blueprint
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.bulk_delete_blueprint_resources(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    request=[
        "c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341"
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

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[BlueprintResourceId]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L1180-L1282">update_blueprint_resource</a>(...) -> UpdateBlueprintResourceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a resource in a Blueprint
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ResourceNodeType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.blueprints.update_blueprint_resource(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    resource_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    type=ResourceNodeType.DESIGNBUILDER,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**resource_id:** `BlueprintResourceId` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `BlueprintResource` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L1284-L1323">delete_blueprint_resource</a>(...) -> DeleteBlueprintResourceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a resource from a Blueprint
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.delete_blueprint_resource(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    resource_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**resource_id:** `BlueprintResourceId` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L1325-L1368">publish_blueprint_v3</a>(...) -> PublishBlueprintV3Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Starts an asynchronous V3 publication. The result is a signed, portable package; poll the existing blueprint job endpoint for completion.

By default this only builds the package and stores it privately for download. Creating or
overwriting the public marketplace listing is opt-in via `publish_to_marketplace`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.publish_blueprint_v3(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**publish_to_marketplace:** `typing.Optional[bool]` 

When true, upload the package with public access and create or overwrite the
blueprint's Webflow CMS listing. Leave unset for a download-only package build.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L1370-L1416">pre_install_blueprint_v3</a>(...) -> BlueprintPreview</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Validates a signed V3 package and returns the destination-specific resource plan used by the install UI.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.pre_install_blueprint_v3(
    blueprint_file="blueprint_file",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_file:** `str` — S3 key of a V3 blueprint package previously uploaded through uploadManifest
    
</dd>
</dl>

<dl>
<dd>

**source_blueprint_type:** `typing.Optional[PreInstallBlueprintV3RequestSourceBlueprintType]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` — Marketplace slug to preserve across updates
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L1418-L1529">install_blueprint_v3</a>(...) -> InstallBlueprintV3Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Install a blueprint into a single destination org using the V3 engine (direct API
calls, no Terraform). Creates resources in topological order with global ID
replacement and supports checkpoint-based resume on failure.

**Lifecycle (how to drive an install to completion):**
1. `POST /v3/blueprint-manifest/blueprint:install` returns `{ job_id }` (202).
2. Poll the job with `GET /v2/blueprint-manifest/jobs/{job_id}` — V3 jobs are
   served by the same v2 jobs endpoints as Terraform jobs and are identified by
   `sync_engine: "v3"`. Watch `status` and `resource_progress[]`.
3. If `auto_apply` is `false` (default), the job pauses at
   `status: "WAITING_USER_ACTION"` after planning. Resume it with
   `POST /v2/blueprint-manifest/jobs/{job_id}:continue`.
4. If `auto_apply` is `true`, the engine applies automatically after plan +
   snapshot — no `:continue` call is needed. This is what the bulk-install worker
   uses; to install into many orgs at once prefer `POST .../bulk-installs`.

For cross-org installs, pass `destination_auth_token` (the destination org's
token); reads use the caller's bearer token, writes use that token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.install_blueprint_v3(
    source_org_id="source-org-id",
    source_blueprint_id="11111111-1111-1111-1111-111111111111",
    destination_org_id="source-org-id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**destination_org_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**source_org_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**source_blueprint_id:** `typing.Optional[BlueprintId]` 
    
</dd>
</dl>

<dl>
<dd>

**source_blueprint_file:** `typing.Optional[str]` — S3 key to the blueprint zip file
    
</dd>
</dl>

<dl>
<dd>

**destination_blueprint_id:** `typing.Optional[BlueprintId]` 
    
</dd>
</dl>

<dl>
<dd>

**destination_auth_token:** `typing.Optional[str]` — Auth token for the destination org. Required for cross-org installs where the caller's token belongs to the source org. Defaults to the caller's bearer token.
    
</dd>
</dl>

<dl>
<dd>

**source_blueprint_type:** `typing.Optional[InstallBlueprintV3RequestSourceBlueprintType]` 
    
</dd>
</dl>

<dl>
<dd>

**options:** `typing.Optional[BlueprintInstallationJobOptions]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` — Slug for marketplace blueprint consistency
    
</dd>
</dl>

<dl>
<dd>

**auto_apply:** `typing.Optional[bool]` 

When `true`, the install skips the manual plan-approval step and applies
straight after plan + snapshot succeed (no `:continue` call needed).
Defaults to `false`. Used internally by the bulk-install worker.
    
</dd>
</dl>

<dl>
<dd>

**session_credentials:** `typing.Optional[InstallBlueprintV3RequestSessionCredentials]` 

Lets the install refresh the caller's session on its own, so a run that
outlives the ~60 minute token lifetime continues without the user present.
Held server-side for the job's lifetime, referenced from the state machine
rather than embedded in it, and deleted when the job finishes.

Optional. Without it an install that outruns its token pauses at
`status: "REAUTH_REQUIRED"` and waits to be resumed through
`POST /v2/blueprint-manifest/jobs/{job_id}:continue`.

Bounded by the refresh token itself (18 hours), not unlimited.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L1531-L1595">restore_blueprint_deployment_v3</a>(...) -> RestoreBlueprintDeploymentV3Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Roll a deployment back to its pre-install state. Two phases:

  1. Upsert — re-applies the captured payloads via snapshot-api's
     `:restore` (server-side; runs config-engine.apply with captured
     target ids pre-seeded). Skipped for pure-create deployments
     whose snapshot was empty.
  2. Delete sweep — for lineage rows of this blueprint instance not
     present in the snapshot's captured set, deletes the live
     resource via the type's adapter. Co-ownership / drift /
     no-delete-capability skip the entry with the corresponding
     reason.

Resolves `(blueprint_id, job_id)` to the entry in
`Blueprint.deployments[]` and reads its `snapshot_id` and
`destination_blueprint_id` — the caller never needs to handle
snapshot ids directly.

Async — returns 202 with a job id. Poll the job to track progress.
The restore holds its own per-instance lock (`active_restore_job_id`),
separate from `installation_status`. Starting a restore is rejected with
409 when another restore already holds that lock, or when an install is
running (`installation_status === 'IN_PROGRESS'`). Keeping the two locks
distinct keeps installs and reverts decoupled: an in-flight or failed
restore never overwrites `installation_status`, which keeps reflecting
the actual install outcome (and drives the install badge in the
Blueprints overview) throughout the revert.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.restore_blueprint_deployment_v3(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**job_id:** `BlueprintJobId` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L1597-L1644">get_restore_preview</a>(...) -> RestoreOutcome</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Computes what would happen if the user triggered a restore on this
deployment, without performing any writes. The forecast uses the
snapshot's captured resources (when present) plus the current lineage
state plus per-adapter gates (co-ownership, no-delete-capability,
heuristic-match, drift when wired).

Idempotent and side-effect free. Safe to call repeatedly. The result
may shift between calls if operators edit destination resources or
another blueprint adopts a shared resource in the meantime.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.get_restore_preview(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**job_id:** `BlueprintJobId` — The install job whose deployment is being previewed.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L1646-L1712">trigger_deployment_health_check_v3</a>(...) -> DeploymentHealthReport</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Starts a read-only health scan of the resources this deployment's
blueprint instance tracks in the destination org (see
docs/rfcs/RFC-org-health-check.md, Phase 0). Checks:

  - live readability — every lineage-tracked resource is read back
    via its adapter; tracked-but-unreadable resources are flagged.
  - referential integrity — destination payloads containing
    unreplaced source-org ids, or references to tracked resources
    that are not readable.
  - install completeness — install operations whose final attempt
    ended `failed` or `skipped`, with their rejection reasons.

Async — returns 202 immediately with a `running` report stub. Poll
the health-report endpoint until `status` is `completed` or
`failed`. Never mutates any resource.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.trigger_deployment_health_check_v3(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**job_id:** `BlueprintJobId` — The install job whose deployment is being checked.
    
</dd>
</dl>

<dl>
<dd>

**source_org_id:** `typing.Optional[str]` — Source/sandbox org to deep-compare entity mappings against.
    
</dd>
</dl>

<dl>
<dd>

**source_auth_token:** `typing.Optional[str]` — Read token for the source org. Never persisted; used only for this scan.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L1714-L1754">get_deployment_health_report_v3</a>(...) -> DeploymentHealthReport</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the most recent health report produced for this deployment
by the `:health-check` endpoint. Idempotent and side-effect free.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.get_deployment_health_report_v3(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    job_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**job_id:** `BlueprintJobId` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L1756-L1787">get_blueprint_lineage_v3</a>(...) -> GetBlueprintLineageV3Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the lineage registry entries for a blueprint's resources in the current org.
Shows the mapping between source lineage IDs and target resource IDs.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.get_blueprint_lineage_v3(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L1789-L1876">create_bulk_install_v3</a>(...) -> BulkInstall</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Install one source blueprint into many destination organizations in a single
request. The server schedules child V3 installs with `auto_apply=true` and caps
active installs at `max_concurrency`. Per-target failures are isolated and
retryable; they do not stop the remaining targets.

Each target carries its own write-only `destination_auth_token` (org-scoped).
Tokens are passed to the worker via Step Functions input only — they are never
persisted in DynamoDB nor returned by any endpoint.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, BlueprintInstallationJobOptions, BulkInstallTargetInput
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.blueprints.create_bulk_install_v3(
    source_org_id="source-org-id",
    source_blueprint_id="11111111-1111-1111-1111-111111111111",
    max_concurrency=2,
    options=BlueprintInstallationJobOptions(
        resources_to_ignore=[
            "epilot-product_product.foo"
        ],
    ),
    targets=[
        BulkInstallTargetInput(
            destination_org_id="dest-org-1",
            destination_auth_token="token-for-org-1",
        ),
        BulkInstallTargetInput(
            destination_org_id="dest-org-2",
            destination_blueprint_id="22222222-2222-2222-2222-222222222222",
            destination_auth_token="token-for-org-2",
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

**source_blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**targets:** `typing.List[BulkInstallTargetInput]` 
    
</dd>
</dl>

<dl>
<dd>

**source_org_id:** `typing.Optional[str]` 

The org that owns the source blueprint. Optional; defaults to the caller org and,
if provided, must equal it — source reads use the caller's token, and the bulk job
is owned/polled by the caller org. A different value is rejected with 400.
    
</dd>
</dl>

<dl>
<dd>

**max_concurrency:** `typing.Optional[int]` — Maximum number of concurrently active child installs.
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**options:** `typing.Optional[BlueprintInstallationJobOptions]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L1878-L1910">get_bulk_install_v3</a>(...) -> BulkInstall</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the bulk install parent with aggregate status and counts. Scoped by the
caller org as `source_org_id`. Target rows are not included — use the targets
endpoint to page through them.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.get_bulk_install_v3(
    bulk_job_id="bulk_job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bulk_job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L1912-L1955">list_bulk_install_targets_v3</a>(...) -> BulkInstallTargetList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Pages through the bulk install's target rows. Each row hydrates its latest child
install job (`job_ids.at(-1)`) with the standard V3 job shape (`events[]`,
`resource_progress[]`) so callers can inspect per-resource progress and errors.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.list_bulk_install_targets_v3(
    bulk_job_id="bulk_job_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bulk_job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blueprints.<a href="src/fern/blueprints/client.py#L1957-L2007">retry_bulk_install_target_v3</a>(...) -> BulkInstallTarget</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retries a single failed target. Allowed only for `FAILED` and `PARTIAL_SUCCESS`
targets. Starts a new child install with `auto_apply=true`, appends its job id to
`job_ids`, and reuses the same target row. Only the destination auth token may be
supplied for the new attempt; source/destination identifiers are immutable.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.blueprints.retry_bulk_install_target_v3(
    bulk_job_id="bulk_job_id",
    destination_org_id="destination_org_id",
    destination_auth_token="destination_auth_token",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bulk_job_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**destination_org_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**destination_auth_token:** `str` — Write-only auth token for the destination org used for the new attempt.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Patches
<details><summary><code>client.patches.<a href="src/fern/patches/client.py#L35-L92">detect_patch_changes</a>(...) -> DetectChangesResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Detect changes between the current state of a blueprint's resources and its tfstate baseline.
Returns field-level diffs for resources that have been modified since the blueprint was last installed/exported.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.patches.detect_patch_changes(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**source_org_id:** `typing.Optional[str]` — Organization ID of the source org where changes were made
    
</dd>
</dl>

<dl>
<dd>

**dest_org_id:** `typing.Optional[str]` — Organization ID of a destination org (used to load tfstate baseline)
    
</dd>
</dl>

<dl>
<dd>

**dest_blueprint_id:** `typing.Optional[str]` — Blueprint ID in the destination org (used to locate tfstate in S3)
    
</dd>
</dl>

<dl>
<dd>

**rollout_id:** `typing.Optional[str]` — ID of the mass rollout
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.patches.<a href="src/fern/patches/client.py#L94-L124">list_patches</a>(...) -> ListPatchesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all patches for a blueprint.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.patches.list_patches(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.patches.<a href="src/fern/patches/client.py#L126-L195">create_patch</a>(...) -> BlueprintPatch</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new patch for a blueprint.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, PatchResourceDiff
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.patches.create_patch(
    blueprint_id_path_param="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    rollout_id="rollout_id",
    source_org_id="source_org_id",
    name="name",
    resources=[
        PatchResourceDiff()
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

**blueprint_id_path_param:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**rollout_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**source_org_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**resources:** `typing.List[PatchResourceDiff]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**changelog:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.patches.<a href="src/fern/patches/client.py#L197-L230">get_patch</a>(...) -> BlueprintPatchWithResults</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a patch by ID, including per-org execution results.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.patches.get_patch(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    patch_id="patch_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**patch_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.patches.<a href="src/fern/patches/client.py#L232-L297">apply_patch</a>(...) -> OrgPatchExecution</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Apply a patch to a single destination org.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.patches.apply_patch(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    patch_id="patch_id",
    org_id="org_id",
    org_name="org_name",
    dest_blueprint_id="dest_blueprint_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**patch_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**org_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**org_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**dest_blueprint_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**dest_org_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**destination_auth_token:** `typing.Optional[str]` — Auth token with access to the destination org (e.g. pipeline token)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.patches.<a href="src/fern/patches/client.py#L299-L357">retry_patch_org</a>(...) -> OrgPatchExecution</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retry a failed patch execution for a specific org.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.patches.retry_patch_org(
    blueprint_id="c2d6cac8-bdd5-4ea2-8a6c-1cbdbe77b341",
    patch_id="patch_id",
    org_id="org_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `BlueprintId` 
    
</dd>
</dl>

<dl>
<dd>

**patch_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**org_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**org_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**dest_blueprint_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**destination_auth_token:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Marketplace Listings
<details><summary><code>client.marketplace_listings.<a href="src/fern/marketplace_listings/client.py#L33-L63">get_marketplace_listing</a>(...) -> GetMarketplaceListingResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get marketplace listing for a blueprint including all versions
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.marketplace_listings.get_marketplace_listing(
    blueprint_id="blueprint_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**blueprint_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.marketplace_listings.<a href="src/fern/marketplace_listings/client.py#L65-L107">create_marketplace_listing</a>(...) -> MarketplaceListing</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a marketplace listing for a blueprint. Returns 409 if one already exists.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.marketplace_listings.create_marketplace_listing(
    blueprint_id="blueprint_id",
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

**blueprint_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.marketplace_listings.<a href="src/fern/marketplace_listings/client.py#L109-L135">list_marketplace_listings</a>() -> ListMarketplaceListingsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all marketplace listings for the authenticated organization
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.marketplace_listings.list_marketplace_listings()

```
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

<details><summary><code>client.marketplace_listings.<a href="src/fern/marketplace_listings/client.py#L137-L167">get_marketplace_listing_by_id</a>(...) -> GetMarketplaceListingByIdResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get marketplace listing by listing ID including all versions
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.marketplace_listings.get_marketplace_listing_by_id(
    listing_id="listing_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**listing_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.marketplace_listings.<a href="src/fern/marketplace_listings/client.py#L169-L198">delete_marketplace_listing</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete listing and all versions
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.marketplace_listings.delete_marketplace_listing(
    listing_id="listing_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**listing_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.marketplace_listings.<a href="src/fern/marketplace_listings/client.py#L200-L372">update_marketplace_listing</a>(...) -> MarketplaceListing</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update listing-level fields
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.marketplace_listings.update_marketplace_listing(
    listing_id="listing_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**listing_id:** `str` 
    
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

**logo:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**documentation_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**pricing_type:** `typing.Optional[MarketplaceListingUpdatePricingType]` 
    
</dd>
</dl>

<dl>
<dd>

**support_email:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**portal_description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**teaser_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**teaser_short_description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**teaser_thumbnail:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**details_page_title:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**details_page_description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**details_page_hero_image:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**details_page_carousel:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**resources_section_description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**resources_section_benefits_title:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**resources_section_benefits_list:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**resources_section_process_details:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**partner:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**partner_subtext:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**partner_logo:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**partner_website_link:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**last_updated_on:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**requires_customer_portal:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**process_details_section_title:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**is_new_blueprint:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**available_in:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**testimonials:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**installation_link:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**installation_slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**demo_form_link:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**categories:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**main_category:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Marketplace Listing Versions
<details><summary><code>client.marketplace_listing_versions.<a href="src/fern/marketplace_listing_versions/client.py#L30-L60">list_marketplace_listing_versions</a>(...) -> ListMarketplaceListingVersionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all versions for a listing, newest first
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.marketplace_listing_versions.list_marketplace_listing_versions(
    listing_id="listing_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**listing_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.marketplace_listing_versions.<a href="src/fern/marketplace_listing_versions/client.py#L62-L92">create_marketplace_listing_version</a>(...) -> MarketplaceListingVersion</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a draft version; auto-snapshots resources, requiredFeatures, recommendedApps from current blueprint
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.marketplace_listing_versions.create_marketplace_listing_version(
    listing_id="listing_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**listing_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.marketplace_listing_versions.<a href="src/fern/marketplace_listing_versions/client.py#L94-L147">update_marketplace_listing_version</a>(...) -> MarketplaceListingVersion</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update updateNote, requiredFeatures, or recommendedApps on a draft version
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.marketplace_listing_versions.update_marketplace_listing_version(
    listing_id="listing_id",
    version_id="version_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**listing_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**version_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**update_note:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**required_features:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**recommended_apps:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.marketplace_listing_versions.<a href="src/fern/marketplace_listing_versions/client.py#L149-L195">publish_marketplace_listing_version</a>(...) -> MarketplaceListingVersion</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Publish a draft version; archives the previous live version
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.marketplace_listing_versions.publish_marketplace_listing_version(
    listing_id="listing_id",
    version_id="version_id",
    version_name="version_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**listing_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**version_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**version_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**update_note:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Uniqueness Criteria
<details><summary><code>client.uniqueness_criteria.<a href="src/fern/uniqueness_criteria/client.py#L31-L60">list_uniqueness_criteria</a>() -> ListUniquenessCriteriaResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all custom uniqueness criteria configured for the caller's organization.
These overrides are applied during install (V2 and V3) when matching incoming
resources against existing ones in the destination org, replacing the default
per-resource-type field set with the caller's chosen fields (AND-combined).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.uniqueness_criteria.list_uniqueness_criteria()

```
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

<details><summary><code>client.uniqueness_criteria.<a href="src/fern/uniqueness_criteria/client.py#L62-L92">get_uniqueness_criteria</a>(...) -> UniquenessCriteria</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the configured uniqueness criteria for a specific resource type, if any.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, UniquenessCriteriaResourceType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.uniqueness_criteria.get_uniqueness_criteria(
    resource_type=UniquenessCriteriaResourceType.EMAILTEMPLATE,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resource_type:** `UniquenessCriteriaResourceType` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.uniqueness_criteria.<a href="src/fern/uniqueness_criteria/client.py#L94-L141">put_uniqueness_criteria</a>(...) -> UniquenessCriteria</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Set or replace the uniqueness criteria for a resource type. The provided fields
must be valid attributes on the resource's schema (the UI typically loads the
schema to populate options). All listed fields are AND-combined during matching.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, UniquenessCriteriaResourceType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.uniqueness_criteria.put_uniqueness_criteria(
    resource_type=UniquenessCriteriaResourceType.EMAILTEMPLATE,
    fields=[
        "fields"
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

**resource_type:** `UniquenessCriteriaResourceType` 
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**propagated_to:** `typing.Optional[typing.List[str]]` 

Org IDs this rule was also applied to (the UI's "Also apply to"
selection). Stored so the selection survives reloads; each target
org still holds its own criteria row.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.uniqueness_criteria.<a href="src/fern/uniqueness_criteria/client.py#L143-L172">delete_uniqueness_criteria</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove the custom criteria for a resource type, reverting to the default fields.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, UniquenessCriteriaResourceType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.uniqueness_criteria.delete_uniqueness_criteria(
    resource_type=UniquenessCriteriaResourceType.EMAILTEMPLATE,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resource_type:** `UniquenessCriteriaResourceType` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

