# Reference
<details><summary><code>client.<a href="src/fern/client.py#L132-L177">export</a>(...) -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Turn a table or a report into a file.

Held in memory and returned whole rather than streamed. These are documents,
not feeds: the PDF writer has to lay out every page before it knows what page
two looks like, and a `Content-Length` is what lets the browser show a real
progress bar instead of an indeterminate spinner.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ExportRequestFormat, ExportRequestSource_Report

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.export(
    format=ExportRequestFormat.CSV,
    source=ExportRequestSource_Report(
        report_id="report_id",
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

**format:** `ExportRequestFormat` 
    
</dd>
</dl>

<dl>
<dd>

**source:** `ExportRequestSource` 
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.auth.<a href="src/fern/auth/client.py#L31-L81">signup</a>(...) -> TokenPair</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create an account and sign in immediately.

No email verification step: nothing here is sent by email, and a
verification flow on a local, on-premise system would add a mail server to
the deployment for no security the deployment actually gains.
</dd>
</dl>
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

client.auth.signup(
    email="email",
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

**email:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**password:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**display_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**locale:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/fern/auth/client.py#L83-L115">login</a>(...) -> TokenPair</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Exchange an email and password for a token pair.
</dd>
</dl>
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

client.auth.login(
    email="email",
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

**email:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**password:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/fern/auth/client.py#L117-L163">reset_password</a>(...) -> ResetPasswordResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Set a new password directly from an email address — demo shortcut.

No emailed token, no proof the requester owns the inbox: whoever submits an
email gets to set that account's password. Fine for a local demo where
nobody else can reach this API; the moment this is reachable by anyone but
the account holder, this needs a time-limited emailed token in front of it.

The response is identical whether or not the email has an account, for the
same reason the module docstring gives for login: a reset endpoint that
answers differently for known/unknown emails is an account-enumeration
oracle.
</dd>
</dl>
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

client.auth.reset_password(
    email="email",
    new_password="new_password",
)

```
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

**new_password:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/fern/auth/client.py#L165-L197">refresh</a>(...) -> TokenPair</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Trade a refresh token for a new pair.

Both tokens are reissued, so a session that stays active never has to log in
again, while an abandoned one expires on the refresh token's clock.
</dd>
</dl>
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

client.auth.refresh(
    refresh_token="refresh_token",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**refresh_token:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/fern/auth/client.py#L199-L224">me</a>() -> UserOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The signed-in user. The frontend's route guard calls this on load.
</dd>
</dl>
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

client.auth.me()

```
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

## Profile
<details><summary><code>client.profile.<a href="src/fern/profile/client.py#L33-L58">get_profile</a>() -> ProfileOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This user's preferences. Empty defaults when they have not answered yet.
</dd>
</dl>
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

<details><summary><code>client.profile.<a href="src/fern/profile/client.py#L60-L120">put_profile</a>(...) -> ProfileOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Write the profile. A partial body updates only the fields it carries.

PUT rather than PATCH is a small lie about semantics, and a deliberate one:
the interview arrives in pieces as the agent asks questions, and requiring
the client to send the whole profile every time would mean a dropped answer
silently erases an earlier one.
</dd>
</dl>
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

client.profile.put_profile()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**persona:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**banks:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**families:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**typical_amount:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**typical_term_months:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**answers:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.profile.<a href="src/fern/profile/client.py#L122-L147">get_notification_settings</a>() -> NotificationSettingsOut</code></summary>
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

client.profile.get_notification_settings()

```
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

<details><summary><code>client.profile.<a href="src/fern/profile/client.py#L149-L181">put_notification_settings</a>(...) -> NotificationSettingsOut</code></summary>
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

client.profile.put_notification_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**notification_email:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.profile.<a href="src/fern/profile/client.py#L183-L218">get_stats</a>() -> StatsOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This user's own usage, for the profile overview.

Eight counts and two timestamps, all from tables that already exist. Written
as separate queries rather than one join with conditional aggregates: they hit
four unrelated tables, each count is an index-only scan, and a single clever
statement here would be harder to read than the page it feeds.

Message counts go through the session join rather than a `user_id` on
`chat_messages`, because there is no such column -- a message belongs to a
conversation, and the conversation belongs to the user. That is the right
shape; it just means these two counts are the only ones with a subquery.
</dd>
</dl>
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

client.profile.get_stats()

```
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

<details><summary><code>client.profile.<a href="src/fern/profile/client.py#L220-L245">list_views</a>() -> typing.List[SavedViewOut]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Every dashboard this user kept, newest first.
</dd>
</dl>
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

client.profile.list_views()

```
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

<details><summary><code>client.profile.<a href="src/fern/profile/client.py#L247-L308">put_view</a>(...) -> SavedViewOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create or replace a saved dashboard.

Component types are not checked against a catalog here. The catalog lives in
the frontend, and duplicating it in Python would guarantee the two drift;
an unknown type renders as a visible placeholder tile instead -- which
matters, because the AI Overview page writes this JSON and a model will
eventually name a component that does not exist.
</dd>
</dl>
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

client.profile.put_view(
    slug_path_param="slug",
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

**slug_path_param:** `str` 
    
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

**components:** `typing.Optional[typing.List[Component]]` 
    
</dd>
</dl>

<dl>
<dd>

**generated:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.profile.<a href="src/fern/profile/client.py#L310-L336">delete_view</a>(...)</code></summary>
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

client.profile.delete_view(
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

## Automations
<details><summary><code>client.automations.<a href="src/fern/automations/client.py#L37-L69">list_automations</a>() -> typing.List[AutomationOut]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Every automation this user has, oldest first.

Oldest first, not newest: this is a list someone maintains rather than a feed
they read, and a list whose rows move when you add one is hard to keep track
of. The newly created row appearing at the bottom is also where the composer
that made it is.
</dd>
</dl>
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

client.automations.list_automations()

```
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

<details><summary><code>client.automations.<a href="src/fern/automations/client.py#L71-L158">create_automation</a>(...) -> AutomationOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create one from an explicit schedule.
</dd>
</dl>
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

client.automations.create_automation(
    title="title",
    prompt="prompt",
    hour=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**title:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**prompt:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**hour:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**minute:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**weekdays:** `typing.Optional[typing.List[int]]` 
    
</dd>
</dl>

<dl>
<dd>

**web_search:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**email_enabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**email_format:** `typing.Optional[AutomationInEmailFormat]` 
    
</dd>
</dl>

<dl>
<dd>

**kind:** `typing.Optional[AutomationInKind]` 
    
</dd>
</dl>

<dl>
<dd>

**condition:** `typing.Optional[ConditionSpec]` 
    
</dd>
</dl>

<dl>
<dd>

**interval_minutes:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**window_start_minute:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**window_end_minute:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.automations.<a href="src/fern/automations/client.py#L160-L242">describe_automation</a>(...) -> AutomationOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create one from a sentence, with any hand-set field overriding the agent.

One round trip, not draft-then-confirm. The list is the confirmation: the row
appears with the schedule the agent read, and every field on it is editable
from the same page -- so a misread hour costs a click rather than a step
everybody has to take every time.

A field the user set by hand **wins**. They moved the picker after reading
their own sentence; a model's reading of "akşam" does not outrank that.
</dd>
</dl>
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

client.automations.describe_automation(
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

**text:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**hour:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**minute:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**weekdays:** `typing.Optional[typing.List[int]]` 
    
</dd>
</dl>

<dl>
<dd>

**web_search:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**email_enabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**email_format:** `typing.Optional[AutomationDescribeInEmailFormat]` 
    
</dd>
</dl>

<dl>
<dd>

**interval_minutes:** `typing.Optional[int]` — Optional user-selected frequency for any automation.
    
</dd>
</dl>

<dl>
<dd>

**window_start_minute:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**window_end_minute:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.automations.<a href="src/fern/automations/client.py#L244-L276">delete_automation</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete an automation. **Its reports are kept.**

`automation_id` on a report is ON DELETE SET NULL, and the report carries its
own snapshot of the title -- cancelling tomorrow's report must not delete
yesterday's.
</dd>
</dl>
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

client.automations.delete_automation(
    automation_id="automation_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**automation_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.automations.<a href="src/fern/automations/client.py#L278-L371">update_automation</a>(...) -> AutomationOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Edit an automation. Only the fields present in the body are written.

Any change to the schedule recomputes `next_run_at` from *now*. Keeping the
old value would fire the automation once more at the time the user just
changed away from, which is exactly the correction they were making.
</dd>
</dl>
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

client.automations.update_automation(
    automation_id="automation_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**automation_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**title:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**prompt:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**hour:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**minute:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**weekdays:** `typing.Optional[typing.List[int]]` 
    
</dd>
</dl>

<dl>
<dd>

**web_search:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**email_enabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**email_format:** `typing.Optional[AutomationPatchEmailFormat]` 
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**interval_minutes:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**window_start_minute:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**window_end_minute:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**condition:** `typing.Optional[ConditionSpec]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.automations.<a href="src/fern/automations/client.py#L373-L415">run_now</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Run one automation immediately, without touching its schedule.

Not a convenience: without it, checking that an automation does what the user
meant means waiting for a wall clock.

In a thread, and 202 rather than 200, because a run is a full supervisor pass
over ten bank specialists -- minutes. The report appears when it appears; the
notification bell is how the user learns it did, which is the same way a
scheduled run tells them.

`next_run_at` is deliberately untouched. This is an extra run, not a
rescheduled one, so tomorrow's report still arrives at the usual time.
</dd>
</dl>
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

client.automations.run_now(
    automation_id="automation_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**automation_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.automations.<a href="src/fern/automations/client.py#L417-L452">list_reports</a>(...) -> typing.List[ReportSummary]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This user's reports, newest first. Bodies excluded -- see `ReportSummary`.
</dd>
</dl>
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

client.automations.list_reports()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**unread_only:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.automations.<a href="src/fern/automations/client.py#L454-L483">unread_count</a>() -> UnreadCount</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

What the notification badge shows.

Its own route rather than `len(list_reports(unread_only=True))`: this is
polled on a timer by every open tab, and it must stay one indexed count
(`ix_automation_reports_unread`) rather than a row fetch.
</dd>
</dl>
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

client.automations.unread_count()

```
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

<details><summary><code>client.automations.<a href="src/fern/automations/client.py#L485-L510">mark_all_reports_read</a>() -> UnreadCount</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Clear this user's unread report notifications in one database update.
</dd>
</dl>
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

client.automations.mark_all_reports_read()

```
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

<details><summary><code>client.automations.<a href="src/fern/automations/client.py#L512-L546">get_report</a>(...) -> ReportOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

One report, with its body and citations.

Reading does not mark it read. Opening it does, through the route below --
separate because the report page fetches this to render and a refetch
(a retry, a cache revalidation) must not silently clear a notification the
user never saw.
</dd>
</dl>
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

client.automations.get_report(
    report_id="report_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**report_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.automations.<a href="src/fern/automations/client.py#L548-L580">mark_report_read</a>(...) -> ReportOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Mark one report read, which is what removes it from the bell.

Idempotent: an already-read report keeps its original `read_at`. Re-stamping
would make "when did I first see this" unanswerable for no gain.
</dd>
</dl>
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

client.automations.mark_report_read(
    report_id="report_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**report_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Banks
<details><summary><code>client.banks.<a href="src/fern/banks/client.py#L33-L62">all_banks</a>() -> typing.List[BankOut]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Every bank, what it publishes, and what is currently in maintenance.

All ten are listed, including the two with no callable endpoint. A bank that
publishes nothing is a legitimate answer with a reason in `notes`, not an
omission.
</dd>
</dl>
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

client.banks.all_banks()

```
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

<details><summary><code>client.banks.<a href="src/fern/banks/client.py#L64-L92">product_families</a>() -> typing.List[FamilyOut]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The product families that make two banks comparable.

Declared ahead of /{bank} so the literal path wins the match -- otherwise
"families" is read as a bank name and every request 404s.
</dd>
</dl>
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

client.banks.product_families()

```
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

<details><summary><code>client.banks.<a href="src/fern/banks/client.py#L94-L122">one_bank</a>(...) -> BankOut</code></summary>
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

client.banks.one_bank(
    bank="bank",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bank:** `str` — A bank key from GET /api/banks.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.banks.<a href="src/fern/banks/client.py#L124-L163">bank_products</a>(...) -> typing.List[ProductOut]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A bank's own catalogue, as the bank publishes it.
</dd>
</dl>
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

client.banks.bank_products(
    bank="bank",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bank:** `str` — A bank key from GET /api/banks.
    
</dd>
</dl>

<dl>
<dd>

**category:** `typing.Optional[str]` — finance | profit_share
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.banks.<a href="src/fern/banks/client.py#L165-L228">bank_finance_quote</a>(...) -> FinanceQuoteOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A live financing quote, including the full payment schedule.

The number is the bank's own. Nothing here recomputes an installment or
fills a gap with a formula -- an endpoint that will not answer is reported
as not answering.
</dd>
</dl>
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

client.banks.bank_finance_quote(
    bank="bank",
    product="product",
    amount=1.1,
    term=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bank:** `str` — A bank key from GET /api/banks.
    
</dd>
</dl>

<dl>
<dd>

**product:** `str` — A product code from /products.
    
</dd>
</dl>

<dl>
<dd>

**amount:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**term:** `int` — Months.
    
</dd>
</dl>

<dl>
<dd>

**monthly_profit_rate:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.banks.<a href="src/fern/banks/client.py#L230-L295">bank_profit_share_quote</a>(...) -> ProfitShareQuoteOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A live participation-account quote.

Banks disagree about whether a product takes a term in days or months, so
the response repeats the unit that actually answered rather than echoing
the one that was asked for.
</dd>
</dl>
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

client.banks.bank_profit_share_quote(
    bank="bank",
    product="product",
    amount=1.1,
    term=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bank:** `str` — A bank key from GET /api/banks.
    
</dd>
</dl>

<dl>
<dd>

**product:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**amount:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**term:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**unit:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**currency:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.banks.<a href="src/fern/banks/client.py#L297-L332">bank_rates</a>(...) -> typing.List[RateOut]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A bank's FX and gold table, with the timestamp it was quoted at.

Cached for a few seconds, and only here. The board is a live page: it polls,
and without this every tab refreshing would be its own request to the bank.
Two of these boards are page reads and one bank fingerprints TLS, so the
browser polls freely and the banks see one request per TTL.
</dd>
</dl>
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

client.banks.bank_rates(
    bank="bank",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bank:** `str` — A bank key from GET /api/banks.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.banks.<a href="src/fern/banks/client.py#L334-L389">bank_card_quote</a>(...) -> CardInstallmentQuoteOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

An instalment plan for a credit-card purchase.

Only two banks publish this (Kuveyt Türk, Vakıf). Kuveyt Türk's own card
catalogue has a duplicate code -- `BP` names two different cards -- so a
caller quoting `BP` gets whichever the catalogue lists first; this is a
known gap in the bank's own data, not something resolved here.
</dd>
</dl>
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

client.banks.bank_card_quote(
    bank="bank",
    card="card",
    amount=1.1,
    installments=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bank:** `str` — A bank key from GET /api/banks.
    
</dd>
</dl>

<dl>
<dd>

**card:** `str` — A card code from GET /{bank}/products?category=card.
    
</dd>
</dl>

<dl>
<dd>

**amount:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**installments:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.banks.<a href="src/fern/banks/client.py#L391-L428">bank_mile_rates</a>(...) -> typing.List[MileRateOut]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Miles earned per lira, by card, tier and spending category.

Kuveyt Türk is the only publisher, and its table is 567 rows -- every
combination of card, membership tier and category. Filtering by card or
category happens in the frontend rather than as query parameters here,
which would need their own "list the valid values" endpoints to be usable.
</dd>
</dl>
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

client.banks.bank_mile_rates(
    bank="bank",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**bank:** `str` — A bank key from GET /api/banks.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Compare
<details><summary><code>client.compare.<a href="src/fern/compare/client.py#L32-L94">finance</a>(...) -> ComparisonOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

One financing product at every bank that sells it.

Payment schedules are omitted -- ten full schedules would be megabytes of
rows nobody reads in a ranking. Fetch one from /api/banks/{bank}/finance.
</dd>
</dl>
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

client.compare.finance(
    family="family",
    amount=1.1,
    term=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**family:** `str` — A family key from /api/banks/families.
    
</dd>
</dl>

<dl>
<dd>

**amount:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**term:** `int` — Months.
    
</dd>
</dl>

<dl>
<dd>

**monthly_profit_rate:** `typing.Optional[float]` — Optional customer-supplied monthly profit-rate scenario, as a percentage.
    
</dd>
</dl>

<dl>
<dd>

**banks:** `typing.Optional[typing.List[str]]` — Limit to these banks. Omitted, every bank that sells it is asked.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compare.<a href="src/fern/compare/client.py#L96-L155">profit_share</a>(...) -> ComparisonOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

One participation account at every bank that sells it.
</dd>
</dl>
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

client.compare.profit_share(
    amount=1.1,
    term=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**amount:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**term:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**family:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**unit:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**currency:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**banks:** `typing.Optional[typing.List[str]]` — Limit to these banks. Omitted, every bank that sells it is asked.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compare.<a href="src/fern/compare/client.py#L157-L210">exchange</a>(...) -> ComparisonOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The same conversion at every bank that converts.

Each result carries `derived`. False means the bank converted it itself;
True means we multiplied the bank's own quoted rate, which is the single
agreed exception to "never compute a number ourselves". The UI must label
a derived figure -- it is our arithmetic, not the bank's answer.
</dd>
</dl>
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

client.compare.exchange(
    source="source",
    target="target",
    amount=1.1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**source:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**target:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**amount:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**banks:** `typing.Optional[typing.List[str]]` — Limit to these banks. Omitted, every bank that sells it is asked.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compare.<a href="src/fern/compare/client.py#L212-L261">card</a>(...) -> ComparisonOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Every card at every bank that publishes a card calculator, ranked.

Cards have no cross-bank family: each bank sells its own catalogue under
its own names, so this quotes every card every in-scope bank publishes
rather than one named product. A bank that states only a rate and no
instalment sinks to the bottom of the ranking rather than winning it.
</dd>
</dl>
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

client.compare.card(
    amount=1.1,
    installments=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**amount:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**installments:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**banks:** `typing.Optional[typing.List[str]]` — Limit to these banks. Omitted, every bank that sells it is asked.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compare.<a href="src/fern/compare/client.py#L263-L315">constraints</a>(...) -> ConstraintsOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

What the selected banks will accept, before anyone is asked.

Read from the catalogues, which the provider layer caches, so a form can
call this on every change without touching a bank endpoint each time.

The value is `intersection`: Dünya's konut product stops at 84 months while
the other five reach 120, so a run including Dünya can only ask for 84.
Showing that as a ceiling -- with the bank that set it -- beats letting
someone submit 360 and watch every bank decline.
</dd>
</dl>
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

client.compare.constraints(
    family="family",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**family:** `str` — A family key from GET /api/banks/families.
    
</dd>
</dl>

<dl>
<dd>

**category:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**banks:** `typing.Optional[typing.List[str]]` — Limit to these banks. Omitted, every bank that sells it is asked.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compare.<a href="src/fern/compare/client.py#L317-L365">get_live_overview</a>(...) -> LiveOverviewState</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Poll for an overview that is being written.

Deliberately never generates, for the reason the pool's GET does not either:
a GET that costs a model call is not safe to retry, and this one is called
on a timer.

`missing` is the failure signal. A digest that is neither cached nor running
was either never asked for or was asked for and did not survive its
generation -- and the client, which posted before it started polling, is the
one that can tell those apart.
</dd>
</dl>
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

client.compare.get_live_overview(
    digest="digest",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**digest:** `str` — The digest returned by POST /api/compare/overview.
    
</dd>
</dl>

<dl>
<dd>

**locale:** `typing.Optional[str]` — 'tr' or 'en'.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compare.<a href="src/fern/compare/client.py#L367-L420">create_live_overview</a>(...) -> LiveOverviewState</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Read whatever `/compare` is showing and say what it shows.

**One call does both jobs.** The pool's equivalent is a GET to check and a
POST to start, because there the client already knows the key -- the table
id is in the URL it navigated to. Here the key is a hash of the page, and
having the browser compute it would mean a SHA-256 over the same bytes in
two languages agreeing forever; when that drifts it fails silently and looks
like an overview that never arrives. So the client posts the page, the
server hashes it, and the answer is either the finished overview or the
digest to poll with.

That makes this POST safe to repeat: the digest is the content, so asking
twice for the same board serves the cache the second time, and a
five-minute refresh over a board that has not moved costs nothing at all.

No authentication, like the rest of this router. The cost is bounded by the
digest cache, by the single-flight lock, and by the process-wide generation
cap this shares with the pool.
</dd>
</dl>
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

client.compare.create_live_overview()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**locale:** `typing.Optional[str]` — 'tr' or 'en'. Anything else is Turkish.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[PageContext]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Components
<details><summary><code>client.components.<a href="src/fern/components/client.py#L27-L52">all_categories</a>() -> typing.List[CategoryOut]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Every topic page, and whether a producer has filled it yet.
</dd>
</dl>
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

client.components.all_categories()

```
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

<details><summary><code>client.components.<a href="src/fern/components/client.py#L54-L90">category_components</a>(...) -> ComponentsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The ordered components for one topic page.

An unknown category 404s naming the valid ones. A known category with no
fixture answers 200 with an empty list: "this page has no content yet" is
an answer, not a failure, and the UI has a state for it.
</dd>
</dl>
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

client.components.category_components(
    category="category",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**category:** `str` — A key from GET /api/components.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## CompareTables
<details><summary><code>client.compare_tables.<a href="src/fern/compare_tables/client.py#L33-L63">list_tables</a>(...) -> TableListOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Every table in one category, for the browse-by-subcategory picker.
</dd>
</dl>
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

client.compare_tables.list_tables(
    category="category",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**category:** `str` — 'ürün' or 'kampanya'.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compare_tables.<a href="src/fern/compare_tables/client.py#L65-L106">get_table</a>(...) -> TableDetailOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

One table, shaped for `<ProducedTable />`.

Column order is: a `Banka` column first (bank keys the frontend already
knows how to render), then every column the table itself declared in the
order the producer chose, then the two derived validity columns.

The validity pair is split rather than shown as one range string because the
two halves are read differently: the verdict is a `badge`, which
`resolveTable` makes filterable, and the end date is a `date`, which it makes
sortable. One combined column would be neither — and filtering by whether an
offer is still live, and sorting by when it ends, are the two things this
data is for.
</dd>
</dl>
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

client.compare_tables.get_table(
    table_id="table_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**table_id:** `str` — An id from GET /api/compare-tables.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compare_tables.<a href="src/fern/compare_tables/client.py#L108-L159">get_overview</a>(...) -> TableOverviewState</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The overview, or what is happening instead.

Deliberately not "generate one if it is missing". Writing an overview needs
the page as the browser sees it — an outline and a screenshot this endpoint
has no way to produce — so the client asks here first and only pays for a
capture when the answer is `missing`. A GET that quietly cost a
vision-model call would also be a GET that is not safe to retry.

`generating` is the reason this returns a wrapper instead of a 404. A model
reading a screenshot takes a minute on a quiet host and several on a busy
one, and a client that cannot tell "still working" from "nothing here" has
to guess a timeout — which is either too short for the busy host or leaves
a card spinning at a dead one.
</dd>
</dl>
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

client.compare_tables.get_overview(
    table_id="table_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**table_id:** `str` — An id from GET /api/compare-tables.
    
</dd>
</dl>

<dl>
<dd>

**locale:** `typing.Optional[str]` — 'tr' or 'en'.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compare_tables.<a href="src/fern/compare_tables/client.py#L161-L223">create_overview</a>(...) -> TableOverviewStarted</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Start writing the overview for one table. Poll the GET for the result.

**Accepted, not written.** A generation takes 70-120 seconds, which is
longer than the things between this and the browser are willing to hold a
socket open -- the dev server's `/api` proxy cuts it at 30. So the work
starts in a thread and the client polls the GET it already calls on
arrival, which is the same row every later visitor will read.

The table the agent reads is `get_table`'s own output, not the payload the
caller sent: the browser supplies what it *saw* -- the outline and the
screenshot -- and the figures come from the same function that rendered
them, so nothing on the wire can talk the agent into summarising a table
the server does not have.

No authentication, like the rest of this router: the pool is public data.
The cost of that is bounded by the cache, which answers every repeat for
free, and by the single-flight lock, which collapses a stampede on one
table into one call. If it ever needs a gate, it needs a rate limit rather
than a login.
</dd>
</dl>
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

client.compare_tables.create_overview(
    table_id="table_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**table_id:** `str` — An id from GET /api/compare-tables.
    
</dd>
</dl>

<dl>
<dd>

**locale:** `typing.Optional[str]` — 'tr' or 'en'. Anything else is Turkish.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[PageContext]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Search
<details><summary><code>client.search.<a href="src/fern/search/client.py#L26-L91">corpus</a>(...) -> SearchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The passages most relevant to the query, each with an openable citation.
</dd>
</dl>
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

client.search.corpus(
    q="q",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**bank:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**doc_kind:** `typing.Optional[str]` — campaign | product | fee | ...
    
</dd>
</dl>

<dl>
<dd>

**source_type:** `typing.Optional[str]` — web | pdf. Omitted searches both together -- the point of the single collection. Set it only to narrow.
    
</dd>
</dl>

<dl>
<dd>

**audience:** `typing.Optional[str]` — retail | corporate
    
</dd>
</dl>

<dl>
<dd>

**active_only:** `typing.Optional[bool]` — Hide expired campaigns. Leave on.
    
</dd>
</dl>

<dl>
<dd>

**k:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.chat.<a href="src/fern/chat/client.py#L47-L77">upload_chat_attachment</a>(...) -> PreparedAttachmentOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Prepare one file without exposing document page images to the browser.
</dd>
</dl>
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

client.chat.upload_chat_attachment(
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

<details><summary><code>client.chat.<a href="src/fern/chat/client.py#L79-L104">list_sessions</a>() -> typing.List[ChatSessionOut]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This user's conversations, most recent first.
</dd>
</dl>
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

client.chat.list_sessions()

```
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

<details><summary><code>client.chat.<a href="src/fern/chat/client.py#L106-L137">get_chat_session</a>(...) -> ChatSessionDetail</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

One conversation with all of its turns.
</dd>
</dl>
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

client.chat.get_chat_session(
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

<details><summary><code>client.chat.<a href="src/fern/chat/client.py#L139-L165">delete_chat_session</a>(...)</code></summary>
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

client.chat.delete_chat_session(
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

<details><summary><code>client.chat.<a href="src/fern/chat/client.py#L167-L217">save_message_feedback</a>(...) -> MessageFeedbackOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create or replace this user's feedback on one assistant answer.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.chat import MessageFeedbackRequestRating

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.chat.save_message_feedback(
    session_id="session_id",
    message_id="message_id",
    rating=MessageFeedbackRequestRating.UP,
    note="note",
)

```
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

**message_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**rating:** `MessageFeedbackRequestRating` 
    
</dd>
</dl>

<dl>
<dd>

**note:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.chat.<a href="src/fern/chat/client.py#L219-L256">create_recommendation</a>(...) -> RecommendationOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generate the next composer message from this conversation's private agent.
</dd>
</dl>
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

client.chat.create_recommendation(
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

**locale:** `typing.Optional[RecommendationRequestLocale]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.chat.<a href="src/fern/chat/client.py#L258-L293">get_context_level</a>(...) -> ContextLevelOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

How full this conversation is, and how far it is from compacting.

Only the supervisor's thread. Each bank specialist has its own, compacted the
same way, but they are private working memory rather than the conversation
and nothing asks after them.
</dd>
</dl>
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

client.chat.get_context_level(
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

<details><summary><code>client.chat.<a href="src/fern/chat/client.py#L295-L330">compact_session</a>(...) -> CompactionResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Summarise this conversation now, without waiting for the threshold.

The stored transcript is untouched: this rewrites the agent's thread, not
`chat_messages`, so the user keeps every message they can scroll back to
while the model continues from the summary.
</dd>
</dl>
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

client.chat.compact_session(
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

<details><summary><code>client.chat.<a href="src/fern/chat/client.py#L332-L399">create_table_metadata</a>(...) -> TableMetadataOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Give one kept table a durable title and future-chat handoff.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, TableMetadataContextMessage, TableMetadataContextMessageRole, TableMetadataSnapshot, TableMetadataColumn, TableMetadataRow

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.chat.create_table_metadata(
    session_id="session_id",
    conversation=[
        TableMetadataContextMessage(
            role=TableMetadataContextMessageRole.USER,
            content="content",
        )
    ],
    table=TableMetadataSnapshot(
        columns=[
            TableMetadataColumn(
                key="key",
            )
        ],
        rows=[
            TableMetadataRow(
                cells={},
            )
        ],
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

**session_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**conversation:** `typing.List[TableMetadataContextMessage]` 
    
</dd>
</dl>

<dl>
<dd>

**table:** `TableMetadataSnapshot` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.chat.<a href="src/fern/chat/client.py#L401-L491">ask</a>(...) -> StreamEvent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Ask a question. Returns an SSE stream of `StreamEvent` frames.

`response_model=StreamEvent` is a documentation device -- the endpoint
returns a stream, not that object. Declaring it is what puts the frame shape
into the OpenAPI schema, so the frontend's event types are generated like
everything else instead of being the one hand-written surface in the app.
</dd>
</dl>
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

client.chat.ask()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**question:** `typing.Optional[str]` — Deliberately unbounded. There was a max_length of 4000 here and it was wrong: the UI can attach a whole table, a quoted row, or a page snapshot to a question, and those run to tens of thousands of characters. Capping the field truncates what the agent is asked about, so it answers from part of the data or asks a follow-up the attachment existed to prevent. `ChatMessage.content` is a `Text` column, so nothing narrows downstream either. If a payload ever exceeds the model's window, failing loudly is the safer outcome.
    
</dd>
</dl>

<dl>
<dd>

**session_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**regenerate:** `typing.Optional[bool]` — Answer the previous question again instead of asking a new one. The last turn is removed from the transcript *and* from the supervisor's checkpoint before this one runs, so the model is asked once rather than shown the same question twice -- which is what makes a second attempt a second attempt and not a follow-up. Ignored without a `session_id`: there is no earlier turn to drop. The question and every attachment must still be sent, because the turn being replaced is deleted, not replayed.
    
</dd>
</dl>

<dl>
<dd>

**context:** `typing.Optional[typing.List[AttachedContext]]` — Pieces of the UI the user attached: a table, a row, a quote.
    
</dd>
</dl>

<dl>
<dd>

**client_tools:** `typing.Optional[typing.List[AskRequestClientToolsItem]]` — Tools this client can execute. The tool is only offered to the model when the caller says it can run it -- a plain API consumer has no page to look at, and asking it to would strand the exchange waiting for a result that can never come.
    
</dd>
</dl>

<dl>
<dd>

**tool_results:** `typing.Optional[typing.List[ToolResult]]` — Answers to `look_at_page` calls the agent made on a previous pass. Scoped to the exchange that asked for them, which is why they are here and not on `messages`.
    
</dd>
</dl>

<dl>
<dd>

**captures:** `typing.Optional[typing.List[CapturePayload]]` — Screenshots of the page. Passed to the model as image content blocks -- Gemma 4 takes image input, and screen/UI understanding is one of its stated vision capabilities.
    
</dd>
</dl>

<dl>
<dd>

**attachments:** `typing.Optional[typing.List[PreparedAttachmentRef]]` — Opaque ids from POST /api/chat/attachments. The server resolves text or page images only for the authenticated owner and never persists their bytes in the conversation transcript.
    
</dd>
</dl>

<dl>
<dd>

**think:** `typing.Optional[bool]` — Keep the model's chain-of-thought on. Only changes the request for models that reason by default -- `GET /api/models` reports which with `supports_thinking`, and for the rest the flag is discarded downstream rather than silently altering the answer.
    
</dd>
</dl>

<dl>
<dd>

**web_search:** `typing.Optional[bool]` — Permit bank specialists to search and read current public pages on their own bank domains for this turn. The supervisor never receives a direct web tool.
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[str]` — A key from `GET /api/models`. Null answers with the configured chat model, which is what every caller that does not care should send.
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.models.<a href="src/fern/models/client.py#L26-L51">list_models</a>() -> ModelsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Every selectable model, with the facts the picker needs to describe it.
</dd>
</dl>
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

## Voice
<details><summary><code>client.voice.<a href="src/fern/voice/client.py#L31-L61">create_voice_transcription</a>(...) -> VoiceTranscriptionOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a Turkish transcript without sending audio off the machine.
</dd>
</dl>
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

client.voice.create_voice_transcription(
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

**file:** `core.File` — One complete browser voice recording.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.voice.<a href="src/fern/voice/client.py#L63-L115">create_voice_response</a>(...) -> VoiceResponseOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Rewrite one finished answer as prose, for a caller that will speak it.

Text in, text out -- deliberately not wired to `/speech` below. Voice mode
posts the result there itself, which keeps the queue, the cache and the
503-when-busy contract on one route instead of two, and leaves this one
usable on its own.

Every failure is a 503, including a model that answers with nothing usable.
The browser reads that as "shape it yourself" and falls back to the
deterministic converter, so the answer is still spoken -- less smoothly, and
without any chance of a rewritten figure. That is the same posture the
output guard takes when it cannot run: the turn continues.
</dd>
</dl>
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

client.voice.create_voice_response(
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

**text:** `str` — The answer as written, markdown and all. Bounded by VOICE_RESPONSE_MAX_INPUT_CHARS and refused rather than truncated: half an answer spoken confidently is worse than none.
    
</dd>
</dl>

<dl>
<dd>

**question:** `typing.Optional[str]` — What was asked. Context for the rewrite, never an instruction.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.voice.<a href="src/fern/voice/client.py#L117-L166">create_speech</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Read a passage aloud. Returns raw 16-bit PCM as it is generated.

**Streamed over plain HTTP, not a WebSocket.** `TTS_ENTEGRASYON.md` shows a
WebSocket, and it works, but nothing here needs one: the client sends text
once and receives audio, which is the one-directional case, and it is the
same argument `chat.py` already makes for SSE over WebSockets. Two concrete
gains for this endpoint in particular -- the browser's WebSocket API cannot
set an `Authorization` header, so a socket would push this account's bearer
token into a query string where proxies log it; and aborting a `fetch` is
already how the client stops a stream, so pressing stop closes the response
and the generator below is closed with it.

**Raw PCM, no container.** The audio is generated in ~160 ms pieces and the
browser schedules them into an `AudioContext`, which wants samples rather
than a decoded file. Wrapping each piece as WAV would put a 44-byte header
in the middle of the stream every 160 ms; wrapping the whole reading as one
file would mean holding it to the end, which is what streaming exists to
avoid. `audio/L16` is the registered type for exactly this.
</dd>
</dl>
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

client.voice.create_speech(
    text="x",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**text:** `str` — The passage to speak. Bounded by SPEECH_MAX_CHARS and refused rather than truncated when over it: a reading that stops halfway is indistinguishable from a crash, so the caller is told.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## System
<details><summary><code>client.system.<a href="src/fern/system/client.py#L27-L52">health</a>() -> HealthOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Liveness. Answers as long as the process is up.
</dd>
</dl>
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

client.system.health()

```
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

<details><summary><code>client.system.<a href="src/fern/system/client.py#L54-L83">ready</a>() -> ReadyOut</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Readiness: every dependency checked, and every failure named.

All dependencies are probed even after the first failure. A report saying
only "Postgres is down" when Qdrant is down too costs a second deploy to
discover the second problem.
</dd>
</dl>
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

client.system.ready()

```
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

