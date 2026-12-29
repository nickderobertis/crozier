# Reference
## Miscellaneous
<details><summary><code>client.miscellaneous.<a href="src/fern/miscellaneous/client.py#L25-L63">getinterstitialmarkup</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The Clerk interstitial endpoint serves an html page that loads clerk.js in order to check the user's authentication state.
It is used by Clerk SDKs when the user's authentication state cannot be immediately determined.
</dd>
</dl>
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

client.miscellaneous.getinterstitialmarkup()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**frontend_api:** `typing.Optional[str]` — The Frontend API key of your instance
    
</dd>
</dl>

<dl>
<dd>

**publishable_key:** `typing.Optional[str]` — The publishable key of your instance
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## JWKS
<details><summary><code>client.jwks.<a href="src/fern/jwks/client.py#L25-L48">getjsonwebkeyset</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the JSON Web Key Set of the instance
</dd>
</dl>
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

client.jwks.getjsonwebkeyset()

```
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

## Clients
<details><summary><code>client.clients.<a href="src/fern/clients/client.py#L30-L75">listsortedbycreationdate</a>(...) -> ClientsListSortedByCreationDateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a list of all clients. The clients are returned sorted by creation date,
with the newest clients appearing first.
Warning: the endpoint is being deprecated and will be removed in future versions.
</dd>
</dl>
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

client.clients.listsortedbycreationdate()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[float]` 

Applies a limit to the number of results returned.
Can be used for paginating the results together with `offset`.
Must be an integer greater than zero and less than 500.
By default, if not supplied, a limit of 10 is used.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[float]` 

Skip the first `offset` results when paginating.
Needs to be an integer greater or equal to zero.
To be used in conjunction with `limit`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clients.<a href="src/fern/clients/client.py#L77-L106">verifyclienttoken</a>(...) -> Client</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Verifies the client in the provided token
</dd>
</dl>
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

client.clients.verifyclienttoken()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**token:** `typing.Optional[str]` — A JWT Token that represents the active client.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clients.<a href="src/fern/clients/client.py#L108-L137">getdetails</a>(...) -> Client</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the details of a client.
</dd>
</dl>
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

client.clients.getdetails(
    client_id="client_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**client_id:** `str` — Client ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Email Addresses
<details><summary><code>client.email_addresses.<a href="src/fern/email_addresses/client.py#L30-L81">email_addresses_create_new_address</a>(...) -> EmailAddress</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new email address
</dd>
</dl>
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

client.email_addresses.email_addresses_create_new_address()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_id:** `typing.Optional[str]` — The ID representing the user
    
</dd>
</dl>

<dl>
<dd>

**email_address:** `typing.Optional[str]` — The new email address. Must adhere to the RFC 5322 specification for email address format.
    
</dd>
</dl>

<dl>
<dd>

**verified:** `typing.Optional[bool]` — When created, the email address will be marked as verified.
    
</dd>
</dl>

<dl>
<dd>

**primary:** `typing.Optional[bool]` 

Create this email address as the primary email address for the user.
Default: false, unless it is the first email address.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.email_addresses.<a href="src/fern/email_addresses/client.py#L83-L114">email_addresses_get_details</a>(...) -> EmailAddress</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the details of an email address.
</dd>
</dl>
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

client.email_addresses.email_addresses_get_details(
    email_address_id="email_address_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**email_address_id:** `str` — The ID of the email address to retrieve
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.email_addresses.<a href="src/fern/email_addresses/client.py#L116-L147">email_addresses_delete_by_id</a>(...) -> DeletedObject</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the email address with the given ID
</dd>
</dl>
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

client.email_addresses.email_addresses_delete_by_id(
    email_address_id="email_address_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**email_address_id:** `str` — The ID of the email address to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.email_addresses.<a href="src/fern/email_addresses/client.py#L149-L193">email_addresses_update_address</a>(...) -> EmailAddress</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates an email address.
</dd>
</dl>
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

client.email_addresses.email_addresses_update_address(
    email_address_id="email_address_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**email_address_id:** `str` — The ID of the email address to update
    
</dd>
</dl>

<dl>
<dd>

**verified:** `typing.Optional[bool]` — The email address will be marked as verified.
    
</dd>
</dl>

<dl>
<dd>

**primary:** `typing.Optional[bool]` — Set this email address as the primary email address for the user.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Phone Numbers
<details><summary><code>client.phone_numbers.<a href="src/fern/phone_numbers/client.py#L30-L88">phone_numbers_create_new_phone_number</a>(...) -> PhoneNumber</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new phone number
</dd>
</dl>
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

client.phone_numbers.phone_numbers_create_new_phone_number()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_id:** `typing.Optional[str]` — The ID representing the user
    
</dd>
</dl>

<dl>
<dd>

**phone_number:** `typing.Optional[str]` — The new phone number. Must adhere to the E.164 standard for phone number format.
    
</dd>
</dl>

<dl>
<dd>

**verified:** `typing.Optional[bool]` — When created, the phone number will be marked as verified.
    
</dd>
</dl>

<dl>
<dd>

**primary:** `typing.Optional[bool]` 

Create this phone number as the primary phone number for the user.
Default: false, unless it is the first phone number.
    
</dd>
</dl>

<dl>
<dd>

**reserved_for_second_factor:** `typing.Optional[bool]` 

Create this phone number as reserved for multi-factor authentication.
The phone number must also be verified.
If there are no other reserved second factors, the phone number will be set as the default second factor.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.phone_numbers.<a href="src/fern/phone_numbers/client.py#L90-L121">phone_numbers_get_details</a>(...) -> PhoneNumber</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the details of a phone number
</dd>
</dl>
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

client.phone_numbers.phone_numbers_get_details(
    phone_number_id="phone_number_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**phone_number_id:** `str` — The ID of the phone number to retrieve
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.phone_numbers.<a href="src/fern/phone_numbers/client.py#L123-L156">phone_numbers_delete_phone_number_by_id</a>(...) -> DeletedObject</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the phone number with the given ID
</dd>
</dl>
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

client.phone_numbers.phone_numbers_delete_phone_number_by_id(
    phone_number_id="phone_number_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**phone_number_id:** `str` — The ID of the phone number to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.phone_numbers.<a href="src/fern/phone_numbers/client.py#L158-L212">phone_numbers_update_details</a>(...) -> PhoneNumber</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a phone number
</dd>
</dl>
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

client.phone_numbers.phone_numbers_update_details(
    phone_number_id="phone_number_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**phone_number_id:** `str` — The ID of the phone number to update
    
</dd>
</dl>

<dl>
<dd>

**verified:** `typing.Optional[bool]` — The phone number will be marked as verified.
    
</dd>
</dl>

<dl>
<dd>

**primary:** `typing.Optional[bool]` — Set this phone number as the primary phone number for the user.
    
</dd>
</dl>

<dl>
<dd>

**reserved_for_second_factor:** `typing.Optional[bool]` 

Set this phone number as reserved for multi-factor authentication.
The phone number must also be verified.
If there are no other reserved second factors, the phone number will be set as the default second factor.
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.sessions.<a href="src/fern/sessions/client.py#L32-L95">listsortedbycreationdate</a>(...) -> SessionsListSortedByCreationDateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a list of all sessions.
The sessions are returned sorted by creation date, with the newest sessions appearing first.
**Deprecation Notice (2024-01-01):** All parameters were initially considered optional, however
moving forward at least one of `client_id` or `user_id` parameters should be provided.
</dd>
</dl>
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

client.sessions.listsortedbycreationdate()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**client_id:** `typing.Optional[str]` — List sessions for the given client
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `typing.Optional[str]` — List sessions for the given user
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[SessionsListSortedByCreationDateRequestStatus]` — Filter sessions by the provided status
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` 

Applies a limit to the number of results returned.
Can be used for paginating the results together with `offset`.
Must be an integer greater than zero and less than 500.
By default, if not supplied, a limit of 10 is used.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[float]` 

Skip the first `offset` results when paginating.
Needs to be an integer greater or equal to zero.
To be used in conjunction with `limit`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sessions.<a href="src/fern/sessions/client.py#L97-L126">getdetails</a>(...) -> Session</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the details of a session
</dd>
</dl>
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

client.sessions.getdetails(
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

**session_id:** `str` — The ID of the session
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sessions.<a href="src/fern/sessions/client.py#L128-L158">revokesession</a>(...) -> Session</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the status of a session as "revoked", which is an unauthenticated state.
In multi-session mode, a revoked session will still be returned along with its client object, however the user will need to sign in again.
</dd>
</dl>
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

client.sessions.revokesession(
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

**session_id:** `str` — The ID of the session
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sessions.<a href="src/fern/sessions/client.py#L160-L202">verifysession</a>(...) -> Session</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the session if it is authenticated, otherwise returns an error.
WARNING: This endpoint is deprecated and will be removed in future versions. We strongly recommend switching to networkless verification using short-lived session tokens,
         which is implemented transparently in all recent SDK versions (e.g. [NodeJS SDK](https://clerk.com/docs/backend-requests/handling/nodejs#clerk-express-require-auth)).
         For more details on how networkless verification works, refer to our [Session Tokens documentation](https://clerk.com/docs/backend-requests/resources/session-tokens).
</dd>
</dl>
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

client.sessions.verifysession(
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

**session_id:** `str` — The ID of the session
    
</dd>
</dl>

<dl>
<dd>

**token:** `typing.Optional[str]` 

The JWT that is sent via the `__session` cookie from your frontend.
Note: this JWT must be associated with the supplied session ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sessions.<a href="src/fern/sessions/client.py#L204-L241">createsessiontokenfromtemplate</a>(...) -> SessionsCreateSessionTokenFromTemplateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a JSON Web Token(JWT) based on a session and a JWT Template name defined for your instance
</dd>
</dl>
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

client.sessions.createsessiontokenfromtemplate(
    session_id="session_id",
    template_name="template_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**session_id:** `str` — The ID of the session
    
</dd>
</dl>

<dl>
<dd>

**template_name:** `str` — The name of the JWT Template defined in your instance (e.g. `custom_hasura`).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Email & SMS Templates
<details><summary><code>client.email_sms_templates.<a href="src/fern/email_sms_templates/client.py#L46-L87">email_sms_templates_list_sorted_by_position</a>(...) -> EmailSmsTemplatesListSortedByPositionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a list of all templates.
The templates are returned sorted by position.
</dd>
</dl>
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
from fern.email_sms_templates import EmailSmsTemplatesListSortedByPositionRequestTemplateType

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.email_sms_templates.email_sms_templates_list_sorted_by_position(
    template_type=EmailSmsTemplatesListSortedByPositionRequestTemplateType.EMAIL,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**template_type:** `EmailSmsTemplatesListSortedByPositionRequestTemplateType` — The type of templates to list (email or SMS)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.email_sms_templates.<a href="src/fern/email_sms_templates/client.py#L89-L134">email_sms_templates_get_template_details</a>(...) -> Template</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the details of a template
</dd>
</dl>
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
from fern.email_sms_templates import EmailSmsTemplatesGetTemplateDetailsRequestTemplateType

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.email_sms_templates.email_sms_templates_get_template_details(
    template_type=EmailSmsTemplatesGetTemplateDetailsRequestTemplateType.EMAIL,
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

**template_type:** `EmailSmsTemplatesGetTemplateDetailsRequestTemplateType` — The type of templates to retrieve (email or SMS)
    
</dd>
</dl>

<dl>
<dd>

**slug:** `str` — The slug (i.e. machine-friendly name) of the template to retrieve
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.email_sms_templates.<a href="src/fern/email_sms_templates/client.py#L136-L216">email_sms_templates_update_template_by_type_and_slug</a>(...) -> Template</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the existing template of the given type and slug
</dd>
</dl>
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
from fern.email_sms_templates import EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.email_sms_templates.email_sms_templates_update_template_by_type_and_slug(
    template_type=EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType.EMAIL,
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

**template_type:** `EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType` — The type of template to update
    
</dd>
</dl>

<dl>
<dd>

**slug:** `str` — The slug of the template to update
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The user-friendly name of the template
    
</dd>
</dl>

<dl>
<dd>

**subject:** `typing.Optional[str]` 

The email subject.
Applicable only to email templates.
    
</dd>
</dl>

<dl>
<dd>

**markup:** `typing.Optional[str]` — The editor markup used to generate the body of the template
    
</dd>
</dl>

<dl>
<dd>

**body:** `typing.Optional[str]` — The template body before variable interpolation
    
</dd>
</dl>

<dl>
<dd>

**delivered_by_clerk:** `typing.Optional[bool]` — Whether Clerk should deliver emails or SMS messages based on the current template
    
</dd>
</dl>

<dl>
<dd>

**from_email_name:** `typing.Optional[str]` 

The local part of the From email address that will be used for emails.
For example, in the address 'hello@example.com', the local part is 'hello'.
Applicable only to email templates.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.email_sms_templates.<a href="src/fern/email_sms_templates/client.py#L218-L263">email_sms_templates_revert_template</a>(...) -> Template</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reverts an updated template to its default state
</dd>
</dl>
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
from fern.email_sms_templates import EmailSmsTemplatesRevertTemplateRequestTemplateType

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.email_sms_templates.email_sms_templates_revert_template(
    template_type=EmailSmsTemplatesRevertTemplateRequestTemplateType.EMAIL,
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

**template_type:** `EmailSmsTemplatesRevertTemplateRequestTemplateType` — The type of template to revert
    
</dd>
</dl>

<dl>
<dd>

**slug:** `str` — The slug of the template to revert
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.email_sms_templates.<a href="src/fern/email_sms_templates/client.py#L265-L326">email_sms_templates_preview_template</a>(...) -> EmailSmsTemplatesPreviewTemplateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a preview of a template for a given template_type, slug and body
</dd>
</dl>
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

client.email_sms_templates.email_sms_templates_preview_template(
    template_type="template_type",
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

**template_type:** `str` — The type of template to preview
    
</dd>
</dl>

<dl>
<dd>

**slug:** `str` — The slug of the template to preview
    
</dd>
</dl>

<dl>
<dd>

**subject:** `typing.Optional[str]` 

The email subject.
Applicable only to email templates.
    
</dd>
</dl>

<dl>
<dd>

**body:** `typing.Optional[str]` — The template body before variable interpolation
    
</dd>
</dl>

<dl>
<dd>

**from_email_name:** `typing.Optional[str]` 

The local part of the From email address that will be used for emails.
For example, in the address 'hello@example.com', the local part is 'hello'.
Applicable only to email templates.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.email_sms_templates.<a href="src/fern/email_sms_templates/client.py#L328-L379">email_sms_templates_toggle_delivery_by_type_and_slug</a>(...) -> Template</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Toggles the delivery by Clerk for a template of a given type and slug.
If disabled, Clerk will not deliver the resulting email or SMS.
The app developer will need to listen to the `email.created` or `sms.created` webhooks in order to handle delivery themselves.
</dd>
</dl>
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
from fern.email_sms_templates import EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.email_sms_templates.email_sms_templates_toggle_delivery_by_type_and_slug(
    template_type=EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType.EMAIL,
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

**template_type:** `EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType` — The type of template to toggle delivery for
    
</dd>
</dl>

<dl>
<dd>

**slug:** `str` — The slug of the template for which to toggle delivery
    
</dd>
</dl>

<dl>
<dd>

**delivered_by_clerk:** `typing.Optional[bool]` — Whether Clerk should deliver emails or SMS messages based on the current template
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.users.<a href="src/fern/users/client.py#L40-L171">listsortedbycreationdate</a>(...) -> UsersListSortedByCreationDateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a list of all users.
The users are returned sorted by creation date, with the newest users appearing first.
</dd>
</dl>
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

client.users.listsortedbycreationdate()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**email_address:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Returns users with the specified email addresses.
Accepts up to 100 email addresses.
Any email addresses not found are ignored.
    
</dd>
</dl>

<dl>
<dd>

**phone_number:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Returns users with the specified phone numbers.
Accepts up to 100 phone numbers.
Any phone numbers not found are ignored.
    
</dd>
</dl>

<dl>
<dd>

**external_id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Returns users with the specified external ids.
For each external id, the `+` and `-` can be
prepended to the id, which denote whether the
respective external id should be included or
excluded from the result set.
Accepts up to 100 external ids.
Any external ids not found are ignored.
    
</dd>
</dl>

<dl>
<dd>

**username:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Returns users with the specified usernames.
Accepts up to 100 usernames.
Any usernames not found are ignored.
    
</dd>
</dl>

<dl>
<dd>

**web3wallet:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Returns users with the specified web3 wallet addresses.
Accepts up to 100 web3 wallet addresses.
Any web3 wallet addressed not found are ignored.
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Returns users with the user ids specified.
For each user id, the `+` and `-` can be
prepended to the id, which denote whether the
respective user id should be included or
excluded from the result set.
Accepts up to 100 user ids.
Any user ids not found are ignored.
    
</dd>
</dl>

<dl>
<dd>

**organization_id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Returns users that have memberships to the
given organizations.
For each organization id, the `+` and `-` can be
prepended to the id, which denote whether the
respective organization should be included or
excluded from the result set.
Accepts up to 100 organization ids.
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` 

Returns users that match the given query.
For possible matches, we check the email addresses, phone numbers, usernames, web3 wallets, user ids, first and last names.
The query value doesn't need to match the exact value you are looking for, it is capable of partial matches as well.
    
</dd>
</dl>

<dl>
<dd>

**last_active_at_since:** `typing.Optional[int]` 

Returns users that had session activity since the given date, with day precision.
Providing a value with higher precision than day will result in an error.
Example: use 1700690400000 to retrieve users that had session activity from 2023-11-23 until the current day.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` 

Applies a limit to the number of results returned.
Can be used for paginating the results together with `offset`.
Must be an integer greater than zero and less than 500.
By default, if not supplied, a limit of 10 is used.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[float]` 

Skip the first `offset` results when paginating.
Needs to be an integer greater or equal to zero.
To be used in conjunction with `limit`.
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` 

Allows to return users in a particular order.
At the moment, you can order the returned users by their `created_at`,`updated_at`,`email_address`,`web3wallet`,`first_name`,`last_name`,`phone_number`,`username`,`last_active_at`,`last_sign_in_at`.
In order to specify the direction, you can use the `+/-` symbols prepended in the property to order by.
For example, if you want users to be returned in descending order according to their `created_at` property, you can use `-created_at`.
If you don't use `+` or `-`, then `+` is implied. We only support one `order_by` parameter, and if multiple `order_by` parameters are provided, we will only keep the first one. For example,
if you pass `order_by=username&order_by=created_at`, we will consider only the first `order_by` parameter, which is `username`. The `created_at` parameter will be ignored in this case.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L173-L425">createnewuser</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new user. Your user management settings determine how you should setup your user model.

Any email address and phone number created using this method will be marked as verified.

Note: If you are performing a migration, check out our guide on [zero downtime migrations](https://clerk.com/docs/deployments/migrate-overview).

A rate limit rule of 20 requests per 10 seconds is applied to this endpoint.
</dd>
</dl>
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

client.users.createnewuser()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**external_id:** `typing.Optional[str]` 

The ID of the user as used in your external systems or your previous authentication solution.
Must be unique across your instance.
    
</dd>
</dl>

<dl>
<dd>

**first_name:** `typing.Optional[str]` — The first name to assign to the user
    
</dd>
</dl>

<dl>
<dd>

**last_name:** `typing.Optional[str]` — The last name to assign to the user
    
</dd>
</dl>

<dl>
<dd>

**email_address:** `typing.Optional[typing.List[str]]` 

Email addresses to add to the user.
Must be unique across your instance.
The first email address will be set as the user's primary email address.
    
</dd>
</dl>

<dl>
<dd>

**phone_number:** `typing.Optional[typing.List[str]]` 

Phone numbers to add to the user.
Must be unique across your instance.
The first phone number will be set as the user's primary phone number.
    
</dd>
</dl>

<dl>
<dd>

**web3wallet:** `typing.Optional[typing.List[str]]` 

Web3 wallets to add to the user.
Must be unique across your instance.
The first wallet will be set as the user's primary wallet.
    
</dd>
</dl>

<dl>
<dd>

**username:** `typing.Optional[str]` 

The username to give to the user.
It must be unique across your instance.
    
</dd>
</dl>

<dl>
<dd>

**password:** `typing.Optional[str]` 

The plaintext password to give the user.
Must be at least 8 characters long, and can not be in any list of hacked passwords.
    
</dd>
</dl>

<dl>
<dd>

**password_digest:** `typing.Optional[str]` 

In case you already have the password digests and not the passwords, you can use them for the newly created user via this property.
The digests should be generated with one of the supported algorithms.
The hashing algorithm can be specified using the `password_hasher` property.
    
</dd>
</dl>

<dl>
<dd>

**password_hasher:** `typing.Optional[UsersCreateNewUserRequestPasswordHasher]` 

The hashing algorithm that was used to generate the password digest.
The algorithms we support at the moment are [bcrypt](https://en.wikipedia.org/wiki/Bcrypt), [bcrypt_sha256_django](https://docs.djangoproject.com/en/4.0/topics/auth/passwords/),
[md5](https://en.wikipedia.org/wiki/MD5), pbkdf2_sha256, [pbkdf2_sha256_django](https://docs.djangoproject.com/en/4.0/topics/auth/passwords/),
[phpass](https://www.openwall.com/phpass/), [scrypt_firebase](https://firebaseopensource.com/projects/firebase/scrypt/),
[scrypt_werkzeug](https://werkzeug.palletsprojects.com/en/3.0.x/utils/#werkzeug.security.generate_password_hash), [sha256](https://en.wikipedia.org/wiki/SHA-2)
and the [argon2](https://argon2.online/) variants argon2i and argon2id.

If you need support for any particular hashing algorithm, [please let us know](https://clerk.com/support).

Note: for password hashers considered insecure (at this moment MD5 and SHA256), the corresponding user password hashes will be transparently migrated to Bcrypt (a secure hasher) upon the user's first successful password sign in.
Insecure schemes are marked with `(insecure)` in the list below.

Each of the supported hashers expects the incoming digest to be in a particular format. Specifically:

**bcrypt:** The digest should be of the following form:

`$<algorithm version>$<cost>$<salt & hash>`

**bcrypt_sha256_django:** This is the Django-specific variant of Bcrypt, using SHA256 hashing function. The format should be as follows (as exported from Django):

`bcrypt_sha256$$<algorithm version>$<cost>$<salt & hash>`

**md5** (insecure): The digest should follow the regular form e.g.:

`5f4dcc3b5aa765d61d8327deb882cf99`

**pbkdf2_sha256:** This is the PBKDF2 algorithm using the SHA256 hashing function. The format should be as follows:

`pbkdf2_sha256$<iterations>$<salt>$<hash>`

Note: Both the salt and the hash are expected to be base64-encoded.

**pbkdf2_sha256_django:** This is the Django-specific variant of PBKDF2 and the digest should have the following format (as exported from Django):

`pbkdf2_sha256$<iterations>$<salt>$<hash>`

Note: The salt is expected to be un-encoded, the hash is expected base64-encoded.

**pbkdf2_sha1:** This is similar to pkbdf2_sha256_django, but with two differences:
1. uses sha1 instead of sha256
2. accepts the hash as a hex-encoded string

The format is the following:

`pbkdf2_sha1$<iterations>$<salt>$<hash-as-hex-string>`

**phpass:** Portable public domain password hashing framework for use in PHP applications. Digests hashed with phpass have the following sections:

The format is the following:

`$P$<rounds><salt><encoded-checksum>`

- $P$ is the prefix used to identify phpass hashes.
- rounds is a single character encoding a 6-bit integer representing the number of rounds used.
- salt is eight characters drawn from [./0-9A-Za-z], providing a 48-bit salt.
- checksum is 22 characters drawn from the same set, encoding the 128-bit checksum with MD5.

**scrypt_firebase:** The Firebase-specific variant of scrypt.
The value is expected to have 6 segments separated by the $ character and include the following information:

_hash:_ The actual Base64 hash. This can be retrieved when exporting the user from Firebase.
_salt:_ The salt used to generate the above hash. Again, this is given when exporting the user.
_signer key:_ The base64 encoded signer key.
_salt separator:_ The base64 encoded salt separator.
_rounds:_ The number of rounds the algorithm needs to run.
_memory cost:_ The cost of the algorithm run

The first 2 (hash and salt) are per user and can be retrieved when exporting the user from Firebase.
The other 4 values (signer key, salt separator, rounds and memory cost) are project-wide settings and can be retrieved from the project's password hash parameters.

Once you have all these, you can combine it in the following format and send this as the digest in order for Clerk to accept it:

`<hash>$<salt>$<signer key>$<salt separator>$<rounds>$<memory cost>`

**scrypt_werkzeug:** The Werkzeug-specific variant of scrypt.

  The value is expected to have 3 segments separated by the $ character and include the following information:

  _algorithm args:_ The algorithm used to generate the hash.
  _salt:_ The salt used to generate the above hash.
  _hash:_ The actual Base64 hash.

  The algorithm args are the parameters used to generate the hash and are included in the digest.

**argon2i:** Algorithms in the argon2 family generate digests that encode the following information:

_version (v):_ The argon version, version 19 is assumed
_memory (m):_ The memory used by the algorithm (in kibibytes)
_iterations (t):_ The number of iterations to perform
_parallelism (p):_ The number of threads to use

Parts are demarcated by the `$` character, with the first part identifying the algorithm variant.
The middle part is a comma-separated list of the encoding options (memory, iterations, parallelism).
The final part is the actual digest.

`$argon2i$v=19$m=4096,t=3,p=1$4t6CL3P7YiHBtwESXawI8Hm20zJj4cs7/4/G3c187e0$m7RQFczcKr5bIR0IIxbpO2P0tyrLjf3eUW3M3QSwnLc`

**argon2id:** See the previous algorithm for an explanation of the formatting.

For the argon2id case, the value of the algorithm in the first part of the digest is `argon2id`:

`$argon2id$v=19$m=64,t=4,p=8$Z2liZXJyaXNo$iGXEpMBTDYQ8G/71tF0qGjxRHEmR3gpGULcE93zUJVU`

**sha256** (insecure): The digest should be a 64-length hex string, e.g.:

`9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08`
    
</dd>
</dl>

<dl>
<dd>

**skip_password_checks:** `typing.Optional[bool]` 

When set to `true` all password checks are skipped.
It is recommended to use this method only when migrating plaintext passwords to Clerk.
Upon migration the user base should be prompted to pick stronger password.
    
</dd>
</dl>

<dl>
<dd>

**skip_password_requirement:** `typing.Optional[bool]` 

When set to `true`, `password` is not required anymore when creating the user and can be omitted.
This is useful when you are trying to create a user that doesn't have a password, in an instance that is using passwords.
Please note that you cannot use this flag if password is the only way for a user to sign into your instance.
    
</dd>
</dl>

<dl>
<dd>

**totp_secret:** `typing.Optional[str]` 

In case TOTP is configured on the instance, you can provide the secret to enable it on the newly created user without the need to reset it.
Please note that currently the supported options are:
* Period: 30 seconds
* Code length: 6 digits
* Algorithm: SHA1
    
</dd>
</dl>

<dl>
<dd>

**backup_codes:** `typing.Optional[typing.List[str]]` 

If Backup Codes are configured on the instance, you can provide them to enable it on the newly created user without the need to reset them.
You must provide the backup codes in plain format or the corresponding bcrypt digest.
    
</dd>
</dl>

<dl>
<dd>

**public_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` — Metadata saved on the user, that is visible to both your Frontend and Backend APIs
    
</dd>
</dl>

<dl>
<dd>

**private_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` — Metadata saved on the user, that is only visible to your Backend API
    
</dd>
</dl>

<dl>
<dd>

**unsafe_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` 

Metadata saved on the user, that can be updated from both the Frontend and Backend APIs.
Note: Since this data can be modified from the frontend, it is not guaranteed to be safe.
    
</dd>
</dl>

<dl>
<dd>

**created_at:** `typing.Optional[str]` — A custom date/time denoting _when_ the user signed up to the application, specified in RFC3339 format (e.g. `2012-10-20T07:15:20.902Z`).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L427-L506">gettotalcount</a>(...) -> TotalCount</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a total count of all users that match the given filtering criteria.
</dd>
</dl>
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

client.users.gettotalcount()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**email_address:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Counts users with the specified email addresses.
Accepts up to 100 email addresses.
Any email addresses not found are ignored.
    
</dd>
</dl>

<dl>
<dd>

**phone_number:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Counts users with the specified phone numbers.
Accepts up to 100 phone numbers.
Any phone numbers not found are ignored.
    
</dd>
</dl>

<dl>
<dd>

**external_id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Counts users with the specified external ids.
Accepts up to 100 external ids.
Any external ids not found are ignored.
    
</dd>
</dl>

<dl>
<dd>

**username:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Counts users with the specified usernames.
Accepts up to 100 usernames.
Any usernames not found are ignored.
    
</dd>
</dl>

<dl>
<dd>

**web3wallet:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Counts users with the specified web3 wallet addresses.
Accepts up to 100 web3 wallet addresses.
Any web3 wallet addressed not found are ignored.
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Counts users with the user ids specified.
Accepts up to 100 user ids.
Any user ids not found are ignored.
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` 

Counts users that match the given query.
For possible matches, we check the email addresses, phone numbers, usernames, web3 wallets, user ids, first and last names.
The query value doesn't need to match the exact value you are looking for, it is capable of partial matches as well.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L508-L537">getuserdetails</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the details of a user
</dd>
</dl>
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

client.users.getuserdetails(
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

**user_id:** `str` — The ID of the user to retrieve
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L539-L568">deleteuserbyid</a>(...) -> DeletedObject</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the specified user
</dd>
</dl>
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

client.users.deleteuserbyid(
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

**user_id:** `str` — The ID of the user to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L570-L848">updateuserattributes</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a user's attributes.

You can set the user's primary contact identifiers (email address and phone numbers) by updating the `primary_email_address_id` and `primary_phone_number_id` attributes respectively.
Both IDs should correspond to verified identifications that belong to the user.

You can remove a user's username by setting the username attribute to null or the blank string "".
This is a destructive action; the identification will be deleted forever.
Usernames can be removed only if they are optional in your instance settings and there's at least one other identifier which can be used for authentication.

This endpoint allows changing a user's password. When passing the `password` parameter directly you have two further options.
You can ignore the password policy checks for your instance by setting the `skip_password_checks` parameter to `true`.
You can also choose to sign the user out of all their active sessions on any device once the password is updated. Just set `sign_out_of_other_sessions` to `true`.
</dd>
</dl>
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

client.users.updateuserattributes(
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

**user_id:** `str` — The ID of the user to update
    
</dd>
</dl>

<dl>
<dd>

**external_id:** `typing.Optional[str]` 

The ID of the user as used in your external systems or your previous authentication solution.
Must be unique across your instance.
    
</dd>
</dl>

<dl>
<dd>

**first_name:** `typing.Optional[str]` — The first name to assign to the user
    
</dd>
</dl>

<dl>
<dd>

**last_name:** `typing.Optional[str]` — The last name to assign to the user
    
</dd>
</dl>

<dl>
<dd>

**primary_email_address_id:** `typing.Optional[str]` 

The ID of the email address to set as primary.
It must be verified, and present on the current user.
    
</dd>
</dl>

<dl>
<dd>

**notify_primary_email_address_changed:** `typing.Optional[bool]` 

If set to `true`, the user will be notified that their primary email address has changed.
By default, no notification is sent.
    
</dd>
</dl>

<dl>
<dd>

**primary_phone_number_id:** `typing.Optional[str]` 

The ID of the phone number to set as primary.
It must be verified, and present on the current user.
    
</dd>
</dl>

<dl>
<dd>

**primary_web3wallet_id:** `typing.Optional[str]` 

The ID of the web3 wallets to set as primary.
It must be verified, and present on the current user.
    
</dd>
</dl>

<dl>
<dd>

**username:** `typing.Optional[str]` 

The username to give to the user.
It must be unique across your instance.
    
</dd>
</dl>

<dl>
<dd>

**profile_image_id:** `typing.Optional[str]` — The ID of the image to set as the user's profile image
    
</dd>
</dl>

<dl>
<dd>

**password:** `typing.Optional[str]` 

The plaintext password to give the user.
Must be at least 8 characters long, and can not be in any list of hacked passwords.
    
</dd>
</dl>

<dl>
<dd>

**password_digest:** `typing.Optional[str]` 

In case you already have the password digests and not the passwords, you can use them for the newly created user via this property.
The digests should be generated with one of the supported algorithms.
The hashing algorithm can be specified using the `password_hasher` property.
    
</dd>
</dl>

<dl>
<dd>

**password_hasher:** `typing.Optional[UsersUpdateUserAttributesRequestPasswordHasher]` 

The hashing algorithm that was used to generate the password digest.
The algorithms we support at the moment are [bcrypt](https://en.wikipedia.org/wiki/Bcrypt), [bcrypt_sha256_django](https://docs.djangoproject.com/en/4.0/topics/auth/passwords/),
[md5](https://en.wikipedia.org/wiki/MD5), pbkdf2_sha256, [pbkdf2_sha256_django](https://docs.djangoproject.com/en/4.0/topics/auth/passwords/),
[phpass](https://www.openwall.com/phpass/), [scrypt_firebase](https://firebaseopensource.com/projects/firebase/scrypt/),
[sha256](https://en.wikipedia.org/wiki/SHA-2), [scrypt_werkzeug](https://werkzeug.palletsprojects.com/en/3.0.x/utils/#werkzeug.security.generate_password_hash)
and the [argon2](https://argon2.online/) variants argon2i and argon2id.

If you need support for any particular hashing algorithm, [please let us know](https://clerk.com/support).

Note: for password hashers considered insecure (at this moment MD5 and SHA256), the corresponding user password hashes will be transparently migrated to Bcrypt (a secure hasher) upon the user's first successful password sign in.
Insecure schemes are marked with `(insecure)` in the list below.

Each of the supported hashers expects the incoming digest to be in a particular format. Specifically:

**bcrypt:** The digest should be of the following form:

`$<algorithm version>$<cost>$<salt & hash>`

**bcrypt_sha256_django:** This is the Django-specific variant of Bcrypt, using SHA256 hashing function. The format should be as follows (as exported from Django):

`bcrypt_sha256$$<algorithm version>$<cost>$<salt & hash>`

**md5** (insecure): The digest should follow the regular form e.g.:

`5f4dcc3b5aa765d61d8327deb882cf99`

**pbkdf2_sha256:** This is the PBKDF2 algorithm using the SHA256 hashing function. The format should be as follows:

`pbkdf2_sha256$<iterations>$<salt>$<hash>`

Note: Both the salt and the hash are expected to be base64-encoded.

**pbkdf2_sha256_django:** This is the Django-specific variant of PBKDF2 and the digest should have the following format (as exported from Django):

`pbkdf2_sha256$<iterations>$<salt>$<hash>`

Note: The salt is expected to be un-encoded, the hash is expected base64-encoded.

**pbkdf2_sha1:** This is similar to pkbdf2_sha256_django, but with two differences:
1. uses sha1 instead of sha256
2. accepts the hash as a hex-encoded string

The format is the following:

`pbkdf2_sha1$<iterations>$<salt>$<hash-as-hex-string>`

**phpass:** Portable public domain password hashing framework for use in PHP applications. Digests hashed with phpass have the following sections:

The format is the following:

`$P$<rounds><salt><encoded-checksum>`

- $P$ is the prefix used to identify phpass hashes.
- rounds is a single character encoding a 6-bit integer representing the number of rounds used.
- salt is eight characters drawn from [./0-9A-Za-z], providing a 48-bit salt.
- checksum is 22 characters drawn from the same set, encoding the 128-bit checksum with MD5.

**scrypt_firebase:** The Firebase-specific variant of scrypt.
The value is expected to have 6 segments separated by the $ character and include the following information:

_hash:_ The actual Base64 hash. This can be retrieved when exporting the user from Firebase.
_salt:_ The salt used to generate the above hash. Again, this is given when exporting the user.
_signer key:_ The base64 encoded signer key.
_salt separator:_ The base64 encoded salt separator.
_rounds:_ The number of rounds the algorithm needs to run.
_memory cost:_ The cost of the algorithm run

The first 2 (hash and salt) are per user and can be retrieved when exporting the user from Firebase.
The other 4 values (signer key, salt separator, rounds and memory cost) are project-wide settings and can be retrieved from the project's password hash parameters.

Once you have all these, you can combine it in the following format and send this as the digest in order for Clerk to accept it:

`<hash>$<salt>$<signer key>$<salt separator>$<rounds>$<memory cost>`

**scrypt_werkzeug:** The Werkzeug-specific variant of scrypt.

The value is expected to have 3 segments separated by the $ character and include the following information:

_algorithm args:_ The algorithm used to generate the hash.
_salt:_ The salt used to generate the above hash.
_hash:_ The actual Base64 hash.

The algorithm args are the parameters used to generate the hash and are included in the digest.

**argon2i:** Algorithms in the argon2 family generate digests that encode the following information:

_version (v):_ The argon version, version 19 is assumed
_memory (m):_ The memory used by the algorithm (in kibibytes)
_iterations (t):_ The number of iterations to perform
_parallelism (p):_ The number of threads to use

Parts are demarcated by the `$` character, with the first part identifying the algorithm variant.
The middle part is a comma-separated list of the encoding options (memory, iterations, parallelism).
The final part is the actual digest.

`$argon2i$v=19$m=4096,t=3,p=1$4t6CL3P7YiHBtwESXawI8Hm20zJj4cs7/4/G3c187e0$m7RQFczcKr5bIR0IIxbpO2P0tyrLjf3eUW3M3QSwnLc`

**argon2id:** See the previous algorithm for an explanation of the formatting.

For the argon2id case, the value of the algorithm in the first part of the digest is `argon2id`:

`$argon2id$v=19$m=64,t=4,p=8$Z2liZXJyaXNo$iGXEpMBTDYQ8G/71tF0qGjxRHEmR3gpGULcE93zUJVU`

**sha256** (insecure): The digest should be a 64-length hex string, e.g.:

`9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08`
    
</dd>
</dl>

<dl>
<dd>

**skip_password_checks:** `typing.Optional[bool]` — Set it to `true` if you're updating the user's password and want to skip any password policy settings check. This parameter can only be used when providing a `password`.
    
</dd>
</dl>

<dl>
<dd>

**sign_out_of_other_sessions:** `typing.Optional[bool]` — Set to `true` to sign out the user from all their active sessions once their password is updated. This parameter can only be used when providing a `password`.
    
</dd>
</dl>

<dl>
<dd>

**totp_secret:** `typing.Optional[str]` 

In case TOTP is configured on the instance, you can provide the secret to enable it on the specific user without the need to reset it.
Please note that currently the supported options are:
* Period: 30 seconds
* Code length: 6 digits
* Algorithm: SHA1
    
</dd>
</dl>

<dl>
<dd>

**backup_codes:** `typing.Optional[typing.List[str]]` 

If Backup Codes are configured on the instance, you can provide them to enable it on the specific user without the need to reset them.
You must provide the backup codes in plain format or the corresponding bcrypt digest.
    
</dd>
</dl>

<dl>
<dd>

**public_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` — Metadata saved on the user, that is visible to both your Frontend and Backend APIs
    
</dd>
</dl>

<dl>
<dd>

**private_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` — Metadata saved on the user, that is only visible to your Backend API
    
</dd>
</dl>

<dl>
<dd>

**unsafe_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` 

Metadata saved on the user, that can be updated from both the Frontend and Backend APIs.
Note: Since this data can be modified from the frontend, it is not guaranteed to be safe.
    
</dd>
</dl>

<dl>
<dd>

**delete_self_enabled:** `typing.Optional[bool]` — If true, the user can delete themselves with the Frontend API.
    
</dd>
</dl>

<dl>
<dd>

**create_organization_enabled:** `typing.Optional[bool]` — If true, the user can create organizations with the Frontend API.
    
</dd>
</dl>

<dl>
<dd>

**created_at:** `typing.Optional[str]` — A custom date/time denoting _when_ the user signed up to the application, specified in RFC3339 format (e.g. `2012-10-20T07:15:20.902Z`).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L850-L879">markbanned</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Marks the given user as banned, which means that all their sessions are revoked and they are not allowed to sign in again.
</dd>
</dl>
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

client.users.markbanned(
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

**user_id:** `str` — The ID of the user to ban
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L881-L910">removebanfromuser</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes the ban mark from the given user.
</dd>
</dl>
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

client.users.removebanfromuser(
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

**user_id:** `str` — The ID of the user to unban
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L912-L942">lockuser</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Marks the given user as locked, which means they are not allowed to sign in again until the lock expires.
Lock duration can be configured in the instance's restrictions settings.
</dd>
</dl>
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

client.users.lockuser(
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

**user_id:** `str` — The ID of the user to lock
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L944-L973">removelock</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes the lock from the given user.
</dd>
</dl>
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

client.users.removelock(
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

**user_id:** `str` — The ID of the user to unlock
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L975-L1013">setprofileimage</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a user's profile image
</dd>
</dl>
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

client.users.setprofileimage(
    user_id="user_id",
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

**user_id:** `str` — The ID of the user to update the profile image for
    
</dd>
</dl>

<dl>
<dd>

**file:** `typing.Optional[core.File]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L1015-L1044">deleteprofileimage</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a user's profile image
</dd>
</dl>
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

client.users.deleteprofileimage(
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

**user_id:** `str` — The ID of the user to delete the profile image for
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L1046-L1110">mergeusermetadataattributes</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a user's metadata attributes by merging existing values with the provided parameters.

This endpoint behaves differently than the *Update a user* endpoint.
Metadata values will not be replaced entirely.
Instead, a deep merge will be performed.
Deep means that any nested JSON objects will be merged as well.

You can remove metadata keys at any level by setting their value to `null`.
</dd>
</dl>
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

client.users.mergeusermetadataattributes(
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

**user_id:** `str` — The ID of the user whose metadata will be updated and merged
    
</dd>
</dl>

<dl>
<dd>

**public_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` 

Metadata saved on the user, that is visible to both your frontend and backend.
The new object will be merged with the existing value.
    
</dd>
</dl>

<dl>
<dd>

**private_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` 

Metadata saved on the user that is only visible to your backend.
The new object will be merged with the existing value.
    
</dd>
</dl>

<dl>
<dd>

**unsafe_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` 

Metadata saved on the user, that can be updated from both the Frontend and Backend APIs.
The new object will be merged with the existing value.

Note: Since this data can be modified from the frontend, it is not guaranteed to be safe.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L1112-L1148">getoauthaccesstoken</a>(...) -> UsersGetOAuthAccessTokenResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetch the corresponding OAuth access token for a user that has previously authenticated with a particular OAuth provider.
For OAuth 2.0, if the access token has expired and we have a corresponding refresh token, the access token will be refreshed transparently the new one will be returned.
</dd>
</dl>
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

client.users.getoauthaccesstoken(
    user_id="user_id",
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

**user_id:** `str` — The ID of the user for which to retrieve the OAuth access token
    
</dd>
</dl>

<dl>
<dd>

**provider:** `str` — The ID of the OAuth provider (e.g. `oauth_google`)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L1150-L1199">getorganizationmemberships</a>(...) -> OrganizationMemberships</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a paginated list of the user's organization memberships
</dd>
</dl>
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

client.users.getorganizationmemberships(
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

**user_id:** `str` — The ID of the user whose organization memberships we want to retrieve
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` 

Applies a limit to the number of results returned.
Can be used for paginating the results together with `offset`.
Must be an integer greater than zero and less than 500.
By default, if not supplied, a limit of 10 is used.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[float]` 

Skip the first `offset` results when paginating.
Needs to be an integer greater or equal to zero.
To be used in conjunction with `limit`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L1201-L1237">verifypassword</a>(...) -> UsersVerifyPasswordResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Check that the user's password matches the supplied input.
Useful for custom auth flows and re-verification.
</dd>
</dl>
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

client.users.verifypassword(
    user_id="user_id",
    password="password",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_id:** `str` — The ID of the user for whom to verify the password
    
</dd>
</dl>

<dl>
<dd>

**password:** `str` — The user password to verify
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L1239-L1277">verifytotp</a>(...) -> UsersVerifyTotpResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Verify that the provided TOTP or backup code is valid for the user.
Verifying a backup code will result it in being consumed (i.e. it will
become invalid).
Useful for custom auth flows and re-verification.
</dd>
</dl>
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

client.users.verifytotp(
    user_id="user_id",
    code="code",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_id:** `str` — The ID of the user for whom to verify the TOTP
    
</dd>
</dl>

<dl>
<dd>

**code:** `str` — The TOTP or backup code to verify
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L1279-L1310">disablemfa</a>(...) -> UsersDisableMfaResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Disable all of a user's MFA methods (e.g. OTP sent via SMS, TOTP on their authenticator app) at once.
</dd>
</dl>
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

client.users.disablemfa(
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

**user_id:** `str` — The ID of the user whose MFA methods are to be disabled
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Invitations
<details><summary><code>client.invitations.<a href="src/fern/invitations/client.py#L32-L79">listallnonrevoked</a>(...) -> InvitationsListAllNonRevokedResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all non-revoked invitations for your application, sorted by creation date
</dd>
</dl>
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

client.invitations.listallnonrevoked()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[float]` 

Applies a limit to the number of results returned.
Can be used for paginating the results together with `offset`.
Must be an integer greater than zero and less than 500.
By default, if not supplied, a limit of 10 is used.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[float]` 

Skip the first `offset` results when paginating.
Needs to be an integer greater or equal to zero.
To be used in conjunction with `limit`.
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[InvitationsListAllNonRevokedRequestStatus]` — Filter invitations based on their status
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.invitations.<a href="src/fern/invitations/client.py#L81-L144">createnewinvitation</a>(...) -> Invitation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new invitation for the given email address and sends the invitation email.
Keep in mind that you cannot create an invitation if there is already one for the given email address.
Also, trying to create an invitation for an email address that already exists in your application will result to an error.
</dd>
</dl>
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

client.invitations.createnewinvitation(
    email_address="email_address",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**email_address:** `str` — The email address the invitation will be sent to
    
</dd>
</dl>

<dl>
<dd>

**public_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` 

Metadata that will be attached to the newly created invitation.
The value of this property should be a well-formed JSON object.
Once the user accepts the invitation and signs up, these metadata will end up in the user's public metadata.
    
</dd>
</dl>

<dl>
<dd>

**redirect_url:** `typing.Optional[str]` 

Optional URL which specifies where to redirect the user once they click the invitation link.
This is only required if you have implemented a [custom flow](https://clerk.com/docs/authentication/invitations#custom-flow) and you're not using Clerk Hosted Pages or Clerk Components.
    
</dd>
</dl>

<dl>
<dd>

**notify:** `typing.Optional[bool]` 

Optional flag which denotes whether an email invitation should be sent to the given email address.
Defaults to true.
    
</dd>
</dl>

<dl>
<dd>

**ignore_existing:** `typing.Optional[bool]` — Whether an invitation should be created if there is already an existing invitation for this email address, or it's claimed by another user.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.invitations.<a href="src/fern/invitations/client.py#L146-L180">revokeinvitation</a>(...) -> InvitationsRevokeInvitationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Revokes the given invitation.
Revoking an invitation will prevent the user from using the invitation link that was sent to them.
However, it doesn't prevent the user from signing up if they follow the sign up flow.
Only active (i.e. non-revoked) invitations can be revoked.
</dd>
</dl>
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

client.invitations.revokeinvitation(
    invitation_id="invitation_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**invitation_id:** `str` — The ID of the invitation to be revoked
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Allow-list / Block-list
<details><summary><code>client.allow_list_block_list.<a href="src/fern/allow_list_block_list/client.py#L35-L61">allowlist_blocklist_list_allowed_identifiers</a>() -> AllowlistBlocklistListAllowedIdentifiersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a list of all identifiers allowed to sign up to an instance
</dd>
</dl>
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

client.allow_list_block_list.allowlist_blocklist_list_allowed_identifiers()

```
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

<details><summary><code>client.allow_list_block_list.<a href="src/fern/allow_list_block_list/client.py#L63-L105">allowlist_blocklist_add_identifier_to_allow_list</a>(...) -> AllowlistIdentifier</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create an identifier allowed to sign up to an instance
</dd>
</dl>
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

client.allow_list_block_list.allowlist_blocklist_add_identifier_to_allow_list(
    identifier="identifier",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**identifier:** `str` 

The identifier to be added in the allow-list.
This can be an email address, a phone number or a web3 wallet.
    
</dd>
</dl>

<dl>
<dd>

**notify:** `typing.Optional[bool]` 

This flag denotes whether the given identifier will receive an invitation to join the application.
Note that this only works for email address and phone number identifiers.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.allow_list_block_list.<a href="src/fern/allow_list_block_list/client.py#L107-L140">allowlist_blocklist_delete_identifier</a>(...) -> DeletedObject</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete an identifier from the instance allow-list
</dd>
</dl>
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

client.allow_list_block_list.allowlist_blocklist_delete_identifier(
    identifier_id="identifier_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**identifier_id:** `str` — The ID of the identifier to delete from the allow-list
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.allow_list_block_list.<a href="src/fern/allow_list_block_list/client.py#L142-L168">allowlist_blocklist_list_blocked_identifiers</a>() -> BlocklistIdentifiers</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a list of all identifiers which are not allowed to access an instance
</dd>
</dl>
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

client.allow_list_block_list.allowlist_blocklist_list_blocked_identifiers()

```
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

<details><summary><code>client.allow_list_block_list.<a href="src/fern/allow_list_block_list/client.py#L170-L204">allowlist_blocklist_add_identifier</a>(...) -> BlocklistIdentifier</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create an identifier that is blocked from accessing an instance
</dd>
</dl>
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

client.allow_list_block_list.allowlist_blocklist_add_identifier(
    identifier="identifier",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**identifier:** `str` 

The identifier to be added in the block-list.
This can be an email address, a phone number or a web3 wallet.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.allow_list_block_list.<a href="src/fern/allow_list_block_list/client.py#L206-L239">allowlist_blocklist_delete_identifier_from_blocklist</a>(...) -> DeletedObject</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete an identifier from the instance block-list
</dd>
</dl>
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

client.allow_list_block_list.allowlist_blocklist_delete_identifier_from_blocklist(
    identifier_id="identifier_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**identifier_id:** `str` — The ID of the identifier to delete from the block-list
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Beta Features
<details><summary><code>client.beta_features.<a href="src/fern/beta_features/client.py#L29-L93">beta_features_update_instance_settings</a>(...) -> BetaFeaturesUpdateInstanceSettingsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the settings of an instance
</dd>
</dl>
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

client.beta_features.beta_features_update_instance_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**restricted_to_allowlist:** `typing.Optional[bool]` — Whether sign up is restricted to email addresses, phone numbers and usernames that are on the allowlist.
    
</dd>
</dl>

<dl>
<dd>

**from_email_address:** `typing.Optional[str]` 

The local part of the email address from which authentication-related emails (e.g. OTP code, magic links) will be sent.
Only alphanumeric values are allowed.
Note that this value should contain only the local part of the address (e.g. `foo` for `foo@example.com`).
    
</dd>
</dl>

<dl>
<dd>

**progressive_sign_up:** `typing.Optional[bool]` — Enable the Progressive Sign Up algorithm. Refer to the [docs](https://clerk.com/docs/upgrade-guides/progressive-sign-up) for more info.
    
</dd>
</dl>

<dl>
<dd>

**session_token_template:** `typing.Optional[str]` — The name of the JWT Template used to augment your session tokens. To disable this, pass an empty string.
    
</dd>
</dl>

<dl>
<dd>

**enhanced_email_deliverability:** `typing.Optional[bool]` 

The "enhanced_email_deliverability" feature will send emails from "verifications@clerk.dev" instead of your domain.
This can be helpful if you do not have a high domain reputation.
    
</dd>
</dl>

<dl>
<dd>

**test_mode:** `typing.Optional[bool]` 

Toggles test mode for this instance, allowing the use of test email addresses and phone numbers.
Defaults to true for development instances.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta_features.<a href="src/fern/beta_features/client.py#L95-L129">beta_features_update_production_instance_domain</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Change the domain of a production instance.

Changing the domain requires updating the [DNS records](https://clerk.com/docs/deployments/overview#dns-records) accordingly, deploying new [SSL certificates](https://clerk.com/docs/deployments/overview#deploy), updating your Social Connection's redirect URLs and setting the new keys in your code.

WARNING: Changing your domain will invalidate all current user sessions (i.e. users will be logged out). Also, while your application is being deployed, a small downtime is expected to occur.
</dd>
</dl>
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

client.beta_features.beta_features_update_production_instance_domain()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**home_url:** `typing.Optional[str]` — The new home URL of the production instance e.g. https://www.example.com
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.beta_features.<a href="src/fern/beta_features/client.py#L131-L165">beta_features_update_instance_domain</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Change the domain of a production instance.

Changing the domain requires updating the [DNS records](https://clerk.com/docs/deployments/overview#dns-records) accordingly, deploying new [SSL certificates](https://clerk.com/docs/deployments/overview#deploy), updating your Social Connection's redirect URLs and setting the new keys in your code.

WARNING: Changing your domain will invalidate all current user sessions (i.e. users will be logged out). Also, while your application is being deployed, a small downtime is expected to occur.
</dd>
</dl>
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

client.beta_features.beta_features_update_instance_domain()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**home_url:** `typing.Optional[str]` — The new home URL of the production instance e.g. https://www.example.com
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Actor Tokens
<details><summary><code>client.actor_tokens.<a href="src/fern/actor_tokens/client.py#L29-L86">actor_tokens_create_token</a>(...) -> ActorToken</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create an actor token that can be used to impersonate the given user.
The `actor` parameter needs to include at least a "sub" key whose value is the ID of the actor (impersonating) user.
</dd>
</dl>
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

client.actor_tokens.actor_tokens_create_token(
    user_id="user_id",
    actor={
        "sub": "user_2OEpKhcCN1Lat9NQ0G6puh7q5Rb"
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

**user_id:** `str` — The ID of the user that can use the newly created sign in token.
    
</dd>
</dl>

<dl>
<dd>

**actor:** `typing.Dict[str, typing.Any]` 

The actor payload. It needs to include a sub property which should contain the ID of the actor.
This whole payload will be also included in the JWT session token.
    
</dd>
</dl>

<dl>
<dd>

**expires_in_seconds:** `typing.Optional[int]` 

Optional parameter to specify the life duration of the actor token in seconds.
By default, the duration is 1 hour.
    
</dd>
</dl>

<dl>
<dd>

**session_max_duration_in_seconds:** `typing.Optional[int]` 

The maximum duration that the session which will be created by the generated actor token should last.
By default, the duration of a session created via an actor token, lasts 30 minutes.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.actor_tokens.<a href="src/fern/actor_tokens/client.py#L88-L119">actor_tokens_revoke_token</a>(...) -> ActorToken</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Revokes a pending actor token.
</dd>
</dl>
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

client.actor_tokens.actor_tokens_revoke_token(
    actor_token_id="actor_token_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**actor_token_id:** `str` — The ID of the actor token to be revoked.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Domains
<details><summary><code>client.domains.<a href="src/fern/domains/client.py#L31-L56">getalldomains</a>() -> Domains</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Use this endpoint to get a list of all domains for an instance.
The response will contain the primary domain for the instance and any satellite domains. Each domain in the response contains information about the URLs where Clerk operates and the required CNAME targets.
</dd>
</dl>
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

client.domains.getalldomains()

```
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

<details><summary><code>client.domains.<a href="src/fern/domains/client.py#L58-L107">addsatellitedomain</a>(...) -> Domain</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add a new domain for your instance.
Useful in the case of multi-domain instances, allows adding satellite domains to an instance.
The new domain must have a `name`. The domain name can contain the port for development instances, like `localhost:3000`.
At the moment, instances can have only one primary domain, so the `is_satellite` parameter must be set to `true`.
If you're planning to configure the new satellite domain to run behind a proxy, pass the `proxy_url` parameter accordingly.
</dd>
</dl>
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

client.domains.addsatellitedomain(
    name="name",
    is_satellite=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — The new domain name. Can contain the port for development instances.
    
</dd>
</dl>

<dl>
<dd>

**is_satellite:** `bool` — Marks the new domain as satellite. Only `true` is accepted at the moment.
    
</dd>
</dl>

<dl>
<dd>

**proxy_url:** `typing.Optional[str]` — The full URL of the proxy which will forward requests to the Clerk Frontend API for this domain. Applicable only to production instances.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.domains.<a href="src/fern/domains/client.py#L109-L141">deletesatellitedomain</a>(...) -> DeletedObject</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a satellite domain for the instance.
It is currently not possible to delete the instance's primary domain.
</dd>
</dl>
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

client.domains.deletesatellitedomain(
    domain_id="domain_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**domain_id:** `str` — The ID of the domain that will be deleted. Must be a satellite domain.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.domains.<a href="src/fern/domains/client.py#L143-L197">updatedomain</a>(...) -> Domain</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The `proxy_url` can be updated only for production instances.
Update one of the instance's domains. Both primary and satellite domains can be updated.
If you choose to use Clerk via proxy, use this endpoint to specify the `proxy_url`.
Whenever you decide you'd rather switch to DNS setup for Clerk, simply set `proxy_url`
to `null` for the domain. When you update a production instance's primary domain name,
you have to make sure that you've completed all the necessary setup steps for DNS and
emails to work. Expect downtime otherwise. Updating a primary domain's name will also
update the instance's home origin, affecting the default application paths.
</dd>
</dl>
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

client.domains.updatedomain(
    domain_id="domain_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**domain_id:** `str` — The ID of the domain that will be updated.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 

The new domain name. For development instances, can contain the port,
i.e `myhostname:3000`. For production instances, must be a valid FQDN,
i.e `mysite.com`. Cannot contain protocol scheme.
    
</dd>
</dl>

<dl>
<dd>

**proxy_url:** `typing.Optional[str]` 

The full URL of the proxy that will forward requests to Clerk's Frontend API.
Can only be updated for production instances.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Instance Settings
<details><summary><code>client.instance_settings.<a href="src/fern/instance_settings/client.py#L30-L105">instance_settings_update_instance_settings</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the settings of an instance
</dd>
</dl>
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

client.instance_settings.instance_settings_update_instance_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**test_mode:** `typing.Optional[bool]` 

Toggles test mode for this instance, allowing the use of test email addresses and phone numbers.
Defaults to true for development instances.
    
</dd>
</dl>

<dl>
<dd>

**hibp:** `typing.Optional[bool]` — Whether the instance should be using the HIBP service to check passwords for breaches
    
</dd>
</dl>

<dl>
<dd>

**enhanced_email_deliverability:** `typing.Optional[bool]` 

The "enhanced_email_deliverability" feature will send emails from "verifications@clerk.dev" instead of your domain.
This can be helpful if you do not have a high domain reputation.
    
</dd>
</dl>

<dl>
<dd>

**support_email:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**clerk_js_version:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**development_origin:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**allowed_origins:** `typing.Optional[typing.List[str]]` 

For browser-like stacks such as browser extensions, Electron, or Capacitor.js the instance allowed origins need to be updated with the request origin value.
For Chrome extensions popup, background, or service worker pages the origin is chrome-extension://extension_uiid. For Electron apps the default origin is http://localhost:3000. For Capacitor, the origin is capacitor://localhost.
    
</dd>
</dl>

<dl>
<dd>

**cookieless_dev:** `typing.Optional[bool]` 

Whether the instance should operate in cookieless development mode (i.e. without third-party cookies).
Deprecated: Please use `url_based_session_syncing` instead.
    
</dd>
</dl>

<dl>
<dd>

**url_based_session_syncing:** `typing.Optional[bool]` — Whether the instance should use URL-based session syncing in development mode (i.e. without third-party cookies).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.instance_settings.<a href="src/fern/instance_settings/client.py#L107-L153">instance_settings_update_restrictions</a>(...) -> InstanceRestrictions</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the restriction settings of an instance
</dd>
</dl>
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

client.instance_settings.instance_settings_update_restrictions()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**allowlist:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**blocklist:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**block_email_subaddresses:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**block_disposable_email_domains:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.instance_settings.<a href="src/fern/instance_settings/client.py#L155-L217">instance_settings_update_organization_settings</a>(...) -> OrganizationSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the organization settings of the instance
</dd>
</dl>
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

client.instance_settings.instance_settings_update_organization_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**max_allowed_memberships:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**admin_delete_enabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**domains_enabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**domains_enrollment_modes:** `typing.Optional[typing.List[str]]` 

Specify which enrollment modes to enable for your Organization Domains.
Supported modes are 'automatic_invitation' & 'automatic_suggestion'.
    
</dd>
</dl>

<dl>
<dd>

**creator_role_id:** `typing.Optional[str]` — Specify what the default organization role is for an organization creator.
    
</dd>
</dl>

<dl>
<dd>

**domains_default_role_id:** `typing.Optional[str]` — Specify what the default organization role is for the organization domains.
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L26-L50">createsvixapp</a>() -> SvixUrl</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a Svix app and associate it with the current instance
</dd>
</dl>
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

client.webhooks.createsvixapp()

```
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

<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L52-L75">deletesvixapp</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a Svix app and disassociate it from the current instance
</dd>
</dl>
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

client.webhooks.deletesvixapp()

```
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

<details><summary><code>client.webhooks.<a href="src/fern/webhooks/client.py#L77-L101">generatesvixdashboardurl</a>() -> SvixUrl</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generate a new url for accessing the Svix's management dashboard for that particular instance
</dd>
</dl>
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

client.webhooks.generatesvixdashboardurl()

```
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

## JWT Templates
<details><summary><code>client.jwt_templates.<a href="src/fern/jwt_templates/client.py#L31-L55">jwt_templates_list_all_templates</a>() -> JwtTemplatesListAllTemplatesResponse</code></summary>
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

client.jwt_templates.jwt_templates_list_all_templates()

```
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

<details><summary><code>client.jwt_templates.<a href="src/fern/jwt_templates/client.py#L57-L122">jwt_templates_create_template</a>(...) -> JwtTemplate</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new JWT template
</dd>
</dl>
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

client.jwt_templates.jwt_templates_create_template()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[str]` — JWT template name
    
</dd>
</dl>

<dl>
<dd>

**claims:** `typing.Optional[typing.Dict[str, typing.Any]]` — JWT template claims in JSON format
    
</dd>
</dl>

<dl>
<dd>

**lifetime:** `typing.Optional[float]` — JWT token lifetime
    
</dd>
</dl>

<dl>
<dd>

**allowed_clock_skew:** `typing.Optional[float]` — JWT token allowed clock skew
    
</dd>
</dl>

<dl>
<dd>

**custom_signing_key:** `typing.Optional[bool]` — Whether a custom signing key/algorithm is also provided for this template
    
</dd>
</dl>

<dl>
<dd>

**signing_algorithm:** `typing.Optional[str]` — The custom signing algorithm to use when minting JWTs
    
</dd>
</dl>

<dl>
<dd>

**signing_key:** `typing.Optional[str]` — The custom signing private key to use when minting JWTs
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.jwt_templates.<a href="src/fern/jwt_templates/client.py#L124-L155">jwt_templates_get_template_details</a>(...) -> JwtTemplate</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the details of a given JWT template
</dd>
</dl>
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

client.jwt_templates.jwt_templates_get_template_details(
    template_id="template_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**template_id:** `str` — JWT Template ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.jwt_templates.<a href="src/fern/jwt_templates/client.py#L157-L188">jwt_templates_delete_template_by_id</a>(...) -> DeletedObject</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>


</dd>
</dl>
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

client.jwt_templates.jwt_templates_delete_template_by_id(
    template_id="template_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**template_id:** `str` — JWT Template ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.jwt_templates.<a href="src/fern/jwt_templates/client.py#L190-L262">jwt_templates_update_template_by_id</a>(...) -> JwtTemplate</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates an existing JWT template
</dd>
</dl>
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

client.jwt_templates.jwt_templates_update_template_by_id(
    template_id="template_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**template_id:** `str` — The ID of the JWT template to update
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — JWT template name
    
</dd>
</dl>

<dl>
<dd>

**claims:** `typing.Optional[typing.Dict[str, typing.Any]]` — JWT template claims in JSON format
    
</dd>
</dl>

<dl>
<dd>

**lifetime:** `typing.Optional[float]` — JWT token lifetime
    
</dd>
</dl>

<dl>
<dd>

**allowed_clock_skew:** `typing.Optional[float]` — JWT token allowed clock skew
    
</dd>
</dl>

<dl>
<dd>

**custom_signing_key:** `typing.Optional[bool]` — Whether a custom signing key/algorithm is also provided for this template
    
</dd>
</dl>

<dl>
<dd>

**signing_algorithm:** `typing.Optional[str]` — The custom signing algorithm to use when minting JWTs
    
</dd>
</dl>

<dl>
<dd>

**signing_key:** `typing.Optional[str]` — The custom signing private key to use when minting JWTs
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Organizations
<details><summary><code>client.organizations.<a href="src/fern/organizations/client.py#L33-L102">listsortedbycreationdate</a>(...) -> Organizations</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This request returns the list of organizations for an instance.
Results can be paginated using the optional `limit` and `offset` query parameters.
The organizations are ordered by descending creation date.
Most recent organizations will be returned first.
</dd>
</dl>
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

client.organizations.listsortedbycreationdate()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[float]` 

Applies a limit to the number of results returned.
Can be used for paginating the results together with `offset`.
Must be an integer greater than zero and less than 500.
By default, if not supplied, a limit of 10 is used.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[float]` 

Skip the first `offset` results when paginating.
Needs to be an integer greater or equal to zero.
To be used in conjunction with `limit`.
    
</dd>
</dl>

<dl>
<dd>

**include_members_count:** `typing.Optional[bool]` — Flag to denote whether the member counts of each organization should be included in the response or not.
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` 

Returns organizations with ID, name, or slug that match the given query.
Uses exact match for organization ID and partial match for name and slug.
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` 

Allows to return organizations in a particular order.
At the moment, you can order the returned organizations either by their `name`, `created_at` or `members_count`.
In order to specify the direction, you can use the `+/-` symbols prepended in the property to order by.
For example, if you want organizations to be returned in descending order according to their `created_at` property, you can use `-created_at`.
If you don't use `+` or `-`, then `+` is implied.
Defaults to `-created_at`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organizations.<a href="src/fern/organizations/client.py#L104-L177">createneworganization</a>(...) -> Organization</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new organization with the given name for an instance.
In order to successfully create an organization you need to provide the ID of the User who will become the organization administrator.
You can specify an optional slug for the new organization.
If provided, the organization slug can contain only lowercase alphanumeric characters (letters and digits) and the dash "-".
Organization slugs must be unique for the instance.
You can provide additional metadata for the organization and set any custom attribute you want.
Organizations support private and public metadata.
Private metadata can only be accessed from the Backend API.
Public metadata can be accessed from the Backend API, and are read-only from the Frontend API.
</dd>
</dl>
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

client.organizations.createneworganization(
    name="name",
    created_by="created_by",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — The name of the new organization
    
</dd>
</dl>

<dl>
<dd>

**created_by:** `str` — The ID of the User who will become the administrator for the new organization
    
</dd>
</dl>

<dl>
<dd>

**private_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` — Metadata saved on the organization, accessible only from the Backend API
    
</dd>
</dl>

<dl>
<dd>

**public_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` — Metadata saved on the organization, read-only from the Frontend API and fully accessible (read/write) from the Backend API
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 

A slug for the new organization.
Can contain only lowercase alphanumeric characters and the dash "-".
Must be unique for the instance.
    
</dd>
</dl>

<dl>
<dd>

**max_allowed_memberships:** `typing.Optional[int]` — The maximum number of memberships allowed for this organization
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organizations.<a href="src/fern/organizations/client.py#L179-L210">getbyidorslug</a>(...) -> Organization</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetches the organization whose ID or slug matches the provided `id_or_slug` URL query parameter.
</dd>
</dl>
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

client.organizations.getbyidorslug(
    organization_id="organization_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — The ID or slug of the organization
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organizations.<a href="src/fern/organizations/client.py#L212-L245">deleteorganization</a>(...) -> DeletedObject</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the given organization.
Please note that deleting an organization will also delete all memberships and invitations.
This is not reversible.
</dd>
</dl>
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

client.organizations.deleteorganization(
    organization_id="organization_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — The ID of the organization to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organizations.<a href="src/fern/organizations/client.py#L247-L314">updateorganization</a>(...) -> Organization</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates an existing organization
</dd>
</dl>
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

client.organizations.updateorganization(
    organization_id="organization_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — The ID of the organization to update
    
</dd>
</dl>

<dl>
<dd>

**public_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` — Metadata saved on the organization, that is visible to both your frontend and backend.
    
</dd>
</dl>

<dl>
<dd>

**private_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` — Metadata saved on the organization that is only visible to your backend.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The new name of the organization
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` — The new slug of the organization, which needs to be unique in the instance
    
</dd>
</dl>

<dl>
<dd>

**max_allowed_memberships:** `typing.Optional[int]` — The maximum number of memberships allowed for this organization
    
</dd>
</dl>

<dl>
<dd>

**admin_delete_enabled:** `typing.Optional[bool]` — If true, an admin can delete this organization with the Frontend API.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organizations.<a href="src/fern/organizations/client.py#L316-L368">mergeorganizationmetadata</a>(...) -> Organization</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update organization metadata attributes by merging existing values with the provided parameters.
Metadata values will be updated via a deep merge.
Deep meaning that any nested JSON objects will be merged as well.
You can remove metadata keys at any level by setting their value to `null`.
</dd>
</dl>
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

client.organizations.mergeorganizationmetadata(
    organization_id="organization_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — The ID of the organization for which metadata will be merged or updated
    
</dd>
</dl>

<dl>
<dd>

**public_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` 

Metadata saved on the organization, that is visible to both your frontend and backend.
The new object will be merged with the existing value.
    
</dd>
</dl>

<dl>
<dd>

**private_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` 

Metadata saved on the organization that is only visible to your backend.
The new object will be merged with the existing value.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organizations.<a href="src/fern/organizations/client.py#L370-L418">updateorganizationlogo</a>(...) -> OrganizationWithLogo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Set or replace an organization's logo, by uploading an image file.
This endpoint uses the `multipart/form-data` request content type and accepts a file of image type.
The file size cannot exceed 10MB.
Only the following file content types are supported: `image/jpeg`, `image/png`, `image/gif`, `image/webp`, `image/x-icon`, `image/vnd.microsoft.icon`.
</dd>
</dl>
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

client.organizations.updateorganizationlogo(
    organization_id="organization_id",
    file="example_file",
    uploader_user_id="uploader_user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — The ID of the organization for which to upload a logo
    
</dd>
</dl>

<dl>
<dd>

**uploader_user_id:** `str` — The ID of the user that will be credited with the image upload.
    
</dd>
</dl>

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

<details><summary><code>client.organizations.<a href="src/fern/organizations/client.py#L420-L451">removelogo</a>(...) -> Organization</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the organization's logo.
</dd>
</dl>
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

client.organizations.removelogo(
    organization_id="organization_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — The ID of the organization for which the logo will be deleted.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Organization Invitations
<details><summary><code>client.organization_invitations.<a href="src/fern/organization_invitations/client.py#L34-L92">organization_invitations_list</a>(...) -> OrganizationInvitations</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This request returns the list of organization invitations.
Results can be paginated using the optional `limit` and `offset` query parameters.
You can filter them by providing the 'status' query parameter, that accepts multiple values.
The organization invitations are ordered by descending creation date.
Most recent invitations will be returned first.
Any invitations created as a result of an Organization Domain are not included in the results.
</dd>
</dl>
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

client.organization_invitations.organization_invitations_list(
    organization_id="organization_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — The organization ID.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` 

Applies a limit to the number of results returned.
Can be used for paginating the results together with `offset`.
Must be an integer greater than zero and less than 500.
By default, if not supplied, a limit of 10 is used.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[float]` 

Skip the first `offset` results when paginating.
Needs to be an integer greater or equal to zero.
To be used in conjunction with `limit`.
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[OrganizationInvitationsListRequestStatus]` — Filter organization invitations based on their status
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organization_invitations.<a href="src/fern/organization_invitations/client.py#L94-L180">organization_invitations_create_and_send</a>(...) -> OrganizationInvitation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new organization invitation and sends an email to the provided `email_address` with a link to accept the invitation and join the organization.
You can specify the `role` for the invited organization member.

New organization invitations get a "pending" status until they are revoked by an organization administrator or accepted by the invitee.

The request body supports passing an optional `redirect_url` parameter.
When the invited user clicks the link to accept the invitation, they will be redirected to the URL provided.
Use this parameter to implement a custom invitation acceptance flow.

You must specify the ID of the user that will send the invitation with the `inviter_user_id` parameter.
That user must be a member with administrator privileges in the organization.
Only "admin" members can create organization invitations.

You can optionally provide public and private metadata for the organization invitation.
The public metadata are visible by both the Frontend and the Backend whereas the private ones only by the Backend.
When the organization invitation is accepted, the metadata will be transferred to the newly created organization membership.
</dd>
</dl>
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

client.organization_invitations.organization_invitations_create_and_send(
    organization_id="organization_id",
    email_address="email_address",
    inviter_user_id="inviter_user_id",
    role="role",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — The ID of the organization for which to send the invitation
    
</dd>
</dl>

<dl>
<dd>

**email_address:** `str` — The email address of the new member that is going to be invited to the organization
    
</dd>
</dl>

<dl>
<dd>

**inviter_user_id:** `str` 

The ID of the user that invites the new member to the organization.
Must be an administrator in the organization.
    
</dd>
</dl>

<dl>
<dd>

**role:** `str` — The role of the new member in the organization
    
</dd>
</dl>

<dl>
<dd>

**public_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` — Metadata saved on the organization invitation, read-only from the Frontend API and fully accessible (read/write) from the Backend API.
    
</dd>
</dl>

<dl>
<dd>

**private_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` — Metadata saved on the organization invitation, fully accessible (read/write) from the Backend API but not visible from the Frontend API.
    
</dd>
</dl>

<dl>
<dd>

**redirect_url:** `typing.Optional[str]` — Optional URL that the invitee will be redirected to once they accept the invitation by clicking the join link in the invitation email.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organization_invitations.<a href="src/fern/organization_invitations/client.py#L182-L240">organization_invitations_bulk_create_and_send</a>(...) -> OrganizationInvitations</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates new organization invitations in bulk and sends out emails to the provided email addresses with a link to accept the invitation and join the organization.
You can specify a different `role` for each invited organization member.
New organization invitations get a "pending" status until they are revoked by an organization administrator or accepted by the invitee.
The request body supports passing an optional `redirect_url` parameter for each invitation.
When the invited user clicks the link to accept the invitation, they will be redirected to the provided URL.
Use this parameter to implement a custom invitation acceptance flow.
You must specify the ID of the user that will send the invitation with the `inviter_user_id` parameter. Each invitation
can have a different inviter user.
Inviter users must be members with administrator privileges in the organization.
Only "admin" members can create organization invitations.
You can optionally provide public and private metadata for each organization invitation. The public metadata are visible
by both the Frontend and the Backend, whereas the private metadata are only visible by the Backend.
When the organization invitation is accepted, the metadata will be transferred to the newly created organization membership.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, OrganizationInvitationsBulkCreateAndSendRequestItem
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.organization_invitations.organization_invitations_bulk_create_and_send(
    organization_id="organization_id",
    request=[
        OrganizationInvitationsBulkCreateAndSendRequestItem(
            email_address="email_address",
            inviter_user_id="inviter_user_id",
            role="role",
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

**organization_id:** `str` — The organization ID.
    
</dd>
</dl>

<dl>
<dd>

**request:** `OrganizationInvitationsBulkCreateAndSendRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organization_invitations.<a href="src/fern/organization_invitations/client.py#L242-L296">organization_invitations_list_pending</a>(...) -> OrganizationInvitations</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This request returns the list of organization invitations with "pending" status.
These are the organization invitations that can still be used to join the organization, but have not been accepted by the invited user yet.
Results can be paginated using the optional `limit` and `offset` query parameters.
The organization invitations are ordered by descending creation date.
Most recent invitations will be returned first.
Any invitations created as a result of an Organization Domain are not included in the results.
</dd>
</dl>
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

client.organization_invitations.organization_invitations_list_pending(
    organization_id="organization_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — The organization ID.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` 

Applies a limit to the number of results returned.
Can be used for paginating the results together with `offset`.
Must be an integer greater than zero and less than 500.
By default, if not supplied, a limit of 10 is used.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[float]` 

Skip the first `offset` results when paginating.
Needs to be an integer greater or equal to zero.
To be used in conjunction with `limit`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organization_invitations.<a href="src/fern/organization_invitations/client.py#L298-L335">organization_invitations_get_by_id</a>(...) -> OrganizationInvitation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Use this request to get an existing organization invitation by ID.
</dd>
</dl>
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

client.organization_invitations.organization_invitations_get_by_id(
    organization_id="organization_id",
    invitation_id="invitation_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — The organization ID.
    
</dd>
</dl>

<dl>
<dd>

**invitation_id:** `str` — The organization invitation ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organization_invitations.<a href="src/fern/organization_invitations/client.py#L337-L388">organization_invitations_revoke_invitation</a>(...) -> OrganizationInvitation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Use this request to revoke a previously issued organization invitation.
Revoking an organization invitation makes it invalid; the invited user will no longer be able to join the organization with the revoked invitation.
Only organization invitations with "pending" status can be revoked.
The request needs the `requesting_user_id` parameter to specify the user which revokes the invitation.
Only users with "admin" role can revoke invitations.
</dd>
</dl>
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

client.organization_invitations.organization_invitations_revoke_invitation(
    organization_id="organization_id",
    invitation_id="invitation_id",
    requesting_user_id="requesting_user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — The organization ID.
    
</dd>
</dl>

<dl>
<dd>

**invitation_id:** `str` — The organization invitation ID.
    
</dd>
</dl>

<dl>
<dd>

**requesting_user_id:** `str` 

The ID of the user that revokes the invitation.
Must be an administrator in the organization.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Organization Memberships
<details><summary><code>client.organization_memberships.<a href="src/fern/organization_memberships/client.py#L30-L85">organization_memberships_get_all_members</a>(...) -> OrganizationMemberships</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves all user memberships for the given organization
</dd>
</dl>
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

client.organization_memberships.organization_memberships_get_all_members(
    organization_id="organization_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — The organization ID.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` 

Applies a limit to the number of results returned.
Can be used for paginating the results together with `offset`.
Must be an integer greater than zero and less than 500.
By default, if not supplied, a limit of 10 is used.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[float]` 

Skip the first `offset` results when paginating.
Needs to be an integer greater or equal to zero.
To be used in conjunction with `limit`.
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` 

Sorts organizations memberships by phone_number, email_address, created_at, first_name, last_name or username.
By prepending one of those values with + or -,
we can choose to sort in ascending (ASC) or descending (DESC) order."
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organization_memberships.<a href="src/fern/organization_memberships/client.py#L87-L130">organization_memberships_add_user_to_organization</a>(...) -> OrganizationMembership</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a user as a member to the given organization.
Only users in the same instance as the organization can be added as members.
</dd>
</dl>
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

client.organization_memberships.organization_memberships_add_user_to_organization(
    organization_id="organization_id",
    user_id="user_id",
    role="role",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — The ID of the organization where the new membership will be created
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` 

The ID of the user that will be added as a member in the organization.
The user needs to exist in the same instance as the organization and must not be a member of the given organization already.
    
</dd>
</dl>

<dl>
<dd>

**role:** `str` — The role that the new member will have in the organization.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organization_memberships.<a href="src/fern/organization_memberships/client.py#L132-L169">organization_memberships_remove_user_from_organization</a>(...) -> OrganizationMembership</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes the given membership from the organization
</dd>
</dl>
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

client.organization_memberships.organization_memberships_remove_user_from_organization(
    organization_id="organization_id",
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

**organization_id:** `str` — The ID of the organization the membership belongs to
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` — The ID of the user that this membership belongs to
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organization_memberships.<a href="src/fern/organization_memberships/client.py#L171-L212">organization_memberships_update_membership_properties</a>(...) -> OrganizationMembership</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the properties of an existing organization membership
</dd>
</dl>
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

client.organization_memberships.organization_memberships_update_membership_properties(
    organization_id="organization_id",
    user_id="user_id",
    role="role",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_id:** `str` — The ID of the organization the membership belongs to
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` — The ID of the user that this membership belongs to
    
</dd>
</dl>

<dl>
<dd>

**role:** `str` — The new role of the given membership.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.organization_memberships.<a href="src/fern/organization_memberships/client.py#L214-L271">organization_memberships_update_membership_metadata</a>(...) -> OrganizationMembership</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an organization membership's metadata attributes by merging existing values with the provided parameters.
Metadata values will be updated via a deep merge. Deep means that any nested JSON objects will be merged as well.
You can remove metadata keys at any level by setting their value to `null`.
</dd>
</dl>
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

client.organization_memberships.organization_memberships_update_membership_metadata(
    organization_id="organization_id",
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

**organization_id:** `str` — The ID of the organization the membership belongs to
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` — The ID of the user that this membership belongs to
    
</dd>
</dl>

<dl>
<dd>

**public_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` 

Metadata saved on the organization membership, that is visible to both your frontend and backend.
The new object will be merged with the existing value.
    
</dd>
</dl>

<dl>
<dd>

**private_metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` 

Metadata saved on the organization membership that is only visible to your backend.
The new object will be merged with the existing value.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Proxy checks
<details><summary><code>client.proxy_checks.<a href="src/fern/proxy_checks/client.py#L29-L74">proxy_checks_verify_proxy_configuration</a>(...) -> ProxyCheck</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint can be used to validate that a proxy-enabled domain is operational.
It tries to verify that the proxy URL provided in the parameters maps to a functional proxy that can reach the Clerk Frontend API.

You can use this endpoint before you set a proxy URL for a domain. This way you can ensure that switching to proxy-based
configuration will not lead to downtime for your instance.

The `proxy_url` parameter allows for testing proxy configurations for domains that don't have a proxy URL yet, or operate on
a different proxy URL than the one provided. It can also be used to re-validate a domain that is already configured to work with a proxy.
</dd>
</dl>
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

client.proxy_checks.proxy_checks_verify_proxy_configuration()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**domain_id:** `typing.Optional[str]` — The ID of the domain that will be updated.
    
</dd>
</dl>

<dl>
<dd>

**proxy_url:** `typing.Optional[str]` — The full URL of the proxy which will forward requests to the Clerk Frontend API for this domain. e.g. https://example.com/__clerk
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Redirect URLs
<details><summary><code>client.redirect_ur_ls.<a href="src/fern/redirect_ur_ls/client.py#L31-L57">redirect_ur_ls_list_all</a>() -> RedirectUrLsListAllResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists all whitelisted redirect_urls for the instance
</dd>
</dl>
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

client.redirect_ur_ls.redirect_ur_ls_list_all()

```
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

<details><summary><code>client.redirect_ur_ls.<a href="src/fern/redirect_ur_ls/client.py#L59-L88">redirect_ur_ls_create_new_url</a>(...) -> RedirectUrl</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a redirect URL
</dd>
</dl>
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

client.redirect_ur_ls.redirect_ur_ls_create_new_url()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**url:** `typing.Optional[str]` — The full url value prefixed with `https://` or a custom scheme e.g. `"https://my-app.com/oauth-callback"` or `"my-app://oauth-callback"`
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.redirect_ur_ls.<a href="src/fern/redirect_ur_ls/client.py#L90-L121">redirect_ur_ls_get_by_id</a>(...) -> RedirectUrl</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the details of the redirect URL with the given ID
</dd>
</dl>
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

client.redirect_ur_ls.redirect_ur_ls_get_by_id(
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

**id:** `str` — The ID of the redirect URL
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.redirect_ur_ls.<a href="src/fern/redirect_ur_ls/client.py#L123-L154">redirect_ur_ls_remove_by_id</a>(...) -> DeletedObject</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove the selected redirect URL from the whitelist of the instance
</dd>
</dl>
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

client.redirect_ur_ls.redirect_ur_ls_remove_by_id(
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

**id:** `str` — The ID of the redirect URL
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Sign-in Tokens
<details><summary><code>client.sign_in_tokens.<a href="src/fern/sign_in_tokens/client.py#L29-L70">signin_tokens_create_token</a>(...) -> SignInToken</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new sign-in token and associates it with the given user.
By default, sign-in tokens expire in 30 days.
You can optionally supply a different duration in seconds using the `expires_in_seconds` property.
</dd>
</dl>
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

client.sign_in_tokens.signin_tokens_create_token()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_id:** `typing.Optional[str]` — The ID of the user that can use the newly created sign in token
    
</dd>
</dl>

<dl>
<dd>

**expires_in_seconds:** `typing.Optional[int]` 

Optional parameter to specify the life duration of the sign in token in seconds.
By default, the duration is 30 days.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sign_in_tokens.<a href="src/fern/sign_in_tokens/client.py#L72-L103">signin_tokens_revoke_token</a>(...) -> SignInToken</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Revokes a pending sign-in token
</dd>
</dl>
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

client.sign_in_tokens.signin_tokens_revoke_token(
    sign_in_token_id="sign_in_token_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sign_in_token_id:** `str` — The ID of the sign-in token to be revoked
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Sign-ups
<details><summary><code>client.sign_ups.<a href="src/fern/sign_ups/client.py#L29-L76">signups_update_sign_up_by_id</a>(...) -> SignUp</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the sign-up with the given ID
</dd>
</dl>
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

client.sign_ups.signups_update_sign_up_by_id(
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

**id:** `str` — The ID of the sign-up to update
    
</dd>
</dl>

<dl>
<dd>

**custom_action:** `typing.Optional[bool]` 

Specifies whether a custom action has run for this sign-up attempt.
This is important when your instance has been configured to require a custom action to run before converting a sign-up into a user.
After executing any external business logic you deem necessary, you can mark the sign-up as ready-to-convert by setting `custom_action` to `true`.
    
</dd>
</dl>

<dl>
<dd>

**external_id:** `typing.Optional[str]` 

The ID of the guest attempting to sign up as used in your external systems or your previous authentication solution.
This will be copied to the resulting user when the sign-up is completed.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## OAuth Applications
<details><summary><code>client.o_auth_applications.<a href="src/fern/o_auth_applications/client.py#L32-L78">o_auth_applications_list_sorted_by_descending_creation_date</a>(...) -> OAuthApplications</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This request returns the list of OAuth applications for an instance.
Results can be paginated using the optional `limit` and `offset` query parameters.
The OAuth applications are ordered by descending creation date.
Most recent OAuth applications will be returned first.
</dd>
</dl>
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

client.o_auth_applications.o_auth_applications_list_sorted_by_descending_creation_date()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[float]` 

Applies a limit to the number of results returned.
Can be used for paginating the results together with `offset`.
Must be an integer greater than zero and less than 500.
By default, if not supplied, a limit of 10 is used.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[float]` 

Skip the first `offset` results when paginating.
Needs to be an integer greater or equal to zero.
To be used in conjunction with `limit`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.o_auth_applications.<a href="src/fern/o_auth_applications/client.py#L80-L133">o_auth_applications_create_new_application</a>(...) -> OAuthApplicationWithSecret</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new OAuth application with the given name and callback URL for an instance.
The callback URL must be a valid url.
All URL schemes are allowed such as `http://`, `https://`, `myapp://`, etc...
</dd>
</dl>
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

client.o_auth_applications.o_auth_applications_create_new_application(
    name="name",
    callback_url="callback_url",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — The name of the new OAuth application
    
</dd>
</dl>

<dl>
<dd>

**callback_url:** `str` — The callback URL of the new OAuth application
    
</dd>
</dl>

<dl>
<dd>

**scopes:** `typing.Optional[str]` — Define the allowed scopes for the new OAuth applications that dictate the user payload of the OAuth user info endpoint. Available scopes are `profile`, `email`, `public_metadata`, `private_metadata`. Provide the requested scopes as a string, separated by spaces.
    
</dd>
</dl>

<dl>
<dd>

**public:** `typing.Optional[bool]` 

If true, this client is public and cannot securely store a client secret.
Only the authorization code flow with proof key for code exchange (PKCE) may be used.
Public clients cannot be updated to be confidential clients, and vice versa.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.o_auth_applications.<a href="src/fern/o_auth_applications/client.py#L135-L168">o_auth_applications_get_by_id</a>(...) -> OAuthApplication</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetches the OAuth application whose ID matches the provided `id` in the path.
</dd>
</dl>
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

client.o_auth_applications.o_auth_applications_get_by_id(
    oauth_application_id="oauth_application_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**oauth_application_id:** `str` — The ID of the OAuth application
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.o_auth_applications.<a href="src/fern/o_auth_applications/client.py#L170-L204">o_auth_applications_delete_by_id</a>(...) -> DeletedObject</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the given OAuth application.
This is not reversible.
</dd>
</dl>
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

client.o_auth_applications.o_auth_applications_delete_by_id(
    oauth_application_id="oauth_application_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**oauth_application_id:** `str` — The ID of the OAuth application to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.o_auth_applications.<a href="src/fern/o_auth_applications/client.py#L206-L254">o_auth_applications_update_application</a>(...) -> OAuthApplication</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates an existing OAuth application
</dd>
</dl>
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

client.o_auth_applications.o_auth_applications_update_application(
    oauth_application_id="oauth_application_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**oauth_application_id:** `str` — The ID of the OAuth application to update
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The new name of the OAuth application
    
</dd>
</dl>

<dl>
<dd>

**callback_url:** `typing.Optional[str]` — The new callback URL of the OAuth application
    
</dd>
</dl>

<dl>
<dd>

**scopes:** `typing.Optional[str]` — Define the allowed scopes for the new OAuth applications that dictate the user payload of the OAuth user info endpoint. Available scopes are `profile`, `email`, `public_metadata`, `private_metadata`. Provide the requested scopes as a string, separated by spaces.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.o_auth_applications.<a href="src/fern/o_auth_applications/client.py#L256-L290">o_auth_applications_rotate_secret</a>(...) -> OAuthApplicationWithSecret</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Rotates the OAuth application's client secret.
When the client secret is rotated, make sure to update it in authorized OAuth clients.
</dd>
</dl>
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

client.o_auth_applications.o_auth_applications_rotate_secret(
    oauth_application_id="oauth_application_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**oauth_application_id:** `str` — The ID of the OAuth application for which to rotate the client secret
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## SAML Connections
<details><summary><code>client.saml_connections.<a href="src/fern/saml_connections/client.py#L40-L85">saml_connections_beta_get_list</a>(...) -> SamlConnections</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the list of SAML Connections for an instance.
Results can be paginated using the optional `limit` and `offset` query parameters.
The SAML Connections are ordered by descending creation date and the most recent will be returned first.
</dd>
</dl>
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

client.saml_connections.saml_connections_beta_get_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[float]` 

Applies a limit to the number of results returned.
Can be used for paginating the results together with `offset`.
Must be an integer greater than zero and less than 500.
By default, if not supplied, a limit of 10 is used.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[float]` 

Skip the first `offset` results when paginating.
Needs to be an integer greater or equal to zero.
To be used in conjunction with `limit`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.saml_connections.<a href="src/fern/saml_connections/client.py#L87-L170">saml_connections_beta_create_new_connection</a>(...) -> SamlConnection</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new SAML Connection.
</dd>
</dl>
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
from fern.saml_connections import SamlConnectionsBetaCreateNewConnectionRequestProvider

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.saml_connections.saml_connections_beta_create_new_connection(
    name="name",
    domain="domain",
    provider=SamlConnectionsBetaCreateNewConnectionRequestProvider.SAML_CUSTOM,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — The name to use as a label for this SAML Connection
    
</dd>
</dl>

<dl>
<dd>

**domain:** `str` — The domain of your organization. Sign in flows using an email with this domain, will use this SAML Connection.
    
</dd>
</dl>

<dl>
<dd>

**provider:** `SamlConnectionsBetaCreateNewConnectionRequestProvider` — The IdP provider of the connection.
    
</dd>
</dl>

<dl>
<dd>

**idp_entity_id:** `typing.Optional[str]` — The Entity ID as provided by the IdP
    
</dd>
</dl>

<dl>
<dd>

**idp_sso_url:** `typing.Optional[str]` — The Single-Sign On URL as provided by the IdP
    
</dd>
</dl>

<dl>
<dd>

**idp_certificate:** `typing.Optional[str]` — The X.509 certificate as provided by the IdP
    
</dd>
</dl>

<dl>
<dd>

**idp_metadata_url:** `typing.Optional[str]` — The URL which serves the IdP metadata. If present, it takes priority over the corresponding individual properties
    
</dd>
</dl>

<dl>
<dd>

**idp_metadata:** `typing.Optional[str]` — The XML content of the IdP metadata file. If present, it takes priority over the corresponding individual properties
    
</dd>
</dl>

<dl>
<dd>

**attribute_mapping:** `typing.Optional[SamlConnectionsBetaCreateNewConnectionRequestAttributeMapping]` — Define the attribute name mapping between Identity Provider and Clerk's user properties
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.saml_connections.<a href="src/fern/saml_connections/client.py#L172-L205">saml_connections_beta_get_by_id</a>(...) -> SamlConnection</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetches the SAML Connection whose ID matches the provided `saml_connection_id` in the path.
</dd>
</dl>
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

client.saml_connections.saml_connections_beta_get_by_id(
    saml_connection_id="saml_connection_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**saml_connection_id:** `str` — The ID of the SAML Connection
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.saml_connections.<a href="src/fern/saml_connections/client.py#L207-L240">saml_connections_beta_delete_connection_by_id</a>(...) -> DeletedObject</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the SAML Connection whose ID matches the provided `id` in the path.
</dd>
</dl>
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

client.saml_connections.saml_connections_beta_delete_connection_by_id(
    saml_connection_id="saml_connection_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**saml_connection_id:** `str` — The ID of the SAML Connection to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.saml_connections.<a href="src/fern/saml_connections/client.py#L242-L339">saml_connections_beta_update_connection_by_id</a>(...) -> SamlConnection</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the SAML Connection whose ID matches the provided `id` in the path.
</dd>
</dl>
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

client.saml_connections.saml_connections_beta_update_connection_by_id(
    saml_connection_id="saml_connection_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**saml_connection_id:** `str` — The ID of the SAML Connection to update
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The name of the new SAML Connection
    
</dd>
</dl>

<dl>
<dd>

**domain:** `typing.Optional[str]` — The domain to use for the new SAML Connection
    
</dd>
</dl>

<dl>
<dd>

**idp_entity_id:** `typing.Optional[str]` — The entity id as provided by the IdP
    
</dd>
</dl>

<dl>
<dd>

**idp_sso_url:** `typing.Optional[str]` — The SSO url as provided by the IdP
    
</dd>
</dl>

<dl>
<dd>

**idp_certificate:** `typing.Optional[str]` — The x509 certificated as provided by the IdP
    
</dd>
</dl>

<dl>
<dd>

**idp_metadata_url:** `typing.Optional[str]` — The URL which serves the IdP metadata. If present, it takes priority over the corresponding individual properties and replaces them
    
</dd>
</dl>

<dl>
<dd>

**idp_metadata:** `typing.Optional[str]` — The XML content of the IdP metadata file. If present, it takes priority over the corresponding individual properties
    
</dd>
</dl>

<dl>
<dd>

**attribute_mapping:** `typing.Optional[SamlConnectionsBetaUpdateConnectionByIdRequestAttributeMapping]` — Define the atrtibute name mapping between Identity Provider and Clerk's user properties
    
</dd>
</dl>

<dl>
<dd>

**active:** `typing.Optional[bool]` — Activate or de-activate the SAML Connection
    
</dd>
</dl>

<dl>
<dd>

**sync_user_attributes:** `typing.Optional[bool]` — Controls whether to update the user's attributes in each sign-in
    
</dd>
</dl>

<dl>
<dd>

**allow_subdomains:** `typing.Optional[bool]` — Allow users with an email address subdomain to use this connection in order to authenticate
    
</dd>
</dl>

<dl>
<dd>

**allow_idp_initiated:** `typing.Optional[bool]` — Enable or deactivate IdP-initiated flows
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

