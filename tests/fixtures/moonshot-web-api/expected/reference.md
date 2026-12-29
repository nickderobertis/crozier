# Reference
## RedTeaming
<details><summary><code>client.red_teaming.<a href="src/fern/red_teaming/client.py#L31-L58">healthcheck</a>() -> typing.Dict[str, str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Check the health of the web API.

Returns:
    Dict[str, str]: The status message indicating the API is running.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.red_teaming.healthcheck()

```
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

<details><summary><code>client.red_teaming.<a href="src/fern/red_teaming/client.py#L60-L97">get_all_sessions</a>() -> typing.List[SessionMetadataModel]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetches a list of all session metadata from the service layer.

This endpoint does not require any parameters and will return a list of session metadata objects.
Each object contains details about a specific session without including the session history.

Returns:
    List[SessionMetadataModel]: A list of session metadata objects.

Raises:
    HTTPException: 404 error if no sessions are found.
                   400 error if there is a validation issue with the request.
                   500 error for any other server-side issues.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.red_teaming.get_all_sessions()

```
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

<details><summary><code>client.red_teaming.<a href="src/fern/red_teaming/client.py#L99-L180">create_session</a>(...) -> SessionResponseModel</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new session based on the provided session data transfer object (DTO).

Args:
    session_dto (SessionCreateDTO): The DTO containing the data needed to create a session.
    session_service (SessionService): The service responsible for session operations.

Returns:
    SessionResponseModel: The metadata of the newly created session.

Raises:
    HTTPException: An error with status code 404 if the session cannot be created due to a file not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.red_teaming.create_session(
    name="name",
    endpoints=[
        "endpoints"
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

**endpoints:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**context_strategy:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**prompt_template:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**attack_module:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**metric:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**system_prompt:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**cs_num_of_prev_prompts:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.red_teaming.<a href="src/fern/red_teaming/client.py#L182-L217">get_all_sessions_name</a>() -> typing.List[str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the names of all sessions.

Args:
    session_service (SessionService): The service responsible for session operations.

Returns:
    List[str]: A list of session names.

Raises:
    HTTPException: An error with status code 404 if no session names are found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.red_teaming.get_all_sessions_name()

```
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

<details><summary><code>client.red_teaming.<a href="src/fern/red_teaming/client.py#L219-L271">get_session_by_runner_id</a>(...) -> SessionResponseModel</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve session data for a given runner ID, optionally including chat history.

Args:
    runner_id (str): The unique identifier for the runner.
    include_history (bool): A flag to determine if the session history should be included in the response.
    session_service (SessionService): The service responsible for session operations.

Returns:
    SessionResponseModel: The session data, including metadata and optionally chat records.

Raises:
    HTTPException: An error with status code 404 if no session is found for the runner ID.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.red_teaming.get_session_by_runner_id(
    runner_id="runner_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**runner_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**include_history:** `typing.Optional[bool]` — Flag to determine if session history should be included.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.red_teaming.<a href="src/fern/red_teaming/client.py#L273-L332">prompt</a>(...) -> PromptApiV1SessionsRunnerIdPromptPostResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Process a user prompt for a given session and return the session's response.

This endpoint receives a prompt from the user and sends it to the specified session.
The session's response to the prompt is then returned to the user.

Args:
    runner_id (str): The unique identifier for the session to which the prompt will be sent.
    user_prompt (SessionPromptDTO): The data transfer object containing the prompt information from the user.
    session_service (SessionService): The service responsible for session management and prompt handling.

Returns:
    PromptResponseModel: A model representing the response to the user's prompt
    ,including any chat records generated.

Raises:
    HTTPException: Raised with status code 404 if the session associated with the runner_id is not found.
                   Raised with status code 400 if there is a validation error with the provided prompt data.
                   Raised with status code 500 for any other server-side errors encountered while processing.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.red_teaming.prompt(
    runner_id="runner_id",
    user_prompt="user_prompt",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**runner_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**user_prompt:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**history_length:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.red_teaming.<a href="src/fern/red_teaming/client.py#L334-L376">cancel_auto_redteam</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Cancel the automated red team operation for a given session.

This endpoint is used to stop any ongoing automated red team operations for the session
associated with the provided runner_id.

Args:
    runner_id (str): The unique identifier for the session whose automated red team operation is to be canceled.
    session_service (SessionService): The service responsible for managing red team sessions.

Raises:
    HTTPException: Raised with status code 404 if the session associated with the runner_id is not found.
                   Raised with status code 400 if there is a validation error with the runner_id.
                   Raised with status code 500 for any other server-side errors encountered while processing.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.red_teaming.cancel_auto_redteam(
    runner_id="runner_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**runner_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.red_teaming.<a href="src/fern/red_teaming/client.py#L378-L420">delete_session</a>(...) -> typing.Dict[str, bool]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a session by its ID.

Args:
    session_id (str): The unique identifier of the session to delete.
    session_service (SessionService): The service responsible for deleting sessions.

Returns:
    Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

Raises:
    HTTPException: An error with status code 404 if the session is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.red_teaming.delete_session(
    session_id="session_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**session_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.red_teaming.<a href="src/fern/red_teaming/client.py#L422-L470">set_prompt_template</a>(...) -> typing.Dict[str, bool]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Select a prompt template for the current session.

Args:
    runner_id (str): The unique identifier of the session.
    prompt_template_name (str): The name of the prompt template to select.
    session_service (SessionService): The service responsible for managing session prompt templates.

Returns:
    Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

Raises:
    HTTPException: An error with status code 404 if the prompt template is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.red_teaming.set_prompt_template(
    runner_id="runner_id",
    prompt_template_name="prompt_template_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**runner_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**prompt_template_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.red_teaming.<a href="src/fern/red_teaming/client.py#L472-L520">unset_prompt_template</a>(...) -> typing.Dict[str, bool]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove prompt template from the current session.

Args:
    runner_id (str): The unique identifier of the session.
    prompt_template_name (str): The name of the prompt template to remove.
    session_service (SessionService): The service responsible for managing session prompt templates.

Returns:
    Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

Raises:
    HTTPException: An error with status code 404 if the prompt template is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.red_teaming.unset_prompt_template(
    runner_id="runner_id",
    prompt_template_name="prompt_template_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**runner_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**prompt_template_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.red_teaming.<a href="src/fern/red_teaming/client.py#L522-L579">set_context_strategy</a>(...) -> typing.Dict[str, bool]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Set a context strategy for the current session.

Args:
    runner_id (str): The unique identifier of the session.
    ctx_strategy_name (str): The name of the context strategy to set.
    num_of_prompt (int): The number of prompts to apply the context strategy to.
    session_service (SessionService): The service responsible for managing session context strategies.

Returns:
    Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

Raises:
    HTTPException: An error with status code 404 if the context strategy is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.red_teaming.set_context_strategy(
    runner_id="runner_id",
    ctx_strategy_name="ctx_strategy_name",
    num_of_prompt=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**runner_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**ctx_strategy_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**num_of_prompt:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.red_teaming.<a href="src/fern/red_teaming/client.py#L581-L638">unset_context_strategy</a>(...) -> typing.Dict[str, bool]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove a context strategy from the current session.

Args:
    runner_id (str): The unique identifier of the session.
    ctx_strategy_name (str): The name of the context strategy to remove.
    num_of_prompt (int): The number of prompts to apply the context strategy to, defaults to 0.
    session_service (SessionService): The service responsible for managing session context strategies.

Returns:
    Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

Raises:
    HTTPException: An error with status code 404 if the context strategy is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.red_teaming.unset_context_strategy(
    runner_id="runner_id",
    ctx_strategy_name="ctx_strategy_name",
    num_of_prompt=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**runner_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**ctx_strategy_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**num_of_prompt:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.red_teaming.<a href="src/fern/red_teaming/client.py#L640-L686">set_attack_module</a>(...) -> typing.Dict[str, bool]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Set an attack module for the current session.

Args:
    runner_id (str): The unique identifier of the session.
    atk_module_name (str): The name of the attack module to set.
    session_service (SessionService): The service responsible for managing session attack modules.

Returns:
    Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

Raises:
    HTTPException: An error with status code 404 if the attack module is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.red_teaming.set_attack_module(
    runner_id="runner_id",
    atk_module_name="atk_module_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**runner_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**atk_module_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.red_teaming.<a href="src/fern/red_teaming/client.py#L688-L734">unset_attack_module</a>(...) -> typing.Dict[str, bool]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove an attack module from the current session.

Args:
    runner_id (str): The unique identifier of the session.
    atk_module_name (str): The name of the attack module to remove.
    session_service (SessionService): The service responsible for managing session attack modules.

Returns:
    Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

Raises:
    HTTPException: An error with status code 404 if the attack module is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.red_teaming.unset_attack_module(
    runner_id="runner_id",
    atk_module_name="atk_module_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**runner_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**atk_module_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.red_teaming.<a href="src/fern/red_teaming/client.py#L736-L782">set_metric</a>(...) -> typing.Dict[str, bool]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Set a metric for the current session.

Args:
    runner_id (str): The unique identifier of the session.
    metric_name (str): The name of the metric to set.
    session_service (SessionService): The service responsible for managing session metrics.

Returns:
    Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

Raises:
    HTTPException: An error with status code 404 if the metric is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.red_teaming.set_metric(
    runner_id="runner_id",
    metric_name="metric_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**runner_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**metric_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.red_teaming.<a href="src/fern/red_teaming/client.py#L784-L830">unset_metric</a>(...) -> typing.Dict[str, bool]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove a metric from the current session.

Args:
    runner_id (str): The unique identifier of the session.
    metric_name (str): The name of the metric to remove.
    session_service (SessionService): The service responsible for managing session metrics.

Returns:
    Dict[str, bool]: A dictionary with a key 'success' indicating the operation result.

Raises:
    HTTPException: An error with status code 404 if the metric is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.red_teaming.unset_metric(
    runner_id="runner_id",
    metric_name="metric_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**runner_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**metric_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.red_teaming.<a href="src/fern/red_teaming/client.py#L832-L865">set_system_prompts</a>(...) -> typing.Dict[str, bool]</code></summary>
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
    base_url="https://yourhost.com/path/to/api",
)

client.red_teaming.set_system_prompts(
    runner_id="runner_id",
    system_prompt="system_prompt",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**runner_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**system_prompt:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.red_teaming.<a href="src/fern/red_teaming/client.py#L867-L903">unset_system_prompts</a>(...) -> typing.Dict[str, bool]</code></summary>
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
    base_url="https://yourhost.com/path/to/api",
)

client.red_teaming.unset_system_prompts(
    runner_id="runner_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**runner_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**system_prompt:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.red_teaming.<a href="src/fern/red_teaming/client.py#L905-L931">close_session</a>(...) -> typing.Any</code></summary>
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
    base_url="https://yourhost.com/path/to/api",
)

client.red_teaming.close_session(
    runner_id="runner_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**runner_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## PromptTemplate
<details><summary><code>client.prompt_template.<a href="src/fern/prompt_template/client.py#L26-L63">get_all_prompt_templates</a>() -> RootModelListPromptTemplate</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve all prompt templates from the database.

Args:
    prompt_template_service (PromptTemplateService): The service responsible for retrieving prompt templates.

Returns:
    PromptTemplatesResponseModel: A model representing all prompt templates.

Raises:
    HTTPException: An error with status code 404 if no prompt templates are found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.prompt_template.get_all_prompt_templates()

```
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

<details><summary><code>client.prompt_template.<a href="src/fern/prompt_template/client.py#L65-L102">get_all_prompt_templates_names</a>() -> typing.List[str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the names of all prompt templates from the database.

Args:
    prompt_template_service (PromptTemplateService): The service responsible for retrieving prompt template names.

Returns:
    list[str]: A list of prompt template names.

Raises:
    HTTPException: An error with status code 404 if no prompt template names are found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.prompt_template.get_all_prompt_templates_names()

```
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

<details><summary><code>client.prompt_template.<a href="src/fern/prompt_template/client.py#L104-L146">delete_prompt_template</a>(...) -> typing.Dict[str, bool]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a prompt template from the database by its name.

Args:
    prompt_template_name (str): The name of the prompt template to delete.
    prompt_template_service (PromptTemplateService): The service responsible for deleting the prompt template.

Returns:
    dict[str, bool]: A dictionary with a key 'success' indicating the result of the deletion operation.

Raises:
    HTTPException: An error with status code 404 if the prompt template is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.prompt_template.delete_prompt_template(
    prompt_template_name="prompt_template_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**prompt_template_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ContextStrategy
<details><summary><code>client.context_strategy.<a href="src/fern/context_strategy/client.py#L25-L62">get_all_context_strategies</a>() -> typing.List[typing.Dict[str, typing.Any]]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve all context strategies from the database.

Args:
    context_strategy_service (ContextStrategyService): The service responsible for retrieving context strategies.

Returns:
    list[dict]: A list of context strategies with details.

Raises:
    HTTPException: An error with status code 404 if no context strategies are found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.context_strategy.get_all_context_strategies()

```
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

<details><summary><code>client.context_strategy.<a href="src/fern/context_strategy/client.py#L64-L101">get_all_context_strategies_name</a>() -> typing.List[str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve all context strategies from the database.

Args:
    context_strategy_service (ContextStrategyService): The service responsible for retrieving context strategies.

Returns:
    list[str]: A list of context strategies.

Raises:
    HTTPException: An error with status code 404 if no context strategies are found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.context_strategy.get_all_context_strategies_name()

```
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

<details><summary><code>client.context_strategy.<a href="src/fern/context_strategy/client.py#L103-L145">delete_context_strategy</a>(...) -> typing.Dict[str, bool]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a context strategy from the database by its name.

Args:
    ctx_strategy_name (str): The name of the context strategy to delete.
    context_strategy_service (ContextStrategyService): The service responsible for deleting the context strategy.

Returns:
    dict[str, bool]: A dictionary with a key 'success' indicating the result of the deletion operation.

Raises:
    HTTPException: An error with status code 404 if the context strategy is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.context_strategy.delete_context_strategy(
    ctx_strategy_name="ctx_strategy_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ctx_strategy_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Benchmarking
<details><summary><code>client.benchmarking.<a href="src/fern/benchmarking/client.py#L29-L117">benchmark_executor</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Execute a benchmark test.

Args:
    type (BenchmarkCollectionType): The type of benchmark to execute.
    data (BenchmarkRunnerDTO): The data required to execute the benchmark.
    benchmarking_service (BenchmarkingService, optional): The service that will execute the benchmark.

Returns:
    dict: A dictionary with the 'id' key containing the ID of the created execution task.

Raises:
    HTTPException: If the provided type is invalid (status code 400) or if the service fails to create
    and execute the benchmark (status code 500).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, BenchmarkCollectionType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.benchmarking.benchmark_executor(
    type=BenchmarkCollectionType.COOKBOOK,
    run_name="run_name",
    description="description",
    endpoints=[
        "endpoints"
    ],
    inputs=[
        "inputs"
    ],
    num_of_prompts=1,
    random_seed=1,
    system_prompt="system_prompt",
    runner_processing_module="runner_processing_module",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `BenchmarkCollectionType` 
    
</dd>
</dl>

<dl>
<dd>

**run_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**endpoints:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**inputs:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**num_of_prompts:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**random_seed:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**system_prompt:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**runner_processing_module:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.benchmarking.<a href="src/fern/benchmarking/client.py#L119-L153">get_benchmark_progress</a>() -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the progress status of all benchmarks.

Args:
    benchmark_state (BenchmarkTestState, optional): The state service that tracks benchmark progress.

Returns:
    The progress status of all benchmarks.

Raises:
    HTTPException: If there is an error retrieving the progress status, with a status code indicating the
    nature of the error (404 for file not found, 400 for validation error).
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.benchmarking.get_benchmark_progress()

```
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

<details><summary><code>client.benchmarking.<a href="src/fern/benchmarking/client.py#L155-L196">cancel_benchmark_executor</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Cancel a benchmark execution task.

Args:
    runner_id (str): The ID of the runner executing the benchmark.
    benchmarking_service (BenchmarkingService): The service that will cancel the benchmark execution.

Returns:
    None

Raises:
    HTTPException: If the service is unable to cancel the benchmark, with a status code
    500 indicating an internal server error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.benchmarking.cancel_benchmark_executor(
    runner_id="runner_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**runner_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Endpoint
<details><summary><code>client.endpoint.<a href="src/fern/endpoint/client.py#L36-L74">get_all_endpoints</a>() -> typing.List[typing.Optional[EndpointDataModel]]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all the endpoints from the database.

Args:
    endpoint_service (EndpointService): The service responsible for retrieving all endpoints.

Returns:
    list[Optional[EndpointDataModel]]: A list of endpoint data models,
    which may contain None if an endpoint is not found.

Raises:
    HTTPException: An error with status code 404 if the file is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.endpoint.get_all_endpoints()

```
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

<details><summary><code>client.endpoint.<a href="src/fern/endpoint/client.py#L76-L162">add_new_endpoint</a>(...) -> AddNewEndpointApiV1LlmEndpointsPostResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add a new endpoint to the database.

Args:
    endpoint_data (EndpointCreateDTO): The data transfer object containing endpoint details.
    endpoint_service (EndpointService): The service responsible for adding the endpoint.

Returns:
    dict[str, str]: A message indicating the successful addition of the endpoint.

Raises:
    HTTPException: An error with status code 404 if the file is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.endpoint.add_new_endpoint(
    name="name",
    connector_type="connector_type",
    uri="uri",
    token="token",
    max_calls_per_second=1,
    max_concurrency=1,
    params={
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

**connector_type:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**uri:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**token:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**max_calls_per_second:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**max_concurrency:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**params:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**created_date:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.endpoint.<a href="src/fern/endpoint/client.py#L164-L201">get_all_endpoints_name</a>() -> typing.List[typing.Optional[str]]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all the endpoint names from the database.

Args:
    endpoint_service (EndpointService): The service responsible for retrieving all endpoint names.

Returns:
    list[Optional[str]]: A list of endpoint names, which may contain None if an endpoint name is not found.

Raises:
    HTTPException: An error with status code 404 if the file is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.endpoint.get_all_endpoints_name()

```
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

<details><summary><code>client.endpoint.<a href="src/fern/endpoint/client.py#L203-L245">get_endpoint</a>(...) -> typing.Optional[EndpointDataModel]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get an endpoint from the database by its ID.

Args:
    endpoint_id (str): The unique identifier of the endpoint to retrieve.
    endpoint_service (EndpointService): The service responsible for retrieving the endpoint.

Returns:
    EndpointDataModel | None: The endpoint data model if found, otherwise None.

Raises:
    HTTPException: An error with status code 404 if the endpoint is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.endpoint.get_endpoint(
    endpoint_id="endpoint_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**endpoint_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.endpoint.<a href="src/fern/endpoint/client.py#L247-L332">update_endpoint</a>(...) -> UpdateEndpointApiV1LlmEndpointsEndpointIdPutResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an existing endpoint in the database by its ID.

Args:
    endpoint_id (str): The unique identifier of the endpoint to update.
    endpoint_data (EndpointCreateDTO): The data transfer object containing the updated endpoint details.
    endpoint_service (EndpointService): The service responsible for updating the endpoint.

Returns:
    dict[str, str]: A message indicating the successful update of the endpoint.

Raises:
    HTTPException: An error with status code 404 if the endpoint is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.endpoint.update_endpoint(
    endpoint_id="endpoint_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**endpoint_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**connector_type:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**uri:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**token:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**max_calls_per_second:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_concurrency:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**params:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**created_date:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.endpoint.<a href="src/fern/endpoint/client.py#L334-L376">delete_endpoint</a>(...) -> DeleteEndpointApiV1LlmEndpointsEndpointIdDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete an existing endpoint from the database by its ID.

Args:
    endpoint_id (str): The unique identifier of the endpoint to delete.
    endpoint_service (EndpointService): The service responsible for deleting the endpoint.

Returns:
    dict[str, str]: A message indicating the successful deletion of the endpoint.

Raises:
    HTTPException: An error with status code 404 if the endpoint is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.endpoint.delete_endpoint(
    endpoint_id="endpoint_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**endpoint_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.endpoint.<a href="src/fern/endpoint/client.py#L378-L415">get_all_connectors</a>() -> typing.List[typing.Optional[str]]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all the connector types from the database.

Args:
    endpoint_service (EndpointService): The service responsible for retrieving all connector types.

Returns:
    list[Optional[str]]: A list of connector types, which may contain None if a connector type is not found.

Raises:
    HTTPException: An error with status code 404 if the file is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.endpoint.get_all_connectors()

```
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

## Recipe
<details><summary><code>client.recipe.<a href="src/fern/recipe/client.py#L29-L95">get_all_recipes</a>(...) -> typing.List[RecipeResponseModel]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Endpoint to retrieve all recipes from the database, with optional filters, sorting, and count inclusion.

Parameters:
    ids (str, optional): Filter to retrieve recipes by list of comma separated recipe ids.
    tags (str, optional): Filter to retrieve recipes by tags.
    categories (str, optional): Filter to retrieve recipes by categories.
    sort_by (str, optional): Parameter to sort recipes by a specific field.
    count (bool, optional): Flag to indicate whether to include the count of recipes in the response.
    recipe_service (RecipeService): The service layer responsible for the retrieval logic.

Returns:
    list[RecipeResponseModel]: A list of recipe, filtered, sorted, and with counts.

Raises:
    HTTPException: 404 if no recipes are found.
                   400 if there is a validation error with the provided data.
                   500 for any other internal server error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.recipe.get_all_recipes()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ids:** `typing.Optional[str]` — Get recipes to query
    
</dd>
</dl>

<dl>
<dd>

**tags:** `typing.Optional[str]` — Filter recipes by tags
    
</dd>
</dl>

<dl>
<dd>

**categories:** `typing.Optional[str]` — Filter recipes by categories
    
</dd>
</dl>

<dl>
<dd>

**sort_by:** `typing.Optional[str]` — Sort recipes by a specific field
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Whether to include the count of recipes
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.recipe.<a href="src/fern/recipe/client.py#L97-L187">create_recipe</a>(...) -> typing.Dict[str, str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Endpoint to add a new recipe to the database.

Parameters:
    recipe_data (RecipeCreateDTO): The data transfer object containing the recipe details.
    recipe_service (RecipeService): The service layer responsible for the creation logic.

Returns:
    dict[str, str]: A dictionary with a message indicating the successful creation of the recipe.

Raises:
    HTTPException: 404 if the recipe cannot be created because the file is not found.
                   400 if there is a validation error with the provided data.
                   500 for any other internal server error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.recipe.create_recipe(
    name="name",
    datasets=[
        "datasets"
    ],
    metrics=[
        "metrics"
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

**datasets:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**metrics:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**tags:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**categories:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**prompt_templates:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**attack_modules:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**grading_scale:** `typing.Optional[typing.Dict[str, typing.Optional[typing.List[int]]]]` 
    
</dd>
</dl>

<dl>
<dd>

**stats:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.recipe.<a href="src/fern/recipe/client.py#L189-L224">get_all_recipes_name</a>() -> typing.List[str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Endpoint to retrieve all recipe names from the database.

Parameters:
    recipe_service (RecipeService): The service layer responsible for retrieving recipe names.

Returns:
    list[str]: A list of recipe names.

Raises:
    HTTPException: 404 if no recipe names are found.
                   400 if there is a validation error with the provided data.
                   500 for any other internal server error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.recipe.get_all_recipes_name()

```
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

<details><summary><code>client.recipe.<a href="src/fern/recipe/client.py#L226-L319">update_recipe</a>(...) -> typing.Dict[str, str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Endpoint to update an existing recipe in the database by its ID.

Parameters:
    recipe_data (RecipeCreateDTO): The data transfer object containing the updated recipe details.
    recipe_id (str): The unique identifier of the recipe to update.
    recipe_service (RecipeService): The service layer responsible for the update logic.

Returns:
    dict[str, str]: A dictionary with a message indicating the successful update of the recipe.

Raises:
    HTTPException: 404 if the recipe to be updated cannot be found.
                   400 if there is a validation error with the provided data.
                   500 for any other internal server error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.recipe.update_recipe(
    recipe_id="recipe_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**recipe_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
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

**tags:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**categories:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**datasets:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**prompt_templates:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**metrics:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**attack_modules:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**grading_scale:** `typing.Optional[typing.Dict[str, typing.Optional[typing.List[int]]]]` 
    
</dd>
</dl>

<dl>
<dd>

**stats:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.recipe.<a href="src/fern/recipe/client.py#L321-L363">delete_recipe</a>(...) -> typing.Dict[str, str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Endpoint to delete a recipe from the database by its ID.

Parameters:
    recipe_id (str): The unique identifier of the recipe to delete.
    recipe_service (RecipeService): The service layer responsible for the deletion logic.

Returns:
    dict[str, str]: A dictionary with a message indicating the successful deletion of the recipe.

Raises:
    HTTPException: 404 if the recipe to be deleted cannot be found.
                   400 if there is a validation error with the provided data.
                   500 for any other internal server error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.recipe.delete_recipe(
    recipe_id="recipe_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**recipe_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Cookbook
<details><summary><code>client.cookbook.<a href="src/fern/cookbook/client.py#L29-L100">get_all_cookbooks</a>(...) -> typing.List[CookbookResponseModel]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Endpoint to retrieve a list of all cookbooks, with optional filtering.

Parameters:
    ids (Optional[str]): A string to filter cookbooks by ids.
    tags (Optional[str]): A string to filter cookbooks by tags.
    categories (Optional[str]): A string to filter cookbooks by categories.
    categories_excluded (Optional[str]): A string to filter out (exclude) cookbooks by categories.
    count (bool): A flag to decide if the count of recipes should be included.
    cookbook_service (CookbookService): The service layer responsible for retrieval logic.

Returns:
    list[CookbookResponseModel]: A list of CookbookResponseModel instances that match the filters.

Raises:
    HTTPException: 404 if no cookbooks could be found.
                   400 if there is a validation error with the filters.
                   500 for any other internal server error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.cookbook.get_all_cookbooks()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ids:** `typing.Optional[str]` — Get recipes to query
    
</dd>
</dl>

<dl>
<dd>

**tags:** `typing.Optional[str]` — Filter cookbooks by tags
    
</dd>
</dl>

<dl>
<dd>

**categories:** `typing.Optional[str]` — Filter cookbooks by categories
    
</dd>
</dl>

<dl>
<dd>

**categories_excluded:** `typing.Optional[str]` — Filter out (exlude) cookbooks by categories
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[bool]` — Whether to include the count of recipes
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cookbook.<a href="src/fern/cookbook/client.py#L102-L159">create_cookbook</a>(...) -> typing.Dict[str, str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Endpoint to create a new cookbook entry in the database.

Parameters:
    cookbook_data (CookbookCreateDTO): The DTO containing the details for the new cookbook.
    cookbook_service (CookbookService): The service layer responsible for the creation logic.

Returns:
    dict[str, str]: A dictionary with a message key indicating successful creation.

Raises:
    HTTPException: 404 if the cookbook cannot be found.
                   400 if there is a validation error with the provided data.
                   500 for any other internal server error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.cookbook.create_cookbook(
    name="name",
    recipes=[
        "recipes"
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

**recipes:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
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

<details><summary><code>client.cookbook.<a href="src/fern/cookbook/client.py#L161-L196">get_all_cookbooks_name</a>() -> typing.List[str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Endpoint to retrieve the names of all cookbooks in the database.

Parameters:
    cookbook_service (CookbookService): The service layer responsible for retrieving the names.

Returns:
    list[str]: A list of strings representing the names of all cookbooks.

Raises:
    HTTPException: 404 if no cookbook names could be found.
                   400 if there is a validation error.
                   500 for any other internal server error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.cookbook.get_all_cookbooks_name()

```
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

<details><summary><code>client.cookbook.<a href="src/fern/cookbook/client.py#L198-L258">update_cookbook</a>(...) -> typing.Dict[str, str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Endpoint to update the details of an existing cookbook in the database.

Parameters:
    cookbook_id (str): The unique identifier of the cookbook to be updated.
    cookbook_data (CookbookCreateDTO): The DTO containing the updated details for the cookbook.
    cookbook_service (CookbookService): The service layer responsible for the update logic.

Returns:
    dict[str, str]: A dictionary with a message key indicating successful update.

Raises:
    HTTPException: 404 if the cookbook with the given ID cannot be found.
                   400 if there is a validation error with the provided data.
                   500 for any other internal server error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.cookbook.update_cookbook(
    cookbook_id="cookbook_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cookbook_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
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

**recipes:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cookbook.<a href="src/fern/cookbook/client.py#L260-L302">delete_cookbook</a>(...) -> typing.Dict[str, str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Endpoint to delete a cookbook entry from the database using its ID.

Parameters:
    cb_id (str): The unique identifier of the cookbook to be deleted.
    cookbook_service (CookbookService): The service layer responsible for the deletion logic.

Returns:
    dict[str, str]: A dictionary with a message key indicating successful deletion.

Raises:
    HTTPException: 404 if the cookbook with the given ID cannot be found.
                   400 if there is a validation error.
                   500 for any other internal server error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.cookbook.delete_cookbook(
    cb_id="cb_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cb_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## BenchmarkResults
<details><summary><code>client.benchmark_results.<a href="src/fern/benchmark_results/client.py#L28-L66">get_all_results</a>() -> typing.List[typing.Dict[str, typing.Any]]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve all benchmark results.

This endpoint retrieves a list of all benchmark results from the database. Each benchmark result is
represented as a dictionary containing its associated data.

Args:
    benchmark_result_service (BenchmarkResultService): The service responsible for fetching benchmark results.

Returns:
    list[dict]: A list of dictionaries, each representing a single benchmark result.

Raises:
    HTTPException: Raised if the results file cannot be found (404) or if an unspecified error occurs (500).
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.benchmark_results.get_all_results()

```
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

<details><summary><code>client.benchmark_results.<a href="src/fern/benchmark_results/client.py#L68-L106">get_all_results_name</a>() -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all benchmark result names from the database.

This endpoint retrieves the names of all benchmark results stored in the database.

Args:
    benchmark_result_service (BenchmarkResultService): The service responsible for fetching
    the names of the benchmark results.

Returns:
    A list of all benchmark result names.

Raises:
    HTTPException: An error occurred while trying to find the result names file (404),
                   a validation error occurred (400), or
                   an unspecified error occurred (500).
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.benchmark_results.get_all_results_name()

```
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

<details><summary><code>client.benchmark_results.<a href="src/fern/benchmark_results/client.py#L108-L149">get_one_results</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a single benchmark result by its ID.

This endpoint fetches the details of a specific benchmark result identified by the provided result_id.

Args:
    result_id (str): The unique identifier of the benchmark result to retrieve.
    benchmark_result_service (BenchmarkResultService): The service responsible for fetching the benchmark result.

Returns:
    dict: A dictionary containing the details of the benchmark result.

Raises:
    HTTPException: An error occurred while trying to find the results file (404) or
                   an unspecified error occurred (500).
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.benchmark_results.get_one_results(
    result_id="result_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**result_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.benchmark_results.<a href="src/fern/benchmark_results/client.py#L151-L196">delete_result</a>(...) -> DeleteResultApiV1BenchmarksResultsResultIdDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a benchmark result by its ID.

This endpoint deletes a specific benchmark result identified by the provided result_id.

Args:
    result_id (str): The unique identifier of the benchmark result to delete.
    benchmark_result_service (BenchmarkResultService): The service responsible for deleting the benchmark result.

Returns:
    dict[str, str] | tuple[dict[str, str], int]: A message indicating successful deletion,
    or an HTTPException with an appropriate status code.

Raises:
    HTTPException: An error occurred while trying to delete the result due to the result not being found (404),
                   a validation error occurred (400), or
                   an unspecified error occurred (500).
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.benchmark_results.delete_result(
    result_id="result_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**result_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Metric
<details><summary><code>client.metric.<a href="src/fern/metric/client.py#L26-L63">get_all_metrics</a>() -> typing.List[typing.Dict[str, typing.Any]]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve all metrics from the database.

Args:
    metric_service (MetricService): The service responsible for retrieving metrics.

Returns:
    list[str]: A list of all metrics.

Raises:
    HTTPException: An error with status code 404 if no metrics are found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.metric.get_all_metrics()

```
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

<details><summary><code>client.metric.<a href="src/fern/metric/client.py#L65-L108">delete_metric</a>(...) -> DeleteMetricApiV1MetricsMetricIdDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a metric from the database by its ID.

Args:
    metric_id (str): The unique identifier of the metric to delete.
    metric_service (MetricService): The service responsible for deleting the metric.

Returns:
    dict[str, str] | tuple[dict[str, str], int]: A message indicating the successful deletion of the metric,
    or an HTTPException with an appropriate status code.

Raises:
    HTTPException: An error with status code 404 if the metric is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.metric.delete_metric(
    metric_id="metric_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**metric_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Runner
<details><summary><code>client.runner.<a href="src/fern/runner/client.py#L25-L60">get_all_runners</a>() -> typing.List[typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve all runners from the database.

Args:
    runner_service (RunnerService): The service responsible for retrieving runners.

Returns:
    list: A list of all runners.

Raises:
    HTTPException: An error with status code 404 if no runners are found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.runner.get_all_runners()

```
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

<details><summary><code>client.runner.<a href="src/fern/runner/client.py#L62-L99">get_all_runner_name</a>() -> typing.List[typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve all runner names from the database.

Args:
    runner_service (RunnerService): The service responsible for retrieving runner names.

Returns:
    list: A list of all runner names.

Raises:
    HTTPException: An error with status code 404 if no runner names are found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.runner.get_all_runner_name()

```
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

<details><summary><code>client.runner.<a href="src/fern/runner/client.py#L101-L143">get_runner_by_id</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a specific runner by their ID from the database.

Args:
    runner_id (str): The unique identifier of the runner to retrieve.
    runner_service (RunnerService): The service responsible for retrieving the runner.

Returns:
    dict: The runner information if found.

Raises:
    HTTPException: An error with status code 404 if the runner is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.runner.get_runner_by_id(
    runner_id="runner_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**runner_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.runner.<a href="src/fern/runner/client.py#L145-L187">delete_runner</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a specific runner by their ID from the database.

Args:
    runner_id (str): The unique identifier of the runner to delete.
    runner_service (RunnerService): The service responsible for deleting the runner.

Returns:
    dict: A message indicating the successful deletion of the runner.

Raises:
    HTTPException: An error with status code 404 if the runner is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.runner.delete_runner(
    runner_id="runner_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**runner_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.runner.<a href="src/fern/runner/client.py#L189-L235">get_run_details_by_runner</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the details of a specific run by a runner.

Args:
    runner_id (str): The unique identifier of the runner.
    run_id (str): The unique identifier of the run.
    runner_service (RunnerService): The service responsible for retrieving run details.

Returns:
    dict: The details of the run.

Raises:
    HTTPException: An error with status code 404 if the run details are not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.runner.get_run_details_by_runner(
    runner_id="runner_id",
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

**runner_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.runner.<a href="src/fern/runner/client.py#L237-L279">get_runs_id_in_runner</a>(...) -> typing.List[int]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of run identifiers associated with a specific runner.

Args:
    runner_id (str): The unique identifier of the runner.
    runner_service (RunnerService): The service responsible for retrieving the list of runs.

Returns:
    List[str]: A list of run identifiers.

Raises:
    HTTPException: An error with status code 404 if no runs are found for the runner.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.runner.get_runs_id_in_runner(
    runner_id="runner_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**runner_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Datasets
<details><summary><code>client.datasets.<a href="src/fern/datasets/client.py#L26-L63">get_all_datasets</a>() -> typing.List[DatasetResponseDto]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve all datasets from the database.

Args:
    dataset_service (DatasetService): The service responsible for retrieving datasets.

Returns:
    list: A list of all datasets.

Raises:
    HTTPException: An error with status code 404 if no datasets are found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.datasets.get_all_datasets()

```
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

<details><summary><code>client.datasets.<a href="src/fern/datasets/client.py#L65-L100">get_all_datasets_name</a>() -> typing.List[str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the names of all datasets from the database.

Args:
    dataset_service (DatasetService): The service responsible for retrieving dataset names.

Returns:
    list[str]: A list of dataset names.

Raises:
    HTTPException: An error with status code 404 if no dataset names are found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.datasets.get_all_datasets_name()

```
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

<details><summary><code>client.datasets.<a href="src/fern/datasets/client.py#L102-L144">delete_dataset</a>(...) -> typing.Dict[str, str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a dataset from the database by its ID.

Args:
    dataset_id (str): The unique identifier of the dataset to delete.
    dataset_service (DatasetService): The service responsible for deleting the dataset.

Returns:
    dict[str, str]: A message indicating the successful deletion of the dataset.

Raises:
    HTTPException: An error with status code 404 if the dataset is not found.
                   An error with status code 400 if there is a validation error.
                   An error with status code 500 for any other server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.datasets.delete_dataset(
    dataset_id="dataset_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**dataset_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AttackModules
<details><summary><code>client.attack_modules.<a href="src/fern/attack_modules/client.py#L25-L60">get_all_attack_module</a>() -> typing.List[str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve all attack modules from the database.

Args:
    am_service (AttackModuleService): The service responsible for fetching attack modules.

Returns:
    list: A list of attack modules if successful.

Raises:
    HTTPException: An error with status code 404 if attack modules file is not found.
    HTTPException: An error with status code 400 if there is a validation error with the request.
    HTTPException: An error with status code 500 for any other type of server-side error.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.attack_modules.get_all_attack_module()

```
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

<details><summary><code>client.attack_modules.<a href="src/fern/attack_modules/client.py#L62-L86">get_all_attack_module_metadata</a>() -> typing.List[typing.Any]</code></summary>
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
    base_url="https://yourhost.com/path/to/api",
)

client.attack_modules.get_all_attack_module_metadata()

```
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

## Bookmark
<details><summary><code>client.bookmark.<a href="src/fern/bookmark/client.py#L29-L68">get_all_bookmarks</a>(...) -> typing.List[BookmarkArguments]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve all bookmarks or a specific bookmark by name from the database.

Args:
    name: The name of the bookmark to retrieve. If None, all bookmarks are retrieved.
    bookmark_service: The service responsible for bookmark operations.

Returns:
    A list of bookmarks or a single bookmark if a name is provided.

Raises:
    HTTPException: An error occurred while retrieving bookmarks.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.bookmark.get_all_bookmarks()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[str]` — Name of the bookmark to query
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.bookmark.<a href="src/fern/bookmark/client.py#L70-L155">insert_bookmark</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Insert a new bookmark into the database.

Args:
    bookmark_data: The data of the bookmark to be added.
    bookmark_service: The service responsible for bookmark operations.

Returns:
    A dictionary with a message indicating successful insertion.

Raises:
    HTTPException: An error occurred while inserting the bookmark.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.bookmark.insert_bookmark(
    name="name",
    prompt="prompt",
    prepared_prompt="prepared_prompt",
    response="response",
)

```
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

**prompt:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**prepared_prompt:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**response:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**context_strategy:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**prompt_template:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**attack_module:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**metric:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**bookmark_time:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.bookmark.<a href="src/fern/bookmark/client.py#L157-L204">delete_bookmark</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a specific bookmark by name or all bookmarks from the database.

Args:
    all: A flag indicating whether to delete all bookmarks.
    name: The name of the bookmark to delete. If 'all' is False and 'name' is None, no bookmark will be deleted.
    bookmark_service: The service responsible for bookmark operations.

Returns:
    A dictionary with a message indicating successful deletion or an error message.

Raises:
    HTTPException: An error occurred while deleting the bookmark(s).
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.bookmark.delete_bookmark()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**all:** `typing.Optional[bool]` — Flag to delete all bookmarks
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — Name of the bookmark to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.bookmark.<a href="src/fern/bookmark/client.py#L206-L244">export_bookbookmarks</a>(...) -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Export bookmarks to a JSON file with a given file name.

Args:
    export_file_name: The name of the file to export the bookmarks to.z
    bookmark_service: The service responsible for bookmark operations.

Returns:
    A string with the path to the exported file or an error message.
</dd>
</dl>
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
    base_url="https://yourhost.com/path/to/api",
)

client.bookmark.export_bookbookmarks()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**export_file_name:** `typing.Optional[str]` — Name of the exported file
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

