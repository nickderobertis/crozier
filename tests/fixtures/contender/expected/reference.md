# Reference
## Admin
<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L34-L56">list_providers</a>() -> AdminStatus</code></summary>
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

client.admin.list_providers()

```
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

<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L58-L92">set_key</a>(...) -> AdminProviderStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Validate the key by listing models, then store it + cache the list atomically. A key the
provider rejects → 400, and nothing is stored.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Provider

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.admin.set_key(
    provider=Provider.ANTHROPIC,
    api_key="apiKey",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider:** `Provider` 
    
</dd>
</dl>

<dl>
<dd>

**api_key:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L94-L122">delete_key</a>(...) -> ProviderKeyStatus</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Provider

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.admin.delete_key(
    provider=Provider.ANTHROPIC,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider:** `Provider` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L124-L166">set_tiers</a>(...) -> ProviderModelStatus</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Provider

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.admin.set_tiers(
    provider=Provider.ANTHROPIC,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider:** `Provider` 
    
</dd>
</dl>

<dl>
<dd>

**cheap:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**fast:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**strong:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L168-L196">sync_models</a>(...) -> SyncModelsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Provider

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.admin.sync_models(
    provider=Provider.ANTHROPIC,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider:** `Provider` 
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.ai.<a href="src/fern/ai/client.py#L29-L57">parse</a>(...) -> JobSpec</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Parse a pasted job posting into a structured JobSpec (Parser agent, Claude).
</dd>
</dl>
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

client.ai.parse(
    raw_text="rawText",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**raw_text:** `str` 
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.auth.<a href="src/fern/auth/client.py#L30-L52">entra_callback</a>() -> typing.Any</code></summary>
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

client.auth.entra_callback()

```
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

<details><summary><code>client.auth.<a href="src/fern/auth/client.py#L54-L76">entra_login</a>() -> typing.Any</code></summary>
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

client.auth.entra_login()

```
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

<details><summary><code>client.auth.<a href="src/fern/auth/client.py#L78-L100">logout</a>() -> OkResponse</code></summary>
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

client.auth.logout()

```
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

<details><summary><code>client.auth.<a href="src/fern/auth/client.py#L102-L128">magic_callback</a>(...) -> typing.Any</code></summary>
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

client.auth.magic_callback(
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

<details><summary><code>client.auth.<a href="src/fern/auth/client.py#L130-L159">magic_request</a>(...) -> OkResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Email a sign-in link IF the address is allowlisted. Always returns ok — never reveal who is
on the allowlist.
</dd>
</dl>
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

client.auth.magic_request(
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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/fern/auth/client.py#L161-L183">me</a>() -> AuthUser</code></summary>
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

## Meta
<details><summary><code>client.meta.<a href="src/fern/meta/client.py#L27-L49">health</a>() -> Health</code></summary>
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

client.meta.health()

```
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

<details><summary><code>client.meta.<a href="src/fern/meta/client.py#L51-L75">schema_bundle</a>() -> SchemaBundle</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Never invoked; exists so every model is part of the OpenAPI schema for TS generation.
</dd>
</dl>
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

client.meta.schema_bundle()

```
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

## Applications
<details><summary><code>client.applications.<a href="src/fern/applications/client.py#L31-L61">list_applications</a>(...) -> typing.List[ApplicationSummary]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Every tracked application in the workspace, newest first (owner-only; invariant 8).
</dd>
</dl>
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

client.applications.list_applications(
    workspace_id="workspace_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.applications.<a href="src/fern/applications/client.py#L63-L128">apply</a>(...) -> Application</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lock a finished CV against a job and move it to the tracker (owner-only). Enforces the export
gate (invariant 2): 409 `ExportBlocked` while any net-new bullet is unsigned. 409 `stale` if the
CV moved since the client read it; 409 `alreadyApplied` if it's already tracked; 422 if no job
title can be resolved; 404 if the CV doesn't exist in this workspace.
</dd>
</dl>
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

client.applications.apply(
    workspace_id="workspace_id",
    base_version=1,
    cv_id="cvId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**base_version:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**cv_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**company:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**job_title:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**job_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**note:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.applications.<a href="src/fern/applications/client.py#L130-L167">get_by_cv</a>(...) -> typing.Optional[ApplicationSummary]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The application tracking this CV as `ApplicationSummary`, or JSON `null` when the CV isn't
applied (owner-gated) — the workspace calls this on every load/refocus to redirect a locked
deep-link to the tracker. Returns 200 `null` (not 404) so the probe never logs a red console
error; a non-member still 403s (invariant 8), and a cross-tenant miss is the same
information-free `null`.
</dd>
</dl>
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

client.applications.get_by_cv(
    workspace_id="workspace_id",
    cv_id="cv_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**cv_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.applications.<a href="src/fern/applications/client.py#L169-L202">get_application</a>(...) -> Application</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The full application (job metadata + status timeline) for the owner. 404 if unknown.
</dd>
</dl>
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

client.applications.get_application(
    workspace_id="workspace_id",
    application_id="application_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**application_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.applications.<a href="src/fern/applications/client.py#L204-L239">delete_application</a>(...) -> OkResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove a tracked application AND the locked CV it froze (owner-only). Unknown/cross-tenant id
→ 404. Returns `200 {ok}` (not 204) so the shared `api()` client, which parses every body,
doesn't throw.
</dd>
</dl>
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

client.applications.delete_application(
    workspace_id="workspace_id",
    application_id="application_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**application_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.applications.<a href="src/fern/applications/client.py#L241-L292">update_recruiter</a>(...) -> Application</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Set the whole recruiter contact (name + email) on an application (owner-only). Both keys are
required (an omitted key → 422); a non-empty invalid email → 422 (request validation). 404 if
unknown. Full-replace, last-write-wins (invariant 7).
</dd>
</dl>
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

client.applications.update_recruiter(
    workspace_id="workspace_id",
    application_id="application_id",
    recruiter_email=None,
    recruiter_name=None,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**application_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**recruiter_email:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**recruiter_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.applications.<a href="src/fern/applications/client.py#L294-L341">update_stage</a>(...) -> Application</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Advance the status pipeline + append a timeline note (owner-only). 422 for a stage not in the
application's `stages`; 404 if unknown.
</dd>
</dl>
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

client.applications.update_stage(
    workspace_id="workspace_id",
    application_id="application_id",
    stage="stage",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**application_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**stage:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**note:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Cv
<details><summary><code>client.cv.<a href="src/fern/cv/client.py#L37-L69">list_cvs</a>(...) -> typing.List[CvSummary]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Every tailored CV in the workspace, newest first, as lightweight summaries for the dashboard
list. Scoped to the path workspace (invariant 8); a non-member fails closed in the auth dep,
never here.
</dd>
</dl>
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

client.cv.list_cvs(
    workspace_id="workspace_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cv.<a href="src/fern/cv/client.py#L71-L111">create_cv</a>(...) -> CreatedCv</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Tailor the workspace's STORED master to the job, run the provenance gate, then persist
(owner-only). The master is loaded server-side (invariant 2): provenance is grounded in stored
truth, never client-supplied JSON. 404 if the owner hasn't saved a master yet.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, JobSpec, Seniority, Tone

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.cv.create_cv(
    workspace_id="workspace_id",
    job_spec=JobSpec(
        raw_text="rawText",
        seniority=Seniority.JUNIOR,
        title="title",
        tone=Tone.CORPORATE,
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

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**job_spec:** `JobSpec` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cv.<a href="src/fern/cv/client.py#L113-L146">create_from_master</a>(...) -> CreatedCv</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Build an AI-free **verbatim draft** from the workspace's stored master and persist it
(owner-only). No provider key needed: every bullet is a verbatim copy of a master highlight, so
the draft has zero net-new bullets and export is never blocked — the keyless path that closes
the loop without a key. 404 if no master is stored yet.
</dd>
</dl>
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

client.cv.create_from_master(
    workspace_id="workspace_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cv.<a href="src/fern/cv/client.py#L148-L182">read_cv</a>(...) -> RenderBundle</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The `{master, cv}` preview bundle. Not sign-off-gated — preview shows net-new bullets so
the owner can decide; export (below) is what the sign-off gate blocks.
</dd>
</dl>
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

client.cv.read_cv(
    workspace_id="workspace_id",
    cv_id="cv_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**cv_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cv.<a href="src/fern/cv/client.py#L184-L219">delete_cv</a>(...) -> OkResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Owner deletes a tailored CV and its dashboard label. Unknown or cross-tenant id → **404**
(the store filters on `(workspace_id, cv_id)`, so no other tenant's CV is reachable). Returns
`200 {ok}` (not 204) so the shared `api()` client, which parses every body, doesn't throw.
</dd>
</dl>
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

client.cv.delete_cv(
    workspace_id="workspace_id",
    cv_id="cv_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**cv_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cv.<a href="src/fern/cv/client.py#L221-L274">apply_corrections</a>(...) -> RenderBundle</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Owner applies accepted review threads as Corrector rewrites (dec #7). A cheap preflight
rejects a stale/locked CV **before** the billed LLM; the Claude call then runs OUTSIDE any DB
transaction (a session-free authoring runner + a committed preflight), and the short critical
section guards + saves under the lock. v1 corrects only **bullet**-anchored threads (item /
section / summary are advisory-only); the server trusts the client threads as INPUT only — the
output structural guard + selective re-ground decide what persists (invariant 2). 404 unknown
id; 409 stale / locked; 422 a structurally-invalid or blank/oversized correction, or no
correctable bullet thread; 503 if the Anthropic tier/key is unset (preflight).
</dd>
</dl>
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

client.cv.apply_corrections(
    workspace_id="workspace_id",
    cv_id="cv_id",
    base_version=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**cv_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `ApplyFeedbackRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cv.<a href="src/fern/cv/client.py#L276-L334">edit_bullet</a>(...) -> RenderBundle</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Owner edits one tailored bullet's text. The server re-grounds just that bullet (invariant 2):
a grounded bullet stays grounded (verbatim→reworded), a net-new bullet stays gated. 422 for an
unknown bullet id; 409 if the CV was changed concurrently (reload and retry).
</dd>
</dl>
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

client.cv.edit_bullet(
    workspace_id="workspace_id",
    cv_id="cv_id",
    base_version=1,
    bullet_id="bulletId",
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

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**cv_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**base_version:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**bullet_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**text:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cv.<a href="src/fern/cv/client.py#L336-L370">export_cv</a>(...) -> RenderBundle</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gate-checked render bundle (invariant 2). 409 with the blocking bullet ids while any net-new
bullet is unsigned; otherwise the `{master, cv}` cleared for render. Owner-only.
</dd>
</dl>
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

client.cv.export_cv(
    workspace_id="workspace_id",
    cv_id="cv_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**cv_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cv.<a href="src/fern/cv/client.py#L372-L409">read_review</a>(...) -> typing.Optional[SavedReview]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The persisted latest review run for a CV (owner-only), or **200-null** when none is stored
(ADR 0013). Deliberately NOT 404: the rehydrate probe fires on every workspace mount, and a 404
would reintroduce the console noise. A stored bundle that no longer validates against the
current `ReviewBundle` (a schema skew — `CamelModel` is `extra="forbid"`) also reads as
**200-null** with a warning, so a contract change self-heals as "no review" instead of a 500.
</dd>
</dl>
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

client.cv.read_review(
    workspace_id="workspace_id",
    cv_id="cv_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**cv_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cv.<a href="src/fern/cv/client.py#L411-L463">review_cv</a>(...) -> ReviewBundle</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Run the AI review panel over a stored CV (owner-only) — Editor / Fact-Checker / Spotter and,
when the CV targets a job, the Gatekeeper. The CV + its stored master + `JobSpec` load
server-side (invariants 2 & 8); the adjudicators read the `TailoredCV` JSON (ADR 0010). A
no-job draft runs only the job-independent agents (Fact-Checker + Spotter), so `gatekeeper` /
`editor` stay null. With `Accept: text/event-stream` the panel STREAMS per-agent SSE
(`AgentStarted` / `AgentReport` / `AgentDone`, terminal `RunDone`); otherwise it blocks and
returns the full `ReviewBundle`. **Advisory** — nothing here gates export (invariant 2); only
sign-off does. Provider config (unset tier / missing key) → 503 preflight; a per-agent in-flight
failure DEGRADES (it lands in `failures` / an `AgentDone(ok=false)`), it never fails the request
(invariant 5 is met by surfacing it explicitly, not by an HTTP error).
</dd>
</dl>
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

client.cv.review_cv(
    workspace_id="workspace_id",
    cv_id="cv_id",
    base_version=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**cv_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `ReviewRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cv.<a href="src/fern/cv/client.py#L465-L501">clear_review</a>(...) -> OkResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Owner clears the persisted review for a CV (the "Clear review" action): wipe the run + its
per-finding decisions so the panel/diff reset. Idempotent — `delete_review` is 0-row-safe, so a
second clear (or clearing a never-reviewed CV) is a **200 no-op**, never a 404. Needs a
commit: `delete_review` rides the caller's transaction (like the GET's orphan-delete).
</dd>
</dl>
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

client.cv.clear_review(
    workspace_id="workspace_id",
    cv_id="cv_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**cv_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cv.<a href="src/fern/cv/client.py#L503-L555">set_review_decisions</a>(...) -> OkResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Persist the owner's WHOLE per-finding decisions snapshot for a stored review (owner-only,
ADR 0013) — whole-snapshot last-write-wins at the same review version (invariant 7). **404**
(`ReviewNotFound`) if no review is stored; **409** (`ReviewVersionConflict`) if the stored
review is a different CV version than the client shows (it was re-run since) — the server-side
defense against a stale writer; **422** if the body is over bounds (≤512 entries, ≤512
chars/key).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ThreadDecision

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.cv.set_review_decisions(
    workspace_id="workspace_id",
    cv_id="cv_id",
    cv_version=1,
    decisions={
        "key": ThreadDecision.ACCEPTED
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

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**cv_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**cv_version:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**decisions:** `typing.Dict[str, ThreadDecision]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cv.<a href="src/fern/cv/client.py#L557-L604">sign_off</a>(...) -> RenderBundle</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Owner approves net-new bullets, clearing `needsSignoff` (idempotent). Unblocks export.
</dd>
</dl>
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

client.cv.sign_off(
    workspace_id="workspace_id",
    cv_id="cv_id",
    base_version=1,
    bullet_ids=[
        "bulletIds"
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

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**cv_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**base_version:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**bullet_ids:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Ingest
<details><summary><code>client.ingest.<a href="src/fern/ingest/client.py#L36-L66">list_ingest_runs</a>(...) -> typing.List[IngestionRun]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Runs newest-first — the recovery / history surface (a dropped upload is reachable here).
</dd>
</dl>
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

client.ingest.list_ingest_runs(
    workspace_id="workspace_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ingest.<a href="src/fern/ingest/client.py#L68-L114">start_ingest</a>(...) -> IngestionRunBundle</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Paste a CV / LinkedIn document → run the Extractor → reviewable net-new proposals. With
`Accept: text/event-stream` the same synchronous run is streamed as per-agent SSE progress
(ending in `RunDone{resultRef}`, then the client reloads the bundle); otherwise it blocks and
returns the bundle. See `_prepare_run` / `_execute_run` for the run-row-first / mark-failed /
409 / 503 semantics.
</dd>
</dl>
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

client.ingest.start_ingest(
    workspace_id="workspace_id",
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

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**text:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**source_type:** `typing.Optional[IngestSourceType]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ingest.<a href="src/fern/ingest/client.py#L116-L162">start_ingest_file</a>(...) -> IngestionRunBundle</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upload a PDF (a CV, or a LinkedIn 'Save to PDF' export) → extract natively via Claude's
document block (ADR 0007) → reviewable net-new proposals. pypdf supplies the stored text copy
and the byte/page guard (413/422); the run then proceeds as the paste path (with the native
text-only fallback), blocking or — with `Accept: text/event-stream` — streamed as SSE progress.
Owner-only; `sourceType=pasted` belongs to the text route (422).
</dd>
</dl>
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

client.ingest.start_ingest_file(
    workspace_id="workspace_id",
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

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**file:** `core.File` 
    
</dd>
</dl>

<dl>
<dd>

**source_type:** `typing.Optional[IngestSourceType]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ingest.<a href="src/fern/ingest/client.py#L164-L197">get_ingest_run</a>(...) -> IngestionRunBundle</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The run + proposals (reload-safe, deep-linkable). Unknown / cross-tenant id → 404.
</dd>
</dl>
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

client.ingest.get_ingest_run(
    workspace_id="workspace_id",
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

**workspace_id:** `str` 
    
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

<details><summary><code>client.ingest.<a href="src/fern/ingest/client.py#L199-L235">apply_ingest_run</a>(...) -> ApplyResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Apply the accepted proposals to the master under the advisory lock. 409 if the master changed
since the run started (staleness); 422 if the result isn't a valid master (e.g. first-run
identity
incomplete); partial — conflicts are reported, the rest still lands.
</dd>
</dl>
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

client.ingest.apply_ingest_run(
    workspace_id="workspace_id",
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

**workspace_id:** `str` 
    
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

<details><summary><code>client.ingest.<a href="src/fern/ingest/client.py#L237-L291">bulk_decide_proposals</a>(...) -> IngestionRunBundle</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Bulk accept/decline. The server only flips proposals that are genuinely still pending, and on
accept ("Add all new items") only `net-new` ones — so the client's list can't widen the gate
(invariant 2). Unknown id → 404; an enrich/correction in an accept → 422; stale item → 409.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ProposalAction, BulkDecideItem

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.ingest.bulk_decide_proposals(
    workspace_id="workspace_id",
    run_id="run_id",
    action=ProposalAction.ACCEPT,
    items=[
        BulkDecideItem(
            base_version=1,
            proposal_id="proposalId",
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

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**action:** `ProposalAction` 
    
</dd>
</dl>

<dl>
<dd>

**items:** `typing.List[BulkDecideItem]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ingest.<a href="src/fern/ingest/client.py#L293-L326">discard_ingest_run</a>(...) -> IngestionRun</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Abandon a run — the escape hatch from a wedged/unwanted run, freeing the workspace.
</dd>
</dl>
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

client.ingest.discard_ingest_run(
    workspace_id="workspace_id",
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

**workspace_id:** `str` 
    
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

<details><summary><code>client.ingest.<a href="src/fern/ingest/client.py#L328-L388">decide_proposal</a>(...) -> IngestionRunBundle</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Accept / decline / edit one proposal (optimistic-locked on its version → 409 if stale).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ProposalAction

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.ingest.decide_proposal(
    workspace_id="workspace_id",
    run_id="run_id",
    proposal_id="proposal_id",
    action=ProposalAction.ACCEPT,
    base_version=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**proposal_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**action:** `ProposalAction` 
    
</dd>
</dl>

<dl>
<dd>

**base_version:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**edited:** `typing.Optional[ProposalContent]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Master
<details><summary><code>client.master.<a href="src/fern/master/client.py#L35-L68">read_master</a>(...) -> typing.Optional[MasterProfile]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The workspace's stored master (owner-gated), or **200-null** when none has been saved.
Deliberately NOT 404 (probe parity with the review-latest GET): the workspace mount and the
/master editor both probe this on load, and a first-run 404 was console noise for an
expected state, not a fault.
</dd>
</dl>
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

client.master.read_master(
    workspace_id="workspace_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.master.<a href="src/fern/master/client.py#L70-L140">put_master</a>(...) -> MasterProfile</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Owner upserts the workspace's master. 422 on a blank / duplicate / unsafe stable id —
these are the provenance anchors and must be valid before storage.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Basics

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.master.put_master(
    workspace_id="workspace_id",
    basics=Basics(
        email="email",
        name="name",
    ),
    schema_version="schemaVersion",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `MasterProfile` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

