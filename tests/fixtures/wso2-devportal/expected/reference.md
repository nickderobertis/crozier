# Reference
## ApIs
<details><summary><code>client.ap_is.<a href="src/fern/ap_is/client.py#L28-L124">retrieve_search_ap_is</a>(...) -> ApiList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation provides you a list of available APIs qualifying under a given search condition.

Each retrieved API is represented with a minimal amount of attributes. If you want to get complete details of an API, you need to use **Get details of an API** operation.

This operation supports retrieving APIs of other tenants. The required tenant domain need to be specified as a header `X-WSO2-Tenant`. If not specified super tenant's APIs will be retrieved. If you used an Authorization header, the user's tenant associated with the access token will be used.

**NOTE:**
* By default, this operation retrieves Published APIs. In order to retrieve Prototyped APIs, you need to use **query** parameter and specify **status:PROTOTYPED**.
* This operation does not require an Authorization header by default. But if it is provided, it will be validated and checked for permissions of the user, hence you may be able to see APIs which are restricted for special permissions/roles.
</dd>
</dl>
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

client.ap_is.retrieve_search_ap_is(
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum size of resource array to return.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Starting point within the complete list of items qualified.
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` 

**Search condition**.

You can search in attributes by using an **"<attribute>:"** modifier.

Eg.
"provider:wso2" will match an API if the provider of the API is exactly "wso2".

Additionally you can use wildcards.

Eg.
"provider:wso2*" will match an API if the provider of the API starts with "wso2".

Supported attribute modifiers are [**version, context, status,
description, doc, provider, tag**]

To search by API Properties provide the query in below format.

**property_name:property_value**

Eg.
"environment:test" where environment is the property name and test is the propert value.

If no advanced attribute modifier has been specified, search will match the
given query string against API Name.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ap_is.<a href="src/fern/ap_is/client.py#L126-L187">get_details_of_an_api</a>(...) -> Api</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Using this operation, you can retrieve complete details of a single API. You need to provide the Id of the API to retrive it.

`X-WSO2-Tenant` header can be used to retrieve an API of a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

**NOTE:**
* This operation does not require an Authorization header by default. But if it is provided, it will be validated and checked for permissions of the user, hence you may be able to see APIs which are restricted for special permissions/roles. \n
</dd>
</dl>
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

client.ap_is.get_details_of_an_api(
    api_id="apiId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ap_is.<a href="src/fern/ap_is/client.py#L189-L255">get_swagger_definition</a>(...) -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

You can use this operation to retrieve the swagger definition of an API.

 `X-WSO2-Tenant` header can be used to retrieve the swagger definition an API of a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

**NOTE:**
* This operation does not require an Authorization header by default. But in order to see a restricted API's swagger definition, you need to provide Authorization header.
</dd>
</dl>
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

client.ap_is.get_swagger_definition(
    api_id="apiId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**environment_name:** `typing.Optional[str]` — Name of the API gateway environment.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ap_is.<a href="src/fern/ap_is/client.py#L257-L318">get_graph_ql_definition</a>(...) -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

You can use this operation to retrieve the GraphQL schema definition of a GraphQL API.

 `X-WSO2-Tenant` header can be used to retrieve the swagger definition an API of a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

**NOTE:**
* This operation does not require an Authorization header by default. But in order to see a restricted API's swagger definition, you need to provide Authorization header.
</dd>
</dl>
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

client.ap_is.get_graph_ql_definition(
    api_id="apiId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ap_is.<a href="src/fern/ap_is/client.py#L320-L379">get_wsdl_of_api</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to retrieve the swagger definition of an API.
</dd>
</dl>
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

client.ap_is.get_wsdl_of_api(
    api_id="apiId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**environment_name:** `typing.Optional[str]` — Name of the API gateway environment.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ap_is.<a href="src/fern/ap_is/client.py#L381-L440">get_thumbnail_image</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to download a thumbnail image of an API.

`X-WSO2-Tenant` header can be used to retrive a thumbnail of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

**NOTE:**
* This operation does not require an Authorization header by default. But in order to see a restricted API's thumbnail, you need to provide Authorization header.
</dd>
</dl>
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

client.ap_is.get_thumbnail_image(
    api_id="apiId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ap_is.<a href="src/fern/ap_is/client.py#L442-L500">get_details_of_the_subscription_throttling_policies_of_an_api</a>(...) -> ThrottlingPolicy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to retrieve details of the subscription throttling policy of an API by specifying the API Id.

`X-WSO2-Tenant` header can be used to retrive API subscription throttling policies that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.
</dd>
</dl>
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

client.ap_is.get_details_of_the_subscription_throttling_policies_of_an_api(
    api_id="apiId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## SdKs
<details><summary><code>client.sd_ks.<a href="src/fern/sd_ks/client.py#L25-L77">generate_a_sdk_for_an_api</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to generate SDKs (System Development Kits), for the APIs available in the API Developer Portal, for a requested development language.
</dd>
</dl>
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

client.sd_ks.generate_a_sdk_for_an_api(
    api_id="apiId",
    language="language",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**language:** `str` 

Programming language of the SDK that is required.

Languages supported by default are **Java**, **Javascript**, **Android** and **JMeter**.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sd_ks.<a href="src/fern/sd_ks/client.py#L79-L106">get_a_list_of_supported_sdk_languages</a>() -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation will provide a list of programming languages that are supported by the swagger codegen library for generating System Development Kits (SDKs) for APIs available in the API Manager Developer Portal
</dd>
</dl>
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

client.sd_ks.get_a_list_of_supported_sdk_languages()

```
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

## ApiDocuments
<details><summary><code>client.api_documents.<a href="src/fern/api_documents/client.py#L27-L98">get_a_list_of_documents_of_an_api</a>(...) -> DocumentList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to retrive a list of documents belonging to an API by providing the id of the API.

`X-WSO2-Tenant` header can be used to retrive documents of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

**NOTE:**
* This operation does not require an Authorization header by default. But in order to see a restricted API's documents, you need to provide Authorization header.
</dd>
</dl>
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

client.api_documents.get_a_list_of_documents_of_an_api(
    api_id="apiId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum size of resource array to return.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Starting point within the complete list of items qualified.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.api_documents.<a href="src/fern/api_documents/client.py#L100-L167">get_a_document_of_an_api</a>(...) -> Document</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to retrieve a particular document's metadata associated with an API.

`X-WSO2-Tenant` header can be used to retrive a document of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

**NOTE:**
* This operation does not require an Authorization header by default. But in order to see a restricted API's document, you need to provide Authorization header.
</dd>
</dl>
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

client.api_documents.get_a_document_of_an_api(
    api_id="apiId",
    document_id="documentId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**document_id:** `str` — Document Identifier
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.api_documents.<a href="src/fern/api_documents/client.py#L169-L243">get_the_content_of_an_api_document</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to retrive the content of an API's document.

The document can be of 3 types. In each cases responses are different.

1. **Inline type**:
   The content of the document will be retrieved in `text/plain` content type
2. **FILE type**:
   The file will be downloaded with the related content type (eg. `application/pdf`)
3. **URL type**:
    The client will recieve the URL of the document as the Location header with the response with - `303 See Other`

`X-WSO2-Tenant` header can be used to retrive the content of a document of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

**NOTE:**
* This operation does not require an Authorization header by default. But in order to see a restricted API's document content, you need to provide Authorization header.
</dd>
</dl>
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

client.api_documents.get_the_content_of_an_api_document(
    api_id="apiId",
    document_id="documentId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**document_id:** `str` — Document Identifier
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Ratings
<details><summary><code>client.ratings.<a href="src/fern/ratings/client.py#L30-L92">retrieve_api_ratings</a>(...) -> RatingList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to retrieve the list of ratings of an API.

`X-WSO2-Tenant` header can be used to retrieve ratings of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.
</dd>
</dl>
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

client.ratings.retrieve_api_ratings(
    api_id="apiId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum size of resource array to return.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Starting point within the complete list of items qualified.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ratings.<a href="src/fern/ratings/client.py#L94-L152">retrieve_api_rating_of_user</a>(...) -> Rating</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to get the user rating of an API.

`X-WSO2-Tenant` header can be used to retrieve the logged in user rating of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.
</dd>
</dl>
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

client.ratings.retrieve_api_rating_of_user(
    api_id="apiId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ratings.<a href="src/fern/ratings/client.py#L154-L223">add_or_update_logged_in_users_rating_for_an_api</a>(...) -> Rating</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to add or update an API rating.

`X-WSO2-Tenant` header can be used to add or update the logged in user rating of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.
</dd>
</dl>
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

client.ratings.add_or_update_logged_in_users_rating_for_an_api(
    api_id_="apiId",
    organization_id="organizationId",
    rating=4,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Rating` 
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ratings.<a href="src/fern/ratings/client.py#L225-L280">delete_user_api_rating</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to delete logged in user API rating.

`X-WSO2-Tenant` header can be used to delete the logged in user rating of an API that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.
</dd>
</dl>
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

client.ratings.delete_user_api_rating(
    api_id="apiId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Comments
<details><summary><code>client.comments.<a href="src/fern/comments/client.py#L30-L95">get_all_comments_of_api</a>(...) -> CommentList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a list of Comments that are already added to APIs
</dd>
</dl>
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

client.comments.get_all_comments_of_api(
    api_id="apiId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum size of resource array to return.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Starting point within the complete list of items qualified.
    
</dd>
</dl>

<dl>
<dd>

**include_commenter_info:** `typing.Optional[bool]` — Whether we need to display commentor details.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.comments.<a href="src/fern/comments/client.py#L97-L156">add_comment_to_api</a>(...) -> Comment</code></summary>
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
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.comments.add_comment_to_api(
    api_id="apiId",
    organization_id="organizationId",
    content="This is a comment",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**content:** `str` — Content of the comment
    
</dd>
</dl>

<dl>
<dd>

**reply_to:** `typing.Optional[str]` — ID of the perent comment.
    
</dd>
</dl>

<dl>
<dd>

**category:** `typing.Optional[str]` — Category of the comment
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.comments.<a href="src/fern/comments/client.py#L158-L235">get_comment_of_api</a>(...) -> Comment</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the individual comment given by a user for a certain API.
</dd>
</dl>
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

client.comments.get_comment_of_api(
    api_id="apiId",
    comment_id="commentId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**comment_id:** `str` — Comment Id
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**include_commenter_info:** `typing.Optional[bool]` — Whether we need to display commentor details.
    
</dd>
</dl>

<dl>
<dd>

**reply_limit:** `typing.Optional[int]` — Maximum size of replies array to return.
    
</dd>
</dl>

<dl>
<dd>

**reply_offset:** `typing.Optional[int]` — Starting point within the complete list of replies.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.comments.<a href="src/fern/comments/client.py#L237-L286">delete_comment</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove a Comment
</dd>
</dl>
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

client.comments.delete_comment(
    api_id="apiId",
    comment_id="commentId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**comment_id:** `str` — Comment Id
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.comments.<a href="src/fern/comments/client.py#L288-L348">edit_comment_of_api</a>(...) -> Comment</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Edit the individual comment
</dd>
</dl>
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

client.comments.edit_comment_of_api(
    api_id="apiId",
    comment_id="commentId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**comment_id:** `str` — Comment Id
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**content:** `typing.Optional[str]` — Content of the comment
    
</dd>
</dl>

<dl>
<dd>

**category:** `typing.Optional[str]` — Category of the comment
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.comments.<a href="src/fern/comments/client.py#L350-L427">get_replies_of_comment</a>(...) -> CommentList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get replies of a comment
</dd>
</dl>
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

client.comments.get_replies_of_comment(
    api_id="apiId",
    comment_id="commentId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**comment_id:** `str` — Comment Id
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum size of resource array to return.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Starting point within the complete list of items qualified.
    
</dd>
</dl>

<dl>
<dd>

**include_commenter_info:** `typing.Optional[bool]` — Whether we need to display commentor details.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Topics
<details><summary><code>client.topics.<a href="src/fern/topics/client.py#L26-L73">get_a_list_of_available_topics_for_a_given_async_api</a>(...) -> TopicList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation will provide a list of topics available for a given Async API, based on the provided API ID.
</dd>
</dl>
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

client.topics.get_a_list_of_available_topics_for_a_given_async_api(
    api_id="apiId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Applications
<details><summary><code>client.applications.<a href="src/fern/applications/client.py#L36-L115">retrieve_search_applications</a>(...) -> ApplicationList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to retrieve list of applications that is belonged to the user associated with the provided access token.
</dd>
</dl>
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

client.applications.retrieve_search_applications(
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**group_id:** `typing.Optional[str]` — Application Group Id
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` 

**Search condition**.

You can search for an application by specifying the name as "query" attribute.

Eg.
"app1" will match an application if the name is exactly "app1".

Currently this does not support wildcards. Given name must exactly match the application name.
    
</dd>
</dl>

<dl>
<dd>

**sort_by:** `typing.Optional[GetApplicationsRequestSortBy]` 
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[GetApplicationsRequestSortOrder]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum size of resource array to return.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Starting point within the complete list of items qualified.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.applications.<a href="src/fern/applications/client.py#L117-L223">create_a_new_application</a>(...) -> Application</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to create a new application specifying the details of the application in the payload.
</dd>
</dl>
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

client.applications.create_a_new_application(
    organization_id="organizationId",
    name="CalculatorApp",
    throttling_policy="Unlimited",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Application` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.applications.<a href="src/fern/applications/client.py#L225-L281">get_details_of_an_application</a>(...) -> Application</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to retrieve details of an individual application specifying the application id in the URI.
</dd>
</dl>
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

client.applications.get_details_of_an_application(
    application_id="applicationId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**application_id:** `str` — Application Identifier consisting of the UUID of the Application.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.applications.<a href="src/fern/applications/client.py#L283-L399">update_an_application</a>(...) -> Application</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to update an application. Upon succesfull you will retrieve the updated application as the response.
</dd>
</dl>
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

client.applications.update_an_application(
    application_id_="applicationId",
    organization_id="organizationId",
    name="CalculatorApp",
    throttling_policy="Unlimited",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**application_id:** `str` — Application Identifier consisting of the UUID of the Application.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Application` 
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.applications.<a href="src/fern/applications/client.py#L401-L447">remove_an_application</a>(...) -> WorkflowResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to remove an application specifying its id.
</dd>
</dl>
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

client.applications.remove_an_application(
    application_id="applicationId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**application_id:** `str` — Application Identifier consisting of the UUID of the Application.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ApplicationKeys
<details><summary><code>client.application_keys.<a href="src/fern/application_keys/client.py#L40-L127">generate_application_keys</a>(...) -> ApplicationKey</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generate keys (Consumer key/secret) for application
</dd>
</dl>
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
from fern.application_keys import ApplicationKeyGenerateRequestKeyType

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.application_keys.generate_application_keys(
    application_id="applicationId",
    organization_id="organizationId",
    key_type=ApplicationKeyGenerateRequestKeyType.PRODUCTION,
    grant_types_to_be_supported=[
        "password",
        "client_credentials"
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

**application_id:** `str` — Application Identifier consisting of the UUID of the Application.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**key_type:** `ApplicationKeyGenerateRequestKeyType` 
    
</dd>
</dl>

<dl>
<dd>

**grant_types_to_be_supported:** `typing.List[str]` — Grant types that should be supported by the application
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**key_manager:** `typing.Optional[str]` — key Manager to Generate Keys
    
</dd>
</dl>

<dl>
<dd>

**callback_url:** `typing.Optional[str]` — Callback URL
    
</dd>
</dl>

<dl>
<dd>

**scopes:** `typing.Optional[typing.List[str]]` — Allowed scopes for the access token
    
</dd>
</dl>

<dl>
<dd>

**validity_time:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**additional_properties:** `typing.Optional[ApplicationKeyGenerateRequestAdditionalProperties]` — Additional properties needed.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.application_keys.<a href="src/fern/application_keys/client.py#L129-L202">map_application_keys</a>(...) -> ApplicationKey</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Map keys (Consumer key/secret) to an application
</dd>
</dl>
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
from fern.application_keys import ApplicationKeyMappingRequestKeyType

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.application_keys.map_application_keys(
    application_id="applicationId",
    organization_id="organizationId",
    consumer_key="oYhwZu4P2ThDmiDprBk6c0YfjR8a",
    key_type=ApplicationKeyMappingRequestKeyType.PRODUCTION,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**application_id:** `str` — Application Identifier consisting of the UUID of the Application.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**consumer_key:** `str` — Consumer key of the application
    
</dd>
</dl>

<dl>
<dd>

**key_type:** `ApplicationKeyMappingRequestKeyType` 
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**consumer_secret:** `typing.Optional[str]` — Consumer secret of the application
    
</dd>
</dl>

<dl>
<dd>

**key_manager:** `typing.Optional[str]` — Key Manager Name
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.application_keys.<a href="src/fern/application_keys/client.py#L204-L251">retrieve_all_application_keys</a>(...) -> ApplicationKeyList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve keys (Consumer key/secret) of application
</dd>
</dl>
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

client.application_keys.retrieve_all_application_keys(
    application_id="applicationId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**application_id:** `str` — Application Identifier consisting of the UUID of the Application.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.application_keys.<a href="src/fern/application_keys/client.py#L253-L308">get_key_details_of_a_given_type</a>(...) -> ApplicationKey</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to retrieve key details of an individual application specifying the key type in the URI.
</dd>
</dl>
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

client.application_keys.get_key_details_of_a_given_type(
    application_id="applicationId",
    key_mapping_id="keyMappingId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**application_id:** `str` — Application Identifier consisting of the UUID of the Application.
    
</dd>
</dl>

<dl>
<dd>

**key_mapping_id:** `str` — OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**group_id:** `typing.Optional[str]` — Application Group Id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.application_keys.<a href="src/fern/application_keys/client.py#L310-L419">update_grant_types_and_callback_url_of_an_application</a>(...) -> ApplicationKey</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to update grant types and callback url of an application. (Consumer Key and Consumer Secret are ignored) Upon succesfull you will retrieve the updated key details as the response.
</dd>
</dl>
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

client.application_keys.update_grant_types_and_callback_url_of_an_application(
    application_id="applicationId",
    key_mapping_id_="keyMappingId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**application_id:** `str` — Application Identifier consisting of the UUID of the Application.
    
</dd>
</dl>

<dl>
<dd>

**key_mapping_id:** `str` — OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**request:** `ApplicationKey` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.application_keys.<a href="src/fern/application_keys/client.py#L421-L468">re_generate_consumer_secret</a>(...) -> ApplicationKeyReGenerateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to re generate consumer secret for an application for the give key type
</dd>
</dl>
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

client.application_keys.re_generate_consumer_secret(
    application_id="applicationId",
    key_mapping_id="keyMappingId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**application_id:** `str` — Application Identifier consisting of the UUID of the Application.
    
</dd>
</dl>

<dl>
<dd>

**key_mapping_id:** `str` — OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.application_keys.<a href="src/fern/application_keys/client.py#L470-L523">clean_up_application_keys</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Clean up keys after failed key generation of an application
</dd>
</dl>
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

client.application_keys.clean_up_application_keys(
    application_id="applicationId",
    key_mapping_id="keyMappingId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**application_id:** `str` — Application Identifier consisting of the UUID of the Application.
    
</dd>
</dl>

<dl>
<dd>

**key_mapping_id:** `str` — OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ApplicationTokens
<details><summary><code>client.application_tokens.<a href="src/fern/application_tokens/client.py#L33-L117">generate_application_token</a>(...) -> ApplicationToken</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generate an access token for application by client_credentials grant type
</dd>
</dl>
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

client.application_tokens.generate_application_token(
    application_id="applicationId",
    key_mapping_id="keyMappingId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**application_id:** `str` — Application Identifier consisting of the UUID of the Application.
    
</dd>
</dl>

<dl>
<dd>

**key_mapping_id:** `str` — OAuth Key Identifier consisting of the UUID of the Oauth Key Mapping.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**request:** `ApplicationTokenGenerateRequest` 
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ApiKeys
<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L36-L105">generate_api_key</a>(...) -> ApiKey</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generate a self contained API Key for the application
</dd>
</dl>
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
from fern.api_keys import PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.generate_api_key(
    application_id="applicationId",
    key_type=PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType.PRODUCTION,
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**application_id:** `str` — Application Identifier consisting of the UUID of the Application.
    
</dd>
</dl>

<dl>
<dd>

**key_type:** `PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType` — **Application Key Type** standing for the type of the keys (i.e. Production or Sandbox).
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**validity_period:** `typing.Optional[int]` — Token validity period
    
</dd>
</dl>

<dl>
<dd>

**additional_properties:** `typing.Optional[ApiKeyGenerateRequestAdditionalProperties]` — Additional parameters if Authorization server needs any
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L107-L169">revoke_api_key</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Revoke a self contained API Key for the application
</dd>
</dl>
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
from fern.api_keys import PostApplicationsApplicationIdApiKeysKeyTypeRevokeRequestKeyType

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.revoke_api_key(
    application_id="applicationId",
    key_type=PostApplicationsApplicationIdApiKeysKeyTypeRevokeRequestKeyType.PRODUCTION,
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**application_id:** `str` — Application Identifier consisting of the UUID of the Application.
    
</dd>
</dl>

<dl>
<dd>

**key_type:** `PostApplicationsApplicationIdApiKeysKeyTypeRevokeRequestKeyType` — **Application Key Type** standing for the type of the keys (i.e. Production or Sandbox).
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**apikey:** `typing.Optional[str]` — API Key to revoke
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ImportExport
<details><summary><code>client.import_export.<a href="src/fern/import_export/client.py#L31-L87">export_an_application</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to export the details of a particular application as a zip file.
</dd>
</dl>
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

client.import_export.export_an_application()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**app_name:** `str` — Application Name
    
</dd>
</dl>

<dl>
<dd>

**app_owner:** `str` — Owner of the Application
    
</dd>
</dl>

<dl>
<dd>

**with_keys:** `typing.Optional[bool]` — Export application keys
    
</dd>
</dl>

<dl>
<dd>

**format:** `typing.Optional[GetApplicationsExportRequestFormat]` — Format of output documents. Can be YAML or JSON.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.import_export.<a href="src/fern/import_export/client.py#L89-L157">import_an_application</a>(...) -> ApplicationInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to import an application.
</dd>
</dl>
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

client.import_export.import_an_application(
    organization_id="organizationId",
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

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**file:** `core.File` — Zip archive consisting of exported Application Configuration.
    
</dd>
</dl>

<dl>
<dd>

**preserve_owner:** `typing.Optional[bool]` — Preserve Original Creator of the Application
    
</dd>
</dl>

<dl>
<dd>

**skip_subscriptions:** `typing.Optional[bool]` — Skip importing Subscriptions of the Application
    
</dd>
</dl>

<dl>
<dd>

**app_owner:** `typing.Optional[str]` — Expected Owner of the Application in the Import Environment
    
</dd>
</dl>

<dl>
<dd>

**skip_application_keys:** `typing.Optional[bool]` — Skip importing Keys of the Application
    
</dd>
</dl>

<dl>
<dd>

**update:** `typing.Optional[bool]` — Update if application exists
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Subscriptions
<details><summary><code>client.subscriptions.<a href="src/fern/subscriptions/client.py#L35-L119">get_all_subscriptions</a>(...) -> SubscriptionList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to retrieve a list of subscriptions of the user associated with the provided access token. This operation is capable of

1. Retrieving applications which are subscribed to a specific API.
`GET https://localhost:9443/api/am/devportal/v2/subscriptions?apiId=c43a325c-260b-4302-81cb-768eafaa3aed`

2. Retrieving APIs which are subscribed by a specific application.
`GET https://localhost:9443/api/am/devportal/v2/subscriptions?applicationId=c43a325c-260b-4302-81cb-768eafaa3aed`

**IMPORTANT:**
* It is mandatory to provide either **apiId** or **applicationId**.
</dd>
</dl>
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

client.subscriptions.get_all_subscriptions(
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**api_id:** `typing.Optional[str]` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**application_id:** `typing.Optional[str]` — **Application Identifier** consisting of the UUID of the Application.
    
</dd>
</dl>

<dl>
<dd>

**group_id:** `typing.Optional[str]` — Application Group Id
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Starting point within the complete list of items qualified.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum size of resource array to return.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.subscriptions.<a href="src/fern/subscriptions/client.py#L121-L209">add_a_new_subscription</a>(...) -> Subscription</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to add a new subscription providing the id of the API and the application.
</dd>
</dl>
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

client.subscriptions.add_a_new_subscription(
    organization_id="organizationId",
    application_id="bbcc3be9-e29c-4ba2-a756-d922a5bd6c4d",
    api_id="abcff4cf-24c5-4298-a7b4-39a1fbd34693",
    throttling_policy="Unlimited",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Subscription` 
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.subscriptions.<a href="src/fern/subscriptions/client.py#L211-L268">add_new_subscriptions</a>(...) -> typing.List[Subscription]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to add a new subscriptions providing the ids of the APIs and the applications.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Subscription
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.subscriptions.add_new_subscriptions(
    organization_id="organizationId",
    request=[
        Subscription(
            application_id="bbcc3be9-e29c-4ba2-a756-d922a5bd6c4d",
            api_id="abcff4cf-24c5-4298-a7b4-39a1fbd34693",
            throttling_policy="Unlimited",
        ),
        Subscription(
            application_id="67543be9-e29c-4ba2-7856-d922a5bd6c4d",
            api_id="abcff4cf-24c5-4298-a7b4-39a1f7896693",
            throttling_policy="Bronze",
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

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[Subscription]` 
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.subscriptions.<a href="src/fern/subscriptions/client.py#L270-L341">get_additional_info_of_api_subscriptions</a>(...) -> AdditionalSubscriptionInfoList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to retrieve all additional Information of subscriptions attached to an API by providing the API id.
</dd>
</dl>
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

client.subscriptions.get_additional_info_of_api_subscriptions(
    api_id="apiId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**group_id:** `typing.Optional[str]` — Application Group Id
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Starting point within the complete list of items qualified.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum size of resource array to return.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.subscriptions.<a href="src/fern/subscriptions/client.py#L343-L393">get_details_of_a_subscription</a>(...) -> Subscription</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to get details of a single subscription.
</dd>
</dl>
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

client.subscriptions.get_details_of_a_subscription(
    subscription_id="subscriptionId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — Subscription Id
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.subscriptions.<a href="src/fern/subscriptions/client.py#L395-L488">update_existing_subscription</a>(...) -> Subscription</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to update a subscription providing the subscription id, api id, application Id, status and updated throttling policy tier.
</dd>
</dl>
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

client.subscriptions.update_existing_subscription(
    subscription_id_="subscriptionId",
    organization_id="organizationId",
    application_id="b3ade481-30b0-4b38-9a67-498a40873a6d",
    throttling_policy="Unlimited",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — Subscription Id
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Subscription` 
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.subscriptions.<a href="src/fern/subscriptions/client.py#L490-L536">remove_a_subscription</a>(...) -> WorkflowResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to remove a subscription.
</dd>
</dl>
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

client.subscriptions.remove_a_subscription(
    subscription_id="subscriptionId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — Subscription Id
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — Validator for conditional requests; based on ETag.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ApiMonetization
<details><summary><code>client.api_monetization.<a href="src/fern/api_monetization/client.py#L26-L64">get_details_of_a_pending_invoice_for_a_monetized_subscription_with_metered_billing</a>(...) -> ApiMonetizationUsage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to get details of a pending invoice for a monetized subscription with metered billing.
</dd>
</dl>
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

client.api_monetization.get_details_of_a_pending_invoice_for_a_monetized_subscription_with_metered_billing(
    subscription_id="subscriptionId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — Subscription Id
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ThrottlingPolicies
<details><summary><code>client.throttling_policies.<a href="src/fern/throttling_policies/client.py#L33-L103">get_all_available_throttling_policies</a>(...) -> ThrottlingPolicyList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to get all available application or subscription level throttling policies
</dd>
</dl>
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
from fern.throttling_policies import GetThrottlingPoliciesPolicyLevelRequestPolicyLevel

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.throttling_policies.get_all_available_throttling_policies(
    policy_level=GetThrottlingPoliciesPolicyLevelRequestPolicyLevel.APPLICATION,
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**policy_level:** `GetThrottlingPoliciesPolicyLevelRequestPolicyLevel` — List Application or Subscription type thro.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum size of resource array to return.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Starting point within the complete list of items qualified.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.throttling_policies.<a href="src/fern/throttling_policies/client.py#L105-L173">get_details_of_a_throttling_policy</a>(...) -> ThrottlingPolicy</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to retrieve details of a single throttling policy by specifying the policy level and policy name.

`X-WSO2-Tenant` header can be used to retrive throttling policy that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.
</dd>
</dl>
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
from fern.throttling_policies import GetThrottlingPoliciesPolicyLevelPolicyIdRequestPolicyLevel

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.throttling_policies.get_details_of_a_throttling_policy(
    policy_level=GetThrottlingPoliciesPolicyLevelPolicyIdRequestPolicyLevel.APPLICATION,
    policy_id="policyId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**policy_level:** `GetThrottlingPoliciesPolicyLevelPolicyIdRequestPolicyLevel` — List Application or Subscription type thro.
    
</dd>
</dl>

<dl>
<dd>

**policy_id:** `str` — The name of the policy
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Tags
<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L26-L91">get_all_tags</a>(...) -> TagList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to retrieve a list of tags that are already added to APIs.

`X-WSO2-Tenant` header can be used to retrive tags that belongs to a different tenant domain. If not specified super tenant will be used. If Authorization header is present in the request, the user's tenant associated with the access token will be used.

**NOTE:**
* This operation does not require an Authorization header by default. But in order to see a restricted API's tags, you need to provide Authorization header.
</dd>
</dl>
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

client.tags.get_all_tags(
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum size of resource array to return.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Starting point within the complete list of items qualified.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## UnifiedSearch
<details><summary><code>client.unified_search.<a href="src/fern/unified_search/client.py#L26-L93">retrieve_search_ap_is_and_api_documents_by_content</a>(...) -> SearchResultList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation provides you a list of available APIs and API Documents qualifying the given keyword match.
</dd>
</dl>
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

client.unified_search.retrieve_search_ap_is_and_api_documents_by_content(
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum size of resource array to return.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Starting point within the complete list of items qualified.
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` 

**Search**.

You can search by using providing the search term in the query parameters.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Webhooks
<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L26-L81">get_available_web_hook_subscriptions_for_a_given_application</a>(...) -> WebhookSubscriptionList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation will provide a list of web hook topic subscriptions for a given application. If the api id is provided
results will be filtered by the api Id.
</dd>
</dl>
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

client.webhooks.get_available_web_hook_subscriptions_for_a_given_application(
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**application_id:** `typing.Optional[str]` — **Application Identifier** consisting of the UUID of the Application.
    
</dd>
</dl>

<dl>
<dd>

**api_id:** `typing.Optional[str]` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Settings
<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L27-L69">retreive_developer_portal_settings</a>(...) -> Settings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retreive Developer Portal settings
</dd>
</dl>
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

client.settings.retreive_developer_portal_settings(
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L71-L113">get_all_application_attributes_from_configuration</a>(...) -> ApplicationAttributeList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to retrieve the application attributes from configuration. It will not return hidden attributes.
</dd>
</dl>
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

client.settings.get_all_application_attributes_from_configuration(
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

Validator for conditional requests; based on the ETag of the formerly retrieved
variant of the resourec.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Tenants
<details><summary><code>client.tenants.<a href="src/fern/tenants/client.py#L27-L78">get_tenants_by_state</a>(...) -> TenantList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation is used to get tenants by state
</dd>
</dl>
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

client.tenants.get_tenants_by_state(
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**state:** `typing.Optional[GetTenantsRequestState]` 

The state represents the current state of the tenant

Supported states are [ active, inactive]
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum size of resource array to return.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Starting point within the complete list of items qualified.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Recommendations
<details><summary><code>client.recommendations.<a href="src/fern/recommendations/client.py#L26-L53">give_api_recommendations_for_a_user</a>() -> Recommendations</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This API can be used to get recommended APIs for a user who logs into the API Developer Portal
</dd>
</dl>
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

client.recommendations.give_api_recommendations_for_a_user()

```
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

## ApiCategories
<details><summary><code>client.api_categories.<a href="src/fern/api_categories/client.py#L26-L68">get_all_api_categories</a>(...) -> ApiCategoryList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all API categories
</dd>
</dl>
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

client.api_categories.get_all_api_categories(
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## KeyManagers
<details><summary><code>client.key_managers.<a href="src/fern/key_managers/client.py#L26-L68">get_all_key_managers</a>(...) -> KeyManagerList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all Key managers
</dd>
</dl>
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

client.key_managers.get_all_key_managers(
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**wso2tenant:** `typing.Optional[str]` 

For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
  retrieved from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## GraphQlPolicies
<details><summary><code>client.graph_ql_policies.<a href="src/fern/graph_ql_policies/client.py#L27-L65">get_the_complexity_related_details_of_an_api</a>(...) -> GraphQlQueryComplexityInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to retrieve complexity related details belonging to an API by providing the API id.
</dd>
</dl>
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

client.graph_ql_policies.get_the_complexity_related_details_of_an_api(
    api_id="apiId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.graph_ql_policies.<a href="src/fern/graph_ql_policies/client.py#L67-L105">retrieve_types_and_fields_of_a_graph_ql_schema</a>(...) -> GraphQlSchemaTypeList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation can be used to retrieve all types and fields of the GraphQL Schema by providing the API id.
</dd>
</dl>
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

client.graph_ql_policies.retrieve_types_and_fields_of_a_graph_ql_schema(
    api_id="apiId",
    organization_id="organizationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_id:** `str` — **API ID** consisting of the **UUID** of the API.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `str` — **ORGANIZATION ID** consisting the **UUID** of the organization.
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.users.<a href="src/fern/users/client.py#L28-L63">change_user_password</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Using this operation, logged-in user can change their password.
</dd>
</dl>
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

client.users.change_user_password()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**current_password:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**new_password:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

