# Reference
## projects
<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L224-L316">contentwarehouse_projects_locations_get_status</a>(...) -> GoogleCloudContentwarehouseV1ProjectStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the project status.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_get_status(
    location="location",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `str` — Required. The location to be queried Format: projects/{project_number}/locations/{location}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsGetStatusRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsGetStatusRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L318-L439">contentwarehouse_projects_locations_initialize</a>(...) -> GoogleLongrunningOperation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Provisions resources for given tenant project. Returns a long running operation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_initialize(
    location="location",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**location:** `str` — Required. The location to be initialized Format: projects/{project_number}/locations/{location}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsInitializeRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsInitializeRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**access_control_mode:** `typing.Optional[GoogleCloudContentwarehouseV1InitializeProjectRequestAccessControlMode]` — Required. The access control mode for accessing the customer data
    
</dd>
</dl>

<dl>
<dd>

**database_type:** `typing.Optional[GoogleCloudContentwarehouseV1InitializeProjectRequestDatabaseType]` — Required. The type of database used to store customer data
    
</dd>
</dl>

<dl>
<dd>

**document_creator_default_role:** `typing.Optional[GoogleCloudContentwarehouseV1InitializeProjectRequestDocumentCreatorDefaultRole]` — Optional. The default role for the person who create a document.
    
</dd>
</dl>

<dl>
<dd>

**enable_cal_user_email_logging:** `typing.Optional[bool]` — Optional. Whether to enable CAL user email logging.
    
</dd>
</dl>

<dl>
<dd>

**kms_key:** `typing.Optional[str]` — Optional. The KMS key used for CMEK encryption. It is required that the kms key is in the same region as the endpoint. The same key will be used for all provisioned resources, if encryption is available. If the kms_key is left empty, no encryption will be enforced.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L441-L533">contentwarehouse_projects_locations_synonym_sets_get</a>(...) -> GoogleCloudContentwarehouseV1SynonymSet</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a SynonymSet for a particular context. Throws a NOT_FOUND exception if the Synonymset does not exist
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_synonym_sets_get(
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

**name:** `str` — Required. The name of the synonymSet to retrieve Format: projects/{project_number}/locations/{location}/synonymSets/{context}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsGetRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsGetRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L535-L627">contentwarehouse_projects_locations_synonym_sets_delete</a>(...) -> GoogleProtobufEmpty</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a SynonymSet for a given context. Throws a NOT_FOUND exception if the SynonymSet is not found.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_synonym_sets_delete(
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

**name:** `str` — Required. The name of the synonymSet to delete Format: projects/{project_number}/locations/{location}/synonymSets/{context}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsDeleteRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L629-L736">contentwarehouse_projects_locations_synonym_sets_patch</a>(...) -> GoogleCloudContentwarehouseV1SynonymSet</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove the existing SynonymSet for the context and replaces it with a new one. Throws a NOT_FOUND exception if the SynonymSet is not found.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_synonym_sets_patch(
    name_="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — Required. The name of the synonymSet to update Format: projects/{project_number}/locations/{location}/synonymSets/{context}.
    
</dd>
</dl>

<dl>
<dd>

**request:** `GoogleCloudContentwarehouseV1SynonymSet` 
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsPatchRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsPatchRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L738-L835">contentwarehouse_projects_locations_documents_reference_id_delete</a>(...) -> GoogleProtobufEmpty</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a document. Returns NOT_FOUND if the document does not exist.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_documents_reference_id_delete(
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

**name:** `str` — Required. The name of the document to delete. Format: projects/{project_number}/locations/{location}/documents/{document_id} or projects/{project_number}/locations/{location}/documents/referenceId/{reference_id}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdDeleteRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**request_metadata:** `typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]` — The meta information collected about the end user, used to enforce access control for the service.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L837-L934">contentwarehouse_projects_locations_documents_reference_id_get</a>(...) -> GoogleCloudContentwarehouseV1Document</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a document. Returns NOT_FOUND if the document does not exist.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_documents_reference_id_get(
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

**name:** `str` — Required. The name of the document to retrieve. Format: projects/{project_number}/locations/{location}/documents/{document_id} or projects/{project_number}/locations/{location}/documents/referenceId/{reference_id}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsReferenceIdGetRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**request_metadata:** `typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]` — The meta information collected about the end user, used to enforce access control for the service.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L936-L1038">contentwarehouse_projects_locations_documents_lock</a>(...) -> GoogleCloudContentwarehouseV1Document</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lock the document so the document cannot be updated by other users.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_documents_lock(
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

**name:** `str` — Required. The name of the document to lock. Format: projects/{project_number}/locations/{location}/documents/{document}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsLockRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsLockRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**collection_id:** `typing.Optional[str]` — The collection the document connects to.
    
</dd>
</dl>

<dl>
<dd>

**locking_user:** `typing.Optional[GoogleCloudContentwarehouseV1UserInfo]` — The user information who locks the document.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L1040-L1159">contentwarehouse_projects_locations_run_pipeline</a>(...) -> GoogleLongrunningOperation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Run a predefined pipeline.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_run_pipeline(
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

**name:** `str` — Required. The resource name which owns the resources of the pipeline. Format: projects/{project_number}/locations/{location}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsRunPipelineRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsRunPipelineRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**export_cdw_pipeline:** `typing.Optional[GoogleCloudContentwarehouseV1ExportToCdwPipeline]` — Export docuemnts from Document Warehouse to CDW for training purpose.
    
</dd>
</dl>

<dl>
<dd>

**gcs_ingest_pipeline:** `typing.Optional[GoogleCloudContentwarehouseV1GcsIngestPipeline]` — Cloud Storage ingestion pipeline.
    
</dd>
</dl>

<dl>
<dd>

**gcs_ingest_with_doc_ai_processors_pipeline:** `typing.Optional[GoogleCloudContentwarehouseV1GcsIngestWithDocAiProcessorsPipeline]` — Use DocAI processors to process documents in Cloud Storage and ingest them to Document Warehouse.
    
</dd>
</dl>

<dl>
<dd>

**process_with_doc_ai_pipeline:** `typing.Optional[GoogleCloudContentwarehouseV1ProcessWithDocAiPipeline]` — Use a DocAI processor to process documents in Document Warehouse, and re-ingest the updated results into Document Warehouse.
    
</dd>
</dl>

<dl>
<dd>

**request_metadata:** `typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]` — The meta information collected about the end user, used to enforce access control for the service.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L1161-L1263">contentwarehouse_projects_locations_documents_document_links_create</a>(...) -> GoogleCloudContentwarehouseV1DocumentLink</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a link between a source document and a target document.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_documents_document_links_create(
    parent="parent",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**parent:** `str` — Required. Parent of the document-link to be created. parent of document-link should be a document. Format: projects/{project_number}/locations/{location}/documents/{source_document_id}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsDocumentLinksCreateRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**document_link:** `typing.Optional[GoogleCloudContentwarehouseV1DocumentLink]` — Required. Document links associated with the source documents (source_document_id).
    
</dd>
</dl>

<dl>
<dd>

**request_metadata:** `typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]` — The meta information collected about the document creator, used to enforce access control for the service.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L1265-L1367">contentwarehouse_projects_locations_document_schemas_list</a>(...) -> GoogleCloudContentwarehouseV1ListDocumentSchemasResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists document schemas.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_document_schemas_list(
    parent="parent",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**parent:** `str` — Required. The parent, which owns this collection of document schemas. Format: projects/{project_number}/locations/{location}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasListRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasListRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — The maximum number of document schemas to return. The service may return fewer than this value. If unspecified, at most 50 document schemas will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000.
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — A page token, received from a previous `ListDocumentSchemas` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListDocumentSchemas` must match the call that provided the page token.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L1369-L1496">contentwarehouse_projects_locations_document_schemas_create</a>(...) -> GoogleCloudContentwarehouseV1DocumentSchema</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a document schema.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_document_schemas_create(
    parent="parent",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**parent:** `str` — Required. The parent name.
    
</dd>
</dl>

<dl>
<dd>

**request:** `GoogleCloudContentwarehouseV1DocumentSchema` 
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentSchemasCreateRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L1498-L1615">contentwarehouse_projects_locations_documents_create</a>(...) -> GoogleCloudContentwarehouseV1CreateDocumentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a document.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_documents_create(
    parent="parent",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**parent:** `str` — Required. The parent name. Format: projects/{project_number}/locations/{location}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsCreateRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsCreateRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**cloud_ai_document_option:** `typing.Optional[GoogleCloudContentwarehouseV1CloudAiDocumentOption]` — Request Option for processing Cloud AI Document in Document Warehouse. This field offers limited support for mapping entities from Cloud AI Document to Warehouse Document. Please consult with product team before using this field and other available options.
    
</dd>
</dl>

<dl>
<dd>

**create_mask:** `typing.Optional[str]` — Field mask for creating Document fields. If mask path is empty, it means all fields are masked. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask.
    
</dd>
</dl>

<dl>
<dd>

**document:** `typing.Optional[GoogleCloudContentwarehouseV1Document]` — Required. The document to create.
    
</dd>
</dl>

<dl>
<dd>

**policy:** `typing.Optional[GoogleIamV1Policy]` — Default document policy during creation. This refers to an Identity and Access (IAM) policy, which specifies access controls for the Document. Conditions defined in the policy will be ignored.
    
</dd>
</dl>

<dl>
<dd>

**request_metadata:** `typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]` — The meta information collected about the end user, used to enforce access control for the service.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L1617-L1759">contentwarehouse_projects_locations_documents_search</a>(...) -> GoogleCloudContentwarehouseV1SearchDocumentsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Searches for documents using provided SearchDocumentsRequest. This call only returns documents that the caller has permission to search against.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_documents_search(
    parent="parent",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**parent:** `str` — Required. The parent, which owns this collection of documents. Format: projects/{project_number}/locations/{location}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsSearchRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsSearchRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**document_query:** `typing.Optional[GoogleCloudContentwarehouseV1DocumentQuery]` — Query used to search against documents (keyword, filters, etc.).
    
</dd>
</dl>

<dl>
<dd>

**histogram_queries:** `typing.Optional[typing.List[GoogleCloudContentwarehouseV1HistogramQuery]]` — An expression specifying a histogram request against matching documents. Expression syntax is an aggregation function call with histogram facets and other options. The following aggregation functions are supported: * `count(string_histogram_facet)`: Count the number of matching entities for each distinct attribute value. Data types: * Histogram facet (aka filterable properties): Facet names with format <schema id>.<facet>. Facets will have the format of: `a-zA-Z`. If the facet is a child facet, then the parent hierarchy needs to be specified separated by dots in the prefix after the schema id. Thus, the format for a multi- level facet is: <schema id>.<parent facet name>. <child facet name>. Example: schema123.root_parent_facet.middle_facet.child_facet * DocumentSchemaId: (with no schema id prefix) to get histograms for each document type (returns the schema id path, e.g. projects/12345/locations/us-west/documentSchemas/abc123). Example expression: * Document type counts: count('DocumentSchemaId') * For schema id, abc123, get the counts for MORTGAGE_TYPE: count('abc123.MORTGAGE_TYPE')
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — An integer that specifies the current offset (that is, starting result location, amongst the documents deemed by the API as relevant) in search results. This field is only considered if page_token is unset. The maximum allowed value is 5000. Otherwise an error is thrown. For example, 0 means to return results starting from the first matching document, and 10 means to return from the 11th document. This can be used for pagination, (for example, pageSize = 10 and offset = 10 means to return from the second page).
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` — The criteria determining how search results are sorted. For non-empty query, default is `"relevance desc"`. For empty query, default is `"upload_date desc"`. Supported options are: * `"relevance desc"`: By relevance descending, as determined by the API algorithms. * `"upload_date desc"`: By upload date descending. * `"upload_date"`: By upload date ascending. * `"update_date desc"`: By last updated date descending. * `"update_date"`: By last updated date ascending. * `"retrieval_importance desc"`: By retrieval importance of properties descending. This feature is still under development, please do not use unless otherwise instructed to do so.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — A limit on the number of documents returned in the search results. Increasing this value above the default value of 10 can increase search response time. The value can be between 1 and 100.
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — The token specifying the current offset within search results. See SearchDocumentsResponse.next_page_token for an explanation of how to obtain the next set of query results.
    
</dd>
</dl>

<dl>
<dd>

**qa_size_limit:** `typing.Optional[int]` — Experimental, do not use. The limit on the number of documents returned for the question-answering feature. To enable the question-answering feature, set [DocumentQuery].is_nl_query to true.
    
</dd>
</dl>

<dl>
<dd>

**request_metadata:** `typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]` — The meta information collected about the end user, used to enforce access control and improve the search quality of the service.
    
</dd>
</dl>

<dl>
<dd>

**require_total_size:** `typing.Optional[bool]` — Controls if the search document request requires the return of a total size of matched documents. See SearchDocumentsResponse.total_size. Enabling this flag may adversely impact performance. Hint: If this is used with pagination, set this flag on the initial query but set this to false on subsequent page calls (keep the total count locally). Defaults to false.
    
</dd>
</dl>

<dl>
<dd>

**total_result_size:** `typing.Optional[GoogleCloudContentwarehouseV1SearchDocumentsRequestTotalResultSize]` — Controls if the search document request requires the return of a total size of matched documents. See SearchDocumentsResponse.total_size.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L1761-L1868">contentwarehouse_projects_locations_documents_linked_sources</a>(...) -> GoogleCloudContentwarehouseV1ListLinkedSourcesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return all source document-links from the document.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_documents_linked_sources(
    parent="parent",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**parent:** `str` — Required. The name of the document, for which all source links are returned. Format: projects/{project_number}/locations/{location}/documents/{source_document_id}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedSourcesRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — The maximum number of document-links to return. The service may return fewer than this value. If unspecified, at most 50 document-links will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000.
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — A page token, received from a previous `ListLinkedSources` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListLinkedSources` must match the call that provided the page token.
    
</dd>
</dl>

<dl>
<dd>

**request_metadata:** `typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]` — The meta information collected about the document creator, used to enforce access control for the service.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L1870-L1967">contentwarehouse_projects_locations_documents_linked_targets</a>(...) -> GoogleCloudContentwarehouseV1ListLinkedTargetsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return all target document-links from the document.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_documents_linked_targets(
    parent="parent",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**parent:** `str` — Required. The name of the document, for which all target links are returned. Format: projects/{project_number}/locations/{location}/documents/{target_document_id}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsLinkedTargetsRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**request_metadata:** `typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]` — The meta information collected about the document creator, used to enforce access control for the service.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L1969-L2071">contentwarehouse_projects_locations_rule_sets_list</a>(...) -> GoogleCloudContentwarehouseV1ListRuleSetsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists rulesets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_rule_sets_list(
    parent="parent",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**parent:** `str` — Required. The parent, which owns this collection of document. Format: projects/{project_number}/locations/{location}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsRuleSetsListRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsRuleSetsListRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — The maximum number of rule sets to return. The service may return fewer than this value. If unspecified, at most 50 rule sets will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000.
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — A page token, received from a previous `ListRuleSets` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListRuleSets` must match the call that provided the page token.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L2073-L2185">contentwarehouse_projects_locations_rule_sets_create</a>(...) -> GoogleCloudContentwarehouseV1RuleSet</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a ruleset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_rule_sets_create(
    parent="parent",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**parent:** `str` — Required. The parent name. Format: projects/{project_number}/locations/{location}.
    
</dd>
</dl>

<dl>
<dd>

**request:** `GoogleCloudContentwarehouseV1RuleSet` 
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsRuleSetsCreateRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsRuleSetsCreateRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L2187-L2289">contentwarehouse_projects_locations_synonym_sets_list</a>(...) -> GoogleCloudContentwarehouseV1ListSynonymSetsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all SynonymSets (for all contexts) for the specified location.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_synonym_sets_list(
    parent="parent",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**parent:** `str` — Required. The parent name. Format: projects/{project_number}/locations/{location}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsListRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsListRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — The maximum number of synonymSets to return. The service may return fewer than this value. If unspecified, at most 50 rule sets will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000.
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — A page token, received from a previous `ListSynonymSets` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListSynonymSets` must match the call that provided the page token.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L2291-L2398">contentwarehouse_projects_locations_synonym_sets_create</a>(...) -> GoogleCloudContentwarehouseV1SynonymSet</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a SynonymSet for a single context. Throws an ALREADY_EXISTS exception if a synonymset already exists for the context.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_synonym_sets_create(
    parent="parent",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**parent:** `str` — Required. The parent name. Format: projects/{project_number}/locations/{location}.
    
</dd>
</dl>

<dl>
<dd>

**request:** `GoogleCloudContentwarehouseV1SynonymSet` 
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsCreateRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsSynonymSetsCreateRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L2400-L2502">contentwarehouse_projects_locations_documents_fetch_acl</a>(...) -> GoogleCloudContentwarehouseV1FetchAclResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the access control policy for a resource. Returns NOT_FOUND error if the resource does not exist. Returns an empty policy if the resource exists but does not have a policy set.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_documents_fetch_acl(
    resource="resource",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resource:** `str` — Required. REQUIRED: The resource for which the policy is being requested. Format for document: projects/{project_number}/locations/{location}/documents/{document_id}. Format for collection: projects/{project_number}/locations/{location}/collections/{collection_id}. Format for project: projects/{project_number}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsFetchAclRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsFetchAclRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**project_owner:** `typing.Optional[bool]` — For Get Project ACL only. Authorization check for end user will be ignored when project_owner=true.
    
</dd>
</dl>

<dl>
<dd>

**request_metadata:** `typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]` — The meta information collected about the end user, used to enforce access control for the service.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L2504-L2611">contentwarehouse_projects_locations_documents_set_acl</a>(...) -> GoogleCloudContentwarehouseV1SetAclResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the access control policy for a resource. Replaces any existing policy.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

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

client.projects.contentwarehouse_projects_locations_documents_set_acl(
    resource="resource",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resource:** `str` — Required. REQUIRED: The resource for which the policy is being requested. Format for document: projects/{project_number}/locations/{location}/documents/{document_id}. Format for collection: projects/{project_number}/locations/{location}/collections/{collection_id}. Format for project: projects/{project_number}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsSetAclRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[ContentwarehouseProjectsLocationsDocumentsSetAclRequestAlt]` — Data format for response.
    
</dd>
</dl>

<dl>
<dd>

**callback:** `typing.Optional[str]` — JSONP
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Selector specifying which fields to include in a partial response.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.
    
</dd>
</dl>

<dl>
<dd>

**oauth_token:** `typing.Optional[str]` — OAuth 2.0 token for the current user.
    
</dd>
</dl>

<dl>
<dd>

**pretty_print:** `typing.Optional[bool]` — Returns response with indentations and line breaks.
    
</dd>
</dl>

<dl>
<dd>

**quota_user:** `typing.Optional[str]` — Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.
    
</dd>
</dl>

<dl>
<dd>

**upload_protocol:** `typing.Optional[str]` — Upload protocol for media (e.g. "raw", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**upload_type:** `typing.Optional[str]` — Legacy upload protocol for media (e.g. "media", "multipart").
    
</dd>
</dl>

<dl>
<dd>

**policy:** `typing.Optional[GoogleIamV1Policy]` — Required. REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. This refers to an Identity and Access (IAM) policy, which specifies access controls for the Document. You can set ACL with condition for projects only. Supported operators are: `=`, `!=`, `<`, `<=`, `>`, and `>=` where the left of the operator is `DocumentSchemaId` or property name and the right of the operator is a number or a quoted string. You must escape backslash (\\) and quote (\") characters. Boolean expressions (AND/OR) are supported up to 3 levels of nesting (for example, "((A AND B AND C) OR D) AND E"), a maximum of 10 comparisons are allowed in the expression. The expression must be < 6000 bytes in length. Sample condition: `"DocumentSchemaId = \"some schema id\" OR SchemaId.floatPropertyName >= 10"`
    
</dd>
</dl>

<dl>
<dd>

**project_owner:** `typing.Optional[bool]` — For Set Project ACL only. Authorization check for end user will be ignored when project_owner=true.
    
</dd>
</dl>

<dl>
<dd>

**request_metadata:** `typing.Optional[GoogleCloudContentwarehouseV1RequestMetadata]` — The meta information collected about the end user, used to enforce access control for the service.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

