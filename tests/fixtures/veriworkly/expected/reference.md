# Reference
## Health
<details><summary><code>client.health.<a href="src/fern/health/client.py#L27-L59">check</a>() -> HealthLivenessResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lightweight liveness probe. Confirms the API process is up and responding.

It deliberately touches **no** external dependency — no database query, no Redis command — so
that frequent uptime polling does not keep database compute awake. It therefore cannot report
on PostgreSQL or Redis, and never returns `503`. For dependency health use
`GET /api/v1/health/ready`.

This is the only truly public endpoint on the API: it requires no session, no API key, and no
first-party origin.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.health.check()

```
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

<details><summary><code>client.health.<a href="src/fern/health/client.py#L61-L89">ready</a>() -> HealthReadyResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deep readiness probe for deploy gates and manual diagnostics. Runs a `SELECT 1` against
PostgreSQL and a `PING` against Redis, and returns `503` if either is unreachable.

Because it wakes database compute on every call, prefer `GET /api/v1/health` for routine
uptime monitoring. Like the liveness probe, it requires no authentication.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.health.ready()

```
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

## Users
<details><summary><code>client.users.<a href="src/fern/users/client.py#L30-L58">get_current_user</a>() -> UserResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves account metadata for the currently authenticated user. Requires the `user:read`
scope when called with an API key.

This returns identity metadata only — resume, cover letter, and portfolio content is never
exposed here. Results are cached for 30 minutes and refreshed on write.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.get_current_user()

```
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L60-L93">update_user_name</a>(...) -> UserResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the display name of the authenticated user. Requires the `user:write` scope when
called with an API key.

The email address is read-only through this API. Leading and trailing whitespace is trimmed
before validation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.update_user_name(
    name="VeriWorkly",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — Name cannot be null or empty when updating.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L95-L143">set_username</a>(...) -> UserResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Claims the authenticated user's username. Requires the `user:write` scope when called with an
API key.

The username is the public identifier in share-link URLs (`/share/{username}/{slug}`) and, for
accounts holding `custom_subdomain`, the published-portfolio subdomain — so a user cannot
create a share link until one is set.

**A username can only be set once.** Once the account has one, this endpoint rejects any
different value with `409 Username is locked and cannot be changed`. Re-sending the value the
account already holds is a no-op and returns `200`, so the call is safe to retry.

The submitted value is **normalised before validation**: lowercased, non-`[a-z0-9_-]`
characters folded to hyphens, leading/trailing hyphens stripped, and truncated to 32
characters. `Jane.Doe` and `jane-doe` therefore claim the same username. It must survive
normalisation as 3–32 characters and must not be a reserved word (`admin`, `api`, `app`,
`docs`, and similar platform-owned names). Check with
`GET /users/{username}/availability` before committing.

A successful claim invalidates the caller's cached session so the new username is visible
immediately rather than at the end of the session-cache TTL.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.set_username(
    username="veriworkly-user",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — Normalised server-side before the validity check runs.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L145-L183">update_auto_sync</a>(...) -> UserResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Turns the account-level background document sync on or off. Requires the `user:write` scope
when called with an API key.

This is the account-wide switch. It does not override a document's own `keepLocalOnly` flag —
a document opted out individually stays local even with auto-sync on. Turning auto-sync off
does not delete anything already synced; it only stops new local edits from being pushed.

Defaults to `true` on a new account. A successful change invalidates the caller's cached
session.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.update_auto_sync(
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

**enabled:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L185-L224">check_username_availability</a>(...) -> UsernameAvailabilityResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reports whether a username can be claimed. Intended to drive live feedback in a username
picker before `PUT /users/me/username` is called.

This route carries **no API-key scope gate**, unlike the rest of the Users module — but it is
still not anonymous, so it needs an API key or a whitelisted first-party origin.

The path segment is normalised the same way the update endpoint normalises it, and
`normalizedUsername` echoes back the value that would actually be stored. A `200` with
`available: false` is the normal negative answer — an unavailable name is not an error.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.check_username_availability(
    username="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — The candidate username. Normalised server-side before the lookup.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Roadmap
<details><summary><code>client.roadmap.<a href="src/fern/roadmap/client.py#L30-L100">get_roadmap</a>(...) -> RoadmapListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetch roadmap features with optional filtering, sorting, and pagination.

This endpoint has no user session of its own: call it with an API key holding the
`roadmap:read` scope, or from a whitelisted first-party origin. A request with neither is
rejected with `401`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.roadmap.get_roadmap()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**status:** `typing.Optional[GetRoadmapRequestStatus]` — Filter features by status
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetRoadmapRequestSort]` 

Sort order. `recently-completed` orders by completion date (nulls last), then by last
update.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Items per page. Values above 50 are rejected with `400`.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of items to skip. Mutually redundant with `page` — `page` wins if both are sent.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — 1-based page index. An alternative to `offset`.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Alternative spelling of `limit`. Takes precedence over `limit` when both are sent.
    
</dd>
</dl>

<dl>
<dd>

**exclude_id:** `typing.Optional[str]` — Omit one feature from the results — useful for "related features" lists.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.roadmap.<a href="src/fern/roadmap/client.py#L102-L126">get_roadmap_stats</a>() -> RoadmapStatsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve aggregated roadmap statistics.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.roadmap.get_roadmap_stats()

```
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

<details><summary><code>client.roadmap.<a href="src/fern/roadmap/client.py#L128-L159">get_roadmap_feature_by_id</a>(...) -> RoadmapFeatureResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetch detailed roadmap feature by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.roadmap.get_roadmap_feature_by_id(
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

**id:** `str` — Feature ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Changelog
<details><summary><code>client.changelog.<a href="src/fern/changelog/client.py#L29-L101">get_changelog_entries</a>(...) -> ChangelogListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetch published changelog entries, newest first, with optional filtering and pagination.

This endpoint has no user session of its own: call it with an API key holding the
`changelog:read` scope, or from a whitelisted first-party origin. A request with neither is
rejected with `401`.

Results are cached per query for `CHANGELOG_CACHE_TTL_SECONDS` (default 30 days) and busted
whenever an admin writes an entry.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.changelog.get_changelog_entries()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `typing.Optional[GetChangelogEntriesRequestType]` — Filter entries by release type.
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[str]` — Return only entries carrying this tag.
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Case-insensitive substring match against the entry title and summary.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Items per page. Values above 50 are rejected with `400`.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of items to skip. Redundant with `page` — `page` wins if both are sent.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — 1-based page index. An alternative to `offset`.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Alternative spelling of `limit`. Takes precedence over `limit` when both are sent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.changelog.<a href="src/fern/changelog/client.py#L103-L130">get_changelog_stats</a>() -> ChangelogStatsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Aggregated release counts by type, the latest published release, and contributor totals
derived from the pull-request references recorded on each entry.

Requires the `changelog:read` scope when called with an API key.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.changelog.get_changelog_stats()

```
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

<details><summary><code>client.changelog.<a href="src/fern/changelog/client.py#L132-L164">get_changelog_entry_by_id</a>(...) -> ChangelogEntryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetch a single changelog entry by its id. Requires the `changelog:read` scope when called
with an API key.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.changelog.get_changelog_entry_by_id(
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

**id:** `str` — The changelog entry id.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## GitHub
<details><summary><code>client.git_hub.<a href="src/fern/git_hub/client.py#L30-L60">get_git_hub_stats</a>() -> GitHubStatsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetch aggregated issue and pull-request statistics for the configured repository, as of the
last sync. Served from the last synced snapshot, not live from GitHub — `syncedAt` tells you
how fresh it is. Cached for 12 hours.

This endpoint has no user session of its own: call it with an API key holding the
`github:read` scope, or from a whitelisted first-party origin. A request with neither is
rejected with `401`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.git_hub.get_git_hub_stats()

```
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

<details><summary><code>client.git_hub.<a href="src/fern/git_hub/client.py#L62-L127">get_git_hub_issues</a>(...) -> GitHubIssuesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetch paginated GitHub issues and pull requests with optional filters, from the last synced
snapshot rather than live from GitHub. Ordered by most recently updated. Returns an empty
page when no sync has run yet.

Requires the `github:read` scope when called with an API key.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.git_hub.get_git_hub_issues()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**status:** `typing.Optional[GetGitHubIssuesRequestStatus]` 

Derived at sync time — closed items and items labelled `done` map to `done`; items
labelled `in-progress`, `in progress`, or `active` map to `in-progress`; everything else
is `todo`.
    
</dd>
</dl>

<dl>
<dd>

**kind:** `typing.Optional[GetGitHubIssuesRequestKind]` — `all` is equivalent to omitting the filter.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Items per page. Values above 50 are rejected with `400`.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — 1-based page index. An alternative to `offset`.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Alternative spelling of `limit`. Takes precedence over `limit` when both are sent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.git_hub.<a href="src/fern/git_hub/client.py#L129-L158">sync_git_hub_stats</a>() -> GenericSuccessResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Manually triggers a GitHub sync. **Administrators only** — the caller's session email must
match the configured `ADMIN_EMAIL`; an API key cannot reach this route.

Incremental by default: only issues updated since the last sync are refetched. The run is
guarded by a 10-minute Redis lock, so a concurrent attempt fails with `409` rather than
double-syncing. The response is the updated sync record.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.git_hub.sync_git_hub_stats()

```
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

## Authentication
<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L33-L77">send_otp</a>(...) -> SendOtpResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Emails a one-time password to the given address.

Authentication is handled by **Better Auth**, mounted at `/api/v1/auth`. Its endpoints return
Better Auth's own payloads — they are **not** wrapped in the `{ success, message, data }`
envelope the rest of this API uses.

Rate limited to 3 requests per minute per IP.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.authentication import SendOtpRequestType

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.send_otp(
    email="user@example.com",
    type=SendOtpRequestType.SIGN_IN,
)

```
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

**type:** `SendOtpRequestType` 

Required. Use `sign-in` for the login flow — that is what the VeriWorkly
dashboard sends.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L79-L121">verify_otp</a>(...) -> VerifyOtpResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Exchanges a valid OTP for a session. On success the session cookie is set via `Set-Cookie`
and the session token plus the user record are returned.

A user is created automatically on first sign-in. Codes expire after 5 minutes and allow 3
attempts by default. This endpoint returns Better Auth's payload, not the
`{ success, message, data }` envelope.

Rate limited to 20 requests per minute per IP — the default for `/api/v1/auth/*`. (A tighter
5/minute rule exists in configuration but targets `/email-otp/verify-otp`, a path this Better
Auth version does not expose, so it never applies.)
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.verify_otp(
    email="user@example.com",
    otp="123456",
)

```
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

**otp:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L123-L152">get_session</a>() -> typing.Optional[GetSessionResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the active session and its user, based on the request's session cookie. Returns
`null` rather than an error when no valid session cookie is present.

This endpoint returns Better Auth's payload, not the `{ success, message, data }` envelope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.get_session()

```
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L154-L181">sign_out</a>() -> SignOutResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Revokes the current session and clears the session cookie. Also flushes the server-side
session cache for that cookie.

This endpoint returns Better Auth's payload, not the `{ success, message, data }` envelope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.sign_out()

```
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

## API Keys
<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L34-L84">get_all_api_keys</a>(...) -> ApiKeyListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the caller's API keys, newest first.

**No form of the secret is returned here — not even a masked one.** Each entry carries only
`keyPrefix`, the first 8 characters of the key, which is enough to tell keys apart in a list.
If you lose a secret, rotate the key.

Session-authenticated only — an API key cannot be used to manage API keys.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.get_all_api_keys()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — 1-based page index. An alternative to `offset`.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Alternative spelling of `limit`. Takes precedence over `limit` when both are sent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L86-L141">create_api_key</a>(...) -> ApiKeyCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generates a new API key. **The full secret is returned exactly once, in this response.** It
is stored only as an HMAC-SHA256 hash and can never be retrieved again — save it immediately.

Session-authenticated only — an API key cannot be used to mint API keys.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ApiKeyScope
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.create_api_key(
    name="My Documentation Key",
    scopes=[
        ApiKeyScope.USER_READ,
        ApiKeyScope.RESUME_READ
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

**name:** `str` — A descriptive name for the API key.
    
</dd>
</dl>

<dl>
<dd>

**scopes:** `typing.Optional[typing.List[ApiKeyScope]]` 

Scopes granted to the new key. Defaults to `["user:read"]` when omitted. Any
value outside the listed set is rejected with `400`.
    
</dd>
</dl>

<dl>
<dd>

**rate_limit:** `typing.Optional[int]` 

Requests allowed per 15-minute window. Defaults to 20; values above 20 are
silently clamped down to 20 rather than rejected.
    
</dd>
</dl>

<dl>
<dd>

**expires_at:** `typing.Optional[datetime.datetime]` 

ISO timestamp for expiry. Defaults to 365 days from creation when omitted — keys
are never issued without an expiry.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L143-L204">rotate_api_key</a>(...) -> ApiKeyCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Revokes the target key and issues a replacement in one transaction. The old secret stops
working immediately.

Every field in the body is optional — send `{}` to rotate the secret while carrying over the
existing name, scopes, and rate limit. As with creation, the new secret is returned exactly
once. The response also carries `rotatedFromId`, the id of the key that was replaced.

Only an active, unrevoked key can be rotated; anything else returns `404`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.rotate_api_key(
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

**id:** `str` — The ID of the API key to rotate.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — Replacement name. Carried over from the old key when omitted or blank.
    
</dd>
</dl>

<dl>
<dd>

**scopes:** `typing.Optional[typing.List[ApiKeyScope]]` — Scopes for the replacement key. Carried over from the old key when omitted.
    
</dd>
</dl>

<dl>
<dd>

**rate_limit:** `typing.Optional[int]` 

Requests allowed per 15-minute window. Carried over when omitted; values above 20
are silently clamped down to 20.
    
</dd>
</dl>

<dl>
<dd>

**expires_at:** `typing.Optional[datetime.datetime]` 

New expiry. Carried over from the old key when omitted, falling back to 365 days
from now if the old key had none.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L206-L240">revoke_api_key</a>(...) -> NullDataResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Immediately disables an API key without deleting its record — `isActive` becomes false and
`revokedAt` is stamped. The cached authentication record is purged at the same time, so the
secret stops working right away rather than after the cache expires.

A revoked key cannot be reactivated; rotate or create a new one instead. `data` is `null` on
success.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.revoke_api_key(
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

**id:** `str` — The ID of the API key to revoke.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L242-L278">get_api_key</a>(...) -> ApiKeyDetailResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the full metadata record for one of the caller's keys — name, scopes, rate limit,
expiry, revocation state, and last-used timestamp.

**The secret is not returned**, and cannot be: only an HMAC-SHA256 hash of it is stored. If
you have lost a key's value, rotate it. `keyPrefix` and `keySuffix` are the only fragments
kept, and neither is enough to reconstruct the key.

Session-authenticated only — an API key cannot be used to manage API keys.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.get_api_key(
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

**id:** `str` — The ID of the API key to fetch.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L280-L312">delete_api_key</a>(...) -> NullDataResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Permanently removes an API key and its record. Use `POST /api-keys/{id}/revoke` instead if
you want to keep the audit trail.

`data` is `null` on success.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.delete_api_key(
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

**id:** `str` — The ID of the API key to delete.
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.profile.<a href="src/fern/profile/client.py#L32-L61">get_master_profile</a>() -> MasterProfileResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves the authenticated user's master profile along with an account summary. Requires the
`resume:read` scope when called with an API key.

When the user has never saved a profile, this still returns `200` with a placeholder whose
`id` is an empty string and whose `content` is `{}` — it does not return `404`. Cached for
1 hour and invalidated on write.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.profile.get_master_profile()

```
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

<details><summary><code>client.profile.<a href="src/fern/profile/client.py#L63-L185">update_master_profile</a>(...) -> MasterProfileUpdateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replaces the authenticated user's master profile. Requires the `resume:write` scope when
called with an API key.

**This is a full replacement, not a patch.** `profile` is validated strictly: every property
of `MasterProfileContent` must be present, and any key not in the schema is rejected. Send
empty arrays for sections you have no data for. Read the profile first, modify the object you
got back, and send the whole thing.

Pass the `updatedAt` you last read as `expectedUpdatedAt` for optimistic concurrency; omit it
only when creating the profile for the first time. The example below is a complete minimal
payload that validates.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, MasterProfileContent, MasterProfileBasics, MasterProfileContentLinks, MasterProfileContentLinksDisplayMode, MasterProfileLink, MasterProfileExperienceItem, MasterProfileEducationItem, MasterProfileProjectItem, MasterProfileSkillItem, MasterProfileLanguageItem, MasterProfileInterestItem, MasterProfileAwardItem, MasterProfileCertificateItem, MasterProfilePublicationItem, MasterProfileVolunteerItem, MasterProfileReferenceItem, MasterProfileAchievementItem, MasterProfileCustomSection, MasterProfileSectionItem, MasterProfileCustomization
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.profile.update_master_profile(
    expected_updated_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
    profile=MasterProfileContent(
        template_id="modern",
        basics=MasterProfileBasics(
            full_name="John Doe",
            role="Software Engineer",
            headline="Building scalable systems",
            email="john@example.com",
            phone="9876543210",
            location="India",
            link_email=True,
            link_phone=False,
            link_location=False,
        ),
        links=MasterProfileContentLinks(
            display_mode=MasterProfileContentLinksDisplayMode.ICON,
            items=[
                MasterProfileLink()
            ],
        ),
        summary="Backend engineer focused on distributed systems.",
        experience=[
            MasterProfileExperienceItem()
        ],
        education=[
            MasterProfileEducationItem()
        ],
        projects=[
            MasterProfileProjectItem()
        ],
        skills=[
            MasterProfileSkillItem()
        ],
        languages=[
            MasterProfileLanguageItem()
        ],
        interests=[
            MasterProfileInterestItem()
        ],
        awards=[
            MasterProfileAwardItem()
        ],
        certificates=[
            MasterProfileCertificateItem()
        ],
        publications=[
            MasterProfilePublicationItem()
        ],
        volunteer=[
            MasterProfileVolunteerItem()
        ],
        references=[
            MasterProfileReferenceItem()
        ],
        achievements=[
            MasterProfileAchievementItem()
        ],
        custom_sections=[
            MasterProfileCustomSection()
        ],
        sections=[
            MasterProfileSectionItem()
        ],
        customization=MasterProfileCustomization(
            accent_color="#2563eb",
            text_color="#111827",
            muted_text_color="#6b7280",
            page_background_color="#ffffff",
            section_background_color="#ffffff",
            border_color="#e5e7eb",
            section_heading_color="#111827",
            font_family="Inter",
            section_spacing=16,
            page_padding=40,
            body_line_height=1.5,
            heading_line_height=1.2,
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

**profile:** `MasterProfileContent` 
    
</dd>
</dl>

<dl>
<dd>

**expected_updated_at:** `typing.Optional[datetime.datetime]` — Pass the `updatedAt` value from your last read. Omit only when creating the profile for the first time.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Profile Import
<details><summary><code>client.profile_import.<a href="src/fern/profile_import/client.py#L30-L71">get_import_quota</a>() -> ProfileImportQuotaResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the caller's current GitHub and LinkedIn import quota status in one call.

- **GitHub import** is a real GitHub OAuth-backed integration (up to 30 of the account's most
  recently updated repositories, deterministically mapped to skills by repository language —
  no AI is involved). Free users get 1 import/day and may only import their own OAuth-connected
  GitHub account. Paid users (any active AI Credits or Portfolio Pro/Bundle plan) may import
  any public GitHub username, but are still capped at a hidden 50 imports/day — this protects
  the single shared `config.github.token` request budget used by every paid import and the
  GitHub sync cron job from being exhausted by one account.
- **LinkedIn import** is not a LinkedIn API integration — it's an AI parse of raw text the
  user pastes in (copied profile text, or text extracted from an exported PDF). Free users get
  1 import/month; paid users get unlimited imports.

Both import types share a single `replaceMaster` request flag and always create a brand-new
RESUME document from the imported data, in addition to optionally overwriting the master
profile.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.profile_import.get_import_quota()

```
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

<details><summary><code>client.profile_import.<a href="src/fern/profile_import/client.py#L73-L120">import_github</a>(...) -> ProfileImportResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Imports a GitHub profile and repositories directly via the GitHub REST API (no AI parsing) and
creates a new RESUME document from the result. Free users can only import their own
OAuth-connected GitHub account (`usernameOrUrl` is ignored in that case); paid users may import
any public username, subject to the hidden 50/day shared-token cap described on
`GET /profiles/import/quota`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.profile_import.import_github(
    username_or_url="octocat",
    replace_master=False,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username_or_url:** `str` 

A GitHub username or profile URL. Free users may only import their own OAuth-connected
account (this value is ignored server-side and the caller's authenticated GitHub login is
used instead); paid users may import any public username.
    
</dd>
</dl>

<dl>
<dd>

**replace_master:** `typing.Optional[bool]` — When true, also overwrites the user's master profile with the imported content.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.profile_import.<a href="src/fern/profile_import/client.py#L122-L166">import_linkedin</a>(...) -> ProfileImportResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Parses raw copy-pasted LinkedIn profile text (or text extracted from an exported PDF) using AI
and creates a new RESUME document from the result. This is an AI-parsed paste, not a LinkedIn
API integration. Free users get 1 import/month; paid users (AI Credits or Portfolio Pro/Bundle)
get unlimited imports.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.profile_import.import_linkedin(
    profile_text="Jane Doe\nSoftware Engineer at VeriWorkly\n...",
    replace_master=False,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**profile_text:** `str` — Raw copy-pasted text from a LinkedIn profile export or PDF (parsed by AI, not fetched via any LinkedIn API).
    
</dd>
</dl>

<dl>
<dd>

**replace_master:** `typing.Optional[bool]` — When true, also overwrites the user's master profile with the imported content.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Documents
<details><summary><code>client.documents.<a href="src/fern/documents/client.py#L35-L68">list_documents</a>(...) -> DocumentListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the authenticated user's documents (resumes, cover letters, portfolios, link-in-bio
pages), optionally filtered by type. Soft-deleted documents are excluded.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.documents.list_documents()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `typing.Optional[ListDocumentsRequestType]` — Filter documents by type.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.documents.<a href="src/fern/documents/client.py#L70-L145">create_document</a>(...) -> DocumentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new document. If no `content` is provided for a RESUME or COVER_LETTER, it is
auto-seeded from the user's MasterProfile (when one exists). Free-tier users are limited to
1 active document per type; upgrading removes that limit.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.documents import DocumentCreateRequestType

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.documents.create_document(
    type=DocumentCreateRequestType.RESUME,
    title="My Resume",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `DocumentCreateRequestType` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` — Optional client-generated id. If a document with this id already exists for the caller, it is returned as-is (idempotent create).
    
</dd>
</dl>

<dl>
<dd>

**title:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**tags:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**content:** `typing.Optional[typing.Dict[str, typing.Any]]` — If omitted for RESUME/COVER_LETTER, content is auto-seeded from the user's MasterProfile when one exists.
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**template_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[DocumentCreateRequestVisibility]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.documents.<a href="src/fern/documents/client.py#L147-L173">get_document</a>(...) -> DocumentResponse</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.documents.get_document(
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

<details><summary><code>client.documents.<a href="src/fern/documents/client.py#L175-L207">delete_document</a>(...) -> NullDataResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Soft-deletes a document by setting `deletedAt`. The document is immediately excluded from
list/get responses. Hard delete and restore exist at the service layer but are not exposed
through any public route.

`data` is `null` on success — the deleted document is not echoed back.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.documents.delete_document(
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

<details><summary><code>client.documents.<a href="src/fern/documents/client.py#L209-L286">update_document</a>(...) -> DocumentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a document using optimistic concurrency control: `revision` must match the
document's current revision or the request fails with `409`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.documents.update_document(
    id="id",
    title="Updated Resume Title",
    revision=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**revision:** `int` — Must match the document's current revision. Mismatch returns 409.
    
</dd>
</dl>

<dl>
<dd>

**title:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**update_share_slug:** `typing.Optional[bool]` — When true and an active share link exists, its slug is updated to track the new document slug.
    
</dd>
</dl>

<dl>
<dd>

**tags:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**content:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**template_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[DocumentUpdateRequestVisibility]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ATS
<details><summary><code>client.ats.<a href="src/fern/ats/client.py#L37-L69">get_ats_quota</a>() -> AtsQuotaResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the caller's current ATS scan quota status. This endpoint works for anonymous
callers too (quota is keyed by a hashed IP when unauthenticated).

There is a single shared scan-quota bucket for both the deterministic `/ats/check` scan and
the AI-powered `/ats/analyze` deep analysis — they are **not** two separate quotas. Limits:

- Anonymous: 1 scan / 48 hours
- Free logged-in: 2 scans / 24 hours
- Subscriber (active AI Credits or Bundle plan): 300 scans / billing period
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ats.get_ats_quota()

```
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

<details><summary><code>client.ats.<a href="src/fern/ats/client.py#L71-L102">extract_ats_resume_text</a>(...) -> AtsExtractResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Extracts plain text from an uploaded resume file (PDF, DOCX, TXT, Markdown, or JSON, max 5MB)
for use as the `resume` field on `/ats/check` or `/ats/analyze`. Does not consume ATS scan
quota — only the check/analyze endpoints do.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ats.extract_ats_resume_text(
    resume="example_resume",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resume:** `core.File` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ats.<a href="src/fern/ats/client.py#L104-L149">check_ats_resume</a>(...) -> AtsCheckResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Runs the free, rule-based ATS readiness scan — no AI call is made. Works for anonymous
callers. Consumes one unit from the shared ATS scan quota (see `GET /ats/quota`).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ats.check_ats_resume(
    resume="Jane Doe\nSoftware Engineer\n...",
    job_description="We are looking for a Software Engineer with React experience...",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resume:** `AtsCheckRequestResume` — Resume text, or a JSON Resume-shaped object. Either is accepted.
    
</dd>
</dl>

<dl>
<dd>

**job_description:** `typing.Optional[str]` — Optional plain-text job description to compute a jobMatchScore against.
    
</dd>
</dl>

<dl>
<dd>

**layout:** `typing.Optional[AtsLayoutSignals]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ats.<a href="src/fern/ats/client.py#L151-L221">analyze_ats_resume</a>(...) -> AtsAnalyzeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Runs the deterministic scan plus an AI deep-analysis pass on top of it (explanation, missing
evidence, keyword opportunities, prioritized fixes). Requires authentication. Consumes one
unit from the same shared ATS scan quota as `/ats/check` — this is not a second, separate
quota. Requires the `ai:write` API key scope when called with an API key.

Optionally fetches a job description from a URL instead of requiring pasted text
(`fetchJobUrl: true` + `jobUrl`). The fetch is SSRF-hardened: HTTPS-only on the standard port,
rejects localhost/private/link-local addresses, resolves DNS once and pins that IP for the
whole request (including redirects), and caps redirects to 3, response size to 2MB, and the
request timeout to 8 seconds.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ats.analyze_ats_resume(
    resume="Jane Doe\nSoftware Engineer\n...",
    job_description="We are looking for a Software Engineer with React experience...",
    fetch_job_url=False,
    request_id="ats-analyze-8f3ac1e2b9",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resume:** `AtsAnalyzeRequestResume` 
    
</dd>
</dl>

<dl>
<dd>

**request_id:** `str` — Client-generated idempotency key for the underlying AI credit reservation.
    
</dd>
</dl>

<dl>
<dd>

**job_description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**job_url:** `typing.Optional[str]` — Required when fetchJobUrl is true. Fetched server-side through an SSRF-hardened HTTPS-only fetcher (blocks localhost/private/link-local IPs, pins the resolved IP for the whole request, caps redirects to 3, response size to 2MB, and timeout to 8s).
    
</dd>
</dl>

<dl>
<dd>

**fetch_job_url:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**layout:** `typing.Optional[AtsLayoutSignals]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ats.<a href="src/fern/ats/client.py#L223-L261">convert_ats_resume</a>(...) -> AtsConvertResumeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Uses AI to convert raw resume text into structured JSON Resume-shaped fields. Requires an
active AI Credits or Bundle entitlement, and spends credits independently of the shared ATS
scan quota above. Requires the `ai:write` API key scope when called with an API key.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ats.convert_ats_resume(
    resume="Jane Doe\nSoftware Engineer\n...",
    request_id="ats-convert-8f3ac1e2b9",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**resume:** `str` — Raw resume text to convert into structured JSON Resume fields.
    
</dd>
</dl>

<dl>
<dd>

**request_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AI
<details><summary><code>client.ai.<a href="src/fern/ai/client.py#L33-L67">get_ai_actions</a>() -> AiActionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists every available AI generation action along with its Standard and Expert mode credit
costs. Use this to build pricing UI before calling `/ai/generate`.

Costs only — no user data is returned, and no credits are spent. This endpoint carries no
scope requirement, but it is not open to the public: the request must carry an API key or
originate from a whitelisted first-party origin, or it is rejected with `401`.

The response always contains an entry for all seven action keys. **Treat this endpoint as the
only source of truth for pricing** — the actual credit values come from server-side
configuration and can change without a documentation update, so read them at runtime rather
than hardcoding the illustrative numbers shown here.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ai.get_ai_actions()

```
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

<details><summary><code>client.ai.<a href="src/fern/ai/client.py#L69-L145">generate_ai_content</a>(...) -> AiGenerateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Runs an AI generation action (rewriting a section, generating a cover letter, tailoring a
resume to a job description, etc). Requires the `ai:write` scope when called with an API key.

Credits are handled with a two-phase reserve → commit/release flow: the cost for the chosen
action + mode is reserved from the caller's AI credit wallet before the AI provider is called,
then committed only after a successful response. If the AI call fails or errors out, the
reservation is released instead of committed — a failed generation never burns credits.

Expert mode uses a stronger, more expensive model than Standard mode for the same action.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AiActionKey
from fern.environment import FernApiEnvironment
from fern.ai import AiGenerateRequestMode, AiGenerateRequestInput

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ai.generate_ai_content(
    action=AiActionKey.GENERATE_COVER_LETTER,
    mode=AiGenerateRequestMode.STANDARD,
    input=AiGenerateRequestInput(
        text="",
        context="5 years of experience building React applications.",
        job_description="We are looking for a Senior Frontend Engineer...",
        instructions="Keep it under 300 words.",
    ),
    request_id="ai-gen-8f3ac1e2b9",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**action:** `AiActionKey` 
    
</dd>
</dl>

<dl>
<dd>

**input:** `AiGenerateRequestInput` 

Required, though every field inside it is optional and defaults to an empty string. At
least one of `text`, `context`, or `jobDescription` must be non-empty or the request fails
with `400`. Per-action character limits apply — see `GET /ai/actions`.
    
</dd>
</dl>

<dl>
<dd>

**request_id:** `str` — Client-generated idempotency key. Credits are reserved against this id before generation and only committed on success — a failed or errored generation releases the reservation instead of spending credits.
    
</dd>
</dl>

<dl>
<dd>

**mode:** `typing.Optional[AiGenerateRequestMode]` — Expert mode uses a stronger model at a higher credit cost.
    
</dd>
</dl>

<dl>
<dd>

**document_id:** `typing.Optional[str]` — Optional document to associate the credit transaction with.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Portfolios
<details><summary><code>client.portfolios.<a href="src/fern/portfolios/client.py#L38-L76">list_public_portfolios</a>(...) -> PortfolioPublicListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the subdomains of every portfolio currently in `LIVE` or `GRACE` status, most recently
updated first. Returns subdomain and timestamp only — no portfolio content.

No user session is required, but the request must carry an API key or originate from a
whitelisted first-party origin; otherwise it is rejected with `401`. Cached for 5 minutes.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.portfolios.list_public_portfolios()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.portfolios.<a href="src/fern/portfolios/client.py#L78-L115">get_public_portfolio</a>(...) -> PortfolioPublicResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the published snapshot for a live portfolio subdomain.

Returns `404` for a suspended portfolio, or one whose grace period has just expired — that
lookup also flips the record to `SUSPENDED` as a side effect. Cached for up to 10 minutes,
shortened to the remaining grace window for portfolios in `GRACE`.

No user session is required, but the request must carry an API key or originate from a
whitelisted first-party origin; otherwise it is rejected with `401`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.portfolios.get_public_portfolio(
    subdomain="subdomain",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subdomain:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.portfolios.<a href="src/fern/portfolios/client.py#L117-L165">record_portfolio_view</a>(...) -> NullDataResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Records an analytics view for a published portfolio. Responds `202 Accepted` with
`data: null` — the count is not persisted synchronously.

Views are buffered in Redis, deduplicated per viewer IP for 30 minutes, and flushed to
Postgres by a scheduled job. A repeat view inside that window is accepted and silently
dropped, so a `202` does not guarantee the count increased.

No user session is required, but the request must carry an API key or originate from a
whitelisted first-party origin; otherwise it is rejected with `401`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.portfolios.record_portfolio_view(
    subdomain="subdomain",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subdomain:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**referrer:** `typing.Optional[str]` 

Full referring URL. Only its hostname is stored, lowercased and truncated to 255
characters; an unparseable value is recorded as an empty host.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.portfolios.<a href="src/fern/portfolios/client.py#L167-L193">get_my_portfolio</a>() -> PortfolioMeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the caller's current portfolio draft document (if any), publication status, and
billing summary in one call. Session-authenticated only — this route does not accept an API
key.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.portfolios.get_my_portfolio()

```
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

<details><summary><code>client.portfolios.<a href="src/fern/portfolios/client.py#L195-L251">save_portfolio_draft</a>(...) -> PortfolioDraftResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates or updates the caller's single PORTFOLIO document with a new content snapshot.
Uses optimistic concurrency via `revision` once a draft already exists. Session-authenticated
only.

The response is a trimmed projection of the document, not a full `Document` record.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.portfolios.save_portfolio_draft(
    subdomain="subdomain",
    snapshot={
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

**subdomain:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**snapshot:** `typing.Dict[str, typing.Any]` — Portfolio content. The draft schema is more permissive than the publish schema (empty strings allowed) so incomplete drafts can still be saved.
    
</dd>
</dl>

<dl>
<dd>

**document_id:** `typing.Optional[str]` — Omit to create (or continue) the user's single PORTFOLIO document.
    
</dd>
</dl>

<dl>
<dd>

**revision:** `typing.Optional[int]` — Required once a draft already exists, for optimistic concurrency (409 on mismatch).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.portfolios.<a href="src/fern/portfolios/client.py#L253-L281">check_portfolio_subdomain_availability</a>(...) -> PortfolioSubdomainAvailabilityResponse</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.portfolios.check_portfolio_subdomain_availability(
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

<details><summary><code>client.portfolios.<a href="src/fern/portfolios/client.py#L283-L315">preview_portfolio</a>(...) -> PortfolioPreviewResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the caller's own portfolio draft for rendering a preview, without publishing it.
The response is a trimmed projection of the document, not a full `Document` record — it has
no `slug`. Session-authenticated only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.portfolios.preview_portfolio(
    document_id="documentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**document_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.portfolios.<a href="src/fern/portfolios/client.py#L317-L368">publish_portfolio</a>(...) -> PortfolioPublishResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Publishes the given draft revision to its chosen subdomain, making it publicly reachable.
Premium templates (`nimbus`, `cipher`) require an active Creator Pro subscription.

**Current-state caveat:** in production, publishing is gated behind a hardcoded
`ADMIN_EMAIL` check independent of plan tier (`isAdminUser`) — regular users can save drafts,
preview, and manage everything except actually flipping a portfolio live. This is a
temporary rollout restriction, not a permanent product limitation. Only administrators can
exercise this endpoint end-to-end in production today; it is unrestricted in development.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.portfolios.publish_portfolio(
    document_id="documentId",
    subdomain="subdomain",
    revision=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**document_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**subdomain:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**revision:** `int` — Must match the draft's current revision (save the latest draft first).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.portfolios.<a href="src/fern/portfolios/client.py#L370-L401">unpublish_portfolio</a>() -> PortfolioUnpublishResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Takes a published portfolio offline — status becomes `SUSPENDED` with reason
`user_unpublished`, and the underlying document reverts to `PRIVATE` visibility. The document
itself is not deleted, so the portfolio can be republished later.

Idempotent: if the caller has never published, the call still succeeds and returns
`data: null`. Session-authenticated only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.portfolios.unpublish_portfolio()

```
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

<details><summary><code>client.portfolios.<a href="src/fern/portfolios/client.py#L403-L429">get_portfolio_analytics</a>() -> PortfolioAnalyticsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Views for the last 30 days plus top referrer hosts. Returns all-zero data if the caller has never published.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.portfolios.get_portfolio_analytics()

```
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

## Portfolio Assets
<details><summary><code>client.portfolio_assets.<a href="src/fern/portfolio_assets/client.py#L33-L85">create_portfolio_asset_upload_url</a>(...) -> PortfolioAssetUploadResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Issues a presigned Cloudflare R2 PUT URL (10-minute expiry) for a JPG, PNG, or WebP image up
to 5MB. Upload the file directly to `uploadUrl` with a matching Content-Type/Content-Length,
then call `POST /portfolio-assets/complete` to verify and activate it. Session-authenticated
only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.portfolio_assets import PortfolioAssetUploadRequestKind, PortfolioAssetUploadRequestMimeType

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.portfolio_assets.create_portfolio_asset_upload_url(
    kind=PortfolioAssetUploadRequestKind.AVATAR,
    mime_type=PortfolioAssetUploadRequestMimeType.IMAGE_PNG,
    size_bytes=204800,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**kind:** `PortfolioAssetUploadRequestKind` 
    
</dd>
</dl>

<dl>
<dd>

**mime_type:** `PortfolioAssetUploadRequestMimeType` 
    
</dd>
</dl>

<dl>
<dd>

**size_bytes:** `int` — Must be greater than 0 and no more than 5 MB.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.portfolio_assets.<a href="src/fern/portfolio_assets/client.py#L87-L128">complete_portfolio_asset_upload</a>(...) -> PortfolioAssetCompleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Verifies an uploaded asset with a server-side HEAD request against R2 (confirming size,
content type, and optional checksum match what was declared) and marks it `READY` so it can
be referenced from a portfolio. Session-authenticated only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.portfolio_assets.complete_portfolio_asset_upload(
    asset_id="assetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**checksum:** `typing.Optional[str]` — Optional ETag to verify against the uploaded object.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.portfolio_assets.<a href="src/fern/portfolio_assets/client.py#L130-L164">delete_portfolio_asset</a>(...) -> NullDataResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the R2 object and its metadata row. `data` is `null` on success.
Session-authenticated only.

This does not rewrite any portfolio that still references the asset — remove the reference
and save the draft first, or publishing will fail with `400`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.portfolio_assets.delete_portfolio_asset(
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

## Billing
<details><summary><code>client.billing.<a href="src/fern/billing/client.py#L39-L66">get_billing_summary</a>() -> BillingSummaryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the caller's plan, subscription status, entitlements, AI credit wallet, and public
catalog in one call. Entitlements (e.g. portfolio publishing) and the AI credit wallet are
two independent systems — a plan can grant one, both, or neither depending on `productKey`.
Session-authenticated only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.billing.get_billing_summary()

```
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

<details><summary><code>client.billing.<a href="src/fern/billing/client.py#L68-L92">get_billing_history</a>() -> BillingHistoryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the caller's processed billing webhook events (most recent 50). Session-authenticated only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.billing.get_billing_history()

```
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

<details><summary><code>client.billing.<a href="src/fern/billing/client.py#L94-L118">get_credit_wallet</a>() -> CreditWalletResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the caller's current AI credit balance, reserved amount, and next expiring grant. Session-authenticated only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.billing.get_credit_wallet()

```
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

<details><summary><code>client.billing.<a href="src/fern/billing/client.py#L120-L144">get_credit_history</a>() -> CreditHistoryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists recent AI credit reservations/commits/releases for the caller's wallet. Session-authenticated only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.billing.get_credit_history()

```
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

<details><summary><code>client.billing.<a href="src/fern/billing/client.py#L146-L196">create_billing_checkout</a>(...) -> CheckoutResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a hosted Dodo Payments checkout session for a subscription product. `productKey` and
`interval` are validated against a fixed whitelist (the product catalog) before being handed
off to Dodo — arbitrary product/interval combinations are rejected with `400`. A Redis lock
prevents starting a second checkout while one is already in flight. Session-authenticated
only; blocked for non-admins in production during the current rollout phase.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.billing import CheckoutRequestProductKey, CheckoutRequestInterval

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.billing.create_billing_checkout(
    product_key=CheckoutRequestProductKey.PORTFOLIO_PRO,
    interval=CheckoutRequestInterval.MONTHLY,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**interval:** `CheckoutRequestInterval` 
    
</dd>
</dl>

<dl>
<dd>

**product_key:** `typing.Optional[CheckoutRequestProductKey]` — Validated against a fixed product/interval whitelist before being handed off to the Dodo Payments checkout API.
    
</dd>
</dl>

<dl>
<dd>

**redirect_url:** `typing.Optional[str]` — Relative path (must start with a single `/`) to return to after checkout.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing.<a href="src/fern/billing/client.py#L198-L224">cancel_billing_checkout</a>() -> CancelCheckoutResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Releases the Redis lock created by `POST /billing/checkout`, allowing a new checkout to be started. Session-authenticated only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.billing.cancel_billing_checkout()

```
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

<details><summary><code>client.billing.<a href="src/fern/billing/client.py#L226-L252">create_billing_portal</a>() -> BillingPortalResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a Dodo Payments customer portal URL for managing an existing subscription. Session-authenticated only; blocked for non-admins in production during the current rollout phase.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.billing.create_billing_portal()

```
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

<details><summary><code>client.billing.<a href="src/fern/billing/client.py#L254-L297">create_credit_pack_checkout</a>(...) -> CreditPackCheckoutResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a one-time Dodo Payments checkout session for an extra AI credit pack, on top of any
subscription. Session-authenticated only; blocked for non-admins in production during the
current rollout phase.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.billing import CreditPackCheckoutRequestPackKey

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.billing.create_credit_pack_checkout(
    pack_key=CreditPackCheckoutRequestPackKey.CREDIT_PACK250,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pack_key:** `CreditPackCheckoutRequestPackKey` 
    
</dd>
</dl>

<dl>
<dd>

**redirect_url:** `typing.Optional[str]` — Relative path (must start with a single `/`) to return to after checkout.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Shares
<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L34-L105">create_share_link</a>(...) -> ShareLinkResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates (or replaces, if one already exists for this document) a public share link for a
document. Optionally password-protected — passwords are scrypt-hashed and never returned in
any response — and optionally set to expire.

The caller **must have claimed a username first**, since it forms the public URL
(`/{username}/{slug}`); without one the request fails with `400`. Requires the
`resume:write` scope when called with an API key.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.create_share_link(
    document_id="doc_123",
    snapshot={
        "key": "value"
    },
    no_expiry=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**document_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**snapshot:** `typing.Dict[str, typing.Any]` — Static content snapshot captured at share time.
    
</dd>
</dl>

<dl>
<dd>

**password:** `typing.Optional[str]` — When provided, the link is scrypt-hashed and requires this password to view.
    
</dd>
</dl>

<dl>
<dd>

**expires_at:** `typing.Optional[datetime.datetime]` 
    
</dd>
</dl>

<dl>
<dd>

**no_expiry:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**update_slug:** `typing.Optional[bool]` — Regenerate the public slug instead of reusing the existing one (if a link already exists for this document).
    
</dd>
</dl>

<dl>
<dd>

**remove_password:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L107-L136">list_shared_document_ids</a>(...) -> SharedDocumentIdsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Given a comma-separated list of document IDs, returns which of them currently have an active (non-expired) share link. Useful for badging a document list in the UI.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.list_shared_document_ids()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ids:** `typing.Optional[str]` — Comma-separated document IDs.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L138-L179">list_share_links_for_document</a>(...) -> ShareLinkListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the (at most one) share link for a document, offset-paginated for shape consistency with other list endpoints.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.list_share_links_for_document(
    document_id="documentId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**document_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L181-L215">revoke_share_link</a>(...) -> NullDataResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the share link, immediately breaking its public URL. `data` is `null` on success.
Requires the `resume:write` scope when called with an API key.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.revoke_share_link(
    document_id="documentId",
    share_link_id="shareLinkId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**document_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**share_link_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L217-L256">get_public_share_link</a>(...) -> PublicShareResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the shared document's title and snapshot, unless the link is password-protected — in
which case only `passwordRequired: true` is returned and the caller must call
`POST /shares/public/{username}/{slug}/verify` with the password.

No user session is required, but the request is still gated: it must carry an API key, or
originate from a whitelisted first-party origin. A bare request from an unrecognised origin
is rejected with `401`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.get_public_share_link(
    username="username",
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

**username:** `str` 
    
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

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L258-L303">verify_public_share_link_password</a>(...) -> PublicShareResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Verifies a password-protected share link's password using a timing-safe comparison against
the stored scrypt hash, and returns the full snapshot on success.

No user session is required, but the request must carry an API key or originate from a
whitelisted first-party origin, same as the read endpoint.

**Rate limited to 3 attempts per 5 minutes per IP** — considerably tighter than the rest of
the API, to make these links impractical to brute-force.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.verify_public_share_link_password(
    username="username",
    slug="slug",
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

**username:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `str` 
    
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

## Affiliates
<details><summary><code>client.affiliates.<a href="src/fern/affiliates/client.py#L34-L75">track_affiliate_click</a>(...) -> AffiliateClickResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Public, unauthenticated endpoint. Records a click against an affiliate's referral code.
Entire affiliate program is gated behind a feature flag (`config.growth.affiliateProgramEnabled`)
that defaults off in production until explicitly enabled — every route in this group,
including this one, returns `503` while the flag is off.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.affiliates.track_affiliate_click(
    code="jane-doe1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**referrer_host:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.affiliates.<a href="src/fern/affiliates/client.py#L77-L108">get_affiliate_leaderboard</a>(...) -> AffiliateLeaderboardResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Public, unauthenticated endpoint. Top 50 affiliates ranked by commission earnings, for the current calendar month or all-time.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.affiliates.get_affiliate_leaderboard()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**period:** `typing.Optional[GetAffiliateLeaderboardRequestPeriod]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.affiliates.<a href="src/fern/affiliates/client.py#L110-L136">get_my_affiliate_dashboard</a>() -> AffiliateDashboardResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the caller's affiliate status, tier, wallet, clicks, referrals, commissions, and withdrawal history. Session-authenticated only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.affiliates.get_my_affiliate_dashboard()

```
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

<details><summary><code>client.affiliates.<a href="src/fern/affiliates/client.py#L138-L164">enroll_as_affiliate</a>() -> AffiliateDashboardResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Enrolls the caller in the affiliate program, generating a unique referral code. Idempotent — calling this again while already enrolled just returns the current dashboard. Session-authenticated only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.affiliates.enroll_as_affiliate()

```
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

<details><summary><code>client.affiliates.<a href="src/fern/affiliates/client.py#L166-L197">apply_affiliate_referral</a>(...) -> AffiliateReferralResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Attaches another affiliate's referral code to the caller's account. Self-referrals are rejected, and each account may only apply one referral code, ever. Session-authenticated only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.affiliates.apply_affiliate_referral(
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

**code:** `str` — Another affiliate's code. Self-referrals are rejected.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.affiliates.<a href="src/fern/affiliates/client.py#L199-L235">request_affiliate_withdrawal</a>(...) -> AffiliateWithdrawalResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requests a payout of available affiliate commission balance (minimum $25 / 2,500 cents).
Payouts are reviewed and marked paid manually by an admin out-of-band (bank transfer, PayPal,
etc) — Dodo Payments only exposes a read-only settlements API, not an outbound transfer API,
so this cannot be automated end-to-end yet. Session-authenticated only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.affiliates.request_affiliate_withdrawal(
    amount_cents=5000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**amount_cents:** `int` — Minimum withdrawal is 2,500 cents ($25).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Ambassador
<details><summary><code>client.ambassador.<a href="src/fern/ambassador/client.py#L30-L62">get_ambassador_status</a>() -> AmbassadorStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the caller's current ambassador application status. This is intentionally a small
surface today — application intake and status are the only things live. There is no
points/rewards/redemption API yet; that system has not been built.

Gated behind a feature flag (`config.growth.ambassadorProgramEnabled`) that defaults off in
production until explicitly enabled — every route in this group returns `503` while the flag
is off. Session-authenticated only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ambassador.get_ambassador_status()

```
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

<details><summary><code>client.ambassador.<a href="src/fern/ambassador/client.py#L64-L132">apply_for_ambassador</a>(...) -> AmbassadorApplicationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Submits (or resubmits, once previously rejected) a campus ambassador application. Rejects a
duplicate application from a user who already has one pending review, and rejects existing
ambassadors from re-applying. `graduationYear` is validated as a real 4-digit year on both the
client and the server. Session-authenticated only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ambassador.apply_for_ambassador(
    college_name="State University",
    graduation_year="2027",
    why_join="I want to help students discover VeriWorkly and build better resumes.",
    superpower="I can explain anything in under a minute.",
    fun_fact="I\'ve organized three hackathons on campus.",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**college_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**graduation_year:** `str` — A real 4-digit year, validated both client- and server-side.
    
</dd>
</dl>

<dl>
<dd>

**why_join:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**superpower:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**fun_fact:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**vibe_check:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**social_handle:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

