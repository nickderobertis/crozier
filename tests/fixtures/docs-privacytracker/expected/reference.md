# Reference
## Admin
<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L30-L71">exchange_the_admin_token_for_a_session_cookie</a>(...) -> PostApiAuthAdminTokenLoginResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Constant-time compares the supplied token against `AUDITOR_ADMIN_TOKEN`
and, on a match, sets `pt_admin_token` — HttpOnly, `SameSite=strict`,
`Secure` over HTTPS, 8-hour max-age. Every route that accepts the
`X-Auditor-Admin-Token` header accepts this cookie instead.

Exempt from the non-local admin gate (it is how a caller obtains the
cookie), but same-origin is still required. Rate-limited to 5 attempts
per minute per client, with an IP-independent backstop of 100 failed
attempts per 15 minutes.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admin.exchange_the_admin_token_for_a_session_cookie(
    token="token",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**token:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L73-L98">clear_the_admin_token_session_cookie</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Server-side counterpart to login — the cookie is HttpOnly, so JavaScript
cannot delete it. Same-origin required.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admin.clear_the_admin_token_session_cookie()

```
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

<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L100-L127">read_admin_token_and_unlock_status</a>() -> GetApiAuthAdminTokenStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Never returns the token itself.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admin.read_admin_token_and_unlock_status()

```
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

<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L129-L153">reset_application_data</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Wipes every tracked app and snapshot. Settings (focus, AI provider, feature flags) are preserved.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admin.reset_application_data()

```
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

<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L155-L179">full_start_over_flow</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Wipes all data including settings and routes the user back to onboarding. Stronger than `/api/reset`.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admin.full_start_over_flow()

```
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

## Health
<details><summary><code>client.health.<a href="src/fern/health/client.py#L27-L52">liveness_probe</a>() -> HealthResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns 200 with `{ status: "ok" }` whenever the process is responding and a one-row SQLite ping succeeds; 503 with `{ status: "degraded" }` otherwise. Used for cheap uptime checks.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.health.liveness_probe()

```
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

<details><summary><code>client.health.<a href="src/fern/health/client.py#L54-L82">readiness_probe</a>() -> ReadyResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns 200 with `{ status: "ready" }` only when the database is
reachable **and** the data directory is writable; otherwise 503 with
`{ status: "not_ready" }` and the failing entries in `checks`. Used by
container healthchecks and reverse-proxy readiness gates.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.health.readiness_probe()

```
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

## Apps
<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L30-L106">list_tracked_apps</a>(...) -> GetApiAppsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Without `limit`, returns the complete fleet as a bare JSON array —
the legacy form, kept stable for existing consumers. Its response
size grows linearly with the fleet (~0.7 KB per app), so for
installs tracking more than ~1,000 apps prefer the paginated form:
the presence of `limit` switches the response to an
`{ apps, total, limit, offset }` envelope. Pages are ordered by app
name (then id), so `offset` paging is deterministic across requests.

Pass `devices` to restrict any list form to apps on particular
devices. Without it the response always covers the whole library,
whatever device is picked in the app's device menu.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.list_tracked_apps()

```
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

Page size (1–500). Supplying this parameter opts into the
paginated envelope response; values outside the range return 400.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` 

Row offset into the name-ordered fleet. Only meaningful together
with `limit`. An offset past the end returns an empty page, not
an error.
    
</dd>
</dl>

<dl>
<dd>

**meta:** `typing.Optional[GetApiAppsRequestMeta]` 

With `meta=grid` (and `limit`), the envelope gains a `meta`
object carrying the per-app side-band maps the apps grid
renders — profile badges, user verdicts, pending-change
breakdown, and device links — scoped to the returned page.
    
</dd>
</dl>

<dl>
<dd>

**view:** `typing.Optional[GetApiAppsRequestView]` — Returns the grouped privacy view used by dashboards.
    
</dd>
</dl>

<dl>
<dd>

**devices:** `typing.Optional[str]` 

Restricts every list form — the bare array, the paginated
envelope, and `view=grouped` — to apps on the given devices: a
comma-separated list of device IDs, optionally including
`unattached` for apps linked to no device, or `all`. In the
envelope, `total` counts the restricted set and pages are drawn
from it, so `offset` paging stays consistent. Opt-in: omitting it
always returns the whole library. IDs that don't match a device
are ignored; if nothing matches, the whole library is returned.
See [Devices](/devices).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L108-L137">delete_an_app</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes the app and its snapshots. Destructive — requires same-origin
and (if configured) the admin token.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.delete_an_app(
    id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L139-L169">mark_an_apps_changes_acknowledged</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Resets `apps.changeCount` to 0 for this app.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.mark_an_apps_changes_acknowledged(
    id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L171-L202">import_wayback_history_for_one_app</a>(...) -> PostApiAppsIdImportHistoryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Walks each calendar quarter from Q1 2021 (1 February 2021) forward and pulls the closest archive.org capture.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.import_wayback_history_for_one_app(
    id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L204-L232">purge_wayback_rows_for_one_app</a>(...)</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.purge_wayback_rows_for_one_app(
    id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L234-L267">per_app_history_aggregates</a>(...) -> GetApiAppsIdHistoryStatsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns timeline aggregate widgets — `categoryTrend` (added/removed
per quarter) and `quarterly` (change-event counts for the sparkline).
Calendar quarters are aligned to Q1 2021 (1 February 2021), the earliest era Apple's HTML carries privacy nutrition labels.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.per_app_history_aggregates(
    id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.search.<a href="src/fern/search/client.py#L29-L68">resolve_app_names_to_app_store_candidates</a>(...) -> PostApiSearchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Hits Apple's iTunes Search API and ranks the results.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.search.resolve_app_names_to_app_store_candidates(
    name="spotify",
)

```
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

**country:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Scrape
<details><summary><code>client.scrape.<a href="src/fern/scrape/client.py#L29-L73">scrape_app_store_privacy_labels</a>(...) -> ScrapeResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetches each App Store URL, parses the privacy section, and persists
the result. With `resync: true`, re-scrapes apps already in the DB and
produces change notifications.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.scrape.scrape_app_store_privacy_labels(
    urls=[
        "https://apps.apple.com/us/app/spotify-music-and-podcasts/id324684580"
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

**urls:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**resync:** `typing.Optional[bool]` — Re-scrape an app already in the database (produces change notifications).
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.changelog.<a href="src/fern/changelog/client.py#L26-L115">read_the_universal_changelog_feed</a>(...) -> GetApiChangelogResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Every recorded change across all tracked apps, one row per change
entry, newest snapshot first. Only snapshots flagged as having
changes are read: label, accessibility and age-rating changes from
syncs, label changes back-filled from the Internet Archive, and
privacy-policy text changes flagged while
`flag.notifications.types.policy_updates` was on. Wayback import
attempts aren't changes, so the `wayback` type and the
`wayback-attempt` category never match.

The feed reads the newest `limit` × 8 of those snapshots (4,000 at
most), filters their entries, then applies `offset` and `limit`. On
a long history, `total` counts only the entries in those snapshots,
and paging with `offset` stops there.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.changelog.read_the_universal_changelog_feed(
    app_id="324684580",
    type="added,removed",
    category="accessibility",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**from:** `typing.Optional[int]` — Only snapshots taken at or after this time (Unix ms).
    
</dd>
</dl>

<dl>
<dd>

**to:** `typing.Optional[int]` — Only snapshots taken at or before this time (Unix ms).
    
</dd>
</dl>

<dl>
<dd>

**app_id:** `typing.Optional[str]` 

Only this app's changes (Apple's numeric track ID). Ignored unless
it contains only letters, digits, `_` and `-`.
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[str]` 

Comma-separated entry types to include: `added`, `removed`,
`modified`, `policy`, `wayback`. Other values are dropped, and if
none are left, every type is returned.
    
</dd>
</dl>

<dl>
<dd>

**category:** `typing.Optional[str]` 

Comma-separated entry categories to include: `privacy-label`,
`privacy-policy`, `wayback-attempt`, `accessibility`. An entry
with no `category` counts as `privacy-label`. Other values,
`age-rating` included, are dropped, and if none are left, every
category is returned.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Page size. Larger values are treated as 500.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Entries to skip from the start of the filtered list.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Tasks
<details><summary><code>client.tasks.<a href="src/fern/tasks/client.py#L28-L53">inspect_bulk_wayback_import_status</a>() -> BulkRunnerStatus</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tasks.inspect_bulk_wayback_import_status()

```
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

<details><summary><code>client.tasks.<a href="src/fern/tasks/client.py#L55-L84">start_a_bulk_wayback_import</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Walks every tracked app. With `?stream=1`, emits NDJSON events:
`batch-start`, `app-start`, `target`, `app-done`, `summary`.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tasks.start_a_bulk_wayback_import()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**stream:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tasks.<a href="src/fern/tasks/client.py#L86-L108">wipe_every_wayback_row</a>()</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tasks.wipe_every_wayback_row()

```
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

<details><summary><code>client.tasks.<a href="src/fern/tasks/client.py#L110-L136">unified_bulk_runner_status</a>() -> TasksActive</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Single snapshot of all three bulk runners. Polled every 4 seconds by
the in-app TaskCenter widget.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tasks.unified_bulk_runner_status()

```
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

<details><summary><code>client.tasks.<a href="src/fern/tasks/client.py#L138-L163">read_scheduled_sync_status</a>() -> GetApiSyncStatusResponse</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tasks.read_scheduled_sync_status()

```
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

<details><summary><code>client.tasks.<a href="src/fern/tasks/client.py#L165-L189">start_a_live_app_store_sync</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Re-scrapes every tracked app. Honours the `sync_running` mutex; returns 409 if a sync is already in flight.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tasks.start_a_live_app_store_sync()

```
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

## PrivacyPolicy
<details><summary><code>client.privacy_policy.<a href="src/fern/privacy_policy/client.py#L30-L55">inspect_bulk_policy_sync_status</a>() -> BulkRunnerStatus</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.privacy_policy.inspect_bulk_policy_sync_status()

```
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

<details><summary><code>client.privacy_policy.<a href="src/fern/privacy_policy/client.py#L57-L81">start_a_bulk_policy_sync</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Re-fetches every app's privacy policy, hashes it, and re-summarises only when the hash changes.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.privacy_policy.start_a_bulk_policy_sync()

```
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

<details><summary><code>client.privacy_policy.<a href="src/fern/privacy_policy/client.py#L83-L111">force_regenerate_ai_summaries</a>(...)</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.privacy_policy.force_regenerate_ai_summaries(
    app_ids=[
        1000000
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

**app_ids:** `typing.List[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.privacy_policy.<a href="src/fern/privacy_policy/client.py#L113-L142">poll_one_apps_policy_summary_status</a>(...) -> GetApiPolicyStatusAppIdResponse</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.privacy_policy.poll_one_apps_policy_summary_status(
    app_id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.privacy_policy.<a href="src/fern/privacy_policy/client.py#L144-L173">read_a_stored_policy_version</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.privacy_policy.read_a_stored_policy_version(
    id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.privacy_policy.<a href="src/fern/privacy_policy/client.py#L175-L204">diff_a_policy_version_against_its_predecessor</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.privacy_policy.diff_a_policy_version_against_its_predecessor(
    id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Backup
<details><summary><code>client.backup.<a href="src/fern/backup/client.py#L34-L69">export_a_versioned_backup_bundle</a>() -> BackupBundle</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a JSON bundle with every app, label, snapshot, annotation,
notification, focus state, and feature-flag override. Signed with this
install's key, so it restores here without extra flags.

This read requires the admin token whenever `AUDITOR_ADMIN_TOKEN` is
set OR the instance is network-exposed. `/api/backup/` is one of the
proxy's gated read prefixes, and this handler additionally checks
`adminTokenConfigured() || isNetworkExposed()` — so a loopback-only
install with a token configured still gets a 401.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.backup.export_a_versioned_backup_bundle()

```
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

<details><summary><code>client.backup.<a href="src/fern/backup/client.py#L71-L113">preview_a_bundle_before_restore</a>(...) -> PostApiBackupPreviewResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Read-only — returns a summary of what would be replaced if this bundle
were restored. Use before calling `POST /api/backup/restore`.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.backup.preview_a_bundle_before_restore()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `BackupBundle` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.backup.<a href="src/fern/backup/client.py#L115-L172">restore_a_backup_bundle</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Wipes the existing database and reloads from the bundle. There is no
`confirm` parameter — the typed `RESTORE` step exists only in the
browser UI, so an API call restores immediately.

Envelopes are HMAC-signed with a key unique to the exporting install.
A bundle from anywhere else fails verification and is rejected with
409 unless `allowUntrusted` is set.

Rate-limited to 3 attempts per 10 minutes.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.backup.restore_a_backup_bundle()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `BackupBundle` 
    
</dd>
</dl>

<dl>
<dd>

**allow_untrusted:** `typing.Optional[PostApiBackupRestoreRequestAllowUntrusted]` 

Restore a bundle whose signature doesn't match this install.
Equivalent to the `x-allow-untrusted-backup` header.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.backup.<a href="src/fern/backup/client.py#L174-L199">list_server_local_rolling_snapshots</a>() -> GetApiBackupSnapshotsResponse</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.backup.list_server_local_rolling_snapshots()

```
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

<details><summary><code>client.backup.<a href="src/fern/backup/client.py#L201-L223">create_a_server_local_snapshot_now</a>()</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.backup.create_a_server_local_snapshot_now()

```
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

<details><summary><code>client.backup.<a href="src/fern/backup/client.py#L225-L260">update_snapshot_schedule_retention</a>(...)</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.backup.update_snapshot_schedule_retention()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cadence:** `typing.Optional[BackupSnapshotsConfigCadence]` 
    
</dd>
</dl>

<dl>
<dd>

**retention:** `typing.Optional[int]` — How many recent snapshots to keep.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.backup.<a href="src/fern/backup/client.py#L262-L291">download_one_server_local_snapshot_file</a>(...) -> BackupBundle</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.backup.download_one_server_local_snapshot_file(
    filename="filename",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**filename:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ManualApps
<details><summary><code>client.manual_apps.<a href="src/fern/manual_apps/client.py#L30-L55">list_manually_tracked_apps</a>() -> GetApiManualAppsResponse</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.manual_apps.list_manually_tracked_apps()

```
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

<details><summary><code>client.manual_apps.<a href="src/fern/manual_apps/client.py#L57-L110">create_a_manually_tracked_app</a>(...) -> ManualApp</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.manual_apps.create_a_manually_tracked_app(
    id="3d6f0c8c-9b6e-4a78-9c3d-1d5b9c8e3a02",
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

**request:** `ManualApp` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.manual_apps.<a href="src/fern/manual_apps/client.py#L112-L139">get_api_manual_apps_id</a>(...) -> ManualApp</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.manual_apps.get_api_manual_apps_id(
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

<details><summary><code>client.manual_apps.<a href="src/fern/manual_apps/client.py#L141-L198">update_a_manual_app</a>(...)</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.manual_apps.update_a_manual_app(
    id_="id",
    id="3d6f0c8c-9b6e-4a78-9c3d-1d5b9c8e3a02",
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `ManualApp` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.manual_apps.<a href="src/fern/manual_apps/client.py#L200-L226">delete_a_manual_app</a>(...)</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.manual_apps.delete_a_manual_app(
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

<details><summary><code>client.manual_apps.<a href="src/fern/manual_apps/client.py#L228-L256">re_scrape_a_manual_apps_policy_url</a>(...)</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.manual_apps.re_scrape_a_manual_apps_policy_url(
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

## Compare
<details><summary><code>client.compare.<a href="src/fern/compare/client.py#L27-L60">compare_data_across_tracked_apps</a>(...) -> GetApiCompareResponse</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.compare.compare_data_across_tracked_apps(
    app_ids=[
        1000000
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

**app_ids:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` — Comma-separated app ids to compare.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compare.<a href="src/fern/compare/client.py#L62-L91">related_app_suggestions</a>(...) -> GetApiRelatedAppsResponse</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.compare.related_app_suggestions(
    app_id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Stats
<details><summary><code>client.stats.<a href="src/fern/stats/client.py#L26-L51">privacy_matrix_stats</a>() -> StatsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Powers the dashboard severity/category heatmap.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.stats.privacy_matrix_stats()

```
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

<details><summary><code>client.stats.<a href="src/fern/stats/client.py#L53-L76">radar_chart_stats</a>() -> StatsResponse</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.stats.radar_chart_stats()

```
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

<details><summary><code>client.stats.<a href="src/fern/stats/client.py#L78-L101">timeline_stats</a>() -> StatsResponse</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.stats.timeline_stats()

```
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

## Annotations
<details><summary><code>client.annotations.<a href="src/fern/annotations/client.py#L35-L71">list_annotations</a>(...) -> GetApiAnnotationsResponse</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.annotations.list_annotations()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app_id:** `typing.Optional[int]` — Filter to one app.
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[GetApiAnnotationsRequestVisibility]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.annotations.<a href="src/fern/annotations/client.py#L73-L124">create_an_annotation</a>(...) -> Annotation</code></summary>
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
from fern.annotations import PostApiAnnotationsRequestTag, PostApiAnnotationsRequestVisibility

client = FernApi(
    api_key="<value>",
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.annotations.create_an_annotation(
    app_id=1000000,
    body="body",
    tag=PostApiAnnotationsRequestTag.CONCERN,
    visibility=PostApiAnnotationsRequestVisibility.EXPORT,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**body:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**tag:** `PostApiAnnotationsRequestTag` 
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `PostApiAnnotationsRequestVisibility` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.annotations.<a href="src/fern/annotations/client.py#L126-L156">restore_a_soft_deleted_annotation</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Used by the 30-second undo affordance.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.annotations.restore_a_soft_deleted_annotation(
    id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.annotations.<a href="src/fern/annotations/client.py#L158-L186">soft_delete_an_annotation</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Marks the annotation deleted. A 30-second undo window is enforced client-side; after that it stays soft-deleted.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.annotations.soft_delete_an_annotation(
    id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.annotations.<a href="src/fern/annotations/client.py#L188-L230">update_an_annotation</a>(...)</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.annotations.update_an_annotation(
    id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**body:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[PatchApiAnnotationsIdRequestTag]` 
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[PatchApiAnnotationsIdRequestVisibility]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Verdicts
<details><summary><code>client.verdicts.<a href="src/fern/verdicts/client.py#L31-L58">list_verdicts</a>(...) -> GetApiVerdictsResponse</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.verdicts.list_verdicts()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.verdicts.<a href="src/fern/verdicts/client.py#L60-L103">set_or_update_a_verdict_for_an_app</a>(...) -> PostApiVerdictsResponse</code></summary>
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
from fern.verdicts import PostApiVerdictsRequestVerdict

client = FernApi(
    api_key="<value>",
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.verdicts.set_or_update_a_verdict_for_an_app(
    app_id="324684580",
    verdict=PostApiVerdictsRequestVerdict.SAFE,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**verdict:** `PostApiVerdictsRequestVerdict` 
    
</dd>
</dl>

<dl>
<dd>

**rationale:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.verdicts.<a href="src/fern/verdicts/client.py#L105-L133">clear_a_verdict_for_an_app</a>(...)</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.verdicts.clear_a_verdict_for_an_app(
    app_id="appId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Notifications
<details><summary><code>client.notifications.<a href="src/fern/notifications/client.py#L32-L69">poll_the_bell_feed</a>() -> GetApiNotificationsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns up to 30 notifications, newest first, and the unread count.
Takes no query parameters.

The 30 newest rows are read before the per-type filters described
under `Notification.change_summary` run, so fewer can come back.
Label and policy change notifications written during quiet hours
stay out of the list and the count until the window ends. The seven
Settings types kept in `notification_prefs` (`profileMismatch`,
`versionUpdates`, `importCompleted`, `manualAppsPrompt`, `aiTimeout`,
`jobResumed`, `parserFallthrough`) aren't applied here: the bell
hides those rows itself.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.notifications.poll_the_bell_feed()

```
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

<details><summary><code>client.notifications.<a href="src/fern/notifications/client.py#L71-L118">mark_notifications_read_or_unread</a>(...) -> PostApiNotificationsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

`mark_read` marks every notification read, including rows that quiet
hours or the per-type filters are hiding. `mark_unread` marks the
listed notifications unread again. The bell sends it to undo opening
the feed.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.notifications import PostApiNotificationsRequestAction

client = FernApi(
    api_key="<value>",
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.notifications.mark_notifications_read_or_unread(
    action=PostApiNotificationsRequestAction.MARK_READ,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**action:** `PostApiNotificationsRequestAction` 
    
</dd>
</dl>

<dl>
<dd>

**ids:** `typing.Optional[typing.List[str]]` 

Notification ids. Required with `mark_unread`, ignored with
`mark_read`. Anything that isn't a non-empty string is
skipped, and only the first 200 of the rest are used.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.notifications.<a href="src/fern/notifications/client.py#L120-L145">read_notification_preferences</a>() -> NotificationPrefs</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.notifications.read_notification_preferences()

```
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

<details><summary><code>client.notifications.<a href="src/fern/notifications/client.py#L147-L203">update_notification_preferences</a>(...) -> NotificationPrefs</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.notifications.update_notification_preferences(
    prefs={
        "labelChanges": True,
        "profileMismatch": True,
        "policyUpdates": True,
        "versionUpdates": True,
        "importCompleted": True,
        "manualAppsPrompt": True,
        "aiTimeout": True,
        "jobResumed": True,
        "parserFallthrough": True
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

**prefs:** `typing.Optional[typing.Dict[str, typing.Optional[bool]]]` 

`null` clears the overrides on all four
`flag.notifications.types.*` flags and empties
`notification_prefs`. An object sets each flag's override
from its snake_case key (`true` for on, `false` for off),
or, if that key is missing, from its camelCase name:
`labelChanges` for `label_changes`, `policyUpdates` for
`policy_updates`. When both spellings are sent, the
snake_case one wins. A flag with neither key has its
override cleared, so it falls back to its default.
`accessibility_changes` and `new_privacy_types` have no
camelCase name, so a Settings save, which sends only the
nine camelCase keys, clears their overrides. The
camelCase keys with boolean values are also saved to
`notification_prefs`, and anything else is dropped.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Activity
<details><summary><code>client.activity.<a href="src/fern/activity/client.py#L26-L60">read_activity_log_rows</a>(...) -> GetApiActivityResponse</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.activity.read_activity_log_rows()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**since:** `typing.Optional[int]` — Unix ms — return only rows newer than this.
    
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

## Ai
<details><summary><code>client.ai.<a href="src/fern/ai/client.py#L33-L78">test_an_ai_provider_configuration</a>(...) -> PostApiAiTestResponse</code></summary>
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
from fern.ai import PostApiAiTestRequestProvider

client = FernApi(
    api_key="<value>",
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ai.test_an_ai_provider_configuration(
    provider=PostApiAiTestRequestProvider.OPENAI,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider:** `PostApiAiTestRequestProvider` 
    
</dd>
</dl>

<dl>
<dd>

**base_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**api_key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai.<a href="src/fern/ai/client.py#L80-L122">fetch_available_models_from_a_provider</a>(...) -> PostApiAiModelsResponse</code></summary>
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
from fern.ai import PostApiAiModelsRequestProvider

client = FernApi(
    api_key="<value>",
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ai.fetch_available_models_from_a_provider(
    provider=PostApiAiModelsRequestProvider.OPENAI,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider:** `PostApiAiModelsRequestProvider` 
    
</dd>
</dl>

<dl>
<dd>

**base_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**api_key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai.<a href="src/fern/ai/client.py#L124-L157">read_ai_debug_log_entries</a>(...) -> GetApiAiDebugLogResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This read requires the admin token whenever `AUDITOR_ADMIN_TOKEN` is
set OR the instance is network-exposed. `/api/ai/debug-log` is one of
the proxy's gated read prefixes, and this handler additionally checks
`adminTokenConfigured() || isNetworkExposed()` — so a loopback-only
install with a token configured still gets a 401.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ai.read_ai_debug_log_entries()

```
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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ai.<a href="src/fern/ai/client.py#L159-L181">clear_the_ai_debug_log</a>()</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.ai.clear_the_ai_debug_log()

```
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

## FocusFlags
<details><summary><code>client.focus_flags.<a href="src/fern/focus_flags/client.py#L33-L56">read_focus_state_audience_goals</a>() -> Focus</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.focus_flags.read_focus_state_audience_goals()

```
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

<details><summary><code>client.focus_flags.<a href="src/fern/focus_flags/client.py#L58-L127">write_focus_state</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, FocusAudience
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.focus_flags.write_focus_state(
    audience=FocusAudience.SELF,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `Focus` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.focus_flags.<a href="src/fern/focus_flags/client.py#L129-L158">resolved_feature_flags</a>() -> FeatureFlagsSnapshot</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the resolved value of every flag the current build knows about.
Resolution order is: hard default → audience → goals → accessibility →
runtime checks (Tauri, dependencies) → user override.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.focus_flags.resolved_feature_flags()

```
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

<details><summary><code>client.focus_flags.<a href="src/fern/focus_flags/client.py#L160-L196">bulk_set_feature_flag_overrides</a>(...)</code></summary>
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
from fern.focus_flags import PostApiFeatureFlagsOverridesRequestValue

client = FernApi(
    api_key="<value>",
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.focus_flags.bulk_set_feature_flag_overrides(
    request={
        "flag.detail.timeline.wayback_rows": PostApiFeatureFlagsOverridesRequestValue.OFF,
        "flag.appgrid.filter.risk_buttons": PostApiFeatureFlagsOverridesRequestValue.COLLAPSED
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

**request:** `typing.Dict[str, PostApiFeatureFlagsOverridesRequestValue]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.focus_flags.<a href="src/fern/focus_flags/client.py#L198-L220">clear_every_override</a>()</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.focus_flags.clear_every_override()

```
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

<details><summary><code>client.focus_flags.<a href="src/fern/focus_flags/client.py#L222-L251">clear_one_feature_flag_override</a>(...)</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.focus_flags.clear_one_feature_flag_override(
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

**key:** `str` — The flag key, URL-encoded (e.g. `flag.detail.timeline.wayback_rows`).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ProfilePreferences
<details><summary><code>client.profile_preferences.<a href="src/fern/profile_preferences/client.py#L32-L55">read_privacy_profile</a>() -> PrivacyProfile</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.profile_preferences.read_privacy_profile()

```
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

<details><summary><code>client.profile_preferences.<a href="src/fern/profile_preferences/client.py#L57-L85">write_privacy_profile</a>(...)</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.profile_preferences.write_privacy_profile(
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

**request:** `PrivacyProfile` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.profile_preferences.<a href="src/fern/profile_preferences/client.py#L87-L112">get_api_accessibility_profile</a>() -> AccessibilityProfile</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.profile_preferences.get_api_accessibility_profile()

```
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

<details><summary><code>client.profile_preferences.<a href="src/fern/profile_preferences/client.py#L114-L142">write_accessibility_profile</a>(...)</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.profile_preferences.write_accessibility_profile(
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

**request:** `AccessibilityProfile` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.profile_preferences.<a href="src/fern/profile_preferences/client.py#L144-L167">get_api_preferences</a>() -> Preferences</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.profile_preferences.get_api_preferences()

```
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

<details><summary><code>client.profile_preferences.<a href="src/fern/profile_preferences/client.py#L169-L197">write_general_preferences</a>(...)</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.profile_preferences.write_general_preferences(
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

**request:** `Preferences` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.profile_preferences.<a href="src/fern/profile_preferences/client.py#L199-L224">read_locale_preference</a>() -> GetApiLocaleResponse</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.profile_preferences.read_locale_preference()

```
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

<details><summary><code>client.profile_preferences.<a href="src/fern/profile_preferences/client.py#L226-L252">write_locale_preference</a>(...)</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.profile_preferences.write_locale_preference(
    locale="zh",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**locale:** `str` 
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L28-L53">read_application_settings</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.settings.read_application_settings()

```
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

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L55-L83">write_application_settings</a>(...)</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.settings.write_application_settings(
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

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L85-L110">read_desktop_only_settings</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.settings.read_desktop_only_settings()

```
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

<details><summary><code>client.settings.<a href="src/fern/settings/client.py#L112-L140">write_desktop_only_settings</a>(...)</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.settings.write_desktop_only_settings(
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

## ImportExport
<details><summary><code>client.import_export.<a href="src/fern/import_export/client.py#L30-L64">export_apps_labels_as_csv_or_json</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

On a network-exposed instance this read requires the admin token —
`/api/export` is one of the gated read prefixes.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.import_export import GetApiExportRequestFormat

client = FernApi(
    api_key="<value>",
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.import_export.export_apps_labels_as_csv_or_json(
    format=GetApiExportRequestFormat.CSV,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**format:** `GetApiExportRequestFormat` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.import_export.<a href="src/fern/import_export/client.py#L66-L121">export_an_audit_bundle</a>(...) -> AuditBundle</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Curated subset suitable for sharing. Notes flagged `private` are excluded
by SQL filter at build time. See [Security & trust → Audit-bundle export
threat model](/security#audit-bundle-export-threat-model).

Gated: allowed when the `flag.settings.admin.export.audit_bundle` feature
flag resolves to `on`, or when `flag.focus.workflow` is `other_handoff`.
Otherwise 403. On a network-exposed instance the admin token is required
too — `/api/export` is a gated read prefix, and this is a mutation.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.import_export.export_an_audit_bundle()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**recommender_name:** `typing.Optional[str]` 

Free-text name attached to your annotations on the
recipient's view. Falls back to "your friend".
    
</dd>
</dl>

<dl>
<dd>

**include_recommender_profile:** `typing.Optional[bool]` — Include the privacy profile you assessed against.
    
</dd>
</dl>

<dl>
<dd>

**migration_flow:** `typing.Optional[bool]` 

Mark the bundle as a same-user migration, so the receiving
install skips the provenance banner.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.import_export.<a href="src/fern/import_export/client.py#L123-L151">import_a_shared_audit_bundle</a>(...)</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.import_export.import_a_shared_audit_bundle(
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

**request:** `AuditBundle` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.import_export.<a href="src/fern/import_export/client.py#L153-L175">list_import_history_batches</a>()</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.import_export.list_import_history_batches()

```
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

<details><summary><code>client.import_export.<a href="src/fern/import_export/client.py#L177-L199">create_an_import_history_batch</a>()</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.import_export.create_an_import_history_batch()

```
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

<details><summary><code>client.import_export.<a href="src/fern/import_export/client.py#L201-L229">delete_an_import_history_batch</a>(...)</code></summary>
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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.import_export.delete_an_import_history_batch(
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

## Deployment
<details><summary><code>client.deployment.<a href="src/fern/deployment/client.py#L26-L57">safe_deployment_diagnostics</a>() -> DeploymentDiagnostics</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Self-host-friendly summary suitable for the Settings page or a support
bundle. Never includes annotations, AI keys, or app names.

On a network-exposed instance this read requires the admin token —
`/api/deployment/` is one of the gated read prefixes.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.deployment.safe_deployment_diagnostics()

```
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

<details><summary><code>client.deployment.<a href="src/fern/deployment/client.py#L59-L88">copy_paste_safe_support_bundle</a>() -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Same shape as `/api/deployment/diagnostics` but framed as a single
copy/paste blob suitable for pasting into a GitHub issue.

On a network-exposed instance this read requires the admin token —
`/api/deployment/` is one of the gated read prefixes.
</dd>
</dl>
</dd>
</dl>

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
    auditor_admin_token="<X-Auditor-Admin-Token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.deployment.copy_paste_safe_support_bundle()

```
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

