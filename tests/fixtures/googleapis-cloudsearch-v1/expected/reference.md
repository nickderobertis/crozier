# Reference
## debug
<details><summary><code>client.debug.<a href="src/fern/debug/client.py#L61-L168">cloudsearch_debug_datasources_items_search_by_view_url</a>(...) -> SearchItemsByViewUrlResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetches the item whose viewUrl exactly matches that of the URL provided in the request. **Note:** This API requires an admin account to execute.
</dd>
</dl>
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

client.debug.cloudsearch_debug_datasources_items_search_by_view_url(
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

**name:** `str` — Source name, format: datasources/{source_id}
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchDebugDatasourcesItemsSearchByViewUrlRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchDebugDatasourcesItemsSearchByViewUrlRequestAlt]` — Data format for response.
    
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

**debug_options:** `typing.Optional[DebugOptions]` — Common debug options.
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — The next_page_token value returned from a previous request, if any.
    
</dd>
</dl>

<dl>
<dd>

**view_url:** `typing.Optional[str]` — Specify the full view URL to find the corresponding item. The maximum length is 2048 characters.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.debug.<a href="src/fern/debug/client.py#L170-L282">cloudsearch_debug_datasources_items_check_access</a>(...) -> CheckAccessResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Checks whether an item is accessible by specified principal. Principal must be a user; groups and domain values aren't supported. **Note:** This API requires an admin account to execute.
</dd>
</dl>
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

client.debug.cloudsearch_debug_datasources_items_check_access(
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

**name:** `str` — Item name, format: datasources/{source_id}/items/{item_id}
    
</dd>
</dl>

<dl>
<dd>

**request:** `Principal` 
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchDebugDatasourcesItemsCheckAccessRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchDebugDatasourcesItemsCheckAccessRequestAlt]` — Data format for response.
    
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

**debug_options_enable_debugging:** `typing.Optional[bool]` — If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.debug.<a href="src/fern/debug/client.py#L284-L399">cloudsearch_debug_identitysources_items_list_forunmappedidentity</a>(...) -> ListItemNamesForUnmappedIdentityResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists names of items associated with an unmapped identity. **Note:** This API requires an admin account to execute.
</dd>
</dl>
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

client.debug.cloudsearch_debug_identitysources_items_list_forunmappedidentity(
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

**parent:** `str` — The name of the identity source, in the following format: identitysources/{source_id}}
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchDebugIdentitysourcesItemsListForunmappedidentityRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchDebugIdentitysourcesItemsListForunmappedidentityRequestAlt]` — Data format for response.
    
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

**debug_options_enable_debugging:** `typing.Optional[bool]` — If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.
    
</dd>
</dl>

<dl>
<dd>

**group_resource_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Maximum number of items to fetch in a request. Defaults to 100.
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — The next_page_token value returned from a previous List request, if any.
    
</dd>
</dl>

<dl>
<dd>

**user_resource_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.debug.<a href="src/fern/debug/client.py#L401-L515">cloudsearch_debug_identitysources_unmappedids_list</a>(...) -> ListUnmappedIdentitiesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists unmapped user identities for an identity source. **Note:** This API requires an admin account to execute.
</dd>
</dl>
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

client.debug.cloudsearch_debug_identitysources_unmappedids_list(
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

**parent:** `str` — The name of the identity source, in the following format: identitysources/{source_id}
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchDebugIdentitysourcesUnmappedidsListRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchDebugIdentitysourcesUnmappedidsListRequestAlt]` — Data format for response.
    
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

**debug_options_enable_debugging:** `typing.Optional[bool]` — If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Maximum number of items to fetch in a request. Defaults to 100.
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — The next_page_token value returned from a previous List request, if any.
    
</dd>
</dl>

<dl>
<dd>

**resolution_status_code:** `typing.Optional[CloudsearchDebugIdentitysourcesUnmappedidsListRequestResolutionStatusCode]` — Limit users selection to this status.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## indexing
<details><summary><code>client.indexing.<a href="src/fern/indexing/client.py#L114-L216">cloudsearch_indexing_datasources_items_get</a>(...) -> Item</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets Item resource by item name. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.
</dd>
</dl>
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

client.indexing.cloudsearch_indexing_datasources_items_get(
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

**name:** `str` — The name of the item to get info. Format: datasources/{source_id}/items/{item_id}
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchIndexingDatasourcesItemsGetRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchIndexingDatasourcesItemsGetRequestAlt]` — Data format for response.
    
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

**connector_name:** `typing.Optional[str]` — The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}
    
</dd>
</dl>

<dl>
<dd>

**debug_options_enable_debugging:** `typing.Optional[bool]` — If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.indexing.<a href="src/fern/indexing/client.py#L218-L330">cloudsearch_indexing_datasources_items_delete</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes Item resource for the specified resource name. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.
</dd>
</dl>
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

client.indexing.cloudsearch_indexing_datasources_items_delete(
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

**name:** `str` — Required. The name of the item to delete. Format: datasources/{source_id}/items/{item_id}
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteRequestAlt]` — Data format for response.
    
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

**connector_name:** `typing.Optional[str]` — The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}
    
</dd>
</dl>

<dl>
<dd>

**debug_options_enable_debugging:** `typing.Optional[bool]` — If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.
    
</dd>
</dl>

<dl>
<dd>

**mode:** `typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteRequestMode]` — Required. The RequestMode for this request.
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` — Required. The incremented version of the item to delete from the index. The indexing system stores the version from the datasource as a byte string and compares the Item version in the index to the version of the queued Item using lexical ordering. Cloud Search Indexing won't delete any queued item with a version value that is less than or equal to the version of the currently indexed item. The maximum length for this field is 1024 bytes. For information on how item version affects the deletion process, refer to [Handle revisions after manual deletes](https://developers.google.com/cloud-search/docs/guides/operations).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.indexing.<a href="src/fern/indexing/client.py#L332-L449">cloudsearch_indexing_datasources_items_list</a>(...) -> ListItemsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists all or a subset of Item resources. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.
</dd>
</dl>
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

client.indexing.cloudsearch_indexing_datasources_items_list(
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

**name:** `str` — The name of the Data Source to list Items. Format: datasources/{source_id}
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchIndexingDatasourcesItemsListRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchIndexingDatasourcesItemsListRequestAlt]` — Data format for response.
    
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

**brief:** `typing.Optional[bool]` — When set to true, the indexing system only populates the following fields: name, version, queue. metadata.hash, metadata.title, metadata.sourceRepositoryURL, metadata.objectType, metadata.createTime, metadata.updateTime, metadata.contentLanguage, metadata.mimeType, structured_data.hash, content.hash, itemType, itemStatus.code, itemStatus.processingError.code, itemStatus.repositoryError.type, If this value is false, then all the fields are populated in Item.
    
</dd>
</dl>

<dl>
<dd>

**connector_name:** `typing.Optional[str]` — The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}
    
</dd>
</dl>

<dl>
<dd>

**debug_options_enable_debugging:** `typing.Optional[bool]` — If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Maximum number of items to fetch in a request. The max value is 1000 when brief is true. The max value is 10 if brief is false. The default value is 10
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — The next_page_token value returned from a previous List request, if any.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.indexing.<a href="src/fern/indexing/client.py#L451-L558">cloudsearch_indexing_datasources_items_delete_queue_items</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes all items in a queue. This method is useful for deleting stale items. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.
</dd>
</dl>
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

client.indexing.cloudsearch_indexing_datasources_items_delete_queue_items(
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

**name:** `str` — The name of the Data Source to delete items in a queue. Format: datasources/{source_id}
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestAlt]` — Data format for response.
    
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

**connector_name:** `typing.Optional[str]` — The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}
    
</dd>
</dl>

<dl>
<dd>

**debug_options:** `typing.Optional[DebugOptions]` — Common debug options.
    
</dd>
</dl>

<dl>
<dd>

**queue:** `typing.Optional[str]` — The name of a queue to delete items from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.indexing.<a href="src/fern/indexing/client.py#L560-L677">cloudsearch_indexing_datasources_items_poll</a>(...) -> PollItemsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Polls for unreserved items from the indexing queue and marks a set as reserved, starting with items that have the oldest timestamp from the highest priority ItemStatus. The priority order is as follows: ERROR MODIFIED NEW_ITEM ACCEPTED Reserving items ensures that polling from other threads cannot create overlapping sets. After handling the reserved items, the client should put items back into the unreserved state, either by calling index, or by calling push with the type REQUEUE. Items automatically become available (unreserved) after 4 hours even if no update or push method is called. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.
</dd>
</dl>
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

client.indexing.cloudsearch_indexing_datasources_items_poll(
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

**name:** `str` — The name of the Data Source to poll items. Format: datasources/{source_id}
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchIndexingDatasourcesItemsPollRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchIndexingDatasourcesItemsPollRequestAlt]` — Data format for response.
    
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

**connector_name:** `typing.Optional[str]` — The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}
    
</dd>
</dl>

<dl>
<dd>

**debug_options:** `typing.Optional[DebugOptions]` — Common debug options.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of items to return. The maximum value is 100 and the default value is 20.
    
</dd>
</dl>

<dl>
<dd>

**queue:** `typing.Optional[str]` — Queue name to fetch items from. If unspecified, PollItems will fetch from 'default' queue. The maximum length is 100 characters.
    
</dd>
</dl>

<dl>
<dd>

**status_codes:** `typing.Optional[typing.List[PollItemsRequestStatusCodesItem]]` — Limit the items polled to the ones with these statuses.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.indexing.<a href="src/fern/indexing/client.py#L679-L786">cloudsearch_indexing_datasources_items_unreserve</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Unreserves all items from a queue, making them all eligible to be polled. This method is useful for resetting the indexing queue after a connector has been restarted. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.
</dd>
</dl>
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

client.indexing.cloudsearch_indexing_datasources_items_unreserve(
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

**name:** `str` — The name of the Data Source to unreserve all items. Format: datasources/{source_id}
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchIndexingDatasourcesItemsUnreserveRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchIndexingDatasourcesItemsUnreserveRequestAlt]` — Data format for response.
    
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

**connector_name:** `typing.Optional[str]` — The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}
    
</dd>
</dl>

<dl>
<dd>

**debug_options:** `typing.Optional[DebugOptions]` — Common debug options.
    
</dd>
</dl>

<dl>
<dd>

**queue:** `typing.Optional[str]` — The name of a queue to unreserve items from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.indexing.<a href="src/fern/indexing/client.py#L788-L885">cloudsearch_indexing_datasources_get_schema</a>(...) -> Schema</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the schema of a data source. **Note:** This API requires an admin or service account to execute.
</dd>
</dl>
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

client.indexing.cloudsearch_indexing_datasources_get_schema(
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

**name:** `str` — The name of the data source to get Schema. Format: datasources/{source_id}
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchIndexingDatasourcesGetSchemaRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchIndexingDatasourcesGetSchemaRequestAlt]` — Data format for response.
    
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

**debug_options_enable_debugging:** `typing.Optional[bool]` — If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.indexing.<a href="src/fern/indexing/client.py#L887-L994">cloudsearch_indexing_datasources_update_schema</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the schema of a data source. This method does not perform incremental updates to the schema. Instead, this method updates the schema by overwriting the entire schema. **Note:** This API requires an admin or service account to execute.
</dd>
</dl>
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

client.indexing.cloudsearch_indexing_datasources_update_schema(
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

**name:** `str` — The name of the data source to update Schema. Format: datasources/{source_id}
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchIndexingDatasourcesUpdateSchemaRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchIndexingDatasourcesUpdateSchemaRequestAlt]` — Data format for response.
    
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

**debug_options:** `typing.Optional[DebugOptions]` — Common debug options.
    
</dd>
</dl>

<dl>
<dd>

**schema:** `typing.Optional[Schema]` — The new schema for the source.
    
</dd>
</dl>

<dl>
<dd>

**validate_only:** `typing.Optional[bool]` — If true, the schema will be checked for validity, but will not be registered with the data source, even if valid.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.indexing.<a href="src/fern/indexing/client.py#L996-L1093">cloudsearch_indexing_datasources_delete_schema</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the schema of a data source. **Note:** This API requires an admin or service account to execute.
</dd>
</dl>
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

client.indexing.cloudsearch_indexing_datasources_delete_schema(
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

**name:** `str` — The name of the data source to delete Schema. Format: datasources/{source_id}
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchIndexingDatasourcesDeleteSchemaRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchIndexingDatasourcesDeleteSchemaRequestAlt]` — Data format for response.
    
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

**debug_options_enable_debugging:** `typing.Optional[bool]` — If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.indexing.<a href="src/fern/indexing/client.py#L1095-L1211">cloudsearch_indexing_datasources_items_index</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates Item ACL, metadata, and content. It will insert the Item if it does not exist. This method does not support partial updates. Fields with no provided values are cleared out in the Cloud Search index. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.
</dd>
</dl>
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

client.indexing.cloudsearch_indexing_datasources_items_index(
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

**name:** `str` — The name of the Item. Format: datasources/{source_id}/items/{item_id} This is a required field. The maximum length is 1536 characters.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchIndexingDatasourcesItemsIndexRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchIndexingDatasourcesItemsIndexRequestAlt]` — Data format for response.
    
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

**connector_name:** `typing.Optional[str]` — The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}
    
</dd>
</dl>

<dl>
<dd>

**debug_options:** `typing.Optional[DebugOptions]` — Common debug options.
    
</dd>
</dl>

<dl>
<dd>

**index_item_options:** `typing.Optional[IndexItemOptions]` 
    
</dd>
</dl>

<dl>
<dd>

**item:** `typing.Optional[Item]` — The name of the item. Format: datasources/{source_id}/items/{item_id}
    
</dd>
</dl>

<dl>
<dd>

**mode:** `typing.Optional[IndexItemRequestMode]` — Required. The RequestMode for this request.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.indexing.<a href="src/fern/indexing/client.py#L1213-L1320">cloudsearch_indexing_datasources_items_push</a>(...) -> Item</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Pushes an item onto a queue for later polling and updating. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.
</dd>
</dl>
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

client.indexing.cloudsearch_indexing_datasources_items_push(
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

**name:** `str` — The name of the item to push into the indexing queue. Format: datasources/{source_id}/items/{ID} This is a required field. The maximum length is 1536 characters.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchIndexingDatasourcesItemsPushRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchIndexingDatasourcesItemsPushRequestAlt]` — Data format for response.
    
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

**connector_name:** `typing.Optional[str]` — The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}
    
</dd>
</dl>

<dl>
<dd>

**debug_options:** `typing.Optional[DebugOptions]` — Common debug options.
    
</dd>
</dl>

<dl>
<dd>

**item:** `typing.Optional[PushItem]` — Item to push onto the queue.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.indexing.<a href="src/fern/indexing/client.py#L1322-L1424">cloudsearch_indexing_datasources_items_upload</a>(...) -> UploadItemRef</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates an upload session for uploading item content. For items smaller than 100 KB, it's easier to embed the content inline within an index request. This API requires an admin or service account to execute. The service account used is the one whitelisted in the corresponding data source.
</dd>
</dl>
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

client.indexing.cloudsearch_indexing_datasources_items_upload(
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

**name:** `str` — The name of the Item to start a resumable upload. Format: datasources/{source_id}/items/{item_id}. The maximum length is 1536 bytes.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchIndexingDatasourcesItemsUploadRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchIndexingDatasourcesItemsUploadRequestAlt]` — Data format for response.
    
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

**connector_name:** `typing.Optional[str]` — The name of connector making this call. Format: datasources/{source_id}/connectors/{ID}
    
</dd>
</dl>

<dl>
<dd>

**debug_options:** `typing.Optional[DebugOptions]` — Common debug options.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## media
<details><summary><code>client.media.<a href="src/fern/media/client.py#L31-L116">cloudsearch_media_upload</a>(...) -> Media</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Uploads media for indexing. The upload endpoint supports direct and resumable upload protocols and is intended for large items that can not be [inlined during index requests](https://developers.google.com/cloud-search/docs/reference/rest/v1/indexing.datasources.items#itemcontent). To index large content: 1. Call indexing.datasources.items.upload with the item name to begin an upload session and retrieve the UploadItemRef. 1. Call media.upload to upload the content, as a streaming request, using the same resource name from the UploadItemRef from step 1. 1. Call indexing.datasources.items.index to index the item. Populate the [ItemContent](/cloud-search/docs/reference/rest/v1/indexing.datasources.items#ItemContent) with the UploadItemRef from step 1. For additional information, see [Create a content connector using the REST API](https://developers.google.com/cloud-search/docs/guides/content-connector#rest). **Note:** This API requires a service account to execute.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.media.cloudsearch_media_upload(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resource_name:** `str` — Name of the media that is being downloaded. See ReadRequest.resource_name.
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]` 
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchMediaUploadRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchMediaUploadRequestAlt]` — Data format for response.
    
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

## query
<details><summary><code>client.query.<a href="src/fern/query/client.py#L47-L176">cloudsearch_query_search</a>(...) -> SearchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The Cloud Search Query API provides the search method, which returns the most relevant results from a user query. The results can come from Google Workspace apps, such as Gmail or Google Drive, or they can come from data that you have indexed from a third party. **Note:** This API requires a standard end user account to execute. A service account can't perform Query API requests directly; to use a service account to perform queries, set up [Google Workspace domain-wide delegation of authority](https://developers.google.com/cloud-search/docs/guides/delegation/).
</dd>
</dl>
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

client.query.cloudsearch_query_search()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchQuerySearchRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchQuerySearchRequestAlt]` — Data format for response.
    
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

**context_attributes:** `typing.Optional[typing.List[ContextAttribute]]` — Context attributes for the request which will be used to adjust ranking of search results. The maximum number of elements is 10.
    
</dd>
</dl>

<dl>
<dd>

**data_source_restrictions:** `typing.Optional[typing.List[DataSourceRestriction]]` — The sources to use for querying. If not specified, all data sources from the current search application are used.
    
</dd>
</dl>

<dl>
<dd>

**facet_options:** `typing.Optional[typing.List[FacetOptions]]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Maximum number of search results to return in one page. Valid values are between 1 and 100, inclusive. Default value is 10. Minimum value is 50 when results beyond 2000 are requested.
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` — The raw query string. See supported search operators in the [Narrow your search with operators](https://support.google.com/cloudsearch/answer/6172299)
    
</dd>
</dl>

<dl>
<dd>

**query_interpretation_options:** `typing.Optional[QueryInterpretationOptions]` — Options to interpret the user query.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request options, such as the search application and user timezone.
    
</dd>
</dl>

<dl>
<dd>

**sort_options:** `typing.Optional[SortOptions]` — The options for sorting the search results
    
</dd>
</dl>

<dl>
<dd>

**start:** `typing.Optional[int]` — Starting index of the results.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.query.<a href="src/fern/query/client.py#L178-L288">cloudsearch_query_sources_list</a>(...) -> ListQuerySourcesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns list of sources that user can use for Search and Suggest APIs. **Note:** This API requires a standard end user account to execute. A service account can't perform Query API requests directly; to use a service account to perform queries, set up [Google Workspace domain-wide delegation of authority](https://developers.google.com/cloud-search/docs/guides/delegation/).
</dd>
</dl>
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

client.query.cloudsearch_query_sources_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchQuerySourcesListRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchQuerySourcesListRequestAlt]` — Data format for response.
    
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

**page_token:** `typing.Optional[str]` — Number of sources to return in the response.
    
</dd>
</dl>

<dl>
<dd>

**request_options_debug_options_enable_debugging:** `typing.Optional[bool]` — If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.
    
</dd>
</dl>

<dl>
<dd>

**request_options_language_code:** `typing.Optional[str]` — The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. For translations. Set this field using the language set in browser or for the page. In the event that the user's language preference is known, set this field to the known user language. When specified, the documents in search results are biased towards the specified language. The Suggest API uses this field as a hint to make better third-party autocomplete predictions.
    
</dd>
</dl>

<dl>
<dd>

**request_options_search_application_id:** `typing.Optional[str]` — The ID generated when you create a search application using the [admin console](https://support.google.com/a/answer/9043922).
    
</dd>
</dl>

<dl>
<dd>

**request_options_time_zone:** `typing.Optional[str]` — Current user's time zone id, such as "America/Los_Angeles" or "Australia/Sydney". These IDs are defined by [Unicode Common Locale Data Repository (CLDR)](http://cldr.unicode.org/) project, and currently available in the file [timezone.xml](http://unicode.org/repos/cldr/trunk/common/bcp47/timezone.xml). This field is used to correctly interpret date and time queries. If this field is not specified, the default time zone (UTC) is used.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.query.<a href="src/fern/query/client.py#L290-L390">cloudsearch_query_suggest</a>(...) -> SuggestResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Provides suggestions for autocompleting the query. **Note:** This API requires a standard end user account to execute. A service account can't perform Query API requests directly; to use a service account to perform queries, set up [Google Workspace domain-wide delegation of authority](https://developers.google.com/cloud-search/docs/guides/delegation/).
</dd>
</dl>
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

client.query.cloudsearch_query_suggest()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchQuerySuggestRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchQuerySuggestRequestAlt]` — Data format for response.
    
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

**data_source_restrictions:** `typing.Optional[typing.List[DataSourceRestriction]]` — The sources to use for suggestions. If not specified, the data sources are taken from the current search application. NOTE: Suggestions are only supported for the following sources: * Third-party data sources * PredefinedSource.PERSON * PredefinedSource.GOOGLE_DRIVE
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` — Partial query for which autocomplete suggestions will be shown. For example, if the query is "sea", then the server might return "season", "search", "seagull" and so on.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request options, such as the search application and user timezone.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.query.<a href="src/fern/query/client.py#L392-L487">cloudsearch_query_remove_activity</a>(...) -> RemoveActivityResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Provides functionality to remove logged activity for a user. Currently to be used only for Chat 1p clients **Note:** This API requires a standard end user account to execute. A service account can't perform Remove Activity requests directly; to use a service account to perform queries, set up [Google Workspace domain-wide delegation of authority](https://developers.google.com/cloud-search/docs/guides/delegation/).
</dd>
</dl>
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

client.query.cloudsearch_query_remove_activity()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchQueryRemoveActivityRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchQueryRemoveActivityRequestAlt]` — Data format for response.
    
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

**request_options:** `typing.Optional[RequestOptions]` — Request options, such as the search application and clientId.
    
</dd>
</dl>

<dl>
<dd>

**user_activity:** `typing.Optional[UserActivity]` — User Activity containing the data to be deleted.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## settings
<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L95-L180">cloudsearch_settings_get_customer</a>(...) -> CustomerSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get customer settings. **Note:** This API requires an admin account to execute.
</dd>
</dl>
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

client.settings.cloudsearch_settings_get_customer()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchSettingsGetCustomerRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchSettingsGetCustomerRequestAlt]` — Data format for response.
    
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

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L182-L282">cloudsearch_settings_update_customer</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update customer settings. **Note:** This API requires an admin account to execute.
</dd>
</dl>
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

client.settings.cloudsearch_settings_update_customer()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `CustomerSettings` 
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchSettingsUpdateCustomerRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchSettingsUpdateCustomerRequestAlt]` — Data format for response.
    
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

**update_mask:** `typing.Optional[str]` — Update mask to control which fields get updated. If you specify a field in the update_mask but don't specify its value here, that field will be cleared. If the mask is not present or empty, all fields will be updated. Currently supported field paths: vpc_settings and audit_logging_settings
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L284-L384">cloudsearch_settings_datasources_list</a>(...) -> ListDataSourceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists datasources. **Note:** This API requires an admin account to execute.
</dd>
</dl>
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

client.settings.cloudsearch_settings_datasources_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchSettingsDatasourcesListRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchSettingsDatasourcesListRequestAlt]` — Data format for response.
    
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

**debug_options_enable_debugging:** `typing.Optional[bool]` — If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Maximum number of datasources to fetch in a request. The max value is 1000. The default value is 1000.
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — Starting index of the results.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L386-L516">cloudsearch_settings_datasources_create</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a datasource. **Note:** This API requires an admin account to execute.
</dd>
</dl>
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

client.settings.cloudsearch_settings_datasources_create()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `DataSource` 
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchSettingsDatasourcesCreateRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchSettingsDatasourcesCreateRequestAlt]` — Data format for response.
    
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

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L518-L618">cloudsearch_settings_searchapplications_list</a>(...) -> ListSearchApplicationsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists all search applications. **Note:** This API requires an admin account to execute.
</dd>
</dl>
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

client.settings.cloudsearch_settings_searchapplications_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchSettingsSearchapplicationsListRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchSettingsSearchapplicationsListRequestAlt]` — Data format for response.
    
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

**debug_options_enable_debugging:** `typing.Optional[bool]` — If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — The maximum number of items to return.
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — The next_page_token value returned from a previous List request, if any. The default value is 10
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L620-L760">cloudsearch_settings_searchapplications_create</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a search application. **Note:** This API requires an admin account to execute.
</dd>
</dl>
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

client.settings.cloudsearch_settings_searchapplications_create()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `SearchApplication` 
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchSettingsSearchapplicationsCreateRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchSettingsSearchapplicationsCreateRequestAlt]` — Data format for response.
    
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

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L762-L859">cloudsearch_settings_searchapplications_get</a>(...) -> SearchApplication</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the specified search application. **Note:** This API requires an admin account to execute.
</dd>
</dl>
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

client.settings.cloudsearch_settings_searchapplications_get(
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

**name:** `str` — The name of the search application. Format: searchapplications/{application_id}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchSettingsSearchapplicationsGetRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchSettingsSearchapplicationsGetRequestAlt]` — Data format for response.
    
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

**debug_options_enable_debugging:** `typing.Optional[bool]` — If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L861-L1013">cloudsearch_settings_searchapplications_update</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a search application. **Note:** This API requires an admin account to execute.
</dd>
</dl>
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

client.settings.cloudsearch_settings_searchapplications_update(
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

**name:** `str` — The name of the Search Application. Format: searchapplications/{application_id}.
    
</dd>
</dl>

<dl>
<dd>

**request:** `SearchApplication` 
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchSettingsSearchapplicationsUpdateRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchSettingsSearchapplicationsUpdateRequestAlt]` — Data format for response.
    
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

**update_mask:** `typing.Optional[str]` — Only applies to [`settings.searchapplications.patch`](https://developers.google.com/cloud-search/docs/reference/rest/v1/settings.searchapplications/patch). Update mask to control which fields to update. Example field paths: `search_application.name`, `search_application.displayName`. * If `update_mask` is non-empty, then only the fields specified in the `update_mask` are updated. * If you specify a field in the `update_mask`, but don't specify its value in the `search_application`, then that field is cleared. * If the `update_mask` is not present or empty or has the value `*`, then all fields are updated.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L1015-L1112">cloudsearch_settings_searchapplications_delete</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a search application. **Note:** This API requires an admin account to execute.
</dd>
</dl>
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

client.settings.cloudsearch_settings_searchapplications_delete(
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

**name:** `str` — The name of the search application to be deleted. Format: applications/{application_id}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchSettingsSearchapplicationsDeleteRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchSettingsSearchapplicationsDeleteRequestAlt]` — Data format for response.
    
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

**debug_options_enable_debugging:** `typing.Optional[bool]` — If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L1114-L1266">cloudsearch_settings_searchapplications_patch</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a search application. **Note:** This API requires an admin account to execute.
</dd>
</dl>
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

client.settings.cloudsearch_settings_searchapplications_patch(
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

**name:** `str` — The name of the Search Application. Format: searchapplications/{application_id}.
    
</dd>
</dl>

<dl>
<dd>

**request:** `SearchApplication` 
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchSettingsSearchapplicationsPatchRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchSettingsSearchapplicationsPatchRequestAlt]` — Data format for response.
    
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

**update_mask:** `typing.Optional[str]` — Only applies to [`settings.searchapplications.patch`](https://developers.google.com/cloud-search/docs/reference/rest/v1/settings.searchapplications/patch). Update mask to control which fields to update. Example field paths: `search_application.name`, `search_application.displayName`. * If `update_mask` is non-empty, then only the fields specified in the `update_mask` are updated. * If you specify a field in the `update_mask`, but don't specify its value in the `search_application`, then that field is cleared. * If the `update_mask` is not present or empty or has the value `*`, then all fields are updated.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L1268-L1365">cloudsearch_settings_searchapplications_reset</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Resets a search application to default settings. This will return an empty response. **Note:** This API requires an admin account to execute.
</dd>
</dl>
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

client.settings.cloudsearch_settings_searchapplications_reset(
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

**name:** `str` — The name of the search application to be reset. Format: applications/{application_id}.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchSettingsSearchapplicationsResetRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchSettingsSearchapplicationsResetRequestAlt]` — Data format for response.
    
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

**debug_options:** `typing.Optional[DebugOptions]` — Common debug options.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## stats
<details><summary><code>client.stats.<a href="src/fern/stats/client.py#L66-L181">cloudsearch_stats_get_index</a>(...) -> GetCustomerIndexStatsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets indexed item statistics aggreggated across all data sources. This API only returns statistics for previous dates; it doesn't return statistics for the current day. **Note:** This API requires a standard end user account to execute.
</dd>
</dl>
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

client.stats.cloudsearch_stats_get_index()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchStatsGetIndexRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchStatsGetIndexRequestAlt]` — Data format for response.
    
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

**from_date_day:** `typing.Optional[int]` — Day of month. Must be from 1 to 31 and valid for the year and month.
    
</dd>
</dl>

<dl>
<dd>

**from_date_month:** `typing.Optional[int]` — Month of date. Must be from 1 to 12.
    
</dd>
</dl>

<dl>
<dd>

**from_date_year:** `typing.Optional[int]` — Year of date. Must be from 1 to 9999.
    
</dd>
</dl>

<dl>
<dd>

**to_date_day:** `typing.Optional[int]` — Day of month. Must be from 1 to 31 and valid for the year and month.
    
</dd>
</dl>

<dl>
<dd>

**to_date_month:** `typing.Optional[int]` — Month of date. Must be from 1 to 12.
    
</dd>
</dl>

<dl>
<dd>

**to_date_year:** `typing.Optional[int]` — Year of date. Must be from 1 to 9999.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.stats.<a href="src/fern/stats/client.py#L183-L305">cloudsearch_stats_index_datasources_get</a>(...) -> GetDataSourceIndexStatsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets indexed item statistics for a single data source. **Note:** This API requires a standard end user account to execute.
</dd>
</dl>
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

client.stats.cloudsearch_stats_index_datasources_get(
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

**name:** `str` — The resource id of the data source to retrieve statistics for, in the following format: "datasources/{source_id}"
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchStatsIndexDatasourcesGetRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchStatsIndexDatasourcesGetRequestAlt]` — Data format for response.
    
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

**from_date_day:** `typing.Optional[int]` — Day of month. Must be from 1 to 31 and valid for the year and month.
    
</dd>
</dl>

<dl>
<dd>

**from_date_month:** `typing.Optional[int]` — Month of date. Must be from 1 to 12.
    
</dd>
</dl>

<dl>
<dd>

**from_date_year:** `typing.Optional[int]` — Year of date. Must be from 1 to 9999.
    
</dd>
</dl>

<dl>
<dd>

**to_date_day:** `typing.Optional[int]` — Day of month. Must be from 1 to 31 and valid for the year and month.
    
</dd>
</dl>

<dl>
<dd>

**to_date_month:** `typing.Optional[int]` — Month of date. Must be from 1 to 12.
    
</dd>
</dl>

<dl>
<dd>

**to_date_year:** `typing.Optional[int]` — Year of date. Must be from 1 to 9999.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.stats.<a href="src/fern/stats/client.py#L307-L422">cloudsearch_stats_get_query</a>(...) -> GetCustomerQueryStatsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the query statistics for customer. **Note:** This API requires a standard end user account to execute.
</dd>
</dl>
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

client.stats.cloudsearch_stats_get_query()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchStatsGetQueryRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchStatsGetQueryRequestAlt]` — Data format for response.
    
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

**from_date_day:** `typing.Optional[int]` — Day of month. Must be from 1 to 31 and valid for the year and month.
    
</dd>
</dl>

<dl>
<dd>

**from_date_month:** `typing.Optional[int]` — Month of date. Must be from 1 to 12.
    
</dd>
</dl>

<dl>
<dd>

**from_date_year:** `typing.Optional[int]` — Year of date. Must be from 1 to 9999.
    
</dd>
</dl>

<dl>
<dd>

**to_date_day:** `typing.Optional[int]` — Day of month. Must be from 1 to 31 and valid for the year and month.
    
</dd>
</dl>

<dl>
<dd>

**to_date_month:** `typing.Optional[int]` — Month of date. Must be from 1 to 12.
    
</dd>
</dl>

<dl>
<dd>

**to_date_year:** `typing.Optional[int]` — Year of date. Must be from 1 to 9999.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.stats.<a href="src/fern/stats/client.py#L424-L546">cloudsearch_stats_query_searchapplications_get</a>(...) -> GetSearchApplicationQueryStatsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the query statistics for search application. **Note:** This API requires a standard end user account to execute.
</dd>
</dl>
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

client.stats.cloudsearch_stats_query_searchapplications_get(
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

**name:** `str` — The resource id of the search application query stats, in the following format: searchapplications/{application_id}
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchStatsQuerySearchapplicationsGetRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchStatsQuerySearchapplicationsGetRequestAlt]` — Data format for response.
    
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

**from_date_day:** `typing.Optional[int]` — Day of month. Must be from 1 to 31 and valid for the year and month.
    
</dd>
</dl>

<dl>
<dd>

**from_date_month:** `typing.Optional[int]` — Month of date. Must be from 1 to 12.
    
</dd>
</dl>

<dl>
<dd>

**from_date_year:** `typing.Optional[int]` — Year of date. Must be from 1 to 9999.
    
</dd>
</dl>

<dl>
<dd>

**to_date_day:** `typing.Optional[int]` — Day of month. Must be from 1 to 31 and valid for the year and month.
    
</dd>
</dl>

<dl>
<dd>

**to_date_month:** `typing.Optional[int]` — Month of date. Must be from 1 to 12.
    
</dd>
</dl>

<dl>
<dd>

**to_date_year:** `typing.Optional[int]` — Year of date. Must be from 1 to 9999.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.stats.<a href="src/fern/stats/client.py#L548-L663">cloudsearch_stats_get_searchapplication</a>(...) -> GetCustomerSearchApplicationStatsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get search application stats for customer. **Note:** This API requires a standard end user account to execute.
</dd>
</dl>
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

client.stats.cloudsearch_stats_get_searchapplication()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchStatsGetSearchapplicationRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchStatsGetSearchapplicationRequestAlt]` — Data format for response.
    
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

**end_date_day:** `typing.Optional[int]` — Day of month. Must be from 1 to 31 and valid for the year and month.
    
</dd>
</dl>

<dl>
<dd>

**end_date_month:** `typing.Optional[int]` — Month of date. Must be from 1 to 12.
    
</dd>
</dl>

<dl>
<dd>

**end_date_year:** `typing.Optional[int]` — Year of date. Must be from 1 to 9999.
    
</dd>
</dl>

<dl>
<dd>

**start_date_day:** `typing.Optional[int]` — Day of month. Must be from 1 to 31 and valid for the year and month.
    
</dd>
</dl>

<dl>
<dd>

**start_date_month:** `typing.Optional[int]` — Month of date. Must be from 1 to 12.
    
</dd>
</dl>

<dl>
<dd>

**start_date_year:** `typing.Optional[int]` — Year of date. Must be from 1 to 9999.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.stats.<a href="src/fern/stats/client.py#L665-L780">cloudsearch_stats_get_session</a>(...) -> GetCustomerSessionStatsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the # of search sessions, % of successful sessions with a click query statistics for customer. **Note:** This API requires a standard end user account to execute.
</dd>
</dl>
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

client.stats.cloudsearch_stats_get_session()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchStatsGetSessionRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchStatsGetSessionRequestAlt]` — Data format for response.
    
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

**from_date_day:** `typing.Optional[int]` — Day of month. Must be from 1 to 31 and valid for the year and month.
    
</dd>
</dl>

<dl>
<dd>

**from_date_month:** `typing.Optional[int]` — Month of date. Must be from 1 to 12.
    
</dd>
</dl>

<dl>
<dd>

**from_date_year:** `typing.Optional[int]` — Year of date. Must be from 1 to 9999.
    
</dd>
</dl>

<dl>
<dd>

**to_date_day:** `typing.Optional[int]` — Day of month. Must be from 1 to 31 and valid for the year and month.
    
</dd>
</dl>

<dl>
<dd>

**to_date_month:** `typing.Optional[int]` — Month of date. Must be from 1 to 12.
    
</dd>
</dl>

<dl>
<dd>

**to_date_year:** `typing.Optional[int]` — Year of date. Must be from 1 to 9999.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.stats.<a href="src/fern/stats/client.py#L782-L904">cloudsearch_stats_session_searchapplications_get</a>(...) -> GetSearchApplicationSessionStatsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the # of search sessions, % of successful sessions with a click query statistics for search application. **Note:** This API requires a standard end user account to execute.
</dd>
</dl>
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

client.stats.cloudsearch_stats_session_searchapplications_get(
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

**name:** `str` — The resource id of the search application session stats, in the following format: searchapplications/{application_id}
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchStatsSessionSearchapplicationsGetRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchStatsSessionSearchapplicationsGetRequestAlt]` — Data format for response.
    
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

**from_date_day:** `typing.Optional[int]` — Day of month. Must be from 1 to 31 and valid for the year and month.
    
</dd>
</dl>

<dl>
<dd>

**from_date_month:** `typing.Optional[int]` — Month of date. Must be from 1 to 12.
    
</dd>
</dl>

<dl>
<dd>

**from_date_year:** `typing.Optional[int]` — Year of date. Must be from 1 to 9999.
    
</dd>
</dl>

<dl>
<dd>

**to_date_day:** `typing.Optional[int]` — Day of month. Must be from 1 to 31 and valid for the year and month.
    
</dd>
</dl>

<dl>
<dd>

**to_date_month:** `typing.Optional[int]` — Month of date. Must be from 1 to 12.
    
</dd>
</dl>

<dl>
<dd>

**to_date_year:** `typing.Optional[int]` — Year of date. Must be from 1 to 9999.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.stats.<a href="src/fern/stats/client.py#L906-L1021">cloudsearch_stats_get_user</a>(...) -> GetCustomerUserStatsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the users statistics for customer. **Note:** This API requires a standard end user account to execute.
</dd>
</dl>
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

client.stats.cloudsearch_stats_get_user()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchStatsGetUserRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchStatsGetUserRequestAlt]` — Data format for response.
    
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

**from_date_day:** `typing.Optional[int]` — Day of month. Must be from 1 to 31 and valid for the year and month.
    
</dd>
</dl>

<dl>
<dd>

**from_date_month:** `typing.Optional[int]` — Month of date. Must be from 1 to 12.
    
</dd>
</dl>

<dl>
<dd>

**from_date_year:** `typing.Optional[int]` — Year of date. Must be from 1 to 9999.
    
</dd>
</dl>

<dl>
<dd>

**to_date_day:** `typing.Optional[int]` — Day of month. Must be from 1 to 31 and valid for the year and month.
    
</dd>
</dl>

<dl>
<dd>

**to_date_month:** `typing.Optional[int]` — Month of date. Must be from 1 to 12.
    
</dd>
</dl>

<dl>
<dd>

**to_date_year:** `typing.Optional[int]` — Year of date. Must be from 1 to 9999.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.stats.<a href="src/fern/stats/client.py#L1023-L1145">cloudsearch_stats_user_searchapplications_get</a>(...) -> GetSearchApplicationUserStatsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the users statistics for search application. **Note:** This API requires a standard end user account to execute.
</dd>
</dl>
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

client.stats.cloudsearch_stats_user_searchapplications_get(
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

**name:** `str` — The resource id of the search application session stats, in the following format: searchapplications/{application_id}
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchStatsUserSearchapplicationsGetRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchStatsUserSearchapplicationsGetRequestAlt]` — Data format for response.
    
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

**from_date_day:** `typing.Optional[int]` — Day of month. Must be from 1 to 31 and valid for the year and month.
    
</dd>
</dl>

<dl>
<dd>

**from_date_month:** `typing.Optional[int]` — Month of date. Must be from 1 to 12.
    
</dd>
</dl>

<dl>
<dd>

**from_date_year:** `typing.Optional[int]` — Year of date. Must be from 1 to 9999.
    
</dd>
</dl>

<dl>
<dd>

**to_date_day:** `typing.Optional[int]` — Day of month. Must be from 1 to 31 and valid for the year and month.
    
</dd>
</dl>

<dl>
<dd>

**to_date_month:** `typing.Optional[int]` — Month of date. Must be from 1 to 12.
    
</dd>
</dl>

<dl>
<dd>

**to_date_year:** `typing.Optional[int]` — Year of date. Must be from 1 to 9999.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## operations
<details><summary><code>client.operations.<a href="src/fern/operations/client.py#L31-L123">cloudsearch_operations_get</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
</dd>
</dl>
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

client.operations.cloudsearch_operations_get(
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

**name:** `str` — The name of the operation resource.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchOperationsGetRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchOperationsGetRequestAlt]` — Data format for response.
    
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

<details><summary><code>client.operations.<a href="src/fern/operations/client.py#L125-L232">cloudsearch_operations_lro_list</a>(...) -> ListOperationsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
</dd>
</dl>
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

client.operations.cloudsearch_operations_lro_list(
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

**name:** `str` — The name of the operation's parent resource.
    
</dd>
</dl>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchOperationsLroListRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchOperationsLroListRequestAlt]` — Data format for response.
    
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

**filter:** `typing.Optional[str]` — The standard list filter.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — The standard list page size.
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — The standard list page token.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## v1
<details><summary><code>client.v1.<a href="src/fern/v1/client.py#L31-L116">cloudsearch_initialize_customer</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Enables `third party` support in Google Cloud Search. **Note:** This API requires an admin account to execute.
</dd>
</dl>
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

client.v1.cloudsearch_initialize_customer()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**xgafv:** `typing.Optional[CloudsearchInitializeCustomerRequestXgafv]` — V1 error format.
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `typing.Optional[str]` — OAuth access token.
    
</dd>
</dl>

<dl>
<dd>

**alt:** `typing.Optional[CloudsearchInitializeCustomerRequestAlt]` — Data format for response.
    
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

