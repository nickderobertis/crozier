# Reference
<details><summary><code>client.<a href="src/fern/client.py#L158-L200">admin_api_keys_list</a>(...) -> ApiKeyList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a paginated list of organization admin API keys.
</dd>
</dl>
</dd>
</dl>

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

client.admin_api_keys_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**after:** `typing.Optional[str]` — Return keys with IDs that come after this ID in the pagination order.
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[AdminApiKeysListRequestOrder]` — Order results by creation time, ascending or descending.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of keys to return.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L202-L232">admin_api_keys_create</a>(...) -> AdminApiKey</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new admin-level API key for the organization.
</dd>
</dl>
</dd>
</dl>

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

client.admin_api_keys_create(
    name="New Admin Key",
)

```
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

<details><summary><code>client.<a href="src/fern/client.py#L234-L265">admin_api_keys_get</a>(...) -> AdminApiKey</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get details for a specific organization API key by its ID.
</dd>
</dl>
</dd>
</dl>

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

client.admin_api_keys_get(
    key_id="key_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key_id:** `str` — The ID of the API key.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L267-L298">admin_api_keys_delete</a>(...) -> AdminApiKeysDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the specified admin API key.
</dd>
</dl>
</dd>
</dl>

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

client.admin_api_keys_delete(
    key_id="key_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key_id:** `str` — The ID of the API key to be deleted.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Assistants
<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L77-L121">list_assistants</a>(...) -> ListAssistantsResponse</code></summary>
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

client.assistants.list_assistants()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[ListAssistantsRequestOrder]` — Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L123-L214">create_assistant</a>(...) -> AssistantObject</code></summary>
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

client.assistants.create_assistant(
    model="o3-mini",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model:** `CreateAssistantRequestModel` — ID of the model to use. You can use the [List models](/docs/api-reference/models/list) API to see all of your available models, or see our [Model overview](/docs/models) for descriptions of them.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The name of the assistant. The maximum length is 256 characters.
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — The description of the assistant. The maximum length is 512 characters.
    
</dd>
</dl>

<dl>
<dd>

**instructions:** `typing.Optional[str]` — The system instructions that the assistant uses. The maximum length is 256,000 characters.
    
</dd>
</dl>

<dl>
<dd>

**reasoning_effort:** `typing.Optional[ReasoningEffort]` 
    
</dd>
</dl>

<dl>
<dd>

**tools:** `typing.Optional[typing.List[CreateAssistantRequestToolsItem]]` — A list of tool enabled on the assistant. There can be a maximum of 128 tools per assistant. Tools can be of types `code_interpreter`, `file_search`, or `function`.
    
</dd>
</dl>

<dl>
<dd>

**tool_resources:** `typing.Optional[CreateAssistantRequestToolResources]` — A set of resources that are used by the assistant's tools. The resources are specific to the type of tool. For example, the `code_interpreter` tool requires a list of file IDs, while the `file_search` tool requires a list of vector store IDs.
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[Metadata]` 
    
</dd>
</dl>

<dl>
<dd>

**temperature:** `typing.Optional[float]` — What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.
    
</dd>
</dl>

<dl>
<dd>

**top_p:** `typing.Optional[float]` 

An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.

We generally recommend altering this or temperature but not both.
    
</dd>
</dl>

<dl>
<dd>

**response_format:** `typing.Optional[CreateAssistantRequestResponseFormat]` 

Specifies the format that the model must output. Compatible with [GPT-4o](/docs/models#gpt-4o), [GPT-4 Turbo](/docs/models#gpt-4-turbo-and-gpt-4), and all GPT-3.5 Turbo models since `gpt-3.5-turbo-1106`.

Setting to `{ "type": "json_schema", "json_schema": {...} }` enables Structured Outputs which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](/docs/guides/structured-outputs).

Setting to `{ "type": "json_object" }` enables JSON mode, which ensures the message the model generates is valid JSON.

**Important:** when using JSON mode, you **must** also instruct the model to produce JSON yourself via a system or user message. Without this, the model may generate an unending stream of whitespace until the generation reaches the token limit, resulting in a long-running and seemingly "stuck" request. Also note that the message content may be partially cut off if `finish_reason="length"`, which indicates the generation exceeded `max_tokens` or the conversation exceeded the max context length.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L216-L245">get_assistant</a>(...) -> AssistantObject</code></summary>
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

client.assistants.get_assistant(
    assistant_id="assistant_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**assistant_id:** `str` — The ID of the assistant to retrieve.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L247-L343">modify_assistant</a>(...) -> AssistantObject</code></summary>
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

client.assistants.modify_assistant(
    assistant_id="assistant_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**assistant_id:** `str` — The ID of the assistant to modify.
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[ModifyAssistantRequestModel]` — ID of the model to use. You can use the [List models](/docs/api-reference/models/list) API to see all of your available models, or see our [Model overview](/docs/models) for descriptions of them.
    
</dd>
</dl>

<dl>
<dd>

**reasoning_effort:** `typing.Optional[ReasoningEffort]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The name of the assistant. The maximum length is 256 characters.
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — The description of the assistant. The maximum length is 512 characters.
    
</dd>
</dl>

<dl>
<dd>

**instructions:** `typing.Optional[str]` — The system instructions that the assistant uses. The maximum length is 256,000 characters.
    
</dd>
</dl>

<dl>
<dd>

**tools:** `typing.Optional[typing.List[ModifyAssistantRequestToolsItem]]` — A list of tool enabled on the assistant. There can be a maximum of 128 tools per assistant. Tools can be of types `code_interpreter`, `file_search`, or `function`.
    
</dd>
</dl>

<dl>
<dd>

**tool_resources:** `typing.Optional[ModifyAssistantRequestToolResources]` — A set of resources that are used by the assistant's tools. The resources are specific to the type of tool. For example, the `code_interpreter` tool requires a list of file IDs, while the `file_search` tool requires a list of vector store IDs.
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[Metadata]` 
    
</dd>
</dl>

<dl>
<dd>

**temperature:** `typing.Optional[float]` — What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.
    
</dd>
</dl>

<dl>
<dd>

**top_p:** `typing.Optional[float]` 

An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.

We generally recommend altering this or temperature but not both.
    
</dd>
</dl>

<dl>
<dd>

**response_format:** `typing.Optional[ModifyAssistantRequestResponseFormat]` 

Specifies the format that the model must output. Compatible with [GPT-4o](/docs/models#gpt-4o), [GPT-4 Turbo](/docs/models#gpt-4-turbo-and-gpt-4), and all GPT-3.5 Turbo models since `gpt-3.5-turbo-1106`.

Setting to `{ "type": "json_schema", "json_schema": {...} }` enables Structured Outputs which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](/docs/guides/structured-outputs).

Setting to `{ "type": "json_object" }` enables JSON mode, which ensures the message the model generates is valid JSON.

**Important:** when using JSON mode, you **must** also instruct the model to produce JSON yourself via a system or user message. Without this, the model may generate an unending stream of whitespace until the generation reaches the token limit, resulting in a long-running and seemingly "stuck" request. Also note that the message content may be partially cut off if `finish_reason="length"`, which indicates the generation exceeded `max_tokens` or the conversation exceeded the max context length.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L345-L374">delete_assistant</a>(...) -> DeleteAssistantResponse</code></summary>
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

client.assistants.delete_assistant(
    assistant_id="assistant_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**assistant_id:** `str` — The ID of the assistant to delete.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L376-L415">create_thread</a>(...) -> ThreadObject</code></summary>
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

client.assistants.create_thread()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `CreateThreadRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L417-L536">create_thread_and_run</a>(...) -> RunObject</code></summary>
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

client.assistants.create_thread_and_run(
    assistant_id="assistant_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**assistant_id:** `str` — The ID of the [assistant](/docs/api-reference/assistants) to use to execute this run.
    
</dd>
</dl>

<dl>
<dd>

**thread:** `typing.Optional[CreateThreadRequest]` 
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[CreateThreadAndRunRequestModel]` — The ID of the [Model](/docs/api-reference/models) to be used to execute this run. If a value is provided here, it will override the model associated with the assistant. If not, the model associated with the assistant will be used.
    
</dd>
</dl>

<dl>
<dd>

**instructions:** `typing.Optional[str]` — Override the default system message of the assistant. This is useful for modifying the behavior on a per-run basis.
    
</dd>
</dl>

<dl>
<dd>

**tools:** `typing.Optional[typing.List[CreateThreadAndRunRequestToolsItem]]` — Override the tools the assistant can use for this run. This is useful for modifying the behavior on a per-run basis.
    
</dd>
</dl>

<dl>
<dd>

**tool_resources:** `typing.Optional[CreateThreadAndRunRequestToolResources]` — A set of resources that are used by the assistant's tools. The resources are specific to the type of tool. For example, the `code_interpreter` tool requires a list of file IDs, while the `file_search` tool requires a list of vector store IDs.
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[Metadata]` 
    
</dd>
</dl>

<dl>
<dd>

**temperature:** `typing.Optional[float]` — What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.
    
</dd>
</dl>

<dl>
<dd>

**top_p:** `typing.Optional[float]` 

An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.

We generally recommend altering this or temperature but not both.
    
</dd>
</dl>

<dl>
<dd>

**stream:** `typing.Optional[bool]` — If `true`, returns a stream of events that happen during the Run as server-sent events, terminating when the Run enters a terminal state with a `data: [DONE]` message.
    
</dd>
</dl>

<dl>
<dd>

**max_prompt_tokens:** `typing.Optional[int]` — The maximum number of prompt tokens that may be used over the course of the run. The run will make a best effort to use only the number of prompt tokens specified, across multiple turns of the run. If the run exceeds the number of prompt tokens specified, the run will end with status `incomplete`. See `incomplete_details` for more info.
    
</dd>
</dl>

<dl>
<dd>

**max_completion_tokens:** `typing.Optional[int]` — The maximum number of completion tokens that may be used over the course of the run. The run will make a best effort to use only the number of completion tokens specified, across multiple turns of the run. If the run exceeds the number of completion tokens specified, the run will end with status `incomplete`. See `incomplete_details` for more info.
    
</dd>
</dl>

<dl>
<dd>

**truncation_strategy:** `typing.Optional[CreateThreadAndRunRequestTruncationStrategy]` — Controls for how a thread will be truncated prior to the run. Use this to control the intial context window of the run.
    
</dd>
</dl>

<dl>
<dd>

**tool_choice:** `typing.Optional[CreateThreadAndRunRequestToolChoice]` 

Controls which (if any) tool is called by the model.
`none` means the model will not call any tools and instead generates a message.
`auto` is the default value and means the model can pick between generating a message or calling one or more tools.
`required` means the model must call one or more tools before responding to the user.
Specifying a particular tool like `{"type": "file_search"}` or `{"type": "function", "function": {"name": "my_function"}}` forces the model to call that tool.
    
</dd>
</dl>

<dl>
<dd>

**parallel_tool_calls:** `typing.Optional[ParallelToolCalls]` 
    
</dd>
</dl>

<dl>
<dd>

**response_format:** `typing.Optional[CreateThreadAndRunRequestResponseFormat]` 

Specifies the format that the model must output. Compatible with [GPT-4o](/docs/models#gpt-4o), [GPT-4 Turbo](/docs/models#gpt-4-turbo-and-gpt-4), and all GPT-3.5 Turbo models since `gpt-3.5-turbo-1106`.

Setting to `{ "type": "json_schema", "json_schema": {...} }` enables Structured Outputs which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](/docs/guides/structured-outputs).

Setting to `{ "type": "json_object" }` enables JSON mode, which ensures the message the model generates is valid JSON.

**Important:** when using JSON mode, you **must** also instruct the model to produce JSON yourself via a system or user message. Without this, the model may generate an unending stream of whitespace until the generation reaches the token limit, resulting in a long-running and seemingly "stuck" request. Also note that the message content may be partially cut off if `finish_reason="length"`, which indicates the generation exceeded `max_tokens` or the conversation exceeded the max context length.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L538-L565">get_thread</a>(...) -> ThreadObject</code></summary>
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

client.assistants.get_thread(
    thread_id="thread_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**thread_id:** `str` — The ID of the thread to retrieve.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L567-L608">modify_thread</a>(...) -> ThreadObject</code></summary>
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

client.assistants.modify_thread(
    thread_id="thread_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**thread_id:** `str` — The ID of the thread to modify. Only the `metadata` can be modified.
    
</dd>
</dl>

<dl>
<dd>

**tool_resources:** `typing.Optional[ModifyThreadRequestToolResources]` — A set of resources that are made available to the assistant's tools in this thread. The resources are specific to the type of tool. For example, the `code_interpreter` tool requires a list of file IDs, while the `file_search` tool requires a list of vector store IDs.
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[Metadata]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L610-L639">delete_thread</a>(...) -> DeleteThreadResponse</code></summary>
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

client.assistants.delete_thread(
    thread_id="thread_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**thread_id:** `str` — The ID of the thread to delete.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L641-L701">list_messages</a>(...) -> ListMessagesResponse</code></summary>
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

client.assistants.list_messages(
    thread_id="thread_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**thread_id:** `str` — The ID of the [thread](/docs/api-reference/threads) the messages belong to.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[ListMessagesRequestOrder]` — Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `typing.Optional[str]` — Filter messages by the run ID that generated them.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L703-L760">create_message</a>(...) -> MessageObject</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CreateMessageRequestRole
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assistants.create_message(
    thread_id="thread_id",
    role=CreateMessageRequestRole.USER,
    content="content",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**thread_id:** `str` — The ID of the [thread](/docs/api-reference/threads) to create a message for.
    
</dd>
</dl>

<dl>
<dd>

**request:** `CreateMessageRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L762-L795">get_message</a>(...) -> MessageObject</code></summary>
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

client.assistants.get_message(
    thread_id="thread_id",
    message_id="message_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**thread_id:** `str` — The ID of the [thread](/docs/api-reference/threads) to which this message belongs.
    
</dd>
</dl>

<dl>
<dd>

**message_id:** `str` — The ID of the message to retrieve.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L797-L839">modify_message</a>(...) -> MessageObject</code></summary>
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

client.assistants.modify_message(
    thread_id="thread_id",
    message_id="message_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**thread_id:** `str` — The ID of the thread to which this message belongs.
    
</dd>
</dl>

<dl>
<dd>

**message_id:** `str` — The ID of the message to modify.
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[Metadata]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L841-L874">delete_message</a>(...) -> DeleteMessageResponse</code></summary>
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

client.assistants.delete_message(
    thread_id="thread_id",
    message_id="message_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**thread_id:** `str` — The ID of the thread to which this message belongs.
    
</dd>
</dl>

<dl>
<dd>

**message_id:** `str` — The ID of the message to delete.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L876-L926">list_runs</a>(...) -> ListRunsResponse</code></summary>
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

client.assistants.list_runs(
    thread_id="thread_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**thread_id:** `str` — The ID of the thread the run belongs to.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[ListRunsRequestOrder]` — Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L928-L1067">create_run</a>(...) -> RunObject</code></summary>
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

client.assistants.create_run(
    thread_id="thread_id",
    assistant_id="assistant_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**thread_id:** `str` — The ID of the thread to run.
    
</dd>
</dl>

<dl>
<dd>

**assistant_id:** `str` — The ID of the [assistant](/docs/api-reference/assistants) to use to execute this run.
    
</dd>
</dl>

<dl>
<dd>

**include_array:** `typing.Optional[typing.Union[CreateRunRequestIncludeItem, typing.Sequence[CreateRunRequestIncludeItem]]]` 

A list of additional fields to include in the response. Currently the only supported value is `step_details.tool_calls[*].file_search.results[*].content` to fetch the file search result content.

See the [file search tool documentation](/docs/assistants/tools/file-search#customizing-file-search-settings) for more information.
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[CreateRunRequestModel]` — The ID of the [Model](/docs/api-reference/models) to be used to execute this run. If a value is provided here, it will override the model associated with the assistant. If not, the model associated with the assistant will be used.
    
</dd>
</dl>

<dl>
<dd>

**reasoning_effort:** `typing.Optional[ReasoningEffort]` 
    
</dd>
</dl>

<dl>
<dd>

**instructions:** `typing.Optional[str]` — Overrides the [instructions](/docs/api-reference/assistants/createAssistant) of the assistant. This is useful for modifying the behavior on a per-run basis.
    
</dd>
</dl>

<dl>
<dd>

**additional_instructions:** `typing.Optional[str]` — Appends additional instructions at the end of the instructions for the run. This is useful for modifying the behavior on a per-run basis without overriding other instructions.
    
</dd>
</dl>

<dl>
<dd>

**additional_messages:** `typing.Optional[typing.List[CreateMessageRequest]]` — Adds additional messages to the thread before creating the run.
    
</dd>
</dl>

<dl>
<dd>

**tools:** `typing.Optional[typing.List[CreateRunRequestToolsItem]]` — Override the tools the assistant can use for this run. This is useful for modifying the behavior on a per-run basis.
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[Metadata]` 
    
</dd>
</dl>

<dl>
<dd>

**temperature:** `typing.Optional[float]` — What sampling temperature to use, between 0 and 2. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic.
    
</dd>
</dl>

<dl>
<dd>

**top_p:** `typing.Optional[float]` 

An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.

We generally recommend altering this or temperature but not both.
    
</dd>
</dl>

<dl>
<dd>

**stream:** `typing.Optional[bool]` — If `true`, returns a stream of events that happen during the Run as server-sent events, terminating when the Run enters a terminal state with a `data: [DONE]` message.
    
</dd>
</dl>

<dl>
<dd>

**max_prompt_tokens:** `typing.Optional[int]` — The maximum number of prompt tokens that may be used over the course of the run. The run will make a best effort to use only the number of prompt tokens specified, across multiple turns of the run. If the run exceeds the number of prompt tokens specified, the run will end with status `incomplete`. See `incomplete_details` for more info.
    
</dd>
</dl>

<dl>
<dd>

**max_completion_tokens:** `typing.Optional[int]` — The maximum number of completion tokens that may be used over the course of the run. The run will make a best effort to use only the number of completion tokens specified, across multiple turns of the run. If the run exceeds the number of completion tokens specified, the run will end with status `incomplete`. See `incomplete_details` for more info.
    
</dd>
</dl>

<dl>
<dd>

**truncation_strategy:** `typing.Optional[CreateRunRequestTruncationStrategy]` — Controls for how a thread will be truncated prior to the run. Use this to control the intial context window of the run.
    
</dd>
</dl>

<dl>
<dd>

**tool_choice:** `typing.Optional[CreateRunRequestToolChoice]` 

Controls which (if any) tool is called by the model.
`none` means the model will not call any tools and instead generates a message.
`auto` is the default value and means the model can pick between generating a message or calling one or more tools.
`required` means the model must call one or more tools before responding to the user.
Specifying a particular tool like `{"type": "file_search"}` or `{"type": "function", "function": {"name": "my_function"}}` forces the model to call that tool.
    
</dd>
</dl>

<dl>
<dd>

**parallel_tool_calls:** `typing.Optional[ParallelToolCalls]` 
    
</dd>
</dl>

<dl>
<dd>

**response_format:** `typing.Optional[CreateRunRequestResponseFormat]` 

Specifies the format that the model must output. Compatible with [GPT-4o](/docs/models#gpt-4o), [GPT-4 Turbo](/docs/models#gpt-4-turbo-and-gpt-4), and all GPT-3.5 Turbo models since `gpt-3.5-turbo-1106`.

Setting to `{ "type": "json_schema", "json_schema": {...} }` enables Structured Outputs which ensures the model will match your supplied JSON schema. Learn more in the [Structured Outputs guide](/docs/guides/structured-outputs).

Setting to `{ "type": "json_object" }` enables JSON mode, which ensures the message the model generates is valid JSON.

**Important:** when using JSON mode, you **must** also instruct the model to produce JSON yourself via a system or user message. Without this, the model may generate an unending stream of whitespace until the generation reaches the token limit, resulting in a long-running and seemingly "stuck" request. Also note that the message content may be partially cut off if `finish_reason="length"`, which indicates the generation exceeded `max_tokens` or the conversation exceeded the max context length.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L1069-L1102">get_run</a>(...) -> RunObject</code></summary>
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

client.assistants.get_run(
    thread_id="thread_id",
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

**thread_id:** `str` — The ID of the [thread](/docs/api-reference/threads) that was run.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `str` — The ID of the run to retrieve.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L1104-L1144">modify_run</a>(...) -> RunObject</code></summary>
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

client.assistants.modify_run(
    thread_id="thread_id",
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

**thread_id:** `str` — The ID of the [thread](/docs/api-reference/threads) that was run.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `str` — The ID of the run to modify.
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[Metadata]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L1146-L1179">cancel_run</a>(...) -> RunObject</code></summary>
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

client.assistants.cancel_run(
    thread_id="thread_id",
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

**thread_id:** `str` — The ID of the thread to which this run belongs.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `str` — The ID of the run to cancel.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L1181-L1251">list_run_steps</a>(...) -> ListRunStepsResponse</code></summary>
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

client.assistants.list_run_steps(
    thread_id="thread_id",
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

**thread_id:** `str` — The ID of the thread the run and run steps belong to.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `str` — The ID of the run the run steps belong to.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[ListRunStepsRequestOrder]` — Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.
    
</dd>
</dl>

<dl>
<dd>

**include_array:** `typing.Optional[typing.Union[ListRunStepsRequestIncludeItem, typing.Sequence[ListRunStepsRequestIncludeItem]]]` 

A list of additional fields to include in the response. Currently the only supported value is `step_details.tool_calls[*].file_search.results[*].content` to fetch the file search result content.

See the [file search tool documentation](/docs/assistants/tools/file-search#customizing-file-search-settings) for more information.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L1253-L1305">get_run_step</a>(...) -> RunStepObject</code></summary>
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

client.assistants.get_run_step(
    thread_id="thread_id",
    run_id="run_id",
    step_id="step_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**thread_id:** `str` — The ID of the thread to which the run and run step belongs.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `str` — The ID of the run to which the run step belongs.
    
</dd>
</dl>

<dl>
<dd>

**step_id:** `str` — The ID of the run step to retrieve.
    
</dd>
</dl>

<dl>
<dd>

**include_array:** `typing.Optional[typing.Union[GetRunStepRequestIncludeItem, typing.Sequence[GetRunStepRequestIncludeItem]]]` 

A list of additional fields to include in the response. Currently the only supported value is `step_details.tool_calls[*].file_search.results[*].content` to fetch the file search result content.

See the [file search tool documentation](/docs/assistants/tools/file-search#customizing-file-search-settings) for more information.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assistants.<a href="src/fern/assistants/client.py#L1307-L1357">submit_tool_ouputs_to_run</a>(...) -> RunObject</code></summary>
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
from fern.assistants import SubmitToolOutputsRunRequestToolOutputsItem

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assistants.submit_tool_ouputs_to_run(
    thread_id="thread_id",
    run_id="run_id",
    tool_outputs=[
        SubmitToolOutputsRunRequestToolOutputsItem()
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

**thread_id:** `str` — The ID of the [thread](/docs/api-reference/threads) to which this run belongs.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `str` — The ID of the run that requires the tool output submission.
    
</dd>
</dl>

<dl>
<dd>

**tool_outputs:** `typing.List[SubmitToolOutputsRunRequestToolOutputsItem]` — A list of tools for which the outputs are being submitted.
    
</dd>
</dl>

<dl>
<dd>

**stream:** `typing.Optional[bool]` — If `true`, returns a stream of events that happen during the Run as server-sent events, terminating when the Run enters a terminal state with a `data: [DONE]` message.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Audio
<details><summary><code>client.audio.<a href="src/fern/audio/client.py#L40-L84">create_speech</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.audio.create_speech(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model:** `CreateSpeechRequestModel` — One of the available [TTS models](/docs/models#tts): `tts-1` or `tts-1-hd`
    
</dd>
</dl>

<dl>
<dd>

**input:** `str` — The text to generate audio for. The maximum length is 4096 characters.
    
</dd>
</dl>

<dl>
<dd>

**voice:** `CreateSpeechRequestVoice` — The voice to use when generating the audio. Supported voices are `alloy`, `ash`, `coral`, `echo`, `fable`, `onyx`, `nova`, `sage` and `shimmer`. Previews of the voices are available in the [Text to speech guide](/docs/guides/text-to-speech#voice-options).
    
</dd>
</dl>

<dl>
<dd>

**response_format:** `typing.Optional[CreateSpeechRequestResponseFormat]` — The format to audio in. Supported formats are `mp3`, `opus`, `aac`, `flac`, `wav`, and `pcm`.
    
</dd>
</dl>

<dl>
<dd>

**speed:** `typing.Optional[float]` — The speed of the generated audio. Select a value from `0.25` to `4.0`. `1.0` is the default.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.audio.<a href="src/fern/audio/client.py#L86-L152">create_transcription</a>(...) -> CreateTranscriptionResponse</code></summary>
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

client.audio.create_transcription(
    file="example_file",
    model="whisper-1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**file:** `core.File` — The audio file object (not file name) to transcribe, in one of these formats: flac, mp3, mp4, mpeg, mpga, m4a, ogg, wav, or webm.
    
</dd>
</dl>

<dl>
<dd>

**model:** `CreateTranscriptionRequestModel` — ID of the model to use. Only `whisper-1` (which is powered by our open source Whisper V2 model) is currently available.
    
</dd>
</dl>

<dl>
<dd>

**language:** `typing.Optional[str]` — The language of the input audio. Supplying the input language in [ISO-639-1](https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes) (e.g. `en`) format will improve accuracy and latency.
    
</dd>
</dl>

<dl>
<dd>

**prompt:** `typing.Optional[str]` — An optional text to guide the model's style or continue a previous audio segment. The [prompt](/docs/guides/speech-to-text#prompting) should match the audio language.
    
</dd>
</dl>

<dl>
<dd>

**response_format:** `typing.Optional[AudioResponseFormat]` 
    
</dd>
</dl>

<dl>
<dd>

**temperature:** `typing.Optional[float]` — The sampling temperature, between 0 and 1. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic. If set to 0, the model will use [log probability](https://en.wikipedia.org/wiki/Log_probability) to automatically increase the temperature until certain thresholds are hit.
    
</dd>
</dl>

<dl>
<dd>

**timestamp_granularities_array:** `typing.Optional[typing.List[CreateTranscriptionRequestTimestampGranularitiesItem]]` — The timestamp granularities to populate for this transcription. `response_format` must be set `verbose_json` to use timestamp granularities. Either or both of these options are supported: `word`, or `segment`. Note: There is no additional latency for segment timestamps, but generating word timestamps incurs additional latency.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.audio.<a href="src/fern/audio/client.py#L154-L208">create_translation</a>(...) -> CreateTranslationResponse</code></summary>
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

client.audio.create_translation(
    file="example_file",
    model="whisper-1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**file:** `core.File` — The audio file object (not file name) translate, in one of these formats: flac, mp3, mp4, mpeg, mpga, m4a, ogg, wav, or webm.
    
</dd>
</dl>

<dl>
<dd>

**model:** `CreateTranslationRequestModel` — ID of the model to use. Only `whisper-1` (which is powered by our open source Whisper V2 model) is currently available.
    
</dd>
</dl>

<dl>
<dd>

**prompt:** `typing.Optional[str]` — An optional text to guide the model's style or continue a previous audio segment. The [prompt](/docs/guides/speech-to-text#prompting) should be in English.
    
</dd>
</dl>

<dl>
<dd>

**response_format:** `typing.Optional[AudioResponseFormat]` 
    
</dd>
</dl>

<dl>
<dd>

**temperature:** `typing.Optional[float]` — The sampling temperature, between 0 and 1. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic. If set to 0, the model will use [log probability](https://en.wikipedia.org/wiki/Log_probability) to automatically increase the temperature until certain thresholds are hit.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Batch
<details><summary><code>client.batch.<a href="src/fern/batch/client.py#L33-L67">list_batches</a>(...) -> ListBatchesResponse</code></summary>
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

client.batch.list_batches()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.batch.<a href="src/fern/batch/client.py#L69-L129">create_batch</a>(...) -> Batch</code></summary>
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
from fern.batch import CreateBatchRequestEndpoint, CreateBatchRequestCompletionWindow

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.batch.create_batch(
    input_file_id="input_file_id",
    endpoint=CreateBatchRequestEndpoint.V1CHAT_COMPLETIONS,
    completion_window=CreateBatchRequestCompletionWindow.TWENTY_FOUR_H,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input_file_id:** `str` 

The ID of an uploaded file that contains requests for the new batch.

See [upload file](/docs/api-reference/files/create) for how to upload a file.

Your input file must be formatted as a [JSONL file](/docs/api-reference/batch/request-input), and must be uploaded with the purpose `batch`. The file can contain up to 50,000 requests, and can be up to 200 MB in size.
    
</dd>
</dl>

<dl>
<dd>

**endpoint:** `CreateBatchRequestEndpoint` — The endpoint to be used for all requests in the batch. Currently `/v1/chat/completions`, `/v1/embeddings`, and `/v1/completions` are supported. Note that `/v1/embeddings` batches are also restricted to a maximum of 50,000 embedding inputs across all requests in the batch.
    
</dd>
</dl>

<dl>
<dd>

**completion_window:** `CreateBatchRequestCompletionWindow` — The time frame within which the batch should be processed. Currently only `24h` is supported.
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[Metadata]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.batch.<a href="src/fern/batch/client.py#L131-L158">retrieve_batch</a>(...) -> Batch</code></summary>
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

client.batch.retrieve_batch(
    batch_id="batch_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**batch_id:** `str` — The ID of the batch to retrieve.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.batch.<a href="src/fern/batch/client.py#L160-L187">cancel_batch</a>(...) -> Batch</code></summary>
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

client.batch.cancel_batch(
    batch_id="batch_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**batch_id:** `str` — The ID of the batch to cancel.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Chat
<details><summary><code>client.chat.<a href="src/fern/chat/client.py#L43-L259">create_chat_completion</a>(...) -> CreateChatCompletionResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ChatCompletionRequestMessage_Developer
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.chat.create_chat_completion(
    messages=[
        ChatCompletionRequestMessage_Developer(
            content="content",
        )
    ],
    model="o3-mini",
)

```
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

**model:** `CreateChatCompletionRequestModel` — ID of the model to use. See the [model endpoint compatibility](/docs/models#model-endpoint-compatibility) table for details on which models work with the Chat API.
    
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

**reasoning_effort:** `typing.Optional[ReasoningEffort]` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[Metadata]` 
    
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

**top_logprobs:** `typing.Optional[int]` 

An integer between 0 and 20 specifying the number of most likely tokens to
return at each token position, each with an associated log probability.
`logprobs` must be set to `true` if this parameter is used.
    
</dd>
</dl>

<dl>
<dd>

**max_completion_tokens:** `typing.Optional[int]` — An upper bound for the number of tokens that can be generated for a completion, including visible output tokens and [reasoning tokens](/docs/guides/reasoning).
    
</dd>
</dl>

<dl>
<dd>

**n:** `typing.Optional[int]` — How many chat completion choices to generate for each input message. Note that you will be charged based on the number of generated tokens across all of the choices. Keep `n` as `1` to minimize costs.
    
</dd>
</dl>

<dl>
<dd>

**modalities:** `typing.Optional[ChatCompletionModalities]` 
    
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

**audio:** `typing.Optional[CreateChatCompletionRequestAudio]` 

Parameters for audio output. Required when audio output is requested with
`modalities: ["audio"]`. [Learn more](/docs/guides/audio).
    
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

**response_format:** `typing.Optional[CreateChatCompletionRequestResponseFormat]` 

An object specifying the format that the model must output.

Setting to `{ "type": "json_schema", "json_schema": {...} }` enables
Structured Outputs which ensures the model will match your supplied JSON
schema. Learn more in the [Structured Outputs
guide](/docs/guides/structured-outputs).

Setting to `{ "type": "json_object" }` enables JSON mode, which ensures
the message the model generates is valid JSON.

**Important:** when using JSON mode, you **must** also instruct the model
to produce JSON yourself via a system or user message. Without this, the
model may generate an unending stream of whitespace until the generation
reaches the token limit, resulting in a long-running and seemingly "stuck"
request. Also note that the message content may be partially cut off if
`finish_reason="length"`, which indicates the generation exceeded
`max_tokens` or the conversation exceeded the max context length.
    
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

**service_tier:** `typing.Optional[CreateChatCompletionRequestServiceTier]` 

Specifies the latency tier to use for processing the request. This parameter is relevant for customers subscribed to the scale tier service:
  - If set to 'auto', and the Project is Scale tier enabled, the system will utilize scale tier credits until they are exhausted.
  - If set to 'auto', and the Project is not Scale tier enabled, the request will be processed using the default service tier with a lower uptime SLA and no latency guarantee.
  - If set to 'default', the request will be processed using the default service tier with a lower uptime SLA and no latency guarantee.
  - When not set, the default behavior is 'auto'.
    
</dd>
</dl>

<dl>
<dd>

**stop:** `typing.Optional[CreateChatCompletionRequestStop]` — Up to 4 sequences where the API will stop generating further tokens.
    
</dd>
</dl>

<dl>
<dd>

**stream:** `typing.Optional[bool]` — If set, partial message deltas will be sent, like in ChatGPT. Tokens will be sent as data-only [server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events#Event_stream_format) as they become available, with the stream terminated by a `data: [DONE]` message. [Example Python code](https://cookbook.openai.com/examples/how_to_stream_completions).
    
</dd>
</dl>

<dl>
<dd>

**stream_options:** `typing.Optional[ChatCompletionStreamOptions]` 
    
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

## Completions
<details><summary><code>client.completions.<a href="src/fern/completions/client.py#L33-L181">create_completion</a>(...) -> CreateCompletionResponse</code></summary>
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

client.completions.create_completion(
    model="gpt-3.5-turbo-instruct",
    prompt="This is a test.",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model:** `CreateCompletionRequestModel` — ID of the model to use. You can use the [List models](/docs/api-reference/models/list) API to see all of your available models, or see our [Model overview](/docs/models) for descriptions of them.
    
</dd>
</dl>

<dl>
<dd>

**prompt:** `typing.Optional[CreateCompletionRequestPrompt]` 

The prompt(s) to generate completions for, encoded as a string, array of strings, array of tokens, or array of token arrays.

Note that <|endoftext|> is the document separator that the model sees during training, so if a prompt is not specified the model will generate as if from the beginning of a new document.
    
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

**stop:** `typing.Optional[CreateCompletionRequestStop]` — Up to 4 sequences where the API will stop generating further tokens. The returned text will not contain the stop sequence.
    
</dd>
</dl>

<dl>
<dd>

**stream:** `typing.Optional[bool]` — Whether to stream back partial progress. If set, tokens will be sent as data-only [server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events#Event_stream_format) as they become available, with the stream terminated by a `data: [DONE]` message. [Example Python code](https://cookbook.openai.com/examples/how_to_stream_completions).
    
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

## Embeddings
<details><summary><code>client.embeddings.<a href="src/fern/embeddings/client.py#L32-L88">create_embedding</a>(...) -> CreateEmbeddingResponse</code></summary>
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

client.embeddings.create_embedding(
    input="This is a test.",
    model="text-embedding-ada-002",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `CreateEmbeddingRequestInput` — Input text to embed, encoded as a string or array of tokens. To embed multiple inputs in a single request, pass an array of strings or array of token arrays. The input must not exceed the max input tokens for the model (8192 tokens for `text-embedding-ada-002`), cannot be an empty string, and any array must be 2048 dimensions or less. [Example Python code](https://cookbook.openai.com/examples/how_to_count_tokens_with_tiktoken) for counting tokens. Some models may also impose a limit on total number of tokens summed across inputs.
    
</dd>
</dl>

<dl>
<dd>

**model:** `CreateEmbeddingRequestModel` — ID of the model to use. You can use the [List models](/docs/api-reference/models/list) API to see all of your available models, or see our [Model overview](/docs/models) for descriptions of them.
    
</dd>
</dl>

<dl>
<dd>

**encoding_format:** `typing.Optional[CreateEmbeddingRequestEncodingFormat]` — The format to return the embeddings in. Can be either `float` or [`base64`](https://pypi.org/project/pybase64/).
    
</dd>
</dl>

<dl>
<dd>

**dimensions:** `typing.Optional[int]` — The number of dimensions the resulting output embeddings should have. Only supported in `text-embedding-3` and later models.
    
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

## Files
<details><summary><code>client.files.<a href="src/fern/files/client.py#L34-L78">list_files</a>(...) -> ListFilesResponse</code></summary>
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

client.files.list_files()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**purpose:** `typing.Optional[str]` — Only return files with the given purpose.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 10,000, and the default is 10,000.
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[ListFilesRequestOrder]` — Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.files.<a href="src/fern/files/client.py#L80-L120">create_file</a>(...) -> OpenAiFile</code></summary>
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
from fern.files import CreateFileRequestPurpose

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.files.create_file(
    file="example_file",
    purpose=CreateFileRequestPurpose.ASSISTANTS,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**file:** `core.File` — The File object (not file name) to be uploaded.
    
</dd>
</dl>

<dl>
<dd>

**purpose:** `CreateFileRequestPurpose` 

The intended purpose of the uploaded file.

Use "assistants" for [Assistants](/docs/api-reference/assistants) and [Message](/docs/api-reference/messages) files, "vision" for Assistants image file inputs, "batch" for [Batch API](/docs/guides/batch), and "fine-tune" for [Fine-tuning](/docs/api-reference/fine-tuning).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.files.<a href="src/fern/files/client.py#L122-L149">retrieve_file</a>(...) -> OpenAiFile</code></summary>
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

client.files.retrieve_file(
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

**file_id:** `str` — The ID of the file to use for this request.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.files.<a href="src/fern/files/client.py#L151-L180">delete_file</a>(...) -> DeleteFileResponse</code></summary>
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

client.files.delete_file(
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

**file_id:** `str` — The ID of the file to use for this request.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.files.<a href="src/fern/files/client.py#L182-L209">download_file</a>(...) -> str</code></summary>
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

client.files.download_file(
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

**file_id:** `str` — The ID of the file to use for this request.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Fine-tuning
<details><summary><code>client.fine_tuning.<a href="src/fern/fine_tuning/client.py#L35-L71">list_paginated_fine_tuning_jobs</a>(...) -> ListPaginatedFineTuningJobsResponse</code></summary>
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

client.fine_tuning.list_paginated_fine_tuning_jobs()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**after:** `typing.Optional[str]` — Identifier for the last job from the previous pagination request.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Number of fine-tuning jobs to retrieve.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.fine_tuning.<a href="src/fern/fine_tuning/client.py#L73-L159">create_fine_tuning_job</a>(...) -> FineTuningJob</code></summary>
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

client.fine_tuning.create_fine_tuning_job(
    model="babbage-002",
    training_file="file-abc123",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model:** `CreateFineTuningJobRequestModel` 

The name of the model to fine-tune. You can select one of the
[supported models](/docs/guides/fine-tuning#which-models-can-be-fine-tuned).
    
</dd>
</dl>

<dl>
<dd>

**training_file:** `str` 

The ID of an uploaded file that contains training data.

See [upload file](/docs/api-reference/files/create) for how to upload a file.

Your dataset must be formatted as a JSONL file. Additionally, you must upload your file with the purpose `fine-tune`.

The contents of the file should differ depending on if the model uses the [chat](/docs/api-reference/fine-tuning/chat-input), [completions](/docs/api-reference/fine-tuning/completions-input) format, or if the fine-tuning method uses the [preference](/docs/api-reference/fine-tuning/preference-input) format.

See the [fine-tuning guide](/docs/guides/fine-tuning) for more details.
    
</dd>
</dl>

<dl>
<dd>

**suffix:** `typing.Optional[str]` 

A string of up to 64 characters that will be added to your fine-tuned model name.

For example, a `suffix` of "custom-model-name" would produce a model name like `ft:gpt-4o-mini:openai:custom-model-name:7p4lURel`.
    
</dd>
</dl>

<dl>
<dd>

**validation_file:** `typing.Optional[str]` 

The ID of an uploaded file that contains validation data.

If you provide this file, the data is used to generate validation
metrics periodically during fine-tuning. These metrics can be viewed in
the fine-tuning results file.
The same data should not be present in both train and validation files.

Your dataset must be formatted as a JSONL file. You must upload your file with the purpose `fine-tune`.

See the [fine-tuning guide](/docs/guides/fine-tuning) for more details.
    
</dd>
</dl>

<dl>
<dd>

**integrations:** `typing.Optional[typing.List[CreateFineTuningJobRequestIntegrationsItem]]` — A list of integrations to enable for your fine-tuning job.
    
</dd>
</dl>

<dl>
<dd>

**seed:** `typing.Optional[int]` 

The seed controls the reproducibility of the job. Passing in the same seed and job parameters should produce the same results, but may differ in rare cases.
If a seed is not specified, one will be generated for you.
    
</dd>
</dl>

<dl>
<dd>

**method:** `typing.Optional[FineTuneMethod]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.fine_tuning.<a href="src/fern/fine_tuning/client.py#L161-L190">retrieve_fine_tuning_job</a>(...) -> FineTuningJob</code></summary>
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

client.fine_tuning.retrieve_fine_tuning_job(
    fine_tuning_job_id="ft-AF1WoRqd3aJAHsqc9NY7iL8F",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**fine_tuning_job_id:** `str` — The ID of the fine-tuning job.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.fine_tuning.<a href="src/fern/fine_tuning/client.py#L192-L221">cancel_fine_tuning_job</a>(...) -> FineTuningJob</code></summary>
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

client.fine_tuning.cancel_fine_tuning_job(
    fine_tuning_job_id="ft-AF1WoRqd3aJAHsqc9NY7iL8F",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**fine_tuning_job_id:** `str` — The ID of the fine-tuning job to cancel.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.fine_tuning.<a href="src/fern/fine_tuning/client.py#L223-L265">list_fine_tuning_job_checkpoints</a>(...) -> ListFineTuningJobCheckpointsResponse</code></summary>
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

client.fine_tuning.list_fine_tuning_job_checkpoints(
    fine_tuning_job_id="ft-AF1WoRqd3aJAHsqc9NY7iL8F",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**fine_tuning_job_id:** `str` — The ID of the fine-tuning job to get checkpoints for.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — Identifier for the last checkpoint ID from the previous pagination request.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Number of checkpoints to retrieve.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.fine_tuning.<a href="src/fern/fine_tuning/client.py#L267-L309">list_fine_tuning_events</a>(...) -> ListFineTuningJobEventsResponse</code></summary>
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

client.fine_tuning.list_fine_tuning_events(
    fine_tuning_job_id="ft-AF1WoRqd3aJAHsqc9NY7iL8F",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**fine_tuning_job_id:** `str` — The ID of the fine-tuning job to get events for.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — Identifier for the last event from the previous pagination request.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Number of events to retrieve.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Images
<details><summary><code>client.images.<a href="src/fern/images/client.py#L41-L111">create_image_edit</a>(...) -> ImagesResponse</code></summary>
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

client.images.create_image_edit(
    image="example_image",
    mask="example_mask",
    prompt="prompt",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**image:** `core.File` — The image to edit. Must be a valid PNG file, less than 4MB, and square. If mask is not provided, image must have transparency, which will be used as the mask.
    
</dd>
</dl>

<dl>
<dd>

**prompt:** `str` — A text description of the desired image(s). The maximum length is 1000 characters.
    
</dd>
</dl>

<dl>
<dd>

**mask:** `typing.Optional[core.File]` — An additional image whose fully transparent areas (e.g. where alpha is zero) indicate where `image` should be edited. Must be a valid PNG file, less than 4MB, and have the same dimensions as `image`.
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[CreateImageEditRequestModel]` — The model to use for image generation. Only `dall-e-2` is supported at this time.
    
</dd>
</dl>

<dl>
<dd>

**n:** `typing.Optional[int]` — The number of images to generate. Must be between 1 and 10.
    
</dd>
</dl>

<dl>
<dd>

**size:** `typing.Optional[CreateImageEditRequestSize]` — The size of the generated images. Must be one of `256x256`, `512x512`, or `1024x1024`.
    
</dd>
</dl>

<dl>
<dd>

**response_format:** `typing.Optional[CreateImageEditRequestResponseFormat]` — The format in which the generated images are returned. Must be one of `url` or `b64_json`. URLs are only valid for 60 minutes after the image has been generated.
    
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

<details><summary><code>client.images.<a href="src/fern/images/client.py#L113-L183">create_image</a>(...) -> ImagesResponse</code></summary>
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

client.images.create_image(
    prompt="A cute baby sea otter",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**prompt:** `str` — A text description of the desired image(s). The maximum length is 1000 characters for `dall-e-2` and 4000 characters for `dall-e-3`.
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[CreateImageRequestModel]` — The model to use for image generation.
    
</dd>
</dl>

<dl>
<dd>

**n:** `typing.Optional[int]` — The number of images to generate. Must be between 1 and 10. For `dall-e-3`, only `n=1` is supported.
    
</dd>
</dl>

<dl>
<dd>

**quality:** `typing.Optional[CreateImageRequestQuality]` — The quality of the image that will be generated. `hd` creates images with finer details and greater consistency across the image. This param is only supported for `dall-e-3`.
    
</dd>
</dl>

<dl>
<dd>

**response_format:** `typing.Optional[CreateImageRequestResponseFormat]` — The format in which the generated images are returned. Must be one of `url` or `b64_json`. URLs are only valid for 60 minutes after the image has been generated.
    
</dd>
</dl>

<dl>
<dd>

**size:** `typing.Optional[CreateImageRequestSize]` — The size of the generated images. Must be one of `256x256`, `512x512`, or `1024x1024` for `dall-e-2`. Must be one of `1024x1024`, `1792x1024`, or `1024x1792` for `dall-e-3` models.
    
</dd>
</dl>

<dl>
<dd>

**style:** `typing.Optional[CreateImageRequestStyle]` — The style of the generated images. Must be one of `vivid` or `natural`. Vivid causes the model to lean towards generating hyper-real and dramatic images. Natural causes the model to produce more natural, less hyper-real looking images. This param is only supported for `dall-e-3`.
    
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

<details><summary><code>client.images.<a href="src/fern/images/client.py#L185-L243">create_image_variation</a>(...) -> ImagesResponse</code></summary>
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

client.images.create_image_variation(
    image="example_image",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**image:** `core.File` — The image to use as the basis for the variation(s). Must be a valid PNG file, less than 4MB, and square.
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[CreateImageVariationRequestModel]` — The model to use for image generation. Only `dall-e-2` is supported at this time.
    
</dd>
</dl>

<dl>
<dd>

**n:** `typing.Optional[int]` — The number of images to generate. Must be between 1 and 10. For `dall-e-3`, only `n=1` is supported.
    
</dd>
</dl>

<dl>
<dd>

**response_format:** `typing.Optional[CreateImageVariationRequestResponseFormat]` — The format in which the generated images are returned. Must be one of `url` or `b64_json`. URLs are only valid for 60 minutes after the image has been generated.
    
</dd>
</dl>

<dl>
<dd>

**size:** `typing.Optional[CreateImageVariationRequestSize]` — The size of the generated images. Must be one of `256x256`, `512x512`, or `1024x1024`.
    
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

## Models
<details><summary><code>client.models.<a href="src/fern/models/client.py#L28-L50">list_models</a>() -> ListModelsResponse</code></summary>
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

client.models.list_models()

```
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

<details><summary><code>client.models.<a href="src/fern/models/client.py#L52-L79">retrieve_model</a>(...) -> Model</code></summary>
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

client.models.retrieve_model(
    model="gpt-4o-mini",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model:** `str` — The ID of the model to use for this request
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.models.<a href="src/fern/models/client.py#L81-L110">delete_model</a>(...) -> DeleteModelResponse</code></summary>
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

client.models.delete_model(
    model="ft:gpt-4o-mini:acemeco:suffix:abc123",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model:** `str` — The model to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Moderations
<details><summary><code>client.moderations.<a href="src/fern/moderations/client.py#L31-L70">create_moderation</a>(...) -> CreateModerationResponse</code></summary>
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

client.moderations.create_moderation(
    input="I want to kill them.",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `CreateModerationRequestInput` 

Input (or inputs) to classify. Can be a single string, an array of strings, or
an array of multi-modal input objects similar to other models.
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[CreateModerationRequestModel]` 

The content moderation model you would like to use. Learn more in
[the moderation guide](/docs/guides/moderation), and learn about
available models [here](/docs/models#moderation).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Audit Logs
<details><summary><code>client.audit_logs.<a href="src/fern/audit_logs/client.py#L28-L101">list_audit_logs</a>(...) -> ListAuditLogsResponse</code></summary>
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

client.audit_logs.list_audit_logs()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**effective_at:** `typing.Optional[ListAuditLogsRequestEffectiveAt]` — Return only events whose `effective_at` (Unix seconds) is in this range.
    
</dd>
</dl>

<dl>
<dd>

**project_ids_array:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only events for these projects.
    
</dd>
</dl>

<dl>
<dd>

**event_types_array:** `typing.Optional[typing.Union[AuditLogEventType, typing.Sequence[AuditLogEventType]]]` — Return only events with a `type` in one of these values. For example, `project.created`. For all options, see the documentation for the [audit log object](/docs/api-reference/audit-logs/object).
    
</dd>
</dl>

<dl>
<dd>

**actor_ids_array:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only events performed by these actors. Can be a user ID, a service account ID, or an api key tracking ID.
    
</dd>
</dl>

<dl>
<dd>

**actor_emails_array:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only events performed by users with these emails.
    
</dd>
</dl>

<dl>
<dd>

**resource_ids_array:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only events performed on these targets. For example, a project ID updated.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Usage
<details><summary><code>client.usage.<a href="src/fern/usage/client.py#L46-L113">costs</a>(...) -> UsageResponse</code></summary>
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

client.usage.costs(
    start_time=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_time:** `int` — Start time (Unix seconds) of the query time range, inclusive.
    
</dd>
</dl>

<dl>
<dd>

**end_time:** `typing.Optional[int]` — End time (Unix seconds) of the query time range, exclusive.
    
</dd>
</dl>

<dl>
<dd>

**bucket_width:** `typing.Optional[UsageCostsRequestBucketWidth]` — Width of each time bucket in response. Currently only `1d` is supported, default to `1d`.
    
</dd>
</dl>

<dl>
<dd>

**project_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only costs for these projects.
    
</dd>
</dl>

<dl>
<dd>

**group_by:** `typing.Optional[typing.Union[UsageCostsRequestGroupByItem, typing.Sequence[UsageCostsRequestGroupByItem]]]` — Group the costs by the specified fields. Support fields include `project_id`, `line_item` and any combination of them.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of buckets to be returned. Limit can range between 1 and 180, and the default is 7.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[str]` — A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.usage.<a href="src/fern/usage/client.py#L115-L200">audio_speeches</a>(...) -> UsageResponse</code></summary>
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

client.usage.audio_speeches(
    start_time=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_time:** `int` — Start time (Unix seconds) of the query time range, inclusive.
    
</dd>
</dl>

<dl>
<dd>

**end_time:** `typing.Optional[int]` — End time (Unix seconds) of the query time range, exclusive.
    
</dd>
</dl>

<dl>
<dd>

**bucket_width:** `typing.Optional[UsageAudioSpeechesRequestBucketWidth]` — Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.
    
</dd>
</dl>

<dl>
<dd>

**project_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these projects.
    
</dd>
</dl>

<dl>
<dd>

**user_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these users.
    
</dd>
</dl>

<dl>
<dd>

**api_key_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these API keys.
    
</dd>
</dl>

<dl>
<dd>

**models:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these models.
    
</dd>
</dl>

<dl>
<dd>

**group_by:** `typing.Optional[typing.Union[UsageAudioSpeechesRequestGroupByItem, typing.Sequence[UsageAudioSpeechesRequestGroupByItem]]]` — Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model` or any combination of them.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 

Specifies the number of buckets to return.
- `bucket_width=1d`: default: 7, max: 31
- `bucket_width=1h`: default: 24, max: 168
- `bucket_width=1m`: default: 60, max: 1440
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[str]` — A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.usage.<a href="src/fern/usage/client.py#L202-L289">audio_transcriptions</a>(...) -> UsageResponse</code></summary>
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

client.usage.audio_transcriptions(
    start_time=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_time:** `int` — Start time (Unix seconds) of the query time range, inclusive.
    
</dd>
</dl>

<dl>
<dd>

**end_time:** `typing.Optional[int]` — End time (Unix seconds) of the query time range, exclusive.
    
</dd>
</dl>

<dl>
<dd>

**bucket_width:** `typing.Optional[UsageAudioTranscriptionsRequestBucketWidth]` — Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.
    
</dd>
</dl>

<dl>
<dd>

**project_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these projects.
    
</dd>
</dl>

<dl>
<dd>

**user_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these users.
    
</dd>
</dl>

<dl>
<dd>

**api_key_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these API keys.
    
</dd>
</dl>

<dl>
<dd>

**models:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these models.
    
</dd>
</dl>

<dl>
<dd>

**group_by:** `typing.Optional[typing.Union[UsageAudioTranscriptionsRequestGroupByItem, typing.Sequence[UsageAudioTranscriptionsRequestGroupByItem]]]` — Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model` or any combination of them.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 

Specifies the number of buckets to return.
- `bucket_width=1d`: default: 7, max: 31
- `bucket_width=1h`: default: 24, max: 168
- `bucket_width=1m`: default: 60, max: 1440
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[str]` — A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.usage.<a href="src/fern/usage/client.py#L291-L364">code_interpreter_sessions</a>(...) -> UsageResponse</code></summary>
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

client.usage.code_interpreter_sessions(
    start_time=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_time:** `int` — Start time (Unix seconds) of the query time range, inclusive.
    
</dd>
</dl>

<dl>
<dd>

**end_time:** `typing.Optional[int]` — End time (Unix seconds) of the query time range, exclusive.
    
</dd>
</dl>

<dl>
<dd>

**bucket_width:** `typing.Optional[UsageCodeInterpreterSessionsRequestBucketWidth]` — Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.
    
</dd>
</dl>

<dl>
<dd>

**project_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these projects.
    
</dd>
</dl>

<dl>
<dd>

**group_by:** `typing.Optional[typing.Union[UsageCodeInterpreterSessionsRequestGroupByItem, typing.Sequence[UsageCodeInterpreterSessionsRequestGroupByItem]]]` — Group the usage data by the specified fields. Support fields include `project_id`.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 

Specifies the number of buckets to return.
- `bucket_width=1d`: default: 7, max: 31
- `bucket_width=1h`: default: 24, max: 168
- `bucket_width=1m`: default: 60, max: 1440
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[str]` — A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.usage.<a href="src/fern/usage/client.py#L366-L456">completions</a>(...) -> UsageResponse</code></summary>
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

client.usage.completions(
    start_time=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_time:** `int` — Start time (Unix seconds) of the query time range, inclusive.
    
</dd>
</dl>

<dl>
<dd>

**end_time:** `typing.Optional[int]` — End time (Unix seconds) of the query time range, exclusive.
    
</dd>
</dl>

<dl>
<dd>

**bucket_width:** `typing.Optional[UsageCompletionsRequestBucketWidth]` — Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.
    
</dd>
</dl>

<dl>
<dd>

**project_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these projects.
    
</dd>
</dl>

<dl>
<dd>

**user_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these users.
    
</dd>
</dl>

<dl>
<dd>

**api_key_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these API keys.
    
</dd>
</dl>

<dl>
<dd>

**models:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these models.
    
</dd>
</dl>

<dl>
<dd>

**batch:** `typing.Optional[bool]` — If `true`, return batch jobs only. If `false`, return non-batch jobs only. By default, return both.
    
</dd>
</dl>

<dl>
<dd>

**group_by:** `typing.Optional[typing.Union[UsageCompletionsRequestGroupByItem, typing.Sequence[UsageCompletionsRequestGroupByItem]]]` — Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model`, `batch` or any combination of them.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 

Specifies the number of buckets to return.
- `bucket_width=1d`: default: 7, max: 31
- `bucket_width=1h`: default: 24, max: 168
- `bucket_width=1m`: default: 60, max: 1440
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[str]` — A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.usage.<a href="src/fern/usage/client.py#L458-L543">embeddings</a>(...) -> UsageResponse</code></summary>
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

client.usage.embeddings(
    start_time=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_time:** `int` — Start time (Unix seconds) of the query time range, inclusive.
    
</dd>
</dl>

<dl>
<dd>

**end_time:** `typing.Optional[int]` — End time (Unix seconds) of the query time range, exclusive.
    
</dd>
</dl>

<dl>
<dd>

**bucket_width:** `typing.Optional[UsageEmbeddingsRequestBucketWidth]` — Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.
    
</dd>
</dl>

<dl>
<dd>

**project_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these projects.
    
</dd>
</dl>

<dl>
<dd>

**user_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these users.
    
</dd>
</dl>

<dl>
<dd>

**api_key_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these API keys.
    
</dd>
</dl>

<dl>
<dd>

**models:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these models.
    
</dd>
</dl>

<dl>
<dd>

**group_by:** `typing.Optional[typing.Union[UsageEmbeddingsRequestGroupByItem, typing.Sequence[UsageEmbeddingsRequestGroupByItem]]]` — Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model` or any combination of them.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 

Specifies the number of buckets to return.
- `bucket_width=1d`: default: 7, max: 31
- `bucket_width=1h`: default: 24, max: 168
- `bucket_width=1m`: default: 60, max: 1440
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[str]` — A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.usage.<a href="src/fern/usage/client.py#L545-L644">images</a>(...) -> UsageResponse</code></summary>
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

client.usage.images(
    start_time=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_time:** `int` — Start time (Unix seconds) of the query time range, inclusive.
    
</dd>
</dl>

<dl>
<dd>

**end_time:** `typing.Optional[int]` — End time (Unix seconds) of the query time range, exclusive.
    
</dd>
</dl>

<dl>
<dd>

**bucket_width:** `typing.Optional[UsageImagesRequestBucketWidth]` — Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.
    
</dd>
</dl>

<dl>
<dd>

**sources:** `typing.Optional[typing.Union[UsageImagesRequestSourcesItem, typing.Sequence[UsageImagesRequestSourcesItem]]]` — Return only usages for these sources. Possible values are `image.generation`, `image.edit`, `image.variation` or any combination of them.
    
</dd>
</dl>

<dl>
<dd>

**sizes:** `typing.Optional[typing.Union[UsageImagesRequestSizesItem, typing.Sequence[UsageImagesRequestSizesItem]]]` — Return only usages for these image sizes. Possible values are `256x256`, `512x512`, `1024x1024`, `1792x1792`, `1024x1792` or any combination of them.
    
</dd>
</dl>

<dl>
<dd>

**project_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these projects.
    
</dd>
</dl>

<dl>
<dd>

**user_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these users.
    
</dd>
</dl>

<dl>
<dd>

**api_key_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these API keys.
    
</dd>
</dl>

<dl>
<dd>

**models:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these models.
    
</dd>
</dl>

<dl>
<dd>

**group_by:** `typing.Optional[typing.Union[UsageImagesRequestGroupByItem, typing.Sequence[UsageImagesRequestGroupByItem]]]` — Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model`, `size`, `source` or any combination of them.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 

Specifies the number of buckets to return.
- `bucket_width=1d`: default: 7, max: 31
- `bucket_width=1h`: default: 24, max: 168
- `bucket_width=1m`: default: 60, max: 1440
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[str]` — A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.usage.<a href="src/fern/usage/client.py#L646-L731">moderations</a>(...) -> UsageResponse</code></summary>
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

client.usage.moderations(
    start_time=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_time:** `int` — Start time (Unix seconds) of the query time range, inclusive.
    
</dd>
</dl>

<dl>
<dd>

**end_time:** `typing.Optional[int]` — End time (Unix seconds) of the query time range, exclusive.
    
</dd>
</dl>

<dl>
<dd>

**bucket_width:** `typing.Optional[UsageModerationsRequestBucketWidth]` — Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.
    
</dd>
</dl>

<dl>
<dd>

**project_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these projects.
    
</dd>
</dl>

<dl>
<dd>

**user_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these users.
    
</dd>
</dl>

<dl>
<dd>

**api_key_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these API keys.
    
</dd>
</dl>

<dl>
<dd>

**models:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these models.
    
</dd>
</dl>

<dl>
<dd>

**group_by:** `typing.Optional[typing.Union[UsageModerationsRequestGroupByItem, typing.Sequence[UsageModerationsRequestGroupByItem]]]` — Group the usage data by the specified fields. Support fields include `project_id`, `user_id`, `api_key_id`, `model` or any combination of them.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 

Specifies the number of buckets to return.
- `bucket_width=1d`: default: 7, max: 31
- `bucket_width=1h`: default: 24, max: 168
- `bucket_width=1m`: default: 60, max: 1440
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[str]` — A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.usage.<a href="src/fern/usage/client.py#L733-L803">vector_stores</a>(...) -> UsageResponse</code></summary>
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

client.usage.vector_stores(
    start_time=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_time:** `int` — Start time (Unix seconds) of the query time range, inclusive.
    
</dd>
</dl>

<dl>
<dd>

**end_time:** `typing.Optional[int]` — End time (Unix seconds) of the query time range, exclusive.
    
</dd>
</dl>

<dl>
<dd>

**bucket_width:** `typing.Optional[UsageVectorStoresRequestBucketWidth]` — Width of each time bucket in response. Currently `1m`, `1h` and `1d` are supported, default to `1d`.
    
</dd>
</dl>

<dl>
<dd>

**project_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Return only usage for these projects.
    
</dd>
</dl>

<dl>
<dd>

**group_by:** `typing.Optional[typing.Union[UsageVectorStoresRequestGroupByItem, typing.Sequence[UsageVectorStoresRequestGroupByItem]]]` — Group the usage data by the specified fields. Support fields include `project_id`.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 

Specifies the number of buckets to return.
- `bucket_width=1d`: default: 7, max: 31
- `bucket_width=1h`: default: 24, max: 168
- `bucket_width=1m`: default: 60, max: 1440
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[str]` — A cursor for use in pagination. Corresponding to the `next_page` field from the previous response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Invites
<details><summary><code>client.invites.<a href="src/fern/invites/client.py#L33-L67">list_invites</a>(...) -> InviteListResponse</code></summary>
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

client.invites.list_invites()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.invites.<a href="src/fern/invites/client.py#L69-L114">invite_user</a>(...) -> Invite</code></summary>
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
from fern.invites import InviteRequestRole

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.invites.invite_user(
    email="email",
    role=InviteRequestRole.READER,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**email:** `str` — Send an email to this address
    
</dd>
</dl>

<dl>
<dd>

**role:** `InviteRequestRole` — `owner` or `reader`
    
</dd>
</dl>

<dl>
<dd>

**projects:** `typing.Optional[typing.List[InviteRequestProjectsItem]]` — An array of projects to which membership is granted at the same time the org invite is accepted. If omitted, the user will be invited to the default project for compatibility with legacy behavior.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.invites.<a href="src/fern/invites/client.py#L116-L143">retrieve_invite</a>(...) -> Invite</code></summary>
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

client.invites.retrieve_invite(
    invite_id="invite_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**invite_id:** `str` — The ID of the invite to retrieve.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.invites.<a href="src/fern/invites/client.py#L145-L174">delete_invite</a>(...) -> InviteDeleteResponse</code></summary>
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

client.invites.delete_invite(
    invite_id="invite_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**invite_id:** `str` — The ID of the invite to delete.
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L44-L84">list_projects</a>(...) -> ProjectListResponse</code></summary>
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

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.
    
</dd>
</dl>

<dl>
<dd>

**include_archived:** `typing.Optional[bool]` — If `true` returns all projects including those that have been `archived`. Archived projects are not included by default.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L86-L113">create_project</a>(...) -> Project</code></summary>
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

client.projects.create_project(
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

**name:** `str` — The friendly name of the project, this name appears in reports.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L115-L142">retrieve_project</a>(...) -> Project</code></summary>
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

client.projects.retrieve_project(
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

**project_id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L144-L177">modify_project</a>(...) -> Project</code></summary>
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

client.projects.modify_project(
    project_id="project_id",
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

**project_id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The updated name of the project, this name appears in reports.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L179-L221">list_project_api_keys</a>(...) -> ProjectApiKeyListResponse</code></summary>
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

client.projects.list_project_api_keys(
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

**project_id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L223-L256">retrieve_project_api_key</a>(...) -> ProjectApiKey</code></summary>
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

client.projects.retrieve_project_api_key(
    project_id="project_id",
    key_id="key_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**key_id:** `str` — The ID of the API key.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L258-L291">delete_project_api_key</a>(...) -> ProjectApiKeyDeleteResponse</code></summary>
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

client.projects.delete_project_api_key(
    project_id="project_id",
    key_id="key_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**key_id:** `str` — The ID of the API key.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L293-L320">archive_project</a>(...) -> Project</code></summary>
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

client.projects.archive_project(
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

**project_id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L322-L368">list_project_rate_limits</a>(...) -> ProjectRateLimitListResponse</code></summary>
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

client.projects.list_project_rate_limits(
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

**project_id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. The default is 100.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, beginning with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L370-L441">update_project_rate_limits</a>(...) -> ProjectRateLimit</code></summary>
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

client.projects.update_project_rate_limits(
    project_id="project_id",
    rate_limit_id="rate_limit_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**rate_limit_id:** `str` — The ID of the rate limit.
    
</dd>
</dl>

<dl>
<dd>

**max_requests_per1minute:** `typing.Optional[int]` — The maximum requests per minute.
    
</dd>
</dl>

<dl>
<dd>

**max_tokens_per1minute:** `typing.Optional[int]` — The maximum tokens per minute.
    
</dd>
</dl>

<dl>
<dd>

**max_images_per1minute:** `typing.Optional[int]` — The maximum images per minute. Only relevant for certain models.
    
</dd>
</dl>

<dl>
<dd>

**max_audio_megabytes_per1minute:** `typing.Optional[int]` — The maximum audio megabytes per minute. Only relevant for certain models.
    
</dd>
</dl>

<dl>
<dd>

**max_requests_per1day:** `typing.Optional[int]` — The maximum requests per day. Only relevant for certain models.
    
</dd>
</dl>

<dl>
<dd>

**batch1day_max_input_tokens:** `typing.Optional[int]` — The maximum batch input tokens per day. Only relevant for certain models.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L443-L485">list_project_service_accounts</a>(...) -> ProjectServiceAccountListResponse</code></summary>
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

client.projects.list_project_service_accounts(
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

**project_id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L487-L522">create_project_service_account</a>(...) -> ProjectServiceAccountCreateResponse</code></summary>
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

client.projects.create_project_service_account(
    project_id="project_id",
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

**project_id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The name of the service account being created.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L524-L559">retrieve_project_service_account</a>(...) -> ProjectServiceAccount</code></summary>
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

client.projects.retrieve_project_service_account(
    project_id="project_id",
    service_account_id="service_account_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**service_account_id:** `str` — The ID of the service account.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L561-L596">delete_project_service_account</a>(...) -> ProjectServiceAccountDeleteResponse</code></summary>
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

client.projects.delete_project_service_account(
    project_id="project_id",
    service_account_id="service_account_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**service_account_id:** `str` — The ID of the service account.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L598-L640">list_project_users</a>(...) -> ProjectUserListResponse</code></summary>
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

client.projects.list_project_users(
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

**project_id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L642-L688">create_project_user</a>(...) -> ProjectUser</code></summary>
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
from fern.projects import ProjectUserCreateRequestRole

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.projects.create_project_user(
    project_id="project_id",
    user_id="user_id",
    role=ProjectUserCreateRequestRole.OWNER,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` — The ID of the user.
    
</dd>
</dl>

<dl>
<dd>

**role:** `ProjectUserCreateRequestRole` — `owner` or `member`
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L690-L723">retrieve_project_user</a>(...) -> ProjectUser</code></summary>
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

client.projects.retrieve_project_user(
    project_id="project_id",
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` — The ID of the user.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L725-L771">modify_project_user</a>(...) -> ProjectUser</code></summary>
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
from fern.projects import ProjectUserUpdateRequestRole

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.projects.modify_project_user(
    project_id="project_id",
    user_id="user_id",
    role=ProjectUserUpdateRequestRole.OWNER,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` — The ID of the user.
    
</dd>
</dl>

<dl>
<dd>

**role:** `ProjectUserUpdateRequestRole` — `owner` or `member`
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L773-L806">delete_project_user</a>(...) -> ProjectUserDeleteResponse</code></summary>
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

client.projects.delete_project_user(
    project_id="project_id",
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `str` — The ID of the project.
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` — The ID of the user.
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.users.<a href="src/fern/users/client.py#L32-L72">list_users</a>(...) -> UserListResponse</code></summary>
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

client.users.list_users()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.
    
</dd>
</dl>

<dl>
<dd>

**emails:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by the email address of users.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L74-L101">retrieve_user</a>(...) -> User</code></summary>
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

client.users.retrieve_user(
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_id:** `str` — The ID of the user.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L103-L138">modify_user</a>(...) -> User</code></summary>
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
from fern.users import UserRoleUpdateRequestRole

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.modify_user(
    user_id="user_id",
    role=UserRoleUpdateRequestRole.OWNER,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_id:** `str` — The ID of the user.
    
</dd>
</dl>

<dl>
<dd>

**role:** `UserRoleUpdateRequestRole` — `owner` or `reader`
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L140-L169">delete_user</a>(...) -> UserDeleteResponse</code></summary>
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

client.users.delete_user(
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_id:** `str` — The ID of the user.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Realtime
<details><summary><code>client.realtime.<a href="src/fern/realtime/client.py#L41-L153">create_realtime_session</a>(...) -> RealtimeSessionCreateResponse</code></summary>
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

client.realtime.create_realtime_session()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `RealtimeSessionCreateRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Uploads
<details><summary><code>client.uploads.<a href="src/fern/uploads/client.py#L32-L87">create_upload</a>(...) -> Upload</code></summary>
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
from fern.uploads import CreateUploadRequestPurpose

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.uploads.create_upload(
    filename="filename",
    purpose=CreateUploadRequestPurpose.ASSISTANTS,
    bytes=1,
    mime_type="mime_type",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**filename:** `str` — The name of the file to upload.
    
</dd>
</dl>

<dl>
<dd>

**purpose:** `CreateUploadRequestPurpose` 

The intended purpose of the uploaded file.

See the [documentation on File purposes](/docs/api-reference/files/create#files-create-purpose).
    
</dd>
</dl>

<dl>
<dd>

**bytes:** `int` — The number of bytes in the file you are uploading.
    
</dd>
</dl>

<dl>
<dd>

**mime_type:** `str` 

The MIME type of the file.

This must fall within the supported MIME types for your file purpose. See the supported MIME types for assistants and vision.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.uploads.<a href="src/fern/uploads/client.py#L89-L116">cancel_upload</a>(...) -> Upload</code></summary>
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

client.uploads.cancel_upload(
    upload_id="upload_abc123",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**upload_id:** `str` — The ID of the Upload.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.uploads.<a href="src/fern/uploads/client.py#L118-L161">complete_upload</a>(...) -> Upload</code></summary>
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

client.uploads.complete_upload(
    upload_id="upload_abc123",
    part_ids=[
        "part_ids"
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

**upload_id:** `str` — The ID of the Upload.
    
</dd>
</dl>

<dl>
<dd>

**part_ids:** `typing.List[str]` — The ordered list of Part IDs.
    
</dd>
</dl>

<dl>
<dd>

**md5:** `typing.Optional[str]` — The optional md5 checksum for the file contents to verify if the bytes uploaded matches what you expect.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.uploads.<a href="src/fern/uploads/client.py#L163-L195">add_upload_part</a>(...) -> UploadPart</code></summary>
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

client.uploads.add_upload_part(
    upload_id="upload_abc123",
    data="example_data",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**upload_id:** `str` — The ID of the Upload.
    
</dd>
</dl>

<dl>
<dd>

**data:** `core.File` — The chunk of bytes for this Part.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## VectorStores
<details><summary><code>client.vector_stores.<a href="src/fern/vector_stores/client.py#L45-L89">list_vector_stores</a>(...) -> ListVectorStoresResponse</code></summary>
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

client.vector_stores.list_vector_stores()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[ListVectorStoresRequestOrder]` — Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vector_stores.<a href="src/fern/vector_stores/client.py#L91-L142">create_vector_store</a>(...) -> VectorStoreObject</code></summary>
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

client.vector_stores.create_vector_store()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**file_ids:** `typing.Optional[typing.List[str]]` — A list of [File](/docs/api-reference/files) IDs that the vector store should use. Useful for tools like `file_search` that can access files.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The name of the vector store.
    
</dd>
</dl>

<dl>
<dd>

**expires_after:** `typing.Optional[VectorStoreExpirationAfter]` 
    
</dd>
</dl>

<dl>
<dd>

**chunking_strategy:** `typing.Optional[CreateVectorStoreRequestChunkingStrategy]` — The chunking strategy used to chunk the file(s). If not set, will use the `auto` strategy. Only applicable if `file_ids` is non-empty.
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[Metadata]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vector_stores.<a href="src/fern/vector_stores/client.py#L144-L173">get_vector_store</a>(...) -> VectorStoreObject</code></summary>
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

client.vector_stores.get_vector_store(
    vector_store_id="vector_store_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vector_store_id:** `str` — The ID of the vector store to retrieve.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vector_stores.<a href="src/fern/vector_stores/client.py#L175-L220">modify_vector_store</a>(...) -> VectorStoreObject</code></summary>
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

client.vector_stores.modify_vector_store(
    vector_store_id="vector_store_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vector_store_id:** `str` — The ID of the vector store to modify.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The name of the vector store.
    
</dd>
</dl>

<dl>
<dd>

**expires_after:** `typing.Optional[UpdateVectorStoreRequestExpiresAfter]` — The expiration policy for a vector store.
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[Metadata]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vector_stores.<a href="src/fern/vector_stores/client.py#L222-L251">delete_vector_store</a>(...) -> DeleteVectorStoreResponse</code></summary>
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

client.vector_stores.delete_vector_store(
    vector_store_id="vector_store_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vector_store_id:** `str` — The ID of the vector store to delete.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vector_stores.<a href="src/fern/vector_stores/client.py#L253-L295">create_vector_store_file_batch</a>(...) -> VectorStoreFileBatchObject</code></summary>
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

client.vector_stores.create_vector_store_file_batch(
    vector_store_id="vs_abc123",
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

**vector_store_id:** `str` — The ID of the vector store for which to create a File Batch.
    
</dd>
</dl>

<dl>
<dd>

**file_ids:** `typing.List[str]` — A list of [File](/docs/api-reference/files) IDs that the vector store should use. Useful for tools like `file_search` that can access files.
    
</dd>
</dl>

<dl>
<dd>

**chunking_strategy:** `typing.Optional[ChunkingStrategyRequestParam]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vector_stores.<a href="src/fern/vector_stores/client.py#L297-L332">get_vector_store_file_batch</a>(...) -> VectorStoreFileBatchObject</code></summary>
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

client.vector_stores.get_vector_store_file_batch(
    vector_store_id="vs_abc123",
    batch_id="vsfb_abc123",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vector_store_id:** `str` — The ID of the vector store that the file batch belongs to.
    
</dd>
</dl>

<dl>
<dd>

**batch_id:** `str` — The ID of the file batch being retrieved.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vector_stores.<a href="src/fern/vector_stores/client.py#L334-L369">cancel_vector_store_file_batch</a>(...) -> VectorStoreFileBatchObject</code></summary>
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

client.vector_stores.cancel_vector_store_file_batch(
    vector_store_id="vector_store_id",
    batch_id="batch_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vector_store_id:** `str` — The ID of the vector store that the file batch belongs to.
    
</dd>
</dl>

<dl>
<dd>

**batch_id:** `str` — The ID of the file batch to cancel.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vector_stores.<a href="src/fern/vector_stores/client.py#L371-L437">list_files_in_vector_store_batch</a>(...) -> ListVectorStoreFilesResponse</code></summary>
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

client.vector_stores.list_files_in_vector_store_batch(
    vector_store_id="vector_store_id",
    batch_id="batch_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vector_store_id:** `str` — The ID of the vector store that the files belong to.
    
</dd>
</dl>

<dl>
<dd>

**batch_id:** `str` — The ID of the file batch that the files belong to.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[ListFilesInVectorStoreBatchRequestOrder]` — Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListFilesInVectorStoreBatchRequestFilter]` — Filter by file status. One of `in_progress`, `completed`, `failed`, `cancelled`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vector_stores.<a href="src/fern/vector_stores/client.py#L439-L499">list_vector_store_files</a>(...) -> ListVectorStoreFilesResponse</code></summary>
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

client.vector_stores.list_vector_store_files(
    vector_store_id="vector_store_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vector_store_id:** `str` — The ID of the vector store that the files belong to.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[ListVectorStoreFilesRequestOrder]` — Sort order by the `created_at` timestamp of the objects. `asc` for ascending order and `desc` for descending order.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination. `after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with obj_foo, your subsequent call can include after=obj_foo in order to fetch the next page of the list.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — A cursor for use in pagination. `before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with obj_foo, your subsequent call can include before=obj_foo in order to fetch the previous page of the list.
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListVectorStoreFilesRequestFilter]` — Filter by file status. One of `in_progress`, `completed`, `failed`, `cancelled`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vector_stores.<a href="src/fern/vector_stores/client.py#L501-L543">create_vector_store_file</a>(...) -> VectorStoreFileObject</code></summary>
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

client.vector_stores.create_vector_store_file(
    vector_store_id="vs_abc123",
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

**vector_store_id:** `str` — The ID of the vector store for which to create a File.
    
</dd>
</dl>

<dl>
<dd>

**file_id:** `str` — A [File](/docs/api-reference/files) ID that the vector store should use. Useful for tools like `file_search` that can access files.
    
</dd>
</dl>

<dl>
<dd>

**chunking_strategy:** `typing.Optional[ChunkingStrategyRequestParam]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vector_stores.<a href="src/fern/vector_stores/client.py#L545-L578">get_vector_store_file</a>(...) -> VectorStoreFileObject</code></summary>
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

client.vector_stores.get_vector_store_file(
    vector_store_id="vs_abc123",
    file_id="file-abc123",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vector_store_id:** `str` — The ID of the vector store that the file belongs to.
    
</dd>
</dl>

<dl>
<dd>

**file_id:** `str` — The ID of the file being retrieved.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vector_stores.<a href="src/fern/vector_stores/client.py#L580-L613">delete_vector_store_file</a>(...) -> DeleteVectorStoreFileResponse</code></summary>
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

client.vector_stores.delete_vector_store_file(
    vector_store_id="vector_store_id",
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

**vector_store_id:** `str` — The ID of the vector store that the file belongs to.
    
</dd>
</dl>

<dl>
<dd>

**file_id:** `str` — The ID of the file to delete.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

