# Reference
## AiGatewayFiles
<details><summary><code>client.ai_gateway_files.<a href="src/fern/ai_gateway_files/client.py#L49-L81">ankole_web_ai_gateway_files_controller_content</a>(...) -> typing.Iterator[bytes]</code></summary>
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

client.ai_gateway_files.ankole_web_ai_gateway_files_controller_content(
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

**file_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway_files.<a href="src/fern/ai_gateway_files/client.py#L83-L115">ankole_web_ai_gateway_files_controller_show</a>(...) -> AnkoleWebAiGatewayFilesControllerShowResponse</code></summary>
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

client.ai_gateway_files.ankole_web_ai_gateway_files_controller_show(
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

**file_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway_files.<a href="src/fern/ai_gateway_files/client.py#L117-L149">ankole_web_ai_gateway_files_controller_delete</a>(...) -> AnkoleWebAiGatewayFilesControllerDeleteResponse</code></summary>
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

client.ai_gateway_files.ankole_web_ai_gateway_files_controller_delete(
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

**file_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway_files.<a href="src/fern/ai_gateway_files/client.py#L151-L196">ankole_web_ai_gateway_files_controller_index</a>(...) -> AnkoleWebAiGatewayFilesControllerIndexResponse</code></summary>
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

client.ai_gateway_files.ankole_web_ai_gateway_files_controller_index()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**after:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — 
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[AnkoleWebAiGatewayFilesControllerIndexRequestOrder]` — 
    
</dd>
</dl>

<dl>
<dd>

**purpose:** `typing.Optional[AnkoleWebAiGatewayFilesControllerIndexRequestPurpose]` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway_files.<a href="src/fern/ai_gateway_files/client.py#L198-L243">ankole_web_ai_gateway_files_controller_create</a>(...) -> AnkoleWebAiGatewayFilesControllerCreateResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.ai_gateway_files import AnkoleWebAiGatewayFilesControllerCreateRequestPurpose

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.ai_gateway_files.ankole_web_ai_gateway_files_controller_create(
    file="example_file",
    purpose=AnkoleWebAiGatewayFilesControllerCreateRequestPurpose.VISION,
)

```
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

**purpose:** `AnkoleWebAiGatewayFilesControllerCreateRequestPurpose` 
    
</dd>
</dl>

<dl>
<dd>

**expires_after:** `typing.Optional[AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfter]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AIGateway
<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L33-L91">ankole_web_ai_gateway_provider_controller_put_credential</a>(...) -> AiGatewayProviderResponse</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_provider_controller_put_credential(
    provider_id="provider_id",
    credential_id="credential_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**credential_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request:** `AiGatewayCredentialWriteRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L93-L129">ankole_web_ai_gateway_provider_controller_delete_credential</a>(...) -> AiGatewayProviderResponse</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_provider_controller_delete_credential(
    provider_id="provider_id",
    credential_id="credential_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**credential_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L131-L178">ankole_web_ai_gateway_provider_controller_add_credential</a>(...) -> AiGatewayProviderResponse</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_provider_controller_add_credential(
    provider_id="provider_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request:** `AiGatewayCredentialWriteRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L180-L211">ankole_web_ai_gateway_controller_responses</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_controller_responses(
    request={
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

**request:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L213-L240">ankole_web_ai_gateway_provider_controller_provider_kinds</a>() -> AiGatewayProviderKindListResponse</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_provider_controller_provider_kinds()

```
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

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L242-L283">ankole_web_ai_gateway_provider_controller_put_credential_strategy</a>(...) -> AiGatewayProviderResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.ai_gateway import AiGatewayCredentialStrategyWriteRequestStrategy

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.ai_gateway.ankole_web_ai_gateway_provider_controller_put_credential_strategy(
    provider_id="provider_id",
    strategy=AiGatewayCredentialStrategyWriteRequestStrategy.FILL_FIRST,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**strategy:** `AiGatewayCredentialStrategyWriteRequestStrategy` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L285-L317">ankole_web_ai_gateway_provider_controller_show</a>(...) -> AiGatewayProviderResponse</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_provider_controller_show(
    provider_id="provider_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L319-L375">ankole_web_ai_gateway_provider_controller_put_provider</a>(...) -> AiGatewayProviderResponse</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_provider_controller_put_provider(
    provider_id_path_param="provider_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider_id_path_param:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**base_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**connection_options:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**credential_pool:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**provider_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**provider_kind:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L377-L409">ankole_web_ai_gateway_provider_controller_delete_provider</a>(...) -> AiGatewayProviderResponse</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_provider_controller_delete_provider(
    provider_id="provider_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L411-L480">ankole_web_ai_gateway_controller_models</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_controller_models()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**output_modalities:** `typing.Optional[str]` — Comma-separated output modalities or all
    
</dd>
</dl>

<dl>
<dd>

**input_modalities:** `typing.Optional[str]` — Comma-separated input modalities
    
</dd>
</dl>

<dl>
<dd>

**supported_parameters:** `typing.Optional[str]` — Comma-separated supported request parameters
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — OpenRouter-style sort key
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Free-text selector search
    
</dd>
</dl>

<dl>
<dd>

**context:** `typing.Optional[int]` — Minimum context length
    
</dd>
</dl>

<dl>
<dd>

**min_price:** `typing.Optional[float]` — Minimum prompt price
    
</dd>
</dl>

<dl>
<dd>

**max_price:** `typing.Optional[float]` — Maximum prompt price
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L482-L513">ankole_web_ai_gateway_controller_web_fetch</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_controller_web_fetch(
    request={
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

**request:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L515-L547">ankole_web_ai_gateway_controller_retrieve_response</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_controller_retrieve_response(
    response_id="response_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**response_id:** `str` — Stored response id, formatted as resp_{uuid}
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L549-L592">ankole_web_ai_gateway_provider_controller_complete_chatgpt_browser_login</a>(...) -> AiGatewayChatGptLoginResponse</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_provider_controller_complete_chatgpt_browser_login(
    provider_id="provider_id",
    callback_url="callback_url",
    login_context={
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

**provider_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**callback_url:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**login_context:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L594-L619">ankole_web_ai_gateway_provider_controller_index</a>() -> AiGatewayProviderListResponse</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_provider_controller_index()

```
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

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L621-L652">ankole_web_ai_gateway_controller_web_search</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_controller_web_search(
    request={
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

**request:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L654-L724">ankole_web_ai_gateway_provider_controller_add_chatgpt_enterprise_credential</a>(...) -> AiGatewayProviderResponse</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_provider_controller_add_chatgpt_enterprise_credential(
    provider_id="provider_id",
    access_token="access_token",
    account_id="account_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**access_token:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**account_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**fedramp:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**label:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**plan_type:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**priority:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L726-L765">ankole_web_ai_gateway_provider_controller_poll_chatgpt_login</a>(...) -> AiGatewayChatGptLoginResponse</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_provider_controller_poll_chatgpt_login(
    provider_id="provider_id",
    login_context={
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

**provider_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**login_context:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L767-L798">ankole_web_ai_gateway_controller_rerank</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_controller_rerank(
    request={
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

**request:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L800-L831">ankole_web_ai_gateway_controller_embeddings</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_controller_embeddings(
    request={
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

**request:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L833-L877">ankole_web_ai_gateway_provider_controller_start_chatgpt_login</a>(...) -> AiGatewayChatGptLoginResponse</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_provider_controller_start_chatgpt_login(
    provider_id="provider_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**label:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**priority:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway.<a href="src/fern/ai_gateway/client.py#L879-L911">ankole_web_ai_gateway_provider_controller_enable_provider</a>(...) -> AiGatewayProviderResponse</code></summary>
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

client.ai_gateway.ankole_web_ai_gateway_provider_controller_enable_provider(
    provider_id="provider_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Workers
<details><summary><code>client.workers.<a href="src/fern/workers/client.py#L41-L88">ankole_web_worker_file_controller_download</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.workers import AnkoleWebWorkerFileControllerDownloadRequestRoot

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.workers.ankole_web_worker_file_controller_download(
    worker_id="worker_id",
    root=AnkoleWebWorkerFileControllerDownloadRequestRoot.USER_FILES,
    path="path",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**worker_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**root:** `AnkoleWebWorkerFileControllerDownloadRequestRoot` — Worker filesystem root
    
</dd>
</dl>

<dl>
<dd>

**path:** `str` — File path relative to the root
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workers.<a href="src/fern/workers/client.py#L90-L136">ankole_web_worker_file_controller_index</a>(...) -> WorkerFileListResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.workers import AnkoleWebWorkerFileControllerIndexRequestRoot

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.workers.ankole_web_worker_file_controller_index(
    worker_id="worker_id",
    root=AnkoleWebWorkerFileControllerIndexRequestRoot.USER_FILES,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**worker_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**root:** `AnkoleWebWorkerFileControllerIndexRequestRoot` — Worker filesystem root
    
</dd>
</dl>

<dl>
<dd>

**path:** `typing.Optional[str]` — Directory path relative to the root
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workers.<a href="src/fern/workers/client.py#L138-L187">ankole_web_worker_file_controller_upload</a>(...) -> WorkerFileUploadResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.workers import AnkoleWebWorkerFileControllerUploadRequestRoot

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.workers.ankole_web_worker_file_controller_upload(
    worker_id="worker_id",
    file="example_file",
    path="path",
    root=AnkoleWebWorkerFileControllerUploadRequestRoot.USER_FILES,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**worker_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**file:** `core.File` 
    
</dd>
</dl>

<dl>
<dd>

**path:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**root:** `AnkoleWebWorkerFileControllerUploadRequestRoot` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workers.<a href="src/fern/workers/client.py#L189-L240">ankole_web_worker_file_controller_delete</a>(...) -> WorkerFileDeleteResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.workers import AnkoleWebWorkerFileControllerDeleteRequestRoot

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.workers.ankole_web_worker_file_controller_delete(
    worker_id="worker_id",
    root=AnkoleWebWorkerFileControllerDeleteRequestRoot.USER_FILES,
    path="path",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**worker_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**root:** `AnkoleWebWorkerFileControllerDeleteRequestRoot` — Worker filesystem root
    
</dd>
</dl>

<dl>
<dd>

**path:** `str` — Path relative to the root
    
</dd>
</dl>

<dl>
<dd>

**recursive:** `typing.Optional[bool]` — Required for directories
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workers.<a href="src/fern/workers/client.py#L242-L299">ankole_web_worker_file_controller_move</a>(...) -> WorkerFileMoveResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.workers import WorkerFileMoveRequestRoot

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.workers.ankole_web_worker_file_controller_move(
    worker_id="worker_id",
    from_path="from_path",
    root=WorkerFileMoveRequestRoot.USER_FILES,
    to_path="to_path",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**worker_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**from_path:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**root:** `WorkerFileMoveRequestRoot` 
    
</dd>
</dl>

<dl>
<dd>

**to_path:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**overwrite:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workers.<a href="src/fern/workers/client.py#L301-L326">ankole_web_agent_computer_worker_controller_index</a>() -> AgentComputerWorkerListResponse</code></summary>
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

client.workers.ankole_web_agent_computer_worker_controller_index()

```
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

## Schedule
<details><summary><code>client.schedule.<a href="src/fern/schedule/client.py#L37-L73">ankole_web_schedule_controller_pause_cron</a>(...) -> ScheduleCronScheduleResponse</code></summary>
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

client.schedule.ankole_web_schedule_controller_pause_cron(
    agent_uid="agent_uid",
    cron_schedule_id="cron_schedule_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**cron_schedule_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.schedule.<a href="src/fern/schedule/client.py#L75-L169">ankole_web_schedule_controller_create_cron</a>(...) -> ScheduleCronScheduleResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ScheduleDelivery, ScheduleDeliveryTarget, ScheduleRecurrence, ScheduleRecurrenceKind

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.schedule.ankole_web_schedule_controller_create_cron(
    agent_uid="agent_uid",
    binding_name="binding_name",
    delivery=ScheduleDelivery(
        targets=[
            ScheduleDeliveryTarget(
                binding_name="binding_name",
                signal_channel_id="signal_channel_id",
            )
        ],
    ),
    idempotency_key="idempotency_key",
    name="name",
    owner_session_id="owner_session_id",
    schedule=ScheduleRecurrence(
        kind=ScheduleRecurrenceKind.CRON,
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

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**binding_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**delivery:** `ScheduleDelivery` 
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**owner_session_id:** `str` — Conversation session that manages this schedule. Fires run in the derived execution session `cron:<schedule_id>`.
    
</dd>
</dl>

<dl>
<dd>

**schedule:** `ScheduleRecurrence` 
    
</dd>
</dl>

<dl>
<dd>

**payload:** `typing.Optional[SchedulePayload]` 
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[ScheduleCronWriteRequestStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**timezone:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.schedule.<a href="src/fern/schedule/client.py#L171-L207">ankole_web_schedule_controller_cancel_checkback</a>(...) -> ScheduleEventResponse</code></summary>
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

client.schedule.ankole_web_schedule_controller_cancel_checkback(
    agent_uid="agent_uid",
    scheduled_event_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**scheduled_event_id:** `int` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.schedule.<a href="src/fern/schedule/client.py#L209-L246">ankole_web_schedule_controller_index_checkbacks</a>(...) -> ScheduleEventListResponse</code></summary>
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

client.schedule.ankole_web_schedule_controller_index_checkbacks()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.schedule.<a href="src/fern/schedule/client.py#L248-L284">ankole_web_schedule_controller_resume_cron</a>(...) -> ScheduleCronScheduleResponse</code></summary>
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

client.schedule.ankole_web_schedule_controller_resume_cron(
    agent_uid="agent_uid",
    cron_schedule_id="cron_schedule_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**cron_schedule_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.schedule.<a href="src/fern/schedule/client.py#L286-L316">ankole_web_schedule_controller_index_cron</a>(...) -> ScheduleCronScheduleListResponse</code></summary>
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

client.schedule.ankole_web_schedule_controller_index_cron()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.schedule.<a href="src/fern/schedule/client.py#L318-L354">ankole_web_schedule_controller_show_cron</a>(...) -> ScheduleCronScheduleResponse</code></summary>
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

client.schedule.ankole_web_schedule_controller_show_cron(
    agent_uid="agent_uid",
    cron_schedule_id="cron_schedule_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**cron_schedule_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.schedule.<a href="src/fern/schedule/client.py#L356-L392">ankole_web_schedule_controller_remove_cron</a>(...) -> ScheduleCronScheduleResponse</code></summary>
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

client.schedule.ankole_web_schedule_controller_remove_cron(
    agent_uid="agent_uid",
    cron_schedule_id="cron_schedule_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**cron_schedule_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.schedule.<a href="src/fern/schedule/client.py#L394-L456">ankole_web_schedule_controller_update_cron</a>(...) -> ScheduleCronScheduleResponse</code></summary>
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

client.schedule.ankole_web_schedule_controller_update_cron(
    agent_uid="agent_uid",
    cron_schedule_id="cron_schedule_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**cron_schedule_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**delivery:** `typing.Optional[ScheduleDelivery]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**payload:** `typing.Optional[SchedulePayload]` 
    
</dd>
</dl>

<dl>
<dd>

**schedule:** `typing.Optional[ScheduleRecurrence]` 
    
</dd>
</dl>

<dl>
<dd>

**timezone:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.schedule.<a href="src/fern/schedule/client.py#L458-L502">ankole_web_schedule_controller_cron_runs</a>(...) -> ScheduleRunListResponse</code></summary>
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

client.schedule.ankole_web_schedule_controller_cron_runs(
    agent_uid="agent_uid",
    cron_schedule_id="cron_schedule_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**cron_schedule_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.schedule.<a href="src/fern/schedule/client.py#L504-L549">ankole_web_schedule_controller_run_cron</a>(...) -> ScheduleEventResponse</code></summary>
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

client.schedule.ankole_web_schedule_controller_run_cron(
    agent_uid="agent_uid",
    cron_schedule_id="cron_schedule_id",
    idempotency_key="Idempotency-Key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**cron_schedule_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Identity Providers
<details><summary><code>client.identity_providers.<a href="src/fern/identity_providers/client.py#L35-L60">ankole_web_identity_provider_controller_index</a>() -> IdentityProviderListResponse</code></summary>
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

client.identity_providers.ankole_web_identity_provider_controller_index()

```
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

<details><summary><code>client.identity_providers.<a href="src/fern/identity_providers/client.py#L62-L113">ankole_web_directory_access_controller_approve</a>(...) -> DirectoryAccessResponse</code></summary>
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

client.identity_providers.ankole_web_directory_access_controller_approve(
    provider_id="provider_id",
    confirm_removals=True,
    reason="reason",
    snapshot_fingerprint="snapshot_fingerprint",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**confirm_removals:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**reason:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**snapshot_fingerprint:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.identity_providers.<a href="src/fern/identity_providers/client.py#L115-L160">ankole_web_identity_provider_controller_put_provider</a>(...) -> IdentityProviderResponse</code></summary>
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

client.identity_providers.ankole_web_identity_provider_controller_put_provider(
    provider_id="provider_id",
    adapter_id="adapter_id",
    config=None,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**adapter_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**config:** `typing.Optional[JsonValue]` 
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.identity_providers.<a href="src/fern/identity_providers/client.py#L162-L187">ankole_web_identity_provider_controller_adapters</a>() -> IdentityProviderAdapterListResponse</code></summary>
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

client.identity_providers.ankole_web_identity_provider_controller_adapters()

```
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

<details><summary><code>client.identity_providers.<a href="src/fern/identity_providers/client.py#L189-L221">ankole_web_identity_provider_controller_run_sync</a>(...) -> IdentityProviderSyncRunResponse</code></summary>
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

client.identity_providers.ankole_web_identity_provider_controller_run_sync(
    provider_id="provider_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.identity_providers.<a href="src/fern/identity_providers/client.py#L223-L273">ankole_web_directory_access_controller_review_event</a>(...) -> DirectoryAccessResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.identity_providers import DirectoryEventReviewRequestAction

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.identity_providers.ankole_web_directory_access_controller_review_event(
    provider_id="provider_id",
    event_id="event_id",
    action=DirectoryEventReviewRequestAction.RETRY,
    reason="reason",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**event_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**action:** `DirectoryEventReviewRequestAction` 
    
</dd>
</dl>

<dl>
<dd>

**reason:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.identity_providers.<a href="src/fern/identity_providers/client.py#L275-L307">ankole_web_directory_access_controller_show</a>(...) -> DirectoryAccessResponse</code></summary>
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

client.identity_providers.ankole_web_directory_access_controller_show(
    provider_id="provider_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ControlPlanePlugins
<details><summary><code>client.control_plane_plugins.<a href="src/fern/control_plane_plugins/client.py#L29-L54">ankole_web_control_plane_plugin_controller_index</a>() -> ControlPlanePluginListResponse</code></summary>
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

client.control_plane_plugins.ankole_web_control_plane_plugin_controller_index()

```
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

<details><summary><code>client.control_plane_plugins.<a href="src/fern/control_plane_plugins/client.py#L56-L90">ankole_web_control_plane_plugin_controller_update</a>(...) -> ControlPlanePluginListResponse</code></summary>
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

client.control_plane_plugins.ankole_web_control_plane_plugin_controller_update(
    enabled=True,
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

**enabled:** `bool` 
    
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

## Principals
<details><summary><code>client.principals.<a href="src/fern/principals/client.py#L37-L67">ankole_web_principal_controller_groups</a>(...) -> PrincipalGroupListResponse</code></summary>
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

client.principals.ankole_web_principal_controller_groups(
    uid="uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.principals.<a href="src/fern/principals/client.py#L69-L107">ankole_web_principal_controller_create_local_password_reset</a>(...) -> LocalPasswordResetResponse</code></summary>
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

client.principals.ankole_web_principal_controller_create_local_password_reset(
    uid="uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**must_change_password:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.principals.<a href="src/fern/principals/client.py#L109-L141">ankole_web_human_access_controller_retry_cleanup</a>(...) -> HumanAccessResponse</code></summary>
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

client.principals.ankole_web_human_access_controller_retry_cleanup(
    uid="uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.principals.<a href="src/fern/principals/client.py#L143-L173">ankole_web_principal_controller_grants</a>(...) -> PermissionGrantListResponse</code></summary>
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

client.principals.ankole_web_principal_controller_grants(
    uid="uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.principals.<a href="src/fern/principals/client.py#L175-L200">ankole_web_human_access_controller_unresolved_work</a>() -> WorkReviewResponse</code></summary>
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

client.principals.ankole_web_human_access_controller_unresolved_work()

```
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

<details><summary><code>client.principals.<a href="src/fern/principals/client.py#L202-L258">ankole_web_human_access_controller_classify_work</a>(...) -> WorkReviewResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.principals import WorkClassifyRequestAuthorizationKind

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.principals.ankole_web_human_access_controller_classify_work(
    authorization_kind=WorkClassifyRequestAuthorizationKind.HUMAN,
    id="id",
    kind="kind",
    reason="reason",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**authorization_kind:** `WorkClassifyRequestAuthorizationKind` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**kind:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**reason:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**human_uid:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.principals.<a href="src/fern/principals/client.py#L260-L290">ankole_web_principal_controller_index</a>(...) -> PrincipalListResponse</code></summary>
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

client.principals.ankole_web_principal_controller_index()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**include_disabled:** `typing.Optional[bool]` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.principals.<a href="src/fern/principals/client.py#L292-L335">ankole_web_principal_controller_create</a>(...) -> PrincipalCreateResponse</code></summary>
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

client.principals.ankole_web_principal_controller_create(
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

**email:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**display_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**must_change_password:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.principals.<a href="src/fern/principals/client.py#L337-L385">ankole_web_human_access_controller_clear_restriction</a>(...) -> HumanAccessResponse</code></summary>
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

client.principals.ankole_web_human_access_controller_clear_restriction(
    uid="uid",
    restriction_id="restriction_id",
    operation_id="operation_id",
    reason="reason",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**restriction_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request:** `AccessReasonRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.principals.<a href="src/fern/principals/client.py#L387-L417">ankole_web_human_access_controller_show</a>(...) -> HumanAccessResponse</code></summary>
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

client.principals.ankole_web_human_access_controller_show(
    uid="uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.principals.<a href="src/fern/principals/client.py#L419-L449">ankole_web_principal_controller_show</a>(...) -> PrincipalResponse</code></summary>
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

client.principals.ankole_web_principal_controller_show(
    uid="uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.principals.<a href="src/fern/principals/client.py#L451-L492">ankole_web_principal_controller_update</a>(...) -> PrincipalResponse</code></summary>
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

client.principals.ankole_web_principal_controller_update(
    uid="uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**display_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.principals.<a href="src/fern/principals/client.py#L494-L532">ankole_web_human_access_controller_disable</a>(...) -> HumanAccessResponse</code></summary>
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

client.principals.ankole_web_human_access_controller_disable(
    uid="uid",
    operation_id="operation_id",
    reason="reason",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request:** `AccessReasonRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.principals.<a href="src/fern/principals/client.py#L534-L590">ankole_web_human_access_controller_restore</a>(...) -> HumanAccessResponse</code></summary>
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

client.principals.ankole_web_human_access_controller_restore(
    uid="uid",
    identity_verified=True,
    operation_id="operation_id",
    reason="reason",
    review_fingerprint="review_fingerprint",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**identity_verified:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**operation_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**reason:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**review_fingerprint:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Brain
<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L55-L85">ankole_web_brain_controller_list_merge_suggestions</a>(...) -> BrainMergeSuggestionListResponse</code></summary>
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

client.brain.ankole_web_brain_controller_list_merge_suggestions()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**status:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L87-L146">ankole_web_brain_controller_resolve_take</a>(...) -> BrainClaimResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.brain import BrainTakeResolveRequestResolvedQuality

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.brain.ankole_web_brain_controller_resolve_take(
    claim_id="claim_id",
    resolved_quality=BrainTakeResolveRequestResolvedQuality.CORRECT,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**claim_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**resolved_quality:** `BrainTakeResolveRequestResolvedQuality` 
    
</dd>
</dl>

<dl>
<dd>

**resolution_provenance:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**resolved_outcome:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**resolved_unit:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**resolved_value:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L148-L183">ankole_web_brain_controller_forget_claim</a>(...) -> BrainClaimResponse</code></summary>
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

client.brain.ankole_web_brain_controller_forget_claim(
    claim_id="claim_id",
    reason="reason",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**claim_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**reason:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L185-L215">ankole_web_brain_controller_list_suggestions</a>(...) -> BrainSuggestionListResponse</code></summary>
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

client.brain.ankole_web_brain_controller_list_suggestions()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**status:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L217-L246">ankole_web_brain_controller_fork_object</a>(...) -> BrainObjectSummaryResponse</code></summary>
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

client.brain.ankole_web_brain_controller_fork_object(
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

**slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L248-L282">ankole_web_brain_controller_forget_object</a>(...) -> BrainObjectSummaryResponse</code></summary>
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

client.brain.ankole_web_brain_controller_forget_object(
    reason="reason",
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

**reason:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L284-L336">ankole_web_brain_controller_search_preview</a>(...) -> BrainSearchPreviewResponse</code></summary>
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

client.brain.ankole_web_brain_controller_search_preview(
    principal_uid="principal_uid",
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

**principal_uid:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**query:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**asker_uid:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**disclosure_mode:** `typing.Optional[BrainSearchPreviewRequestDisclosureMode]` 
    
</dd>
</dl>

<dl>
<dd>

**present_uids:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L338-L377">ankole_web_brain_controller_update_source</a>(...) -> BrainSourceCreateResponse</code></summary>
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

client.brain.ankole_web_brain_controller_update_source(
    source_id="source_id",
    default_audience_scope=None,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**source_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**default_audience_scope:** `typing.Optional[str]` — Applies when a conversation first enters Brain. Null keeps it private to the submitting Human. Existing conversations keep their audience.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L379-L404">ankole_web_brain_controller_list_sources</a>() -> BrainSourceListResponse</code></summary>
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

client.brain.ankole_web_brain_controller_list_sources()

```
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

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L406-L461">ankole_web_brain_controller_create_source</a>(...) -> BrainSourceCreateResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.brain import BrainSourceCreateRequestKind

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.brain.ankole_web_brain_controller_create_source(
    kind=BrainSourceCreateRequestKind.FILE,
    name="name",
    upstream_id="upstream_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**kind:** `BrainSourceCreateRequestKind` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**upstream_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**config:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**default_audience_scope:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L463-L494">ankole_web_brain_controller_restore_object</a>(...) -> BrainObjectSummaryResponse</code></summary>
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

client.brain.ankole_web_brain_controller_restore_object(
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

**slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L496-L521">ankole_web_brain_controller_health</a>() -> BrainHealthResponse</code></summary>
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

client.brain.ankole_web_brain_controller_health()

```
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

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L523-L588">ankole_web_brain_controller_supersede_claim</a>(...) -> BrainClaimResponse</code></summary>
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

client.brain.ankole_web_brain_controller_supersede_claim(
    claim_id="claim_id",
    claim="claim",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**claim_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**claim:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**audience_scope:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**confidence:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**kind:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**notability:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**provenance:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**weight:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L590-L615">ankole_web_brain_controller_dream</a>() -> BrainDreamResponse</code></summary>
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

client.brain.ankole_web_brain_controller_dream()

```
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

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L617-L676">ankole_web_brain_controller_decide_suggestion</a>(...) -> BrainPromotionResultResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.brain import BrainSuggestionDecideRequestDecision

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.brain.ankole_web_brain_controller_decide_suggestion(
    suggestion_id="suggestion_id",
    decision=BrainSuggestionDecideRequestDecision.APPROVE,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**suggestion_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**decision:** `BrainSuggestionDecideRequestDecision` 
    
</dd>
</dl>

<dl>
<dd>

**extractable:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**primitive:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug_prefix:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**target_type:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L678-L710">ankole_web_brain_controller_principal_knowledge</a>(...) -> BrainClaimListResponse</code></summary>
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

client.brain.ankole_web_brain_controller_principal_knowledge(
    principal_uid="principal_uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**principal_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L712-L757">ankole_web_brain_controller_list_claims</a>(...) -> BrainClaimListResponse</code></summary>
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

client.brain.ankole_web_brain_controller_list_claims()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**object_slug:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**claim_type:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L759-L803">ankole_web_brain_controller_decide_contradiction</a>(...) -> BrainContradictionDecisionResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.brain import BrainContradictionDecideRequestStatus

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.brain.ankole_web_brain_controller_decide_contradiction(
    contradiction_id="contradiction_id",
    status=BrainContradictionDecideRequestStatus.RESOLVED,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**contradiction_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**status:** `BrainContradictionDecideRequestStatus` 
    
</dd>
</dl>

<dl>
<dd>

**resolution_note:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L805-L846">ankole_web_brain_controller_list_objects</a>(...) -> BrainObjectListResponse</code></summary>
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

client.brain.ankole_web_brain_controller_list_objects()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**prefix:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**deleted:** `typing.Optional[bool]` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L848-L911">ankole_web_brain_controller_create_object</a>(...) -> BrainObjectShowResponse</code></summary>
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

client.brain.ankole_web_brain_controller_create_object(
    body="body",
    meta={
        "key": "value"
    },
    slug="slug",
    title="title",
    type="type",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**body:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**meta:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**title:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**effective_date:** `typing.Optional[datetime.date]` 
    
</dd>
</dl>

<dl>
<dd>

**subtype:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L913-L976">ankole_web_brain_controller_update_object</a>(...) -> BrainObjectShowResponse</code></summary>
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

client.brain.ankole_web_brain_controller_update_object(
    body="body",
    expected_content_hash="expected_content_hash",
    meta={
        "key": "value"
    },
    slug="slug",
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

**body:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**expected_content_hash:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**meta:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**title:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**effective_date:** `typing.Optional[datetime.date]` 
    
</dd>
</dl>

<dl>
<dd>

**subtype:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L978-L1008">ankole_web_brain_controller_list_contradictions</a>(...) -> BrainContradictionListResponse</code></summary>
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

client.brain.ankole_web_brain_controller_list_contradictions()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**status:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L1010-L1042">ankole_web_brain_controller_object_versions</a>(...) -> BrainObjectVersionsResponse</code></summary>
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

client.brain.ankole_web_brain_controller_object_versions(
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

**slug:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L1044-L1078">ankole_web_brain_controller_rollback_object</a>(...) -> BrainObjectSummaryResponse</code></summary>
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

client.brain.ankole_web_brain_controller_rollback_object(
    slug="slug",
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

**slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**version_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L1080-L1112">ankole_web_brain_controller_archive_source</a>(...) -> BrainSourceArchiveResponse</code></summary>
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

client.brain.ankole_web_brain_controller_archive_source(
    source_id="source_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**source_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L1114-L1139">ankole_web_brain_controller_object_types</a>() -> BrainObjectTypesResponse</code></summary>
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

client.brain.ankole_web_brain_controller_object_types()

```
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

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L1141-L1171">ankole_web_brain_controller_show_object</a>(...) -> BrainObjectShowResponse</code></summary>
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

client.brain.ankole_web_brain_controller_show_object(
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

**slug:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L1173-L1205">ankole_web_brain_controller_learn_source</a>(...) -> BrainSourceLearnResponse</code></summary>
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

client.brain.ankole_web_brain_controller_learn_source(
    source_id="source_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**source_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.brain.<a href="src/fern/brain/client.py#L1207-L1251">ankole_web_brain_controller_decide_merge_suggestion</a>(...) -> BrainMergeResultResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.brain import BrainMergeSuggestionDecideRequestDecision

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.brain.ankole_web_brain_controller_decide_merge_suggestion(
    suggestion_id="suggestion_id",
    decision=BrainMergeSuggestionDecideRequestDecision.APPROVE,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**suggestion_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**decision:** `BrainMergeSuggestionDecideRequestDecision` 
    
</dd>
</dl>

<dl>
<dd>

**canonical_slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AppConfigure
<details><summary><code>client.app_configure.<a href="src/fern/app_configure/client.py#L32-L57">ankole_web_app_configuration_controller_index</a>() -> AppConfigurationListResponse</code></summary>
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

client.app_configure.ankole_web_app_configuration_controller_index()

```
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

<details><summary><code>client.app_configure.<a href="src/fern/app_configure/client.py#L59-L91">ankole_web_app_configuration_controller_decrypt</a>(...) -> AppConfigurationDecryptionResponse</code></summary>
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

client.app_configure.ankole_web_app_configuration_controller_decrypt(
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

**key:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.app_configure.<a href="src/fern/app_configure/client.py#L93-L123">ankole_web_app_configuration_controller_show</a>(...) -> AppConfigurationResponse</code></summary>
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

client.app_configure.ankole_web_app_configuration_controller_show(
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

**key:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.app_configure.<a href="src/fern/app_configure/client.py#L125-L163">ankole_web_app_configuration_controller_update</a>(...) -> AppConfigurationResponse</code></summary>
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

client.app_configure.ankole_web_app_configuration_controller_update(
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

**key:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**value:** `typing.Optional[JsonValue]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.app_configure.<a href="src/fern/app_configure/client.py#L165-L197">ankole_web_app_configuration_controller_delete</a>(...) -> AppConfigurationResponse</code></summary>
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

client.app_configure.ankole_web_app_configuration_controller_delete(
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

**key:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AuthZ
<details><summary><code>client.auth_z.<a href="src/fern/auth_z/client.py#L34-L59">ankole_web_auth_z_group_controller_index</a>() -> PrincipalGroupListResponse</code></summary>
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

client.auth_z.ankole_web_auth_z_group_controller_index()

```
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

<details><summary><code>client.auth_z.<a href="src/fern/auth_z/client.py#L61-L115">ankole_web_auth_z_group_controller_create</a>(...) -> PrincipalGroupResponse</code></summary>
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

client.auth_z.ankole_web_auth_z_group_controller_create(
    display_name="display_name",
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

**display_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — Lowercase stable policy key
    
</dd>
</dl>

<dl>
<dd>

**computed_condition:** `typing.Optional[str]` — CEL condition required when kind is computed
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**kind:** `typing.Optional[PrincipalGroupCreateRequestKind]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth_z.<a href="src/fern/auth_z/client.py#L117-L149">ankole_web_auth_z_group_controller_preview_computed_members</a>(...) -> PrincipalGroupMemberListResponse</code></summary>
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

client.auth_z.ankole_web_auth_z_group_controller_preview_computed_members(
    condition="condition",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**condition:** `str` — CEL condition over the principal object
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth_z.<a href="src/fern/auth_z/client.py#L151-L187">ankole_web_auth_z_group_controller_add_member</a>(...) -> PrincipalGroupMemberListResponse</code></summary>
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

client.auth_z.ankole_web_auth_z_group_controller_add_member(
    name="name",
    principal_uid="principal_uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**principal_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth_z.<a href="src/fern/auth_z/client.py#L189-L225">ankole_web_auth_z_group_controller_remove_member</a>(...) -> PrincipalGroupMemberListResponse</code></summary>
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

client.auth_z.ankole_web_auth_z_group_controller_remove_member(
    name="name",
    principal_uid="principal_uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**principal_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth_z.<a href="src/fern/auth_z/client.py#L227-L257">ankole_web_auth_z_group_controller_show</a>(...) -> PrincipalGroupResponse</code></summary>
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

client.auth_z.ankole_web_auth_z_group_controller_show(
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

**name:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth_z.<a href="src/fern/auth_z/client.py#L259-L289">ankole_web_auth_z_group_controller_delete</a>(...) -> PrincipalGroupResponse</code></summary>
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

client.auth_z.ankole_web_auth_z_group_controller_delete(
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

**name:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth_z.<a href="src/fern/auth_z/client.py#L291-L339">ankole_web_auth_z_group_controller_update</a>(...) -> PrincipalGroupResponse</code></summary>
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

client.auth_z.ankole_web_auth_z_group_controller_update(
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

**name:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**computed_condition:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**display_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth_z.<a href="src/fern/auth_z/client.py#L341-L399">ankole_web_permission_grant_controller_create</a>(...) -> PermissionGrantResponse</code></summary>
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

client.auth_z.ankole_web_permission_grant_controller_create(
    action="action",
    resource_pattern="resource_pattern",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**action:** `str` — Exact action token without colons
    
</dd>
</dl>

<dl>
<dd>

**resource_pattern:** `str` — AuthZ resource glob pattern, for example workspace:**
    
</dd>
</dl>

<dl>
<dd>

**condition:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**group_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**principal_uid:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth_z.<a href="src/fern/auth_z/client.py#L401-L433">ankole_web_auth_z_group_controller_members</a>(...) -> PrincipalGroupMemberListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Static groups return stored memberships. Computed groups return the members evaluated from their condition.
</dd>
</dl>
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

client.auth_z.ankole_web_auth_z_group_controller_members(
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

**name:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth_z.<a href="src/fern/auth_z/client.py#L435-L465">ankole_web_permission_grant_controller_show</a>(...) -> PermissionGrantResponse</code></summary>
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

client.auth_z.ankole_web_permission_grant_controller_show(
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

**id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth_z.<a href="src/fern/auth_z/client.py#L467-L497">ankole_web_permission_grant_controller_delete</a>(...) -> PermissionGrantResponse</code></summary>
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

client.auth_z.ankole_web_permission_grant_controller_delete(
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

**id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth_z.<a href="src/fern/auth_z/client.py#L499-L551">ankole_web_permission_grant_controller_update</a>(...) -> PermissionGrantResponse</code></summary>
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

client.auth_z.ankole_web_permission_grant_controller_update(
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

**id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**action:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**condition:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**resource_pattern:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth_z.<a href="src/fern/auth_z/client.py#L553-L583">ankole_web_auth_z_group_controller_grants</a>(...) -> PermissionGrantListResponse</code></summary>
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

client.auth_z.ankole_web_auth_z_group_controller_grants(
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

**name:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Agents
<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L42-L74">ankole_web_agent_controller_reset_token_quota</a>(...) -> TokenQuotaResponse</code></summary>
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

client.agents.ankole_web_agent_controller_reset_token_quota(
    agent_uid="agent_uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L76-L138">ankole_web_agent_controller_put_model_profile</a>(...) -> ModelProfileResponse</code></summary>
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

client.agents.ankole_web_agent_controller_put_model_profile(
    agent_uid="agent_uid",
    profile="profile",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**profile:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request:** `ModelProfileWriteRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L140-L176">ankole_web_agent_controller_delete_model_profile</a>(...) -> ModelProfileResponse</code></summary>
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

client.agents.ankole_web_agent_controller_delete_model_profile(
    agent_uid="agent_uid",
    profile="profile",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**profile:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L178-L208">ankole_web_agent_controller_show</a>(...) -> AgentResponse</code></summary>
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

client.agents.ankole_web_agent_controller_show(
    agent_uid="agent_uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L210-L240">ankole_web_agent_controller_delete</a>(...) -> AgentResponse</code></summary>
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

client.agents.ankole_web_agent_controller_delete(
    agent_uid="agent_uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L242-L302">ankole_web_agent_controller_update</a>(...) -> AgentResponse</code></summary>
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

client.agents.ankole_web_agent_controller_update(
    agent_uid="agent_uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**avatar_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**display_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**group_memory_disclosure_mode:** `typing.Optional[AgentUpdateRequestGroupMemoryDisclosureMode]` 
    
</dd>
</dl>

<dl>
<dd>

**options:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**owner_principal_uid:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**role:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L304-L340">ankole_web_agent_skill_lesson_controller_retire</a>(...) -> AgentSkillLessonsResponse</code></summary>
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

client.agents.ankole_web_agent_skill_lesson_controller_retire(
    agent_uid="agent_uid",
    lesson_id="lesson_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**lesson_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L342-L367">ankole_web_agent_controller_index</a>() -> AgentListResponse</code></summary>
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

client.agents.ankole_web_agent_controller_index()

```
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

<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L369-L431">ankole_web_agent_controller_create</a>(...) -> AgentResponse</code></summary>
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

client.agents.ankole_web_agent_controller_create(
    display_name="display_name",
    owner_principal_uid="owner_principal_uid",
    role="role",
    uid="uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**display_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**owner_principal_uid:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**role:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**uid:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**avatar_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**group_memory_disclosure_mode:** `typing.Optional[AgentCreateRequestGroupMemoryDisclosureMode]` 
    
</dd>
</dl>

<dl>
<dd>

**options:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L433-L465">ankole_web_agent_controller_index_model_profiles</a>(...) -> ModelProfilesResponse</code></summary>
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

client.agents.ankole_web_agent_controller_index_model_profiles(
    agent_uid="agent_uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L467-L499">ankole_web_agent_skill_lesson_controller_index</a>(...) -> AgentSkillLessonsResponse</code></summary>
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

client.agents.ankole_web_agent_skill_lesson_controller_index(
    agent_uid="agent_uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L501-L539">ankole_web_agent_skill_lesson_controller_create</a>(...) -> AgentSkillLessonsResponse</code></summary>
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

client.agents.ankole_web_agent_skill_lesson_controller_create(
    agent_uid="agent_uid",
    content="content",
    skill_name="skill_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**content:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**skill_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L541-L573">ankole_web_agent_controller_show_token_quota</a>(...) -> TokenQuotaResponse</code></summary>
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

client.agents.ankole_web_agent_controller_show_token_quota(
    agent_uid="agent_uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L575-L626">ankole_web_agent_controller_put_token_quota</a>(...) -> TokenQuotaResponse</code></summary>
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

client.agents.ankole_web_agent_controller_put_token_quota(
    agent_uid="agent_uid",
    limit_tokens=1,
    period_days=1,
    period_start_at="period_start_at",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**limit_tokens:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**period_days:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**period_start_at:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L628-L660">ankole_web_agent_controller_delete_token_quota</a>(...) -> TokenQuotaResponse</code></summary>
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

client.agents.ankole_web_agent_controller_delete_token_quota(
    agent_uid="agent_uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L662-L694">ankole_web_agent_library_controller_index</a>(...) -> AgentLibraryDocumentsResponse</code></summary>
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

client.agents.ankole_web_agent_library_controller_index(
    agent_uid="agent_uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L696-L750">ankole_web_agent_library_controller_update</a>(...) -> AgentLibraryDocumentResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.agents import AnkoleWebAgentLibraryControllerUpdateRequestDocumentKind

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.agents.ankole_web_agent_library_controller_update(
    agent_uid="agent_uid",
    document_kind=AnkoleWebAgentLibraryControllerUpdateRequestDocumentKind.MISSION,
    content="content",
    expected_content_hash="expected_content_hash",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**document_kind:** `AnkoleWebAgentLibraryControllerUpdateRequestDocumentKind` — 
    
</dd>
</dl>

<dl>
<dd>

**content:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**expected_content_hash:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L752-L793">ankole_web_agent_controller_put_provider_hosted</a>(...) -> ProviderHostedResponse</code></summary>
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

client.agents.ankole_web_agent_controller_put_provider_hosted(
    agent_uid="agent_uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**image_generate:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**web_search:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L795-L825">ankole_web_agent_controller_enable</a>(...) -> AgentResponse</code></summary>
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

client.agents.ankole_web_agent_controller_enable(
    agent_uid="agent_uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Signal Bindings
<details><summary><code>client.signal_bindings.<a href="src/fern/signal_bindings/client.py#L39-L71">ankole_web_signal_binding_controller_show_channel_standing_orders</a>(...) -> SignalChannelStandingOrdersResponse</code></summary>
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

client.signal_bindings.ankole_web_signal_binding_controller_show_channel_standing_orders(
    channel_id="channel_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**channel_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.signal_bindings.<a href="src/fern/signal_bindings/client.py#L73-L109">ankole_web_signal_binding_controller_put_channel_standing_orders</a>(...) -> SignalChannelStandingOrdersResponse</code></summary>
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

client.signal_bindings.ankole_web_signal_binding_controller_put_channel_standing_orders(
    channel_id="channel_id",
    orders="orders",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**channel_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**orders:** `str` — Full replacement standing-orders text; empty clears them.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.signal_bindings.<a href="src/fern/signal_bindings/client.py#L111-L141">ankole_web_signal_binding_controller_index</a>(...) -> SignalBindingListResponse</code></summary>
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

client.signal_bindings.ankole_web_signal_binding_controller_index()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.signal_bindings.<a href="src/fern/signal_bindings/client.py#L143-L168">ankole_web_signal_binding_controller_adapters</a>() -> SignalAdapterListResponse</code></summary>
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

client.signal_bindings.ankole_web_signal_binding_controller_adapters()

```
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

<details><summary><code>client.signal_bindings.<a href="src/fern/signal_bindings/client.py#L170-L206">ankole_web_signal_binding_controller_show</a>(...) -> SignalBindingDetailResponse</code></summary>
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

client.signal_bindings.ankole_web_signal_binding_controller_show(
    agent_uid="agent_uid",
    binding_name="binding_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**binding_name:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.signal_bindings.<a href="src/fern/signal_bindings/client.py#L208-L244">ankole_web_signal_binding_controller_delete</a>(...) -> SignalBindingResponse</code></summary>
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

client.signal_bindings.ankole_web_signal_binding_controller_delete(
    agent_uid="agent_uid",
    binding_name="binding_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**binding_name:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.signal_bindings.<a href="src/fern/signal_bindings/client.py#L246-L305">ankole_web_signal_binding_controller_update_binding</a>(...) -> SignalBindingResponse</code></summary>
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

client.signal_bindings.ankole_web_signal_binding_controller_update_binding(
    agent_uid="agent_uid",
    binding_name="binding_name",
    config=None,
    target_agent_uid="target_agent_uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**binding_name:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**target_agent_uid:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**config:** `typing.Optional[JsonValue]` 
    
</dd>
</dl>

<dl>
<dd>

**group_message_mode:** `typing.Optional[SignalBindingUpdateRequestGroupMessageMode]` 
    
</dd>
</dl>

<dl>
<dd>

**unmatched_sender_policy:** `typing.Optional[SignalBindingUpdateRequestUnmatchedSenderPolicy]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.signal_bindings.<a href="src/fern/signal_bindings/client.py#L307-L367">ankole_web_signal_binding_controller_put_binding</a>(...) -> SignalBindingResponse</code></summary>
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

client.signal_bindings.ankole_web_signal_binding_controller_put_binding(
    agent_uid="agent_uid",
    adapter_id="adapter_id",
    binding_name="binding_name",
    config=None,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**adapter_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**binding_name:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**config:** `typing.Optional[JsonValue]` 
    
</dd>
</dl>

<dl>
<dd>

**group_message_mode:** `typing.Optional[SignalBindingWriteRequestGroupMessageMode]` 
    
</dd>
</dl>

<dl>
<dd>

**unmatched_sender_policy:** `typing.Optional[SignalBindingWriteRequestUnmatchedSenderPolicy]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.signal_bindings.<a href="src/fern/signal_bindings/client.py#L369-L412">ankole_web_signal_binding_controller_requeue_delivery</a>(...) -> SignalDeliveryRequeueResponse</code></summary>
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

client.signal_bindings.ankole_web_signal_binding_controller_requeue_delivery(
    agent_uid="agent_uid",
    binding_name="binding_name",
    outbound_key="outbound_key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**binding_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**outbound_key:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AgentLibrary
<details><summary><code>client.agent_library.<a href="src/fern/agent_library/client.py#L29-L72">ankole_web_agent_library_capability_controller_put_agent_plugin_override</a>(...) -> AgentLibraryCapabilitiesResponse</code></summary>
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

client.agent_library.ankole_web_agent_library_capability_controller_put_agent_plugin_override(
    agent_uid="agent_uid",
    id="id",
    enabled=None,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request:** `AgentLibraryAgentOverrideWriteRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agent_library.<a href="src/fern/agent_library/client.py#L74-L106">ankole_web_agent_library_capability_controller_agent_index</a>(...) -> AgentLibraryCapabilitiesResponse</code></summary>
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

client.agent_library.ankole_web_agent_library_capability_controller_agent_index(
    agent_uid="agent_uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agent_library.<a href="src/fern/agent_library/client.py#L108-L143">ankole_web_agent_library_capability_controller_put_global_skill</a>(...) -> AgentLibraryCapabilitiesResponse</code></summary>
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

client.agent_library.ankole_web_agent_library_capability_controller_put_global_skill(
    id="id",
    enabled=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request:** `AgentLibraryGlobalDefaultWriteRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agent_library.<a href="src/fern/agent_library/client.py#L145-L188">ankole_web_agent_library_capability_controller_put_agent_skill_override</a>(...) -> AgentLibraryCapabilitiesResponse</code></summary>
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

client.agent_library.ankole_web_agent_library_capability_controller_put_agent_skill_override(
    agent_uid="agent_uid",
    id="id",
    enabled=None,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request:** `AgentLibraryAgentOverrideWriteRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agent_library.<a href="src/fern/agent_library/client.py#L190-L225">ankole_web_agent_library_capability_controller_put_global_agent_plugin</a>(...) -> AgentLibraryCapabilitiesResponse</code></summary>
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

client.agent_library.ankole_web_agent_library_capability_controller_put_global_agent_plugin(
    id="id",
    enabled=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request:** `AgentLibraryGlobalDefaultWriteRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agent_library.<a href="src/fern/agent_library/client.py#L227-L254">ankole_web_agent_library_capability_controller_global_index</a>() -> AgentLibraryCapabilitiesResponse</code></summary>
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

client.agent_library.ankole_web_agent_library_capability_controller_global_index()

```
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

## Webhooks
<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L27-L57">ankole_web_webhook_endpoint_controller_index</a>(...) -> WebhookEndpointListResponse</code></summary>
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

client.webhooks.ankole_web_webhook_endpoint_controller_index()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L59-L95">ankole_web_webhook_endpoint_controller_delete</a>(...) -> WebhookEndpointResponse</code></summary>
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

client.webhooks.ankole_web_webhook_endpoint_controller_delete(
    agent_uid="agent_uid",
    webhook_endpoint_id="webhook_endpoint_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**webhook_endpoint_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## IdentityMappings
<details><summary><code>client.identity_mappings.<a href="src/fern/identity_mappings/client.py#L30-L72">ankole_web_identity_mapping_request_controller_create_mapping</a>(...) -> IdentityMappingResponse</code></summary>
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

client.identity_mappings.ankole_web_identity_mapping_request_controller_create_mapping(
    external_id="external_id",
    principal_uid="principal_uid",
    provider="provider",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**external_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**principal_uid:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**provider:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.identity_mappings.<a href="src/fern/identity_mappings/client.py#L74-L109">ankole_web_identity_mapping_request_controller_bind</a>(...) -> IdentityMappingResponse</code></summary>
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

client.identity_mappings.ankole_web_identity_mapping_request_controller_bind(
    id="id",
    principal_uid="principal_uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**principal_uid:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.identity_mappings.<a href="src/fern/identity_mappings/client.py#L111-L138">ankole_web_identity_mapping_request_controller_index</a>() -> IdentityMappingRequestListResponse</code></summary>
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

client.identity_mappings.ankole_web_identity_mapping_request_controller_index()

```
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

<details><summary><code>client.identity_mappings.<a href="src/fern/identity_mappings/client.py#L140-L172">ankole_web_identity_mapping_request_controller_delete</a>(...) -> IdentityMappingRequestListResponse</code></summary>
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

client.identity_mappings.ankole_web_identity_mapping_request_controller_delete(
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

**id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Background Agent Jobs
<details><summary><code>client.background_agent_jobs.<a href="src/fern/background_agent_jobs/client.py#L34-L83">ankole_web_background_agent_job_controller_index</a>(...) -> BackgroundAgentJobListResponse</code></summary>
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

client.background_agent_jobs.ankole_web_background_agent_job_controller_index()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**status:** `typing.Optional[AnkoleWebBackgroundAgentJobControllerIndexRequestStatus]` — 
    
</dd>
</dl>

<dl>
<dd>

**agent:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Matches an exact Job ID or a case-insensitive title fragment.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.background_agent_jobs.<a href="src/fern/background_agent_jobs/client.py#L85-L124">ankole_web_background_agent_job_controller_show</a>(...) -> BackgroundAgentJobResponse</code></summary>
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

client.background_agent_jobs.ankole_web_background_agent_job_controller_show(
    job_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `int` — 
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The `turns_next_cursor` of the preceding page; omit it for the newest Turns.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.background_agent_jobs.<a href="src/fern/background_agent_jobs/client.py#L126-L161">ankole_web_background_agent_job_controller_complete</a>(...) -> BackgroundAgentJobResponse</code></summary>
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

client.background_agent_jobs.ankole_web_background_agent_job_controller_complete(
    job_id=1,
    result_summary="result_summary",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `int` — 
    
</dd>
</dl>

<dl>
<dd>

**result_summary:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.background_agent_jobs.<a href="src/fern/background_agent_jobs/client.py#L163-L195">ankole_web_background_agent_job_controller_cancel</a>(...) -> BackgroundAgentJobResponse</code></summary>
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

client.background_agent_jobs.ankole_web_background_agent_job_controller_cancel(
    job_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**job_id:** `int` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.background_agent_jobs.<a href="src/fern/background_agent_jobs/client.py#L197-L222">ankole_web_background_agent_job_controller_health</a>() -> BackgroundAgentJobHealthResponse</code></summary>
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

client.background_agent_jobs.ankole_web_background_agent_job_controller_health()

```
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

## OidcClients
<details><summary><code>client.oidc_clients.<a href="src/fern/oidc_clients/client.py#L36-L66">ankole_web_oidc_client_controller_show</a>(...) -> OidcClientResponse</code></summary>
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

client.oidc_clients.ankole_web_oidc_client_controller_show(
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

**id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.oidc_clients.<a href="src/fern/oidc_clients/client.py#L68-L98">ankole_web_oidc_client_controller_delete</a>(...) -> OidcClientResponse</code></summary>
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

client.oidc_clients.ankole_web_oidc_client_controller_delete(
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

**id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.oidc_clients.<a href="src/fern/oidc_clients/client.py#L100-L180">ankole_web_oidc_client_controller_update</a>(...) -> OidcClientResponse</code></summary>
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

client.oidc_clients.ankole_web_oidc_client_controller_update(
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

**id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**allow_insecure_local_logout:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allowed_group_ids:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**allowed_identity_provider_ids:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**allowed_models:** `typing.Optional[typing.Dict[str, ModelProfileWriteRequest]]` 
    
</dd>
</dl>

<dl>
<dd>

**backchannel_logout_session_required:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**backchannel_logout_uri:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**post_logout_redirect_uris:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**redirect_uris:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**scopes:** `typing.Optional[typing.List[OidcClientUpdateRequestScopesItem]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.oidc_clients.<a href="src/fern/oidc_clients/client.py#L182-L214">ankole_web_oidc_client_controller_rotate_secret</a>(...) -> OidcClientSecretResponse</code></summary>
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

client.oidc_clients.ankole_web_oidc_client_controller_rotate_secret(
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

**id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.oidc_clients.<a href="src/fern/oidc_clients/client.py#L216-L248">ankole_web_oidc_client_controller_logout_deliveries</a>(...) -> LogoutDeliveriesResponse</code></summary>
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

client.oidc_clients.ankole_web_oidc_client_controller_logout_deliveries(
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

**id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.oidc_clients.<a href="src/fern/oidc_clients/client.py#L250-L286">ankole_web_oidc_client_controller_retry_logout</a>(...) -> LogoutDeliveriesResponse</code></summary>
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

client.oidc_clients.ankole_web_oidc_client_controller_retry_logout(
    id="id",
    delivery_id="delivery_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**delivery_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.oidc_clients.<a href="src/fern/oidc_clients/client.py#L288-L313">ankole_web_oidc_client_controller_index</a>() -> OidcClientListResponse</code></summary>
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

client.oidc_clients.ankole_web_oidc_client_controller_index()

```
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

<details><summary><code>client.oidc_clients.<a href="src/fern/oidc_clients/client.py#L315-L405">ankole_web_oidc_client_controller_create</a>(...) -> OidcClientSecretResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ModelProfileWriteRequest
from fern.oidc_clients import OidcClientCreateRequestScopesItem, OidcClientCreateRequestType

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.oidc_clients.ankole_web_oidc_client_controller_create(
    allowed_group_ids=[
        "allowed_group_ids"
    ],
    allowed_models={
        "key": ModelProfileWriteRequest()
    },
    enabled=True,
    name="name",
    redirect_uris=[
        "redirect_uris"
    ],
    scopes=[
        OidcClientCreateRequestScopesItem.OPENID
    ],
    type=OidcClientCreateRequestType.PUBLIC,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**allowed_group_ids:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**allowed_models:** `typing.Dict[str, ModelProfileWriteRequest]` 
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**redirect_uris:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**scopes:** `typing.List[OidcClientCreateRequestScopesItem]` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `OidcClientCreateRequestType` 
    
</dd>
</dl>

<dl>
<dd>

**allow_insecure_local_logout:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allowed_identity_provider_ids:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**backchannel_logout_session_required:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**backchannel_logout_uri:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**post_logout_redirect_uris:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## WorkerEnv
<details><summary><code>client.worker_env.<a href="src/fern/worker_env/client.py#L32-L68">ankole_web_worker_env_controller_decrypt_for_agent</a>(...) -> WorkerEnvDecryptionResponse</code></summary>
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

client.worker_env.ankole_web_worker_env_controller_decrypt_for_agent(
    agent_uid="agent_uid",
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

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.worker_env.<a href="src/fern/worker_env/client.py#L70-L100">ankole_web_worker_env_controller_decrypt</a>(...) -> WorkerEnvDecryptionResponse</code></summary>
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

client.worker_env.ankole_web_worker_env_controller_decrypt(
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

**name:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.worker_env.<a href="src/fern/worker_env/client.py#L102-L132">ankole_web_worker_env_controller_show</a>(...) -> WorkerEnvResponse</code></summary>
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

client.worker_env.ankole_web_worker_env_controller_show(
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

**name:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.worker_env.<a href="src/fern/worker_env/client.py#L134-L178">ankole_web_worker_env_controller_update</a>(...) -> WorkerEnvResponse</code></summary>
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

client.worker_env.ankole_web_worker_env_controller_update(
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

**name:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request:** `WorkerEnvUpdateRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.worker_env.<a href="src/fern/worker_env/client.py#L180-L210">ankole_web_worker_env_controller_delete</a>(...) -> WorkerEnvResponse</code></summary>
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

client.worker_env.ankole_web_worker_env_controller_delete(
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

**name:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.worker_env.<a href="src/fern/worker_env/client.py#L212-L237">ankole_web_worker_env_controller_index</a>() -> WorkerEnvListResponse</code></summary>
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

client.worker_env.ankole_web_worker_env_controller_index()

```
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

<details><summary><code>client.worker_env.<a href="src/fern/worker_env/client.py#L239-L271">ankole_web_worker_env_controller_index_for_agent</a>(...) -> WorkerEnvListResponse</code></summary>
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

client.worker_env.ankole_web_worker_env_controller_index_for_agent(
    agent_uid="agent_uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.worker_env.<a href="src/fern/worker_env/client.py#L273-L322">ankole_web_worker_env_controller_update_for_agent</a>(...) -> WorkerEnvResponse</code></summary>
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

client.worker_env.ankole_web_worker_env_controller_update_for_agent(
    agent_uid="agent_uid",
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

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request:** `WorkerEnvUpdateRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.worker_env.<a href="src/fern/worker_env/client.py#L324-L360">ankole_web_worker_env_controller_delete_for_agent</a>(...) -> WorkerEnvResponse</code></summary>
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

client.worker_env.ankole_web_worker_env_controller_delete_for_agent(
    agent_uid="agent_uid",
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

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AutomationJobs
<details><summary><code>client.automation_jobs.<a href="src/fern/automation_jobs/client.py#L27-L71">ankole_web_automation_job_controller_show</a>(...) -> AutomationJobResponse</code></summary>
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

client.automation_jobs.ankole_web_automation_job_controller_show(
    agent_uid="agent_uid",
    automation_job_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**automation_job_id:** `int` — 
    
</dd>
</dl>

<dl>
<dd>

**runs:** `typing.Optional[int]` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.automation_jobs.<a href="src/fern/automation_jobs/client.py#L73-L110">ankole_web_automation_job_controller_index</a>(...) -> AutomationJobListResponse</code></summary>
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

client.automation_jobs.ankole_web_automation_job_controller_index()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AI Gateway Conversations
<details><summary><code>client.ai_gateway_conversations.<a href="src/fern/ai_gateway_conversations/client.py#L28-L60">ankole_web_ai_gateway_conversation_controller_show</a>(...) -> AiGatewayConversationResponse</code></summary>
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

client.ai_gateway_conversations.ankole_web_ai_gateway_conversation_controller_show(
    conversation_id="conversation_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**conversation_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway_conversations.<a href="src/fern/ai_gateway_conversations/client.py#L62-L126">ankole_web_ai_gateway_conversation_controller_index</a>(...) -> AiGatewayConversationListResponse</code></summary>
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

client.ai_gateway_conversations.ankole_web_ai_gateway_conversation_controller_index()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subject:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Matches an exact subject UID, a conversation-key fragment, or a fragment of a channel or DM peer name.
    
</dd>
</dl>

<dl>
<dd>

**active:** `typing.Optional[bool]` — 
    
</dd>
</dl>

<dl>
<dd>

**min_messages:** `typing.Optional[int]` — 
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai_gateway_conversations.<a href="src/fern/ai_gateway_conversations/client.py#L128-L171">ankole_web_ai_gateway_conversation_controller_messages</a>(...) -> AiGatewayMessageListResponse</code></summary>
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

client.ai_gateway_conversations.ankole_web_ai_gateway_conversation_controller_messages(
    conversation_id="conversation_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**conversation_id:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Auth
<details><summary><code>client.auth.<a href="src/fern/auth/client.py#L26-L51">ankole_web_auth_controller_delete_session</a>() -> AuthSessionDeleteResponse</code></summary>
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

client.auth.ankole_web_auth_controller_delete_session()

```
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

## Sessions
<details><summary><code>client.sessions.<a href="src/fern/sessions/client.py#L26-L58">ankole_web_agent_session_controller_index</a>(...) -> AgentSessionListResponse</code></summary>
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

client.sessions.ankole_web_agent_session_controller_index(
    agent_uid="agent_uid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**agent_uid:** `str` — 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Console
<details><summary><code>client.console.<a href="src/fern/console/client.py#L26-L51">ankole_web_console_readiness_controller_show</a>() -> ConsoleReadinessResponse</code></summary>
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

client.console.ankole_web_console_readiness_controller_show()

```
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

