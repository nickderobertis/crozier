# Reference
## Profile
<details><summary><code>client.profile.<a href="src/fern/profile/client.py#L28-L52">get_limits</a>() -> LimitsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the limits of Public API usage for the current user
</dd>
</dl>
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

client.profile.get_limits()

```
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

<details><summary><code>client.profile.<a href="src/fern/profile/client.py#L54-L90">get_pastes</a>(...) -> PastesListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a list of pastes that belong to the current user
</dd>
</dl>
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

client.profile.get_pastes()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of pastes to skip
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of pastes to return
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.profile.<a href="src/fern/profile/client.py#L92-L116">get_profile</a>() -> GetProfileResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the profile of the current user
</dd>
</dl>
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

client.profile.get_profile()

```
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

## Pastes
<details><summary><code>client.pastes.<a href="src/fern/pastes/client.py#L30-L93">create_paste</a>(...) -> CreatePasteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new paste for the current user
### URL Shortening
Provide a valid URL in the `content` field to create a shortened URL paste:
- It will redirect the user to the target URL when accessed from the browser
- The `contentType` will be set to `url`
> [!note]
A valid URL is defined by the [WHATWG URL Specification](https://url.spec.whatwg.org/)<br />
Only **HTTP** and **HTTPS** protocols are allowed
</dd>
</dl>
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

client.pastes.create_paste(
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

**content:** `str` 

Content of the paste. Can be plain text or a valid URL for URL shortening.
When providing a URL, it will be automatically detected and treated as a shortened URL paste.
> [!note]
The length of the paste is counted by the number of [UTF-16 code units](https://en.wikipedia.org/wiki/UTF-16#Description)
    
</dd>
</dl>

<dl>
<dd>

**url:** `typing.Optional[str]` 

The URL of the paste, which can be used to access it.
Will be generated if not specified. Must not be used by existing paste
    
</dd>
</dl>

<dl>
<dd>

**expiration_time:** `typing.Optional[int]` — Expiration time in seconds. If not specified, paste will not expire
    
</dd>
</dl>

<dl>
<dd>

**code_language:** `typing.Optional[str]` — Optional code language for syntax highlighting
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pastes.<a href="src/fern/pastes/client.py#L95-L123">get_paste</a>(...) -> GetPasteModel</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a paste with the specified URL
</dd>
</dl>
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

client.pastes.get_paste(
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

**url:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pastes.<a href="src/fern/pastes/client.py#L125-L152">delete_paste</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a paste that belongs to the current user
</dd>
</dl>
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

client.pastes.delete_paste(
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

**url:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pastes.<a href="src/fern/pastes/client.py#L154-L204">update_paste</a>(...) -> CreatePasteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a paste that belongs to the current user. Only pastes with `contentType=text` can be updated.
At least one field must be not null for a successful response
</dd>
</dl>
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

client.pastes.update_paste(
    url_path_param="url",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**url_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**url:** `typing.Optional[str]` — The URL of the paste, which can be used to access it
    
</dd>
</dl>

<dl>
<dd>

**code_language:** `typing.Optional[str]` — Optional code language for syntax highlighting
    
</dd>
</dl>

<dl>
<dd>

**content:** `typing.Optional[str]` 

Content of the paste. Can be plain text or a valid URL for URL shortening.
> [!note]
The length of the paste is counted by the number of [UTF-16 code units](https://en.wikipedia.org/wiki/UTF-16#Description)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

