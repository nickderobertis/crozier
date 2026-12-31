# Reference
<details><summary><code>client.<a href="src/fern/client.py#L249-L296">list_workspace_chat_conversations</a>(...) -> GetApiV1WorkspacesWsIdChatConversationsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated read path for native workspace conversations. Passing scope=external uses the dedicated bounded connected-site inbox RPC; POST remains on the live Next.js route and falls through from Rust.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.list_workspace_chat_conversations(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scope:** `typing.Optional[GetApiV1WorkspacesWsIdChatConversationsRequestScope]` 
    
</dd>
</dl>

<dl>
<dd>

**archived:** `typing.Optional[GetApiV1WorkspacesWsIdChatConversationsRequestArchived]` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L298-L343">list_chat_conversation_messages</a>(...) -> GetApiV1WorkspacesWsIdChatConversationsConversationIdMessagesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated read path for native conversations, AI chats, and external AI-agent threads. POST remains on the live Next.js route and falls through from Rust.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.list_chat_conversation_messages(
    ws_id="wsId",
    conversation_id="conversationId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**conversation_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[datetime.datetime]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L345-L371">legacy_compatible_current_supabase_user</a>() -> AuthMeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/auth/me/route.ts GET. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, then returns the raw legacy `{ user }` payload. Tuturuuu app-session tokens are intentionally ignored for this Supabase browser-session route.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_current_supabase_user()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L373-L399">legacy_compatible_supabase_mfa_assurance_level</a>() -> AuthMfaAssuranceLevelResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/auth/mfa/totp/assurance-level/route.ts GET. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, then derives the no-argument Supabase Auth MFA assurance-level response from the JWT `aal` and `amr` claims plus verified factors on the revalidated user JSON. Tuturuuu app-session tokens are intentionally ignored for this Supabase browser-session route.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_supabase_mfa_assurance_level()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L401-L427">legacy_compatible_supabase_mfa_factor_list</a>() -> AuthMfaFactorsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/auth/mfa/totp/factors/route.ts GET. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, then mirrors Auth JS listFactors by grouping factors from the revalidated user JSON.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_supabase_mfa_factor_list()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L429-L459">legacy_compatible_supabase_totp_factor_enrollment</a>(...) -> AuthMfaEnrollTotpResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/auth/mfa/totp/factors/route.ts POST. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, then enrolls a TOTP factor through Supabase Auth REST and preserves Auth JS QR-code normalization.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_supabase_totp_factor_enrollment()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**friendly_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L461-L493">legacy_compatible_supabase_totp_factor_detail</a>(...) -> AuthMfaFactor</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/auth/mfa/totp/factors/[factorId]/route.ts GET. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token, derives the Auth JS factor list from the user JSON, and returns the matching verified TOTP factor.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_supabase_totp_factor_detail(
    factor_id="factorId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**factor_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L495-L527">legacy_compatible_supabase_totp_factor_unenrollment</a>(...) -> AuthMfaUnenrollResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/auth/mfa/totp/factors/[factorId]/route.ts DELETE. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, then unenrolls the factor through Supabase Auth REST and returns the legacy success wrapper.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_supabase_totp_factor_unenrollment(
    factor_id="factorId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**factor_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L529-L568">legacy_compatible_supabase_browser_session_profile_update</a>(...) -> UserProfilePatchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/user/profile/route.ts PATCH. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, validates the legacy display_name, bio, and avatar_url payload, and updates only the authenticated user's users row through the server-owned Supabase REST adapter.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_supabase_browser_session_profile_update()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**display_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**bio:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**avatar_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L570-L596">legacy_compatible_admin_task_embedding_statistics</a>() -> AdminTaskEmbeddingStats</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/admin/tasks/embeddings/stats/route.ts GET. The Rust backend validates the browser Supabase auth cookie with Supabase Auth, requires a Tuturuuu admin email domain, then reads only exact task counts through the server-owned Supabase REST adapter. It returns the derived legacy statistics payload without exposing raw task rows or service-role access.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_admin_task_embedding_statistics()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L598-L624">legacy_compatible_workspace_creation_limit_check</a>() -> WorkspaceLimitResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/limits/route.ts GET. The Rust backend validates the browser Supabase auth cookie with Supabase Auth, treats `tuturuuu.com` and `xwf.tuturuuu.com` users as unlimited, and otherwise reads only an exact count of non-deleted workspaces created by the authenticated user through the server-owned Supabase REST adapter. Browser callers receive the derived legacy limit payload without raw workspace rows or service-role access.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_workspace_creation_limit_check()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L626-L657">workspace_billing_summary</a>(...) -> WorkspaceBillingResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/billing/route.ts GET. The Rust backend revalidates the caller's Supabase browser session or non-app-session Bearer token, requires the workspace manage_subscription permission, reads subscription, credit-pack, order, and seat-limit data through server-owned Supabase REST, and fetches Polar seat/catalog data best-effort when native runtime credentials are available.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace_billing_summary(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace ID or supported workspace alias.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L659-L690">workspace_ai_credit_status</a>(...) -> WorkspaceAiCreditsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/ai/credits/route.ts GET. The Rust backend accepts Supabase browser/Bearer credentials or allowed chat, mind, and tasks app-session credentials, resolves personal/internal workspace aliases, verifies workspace membership, reads current credit balances and allocation policy through server-owned Supabase REST/RPC calls, and returns the legacy AI-credit status shape without browser-side Supabase access.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace_ai_credit_status(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace ID, `personal`, or `internal`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L692-L718">current_user_onboarding_progress</a>() -> typing.Optional[OnboardingProgress]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/user/onboarding-progress/route.ts GET. The Rust backend validates the browser Supabase session with Supabase Auth, reads only the authenticated user's onboarding_progress row through the server-owned Supabase REST adapter, and preserves the legacy null response when no row exists.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.current_user_onboarding_progress()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L720-L810">update_current_user_onboarding_progress</a>(...) -> OnboardingProgress</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/user/onboarding-progress/route.ts PATCH. The Rust backend validates the browser Supabase session with Supabase Auth, filters the JSON body to the legacy allowed onboarding fields, fixes user_id to the authenticated user, and upserts through the server-owned Supabase REST adapter.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.update_current_user_onboarding_progress()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**completed_steps:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**current_step:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**workspace_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**workspace_description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**workspace_avatar_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**profile_completed:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**tour_completed:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**completed_at:** `typing.Optional[datetime.datetime]` 
    
</dd>
</dl>

<dl>
<dd>

**use_case:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**flow_type:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**invited_emails:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**theme_preference:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**language_preference:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**notifications_enabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**team_workspace_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L812-L838">current_user_ai_whitelist_status</a>() -> AiWhitelistMeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/ai/whitelist/me/route.ts GET. The Rust backend preserves the legacy app-session-first auth behavior for satellite app-session targets, falls back to browser Supabase auth cookies only when no app-session token is present, reads only the `enabled` flag for the authenticated user's email from `private.ai_whitelisted_emails`, and returns the derived `{ email, enabled }` payload without exposing private whitelist rows.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.current_user_ai_whitelist_status()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L840-L882">legacy_compatible_ai_whitelist_domain_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/domains/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, reads private.ai_whitelisted_domains through the server-owned private-schema REST adapter, and preserves the legacy page/pageSize/q query behavior, created_at descending order, exact-count pagination, raw row list response, 403 denial body, and plain-text 500 body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_ai_whitelist_domain_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[str]` — Positive integer page number. Defaults to 1.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[str]` — Positive integer page size. Defaults to 10.
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Optional trimmed domain substring search.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L884-L927">legacy_compatible_ai_whitelist_domain_creation</a>(...) -> AiWhitelistCreatedResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the POST method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/domains/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, preserves the legacy invalid-payload validation body, trims the domain and optional description fields, defaults `enabled` to true, inserts private.ai_whitelisted_domains through the service-role private-schema REST adapter, and returns the legacy 201 `{ data }` wrapper or plain-text 500 body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_ai_whitelist_domain_creation(
    domain="domain",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**domain:** `str` — Domain to add to the AI whitelist. The Rust route trims strings before validation and insert.
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Optional domain description. The Rust route trims strings before insert.
    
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

<details><summary><code>client.<a href="src/fern/client.py#L929-L969">legacy_compatible_ai_whitelist_domain_update</a>(...) -> AiWhitelistSuccess</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the PUT method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/domain/[domain]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, decodes the domain path segment, applies the legacy Boolean(enabled) truthiness rule, patches private.ai_whitelisted_domains through the service-role private-schema REST adapter, and preserves the legacy success body, 403 denial body, and plain-text 500 body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_ai_whitelist_domain_update(
    domain="domain",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**domain:** `str` — URL-encoded whitelist domain to update.
    
</dd>
</dl>

<dl>
<dd>

**request:** `AiWhitelistEnabledUpdate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L971-L1004">legacy_compatible_ai_whitelist_domain_deletion</a>(...) -> AiWhitelistSuccess</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the DELETE method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/domain/[domain]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, decodes the domain path segment, deletes the matching row from private.ai_whitelisted_domains through the service-role private-schema REST adapter, and preserves the legacy success body, 403 denial body, and plain-text 500 body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_ai_whitelist_domain_deletion(
    domain="domain",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**domain:** `str` — URL-encoded whitelist domain to delete.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1006-L1048">legacy_compatible_ai_whitelist_email_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/emails/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, reads private.ai_whitelisted_emails through the server-owned private-schema REST adapter, and preserves the legacy page/pageSize/q query behavior, created_at descending order, exact-count pagination, raw row list response, 403 denial body, and plain-text 500 body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_ai_whitelist_email_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[str]` — Positive integer page number. Defaults to 1.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[str]` — Positive integer page size. Defaults to 10.
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Optional trimmed email substring search.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1050-L1088">legacy_compatible_ai_whitelist_email_creation</a>(...) -> AiWhitelistCreatedResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the POST method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/emails/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, preserves the legacy invalid-payload validation body, defaults `enabled` to true, inserts private.ai_whitelisted_emails through the service-role private-schema REST adapter, and returns the legacy 201 `{ data }` wrapper or plain-text 500 body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_ai_whitelist_email_creation(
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

<details><summary><code>client.<a href="src/fern/client.py#L1090-L1130">legacy_compatible_ai_whitelist_email_update</a>(...) -> AiWhitelistSuccess</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the PUT method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/[email]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, decodes the email path segment, applies the legacy Boolean(enabled) truthiness rule, patches private.ai_whitelisted_emails through the service-role private-schema REST adapter, and preserves the legacy success body, empty-email validation body, 403 denial body, and JSON 500 body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_ai_whitelist_email_update(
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

**email:** `str` — URL-encoded whitelist email address to update.
    
</dd>
</dl>

<dl>
<dd>

**request:** `AiWhitelistEnabledUpdate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1132-L1165">legacy_compatible_ai_whitelist_email_deletion</a>(...) -> AiWhitelistSuccess</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the DELETE method in apps/web/src/app/api/v1/infrastructure/ai/whitelist/[email]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires a caller email ending in @tuturuuu.com, decodes the email path segment, deletes the matching row from private.ai_whitelisted_emails through the service-role private-schema REST adapter, and preserves the legacy success body, empty-email validation body, 403 denial body, and JSON 500 body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_ai_whitelist_email_deletion(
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

**email:** `str` — URL-encoded whitelist email address to delete.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1167-L1195">legacy_compatible_post_email_queue_infrastructure_summary</a>() -> GetApiV1InfrastructurePostEmailQueueResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/infrastructure/post-email-queue/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires root workspace membership, reads post_email_queue through the service-role Supabase REST adapter, preserves the legacy queue status, workspace, and recent batch aggregation shape, keeps workspace and batch breakdown read failures non-fatal, and returns the legacy summary error body when the primary queue status read fails.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_post_email_queue_infrastructure_summary()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L1197-L1223">current_user_nova_team</a>() -> NovaCurrentTeamResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/nova/me/team/route.ts GET. The Rust backend preserves the legacy app-session-first auth behavior for the Nova app-session target, falls back to browser Supabase auth cookies only when no app-session token is present, reads only `team_id` from `private.nova_team_members` for the authenticated user through the server-owned private-schema REST adapter, and returns the derived `{ teamId }` payload without exposing private membership rows.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.current_user_nova_team()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L1225-L1251">task_board_status_templates</a>() -> TaskBoardStatusTemplatesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/task-board-status-templates/route.ts GET. The Rust backend preserves authenticated Supabase session access for browser cookies and non-app-session Bearer tokens, rejects Tuturuuu app-session tokens without falling back to stale cookies, reads the global `task_board_status_templates` catalog through the server-owned Supabase REST adapter, preserves the legacy `is_default.desc,name.asc` ordering, and returns the raw template row payload behind `{ templates }`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.task_board_status_templates()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L1253-L1279">current_user_hive_access_status</a>() -> HiveAccessResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/users/me/hive-access/route.ts GET. The Rust backend preserves the legacy app-session-first auth behavior for current-user app-session targets, falls back to browser Supabase auth cookies only when no app-session token is present, reads only `hive_members.enabled` and `platform_user_roles.enabled,allow_role_management` for the authenticated user through the server-owned Supabase REST adapter, and returns the derived `{ hasAccess, isAdmin, isMember }` payload without exposing private membership rows.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.current_user_hive_access_status()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L1281-L1307">cms_accessible_workspace_list</a>() -> CmsWorkspacesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/cms/workspaces/route.ts GET. The Rust backend preserves the legacy app-session and browser Supabase auth boundary, reads the caller's admin-visible workspaces through the server-owned Supabase REST adapter, applies root-admin and per-workspace external-project permission checks, resolves active external-project bindings, and returns the legacy workspace array with subscription tier metadata.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.cms_accessible_workspace_list()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L1309-L1340">current_user_unread_notification_count</a>(...) -> NotificationUnreadCountResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/notifications/unread-count/route.ts GET. The Rust backend preserves the legacy app-session and browser Supabase auth behavior, validates the optional workspace query filter, verifies workspace membership before scoped counts, builds the legacy notification access filter, and reads the exact unread count through the service-role Supabase REST adapter.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.current_user_unread_notification_count()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `typing.Optional[str]` — Optional workspace UUID used to scope the unread count.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1342-L1368">mira_achievement_catalog_with_caller_unlock_status</a>() -> MiraAchievementsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/mira/achievements/route.ts GET. The Rust backend revalidates the browser Supabase session or non-app-session Bearer token, reads the private Mira achievement catalog through the service-role private-schema Supabase REST adapter, reads the caller's unlocked achievements through the caller-token Supabase REST adapter, and preserves the legacy unlocked-status merge, category grouping, XP/stat calculation, and empty-unlocked fallback when the user-achievement read fails.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.mira_achievement_catalog_with_caller_unlock_status()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L1370-L1428">workspace_drive_storage_list</a>(...) -> StorageListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/storage/list/route.ts GET. The Rust backend validates legacy `ttr_` workspace API keys, resolves the union of role and default workspace permissions, requires `manage_drive` or `admin`, preserves query coercion and storage path sanitization, blocks the reserved mobile-deployment vault path, lists Supabase Storage objects through the server-owned storage REST adapter, filters placeholder and reserved entries, recursively counts matching files for pagination totals, and returns the legacy `{ data, pagination }` envelope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace_drive_storage_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**path:** `typing.Optional[str]` — Workspace-relative storage path. Backslashes, repeated separators, and leading/trailing slashes are normalized; traversal segments are rejected.
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Optional case-insensitive file-name search term used for the legacy recursive total count.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Page size parsed with legacy Zod number coercion.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Zero-based storage list offset parsed with legacy Zod number coercion.
    
</dd>
</dl>

<dl>
<dd>

**sort_by:** `typing.Optional[GetApiV1StorageListRequestSortBy]` 
    
</dd>
</dl>

<dl>
<dd>

**sort_order:** `typing.Optional[GetApiV1StorageListRequestSortOrder]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1430-L1466">hive_ai_model_catalog</a>(...) -> HiveAiModelsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/hive/ai/models/route.ts GET. The Rust backend preserves Hive-only app-session auth and browser Supabase cookie fallback, requires Hive member or admin access before private reads, reads only the UI-safe model columns from `private.ai_gateway_models`, applies legacy `enabled` and `type` filters, orders by provider then name, and returns the derived `{ models }` UI payload without exposing private rows or service-role access to the browser.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.hive_ai_model_catalog()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**enabled:** `typing.Optional[GetApiV1HiveAiModelsRequestEnabled]` — When set to `false`, disabled models are included. Any other value preserves the legacy default enabled-only filter.
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[str]` — Model type filter. The `all` sentinel disables type filtering.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1468-L1499">public_inventory_storefront</a>(...) -> GetApiV1InventoryStorefrontsSlugResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/inventory/storefronts/[slug]/route.ts GET. The Rust backend reads the storefront payload through the server-owned private.get_public_inventory_storefront RPC. Public storefronts receive short CDN cache headers. Private storefronts require a valid storefront/inventory app-session token or browser Supabase session plus workspace membership, and never expose private inventory tables directly to browser code.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.public_inventory_storefront(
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

**slug:** `str` — Public storefront slug.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1501-L1532">public_inventory_order_lookup</a>(...) -> GetApiV1InventoryOrdersPublicTokenResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/inventory/orders/[publicToken]/route.ts GET. The Rust backend verifies simulated HMAC order tokens locally, reads persisted orders through private.get_inventory_checkout_by_public_token, and checks private storefront order access with server-owned private-schema metadata reads. Public orders preserve the legacy no explicit cache header, while private storefront orders return private no-store.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.public_inventory_order_lookup(
    public_token="publicToken",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**public_token:** `str` — Public checkout token, including signed simulated-order tokens.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1534-L1564">retired_legacy_shared_course_api</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminal decommission replacement for apps/web/src/app/api/share/course/[courseId]/route.ts. The maintained shared-course reader remains GET /api/v1/course?courseId=..., so the legacy alias returns 410 instead of preserving duplicate route ownership.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.retired_legacy_shared_course_api(
    course_id="courseId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**course_id:** `str` — Legacy shared-course identifier.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1566-L1591">retired_legacy_all_workspace_sync_logs_api</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminal decommission replacement for apps/web/src/app/api/sync-logs/route.ts. Calendar sync monitoring now uses workspace-scoped server-owned data fetching, so the broad legacy API returns 410.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.retired_legacy_all_workspace_sync_logs_api()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L1593-L1616">retired_legacy_user_search_api</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminal decommission replacement for apps/web/src/app/api/users/search/route.ts. The legacy unauthenticated RPC wrapper is not preserved for the Rust backend cutover; future people search must use a maintained server-owned API.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.retired_legacy_user_search_api()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L1618-L1643">retired_development_tuturuuu_api_proxy</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminal decommission replacement for apps/web/src/app/api/v1/proxy/tuturuuu/route.ts. The legacy route was a development-only Next.js/Undici proxy for arbitrary allowlisted Tuturuuu API paths; the Cloudflare cutover uses maintained internal API clients or direct backend routes instead of preserving the SSRF-sensitive proxy surface.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.retired_development_tuturuuu_api_proxy()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L1645-L1671">legacy_compatible_aurora_forecast_response</a>() -> AuroraForecastResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/aurora/forecast/route.ts GET. The Rust backend reads the public Aurora statistical and ML forecast tables through the server-owned Supabase REST adapter, preserves date-ascending ordering, normalizes forecast date fields to the legacy YYYY-MM-DD response shape, and returns the legacy combined object.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_aurora_forecast_response()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L1673-L1701">legacy_compatible_protected_aurora_forecast_ingestion</a>() -> AuroraIngestResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/aurora/forecast/route.ts POST. The Rust backend preserves the legacy `AURORA_EXTERNAL_URL` and `AURORA_EXTERNAL_WSID` config checks, revalidates the caller's Supabase session, keeps the exact `@tuturuuu.com` email-domain gate, fetches `AURORA_EXTERNAL_URL/forecast`, inserts statistical and ML forecast rows into Supabase with the caller token, and returns the legacy `{ message, data }` success body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_protected_aurora_forecast_ingestion()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L1703-L1729">legacy_compatible_protected_aurora_health_probe</a>() -> AuroraHealthResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/aurora/health/route.ts POST. The Rust backend revalidates the caller's Supabase session through Supabase Auth, preserves the legacy exact `@tuturuuu.com` email-domain gate, then checks `AURORA_EXTERNAL_URL/health` through the shared outbound HTTP adapter. It returns the legacy JSON bodies for missing auth, unauthorized email domains, upstream failure, and success.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_protected_aurora_health_probe()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L1731-L1757">legacy_compatible_aurora_ml_metrics_list</a>() -> typing.List[AuroraMetricRow]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/aurora/ml-metrics/route.ts GET. The Rust backend reads public Aurora ML metric rows through the server-owned Supabase REST adapter and returns the raw legacy row array.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_aurora_ml_metrics_list()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L1759-L1787">legacy_compatible_protected_aurora_ml_metrics_ingestion</a>() -> AuroraIngestResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/aurora/ml-metrics/route.ts POST. The Rust backend preserves the legacy Aurora config checks, Supabase session auth, exact `@tuturuuu.com` email-domain gate, external `AURORA_EXTERNAL_URL/ml_metrics` fetch, normalized metric-row inserts into Supabase with the caller token, and the legacy `{ message, data }` success body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_protected_aurora_ml_metrics_ingestion()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L1789-L1815">legacy_compatible_aurora_statistical_metrics_list</a>() -> typing.List[AuroraMetricRow]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/aurora/statistical-metrics/route.ts GET. The Rust backend reads public Aurora statistical metric rows through the server-owned Supabase REST adapter and returns the raw legacy row array.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_aurora_statistical_metrics_list()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L1817-L1845">legacy_compatible_protected_aurora_statistical_metrics_ingestion</a>() -> AuroraIngestResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/aurora/statistical-metrics/route.ts POST. The Rust backend preserves the legacy Aurora config checks, Supabase session auth, exact `@tuturuuu.com` email-domain gate, external `AURORA_EXTERNAL_URL/statistical_metrics` fetch, normalized scaled/unscaled metric-row inserts into Supabase with the caller token, and the legacy `{ message, data }` success body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_protected_aurora_statistical_metrics_ingestion()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L1847-L1929">legacy_compatible_public_ai_model_catalog</a>(...) -> GetApiV1InfrastructureAiModelsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/infrastructure/ai/models/route.ts GET. The Rust backend reads private.ai_gateway_models through the server-owned Supabase REST adapter with the fixed public column list, private-schema PostgREST headers, legacy filters, optional exact-count pagination, sanitized ILIKE search, capped ID filtering, and the legacy error body. No browser-visible service-role or private-schema access is exposed.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_public_ai_model_catalog(
    type="language",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**format:** `typing.Optional[GetApiV1InfrastructureAiModelsRequestFormat]` — Enables the legacy paginated response shape when set to paginated.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[str]` — Positive numeric page value. Presence also enables pagination.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[str]` — Positive numeric page size capped at 100. Presence also enables pagination.
    
</dd>
</dl>

<dl>
<dd>

**provider:** `typing.Optional[str]` — Optional exact provider filter.
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[GetApiV1InfrastructureAiModelsRequestEnabled]` — Optional enabled/disabled filter.
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[str]` — Optional model type filter. Defaults to language; all disables the type filter.
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Optional sanitized search term. Alias of search.
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Optional sanitized search term applied to id, name, provider, and description.
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[str]` — Optional tag contained in the model tags array.
    
</dd>
</dl>

<dl>
<dd>

**ids:** `typing.Optional[str]` — Optional comma-separated model IDs, deduplicated and capped at 100.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1931-L1981">legacy_compatible_changelog_list</a>(...) -> ChangelogEntryListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/route.ts GET. The Rust backend reads changelog_entries through the server-owned Supabase REST adapter, validates browser Supabase auth cookies with Supabase Auth before checking root workspace manage_changelog through has_workspace_permission, falls back to published-only public reads for anonymous or unauthorized callers, preserves published/category filters, published_at/created_at ordering, exact-count pagination, and the legacy 500 JSON body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_changelog_list(
    published="true",
    page="1",
    page_size="20",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**published:** `typing.Optional[str]` — Admin-only draft filter. Public callers always receive published entries with non-null published_at.
    
</dd>
</dl>

<dl>
<dd>

**category:** `typing.Optional[str]` — Optional raw changelog category filter.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[str]` — Legacy parseInt-style page value.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[str]` — Legacy parseInt-style page size value.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1983-L2053">legacy_compatible_changelog_creation</a>(...) -> ChangelogEntry</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/route.ts POST. The Rust backend buffers the JSON body, revalidates the browser Supabase session, requires root workspace manage_changelog, normalizes the slug, inserts with the caller's Supabase token so changelog_entries RLS remains active, maps duplicate slugs to the legacy 409 body, and preserves the legacy validation and error response bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ChangelogEditorDocument, ChangelogEditorDocumentType, ChangelogEntryCategory
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_changelog_creation(
    title="title",
    slug="slug",
    content=ChangelogEditorDocument(
        type=ChangelogEditorDocumentType.DOC,
    ),
    category=ChangelogEntryCategory.FEATURE,
)

```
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

**slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**content:** `ChangelogEditorDocument` 
    
</dd>
</dl>

<dl>
<dd>

**category:** `ChangelogEntryCategory` 
    
</dd>
</dl>

<dl>
<dd>

**summary:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**cover_image_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2055-L2086">legacy_compatible_changelog_lookup_by_id</a>(...) -> ChangelogEntry</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/[id]/route.ts GET. The Rust backend reads changelog_entries through the server-owned Supabase REST adapter, validates browser Supabase auth cookies with Supabase Auth before checking root workspace manage_changelog through has_workspace_permission, falls back to published-only public reads for anonymous or unauthorized callers, requests the PostgREST singular object response used by the legacy Supabase single() call, and maps PGRST116 to the legacy 404 JSON body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_changelog_lookup_by_id(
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

**id:** `str` — Changelog entry identifier.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2088-L2153">legacy_compatible_changelog_update</a>(...) -> ChangelogEntry</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/[id]/route.ts PUT. The Rust backend buffers the JSON body, revalidates the browser Supabase session, requires root workspace manage_changelog, checks the entry exists before updating, normalizes an updated slug, writes with the caller's Supabase token so changelog_entries RLS remains active, maps duplicate slugs to the legacy 409 body, and preserves legacy validation, not-found, and error bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_changelog_update(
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

**id:** `str` — Changelog entry identifier.
    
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

**content:** `typing.Optional[ChangelogEditorDocument]` 
    
</dd>
</dl>

<dl>
<dd>

**summary:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**category:** `typing.Optional[ChangelogEntryCategory]` 
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**cover_image_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2155-L2186">legacy_compatible_changelog_delete</a>(...) -> ChangelogDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/[id]/route.ts DELETE. The Rust backend revalidates the browser Supabase session, requires root workspace manage_changelog, checks the entry exists before deleting, deletes with the caller's Supabase token so changelog_entries RLS remains active, and preserves the legacy success, not-found, and error bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_changelog_delete(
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

**id:** `str` — Changelog entry identifier.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2188-L2224">legacy_compatible_changelog_publish_toggle</a>(...) -> ChangelogEntry</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/[id]/publish/route.ts POST. The Rust backend buffers the JSON body, revalidates the browser Supabase session, requires root workspace manage_changelog, checks the entry exists before updating, preserves the existing published_at timestamp when publishing an already-published entry, sets published_at to the current UTC timestamp for first publish, nulls it when unpublishing, and writes with the caller's Supabase token so changelog_entries RLS remains active.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_changelog_publish_toggle(
    id="id",
    is_published=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Changelog entry identifier.
    
</dd>
</dl>

<dl>
<dd>

**is_published:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2226-L2259">legacy_compatible_published_changelog_lookup_by_slug</a>(...) -> ChangelogEntry</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/infrastructure/changelog/slug/[slug]/route.ts GET. The Rust backend reads changelog_entries through the server-owned Supabase REST adapter, preserves the published-only filters, requires a non-null published_at value, requests the PostgREST singular object response used by the legacy Supabase single() call, and maps PGRST116 to the legacy 404 JSON body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_published_changelog_lookup_by_slug(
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

**slug:** `str` — Public changelog slug.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2261-L2292">verify_a_topic_announcements_contact_email</a>(...) -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/topic-announcement-verifications/[token]/route.ts GET. The Rust backend decodes the path token, hashes it with SHA-256, reads and updates `private.topic_announcement_contact_verifications` through the server-owned Supabase REST adapter, preserves the legacy public HTML response texts/statuses, and keeps the service-role/private-schema access on the server side for Cloudflare Workers deployment.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.verify_a_topic_announcements_contact_email(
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

**token:** `str` — URL-encoded public email verification token generated for a Topic Announcements contact.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2294-L2325">list_crawler_domains</a>(...) -> GetApiWsIdCrawlersDomainsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/[wsId]/crawlers/domains/route.ts. Reads `crawled_urls.url` and non-skipped `crawled_url_next_urls.url` through the server-owned Supabase REST adapter, extracts valid URL hostnames, deduplicates them, and returns the sorted legacy domain list with `cached: false`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.list_crawler_domains(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Legacy workspace path segment. The legacy Next.js route ignored this value, and the Rust migration preserves that behavior until crawler workspace ownership is redesigned.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2327-L2377">list_crawled_ur_ls</a>(...) -> GetApiWsIdCrawlersListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/[wsId]/crawlers/list/route.ts. Revalidates the browser Supabase session, requires a `@tuturuuu.com` user email before server-owned admin reads, queries raw `crawled_urls` rows with the legacy domain/search filters, `created_at.desc` ordering, exact-count pagination, and returns the legacy `{ data, count }` shape without exposing service-role access to the browser. Unauthorized callers now receive an explicit 401 instead of the legacy catch-all 500.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.list_crawled_ur_ls(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Legacy workspace path segment. The legacy Next.js route ignored this value, and the Rust migration preserves that behavior until crawler workspace ownership is redesigned.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**domain:** `typing.Optional[str]` — Optional crawler URL domain filter. The `all` sentinel disables this filter.
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Optional search applied to crawler URL, markdown, and HTML fields.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2379-L2429">list_uncrawled_crawler_ur_ls</a>(...) -> GetApiWsIdCrawlersUncrawledResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/[wsId]/crawlers/uncrawled/route.ts. Reads non-skipped `crawled_url_next_urls` through the server-owned Supabase REST adapter, preserves the legacy domain/search URL filters and pagination shape, removes URLs that already exist in `crawled_urls`, groups the remaining rows by `origin_id`, and returns the legacy `uncrawledUrls`, `groupedUrls`, and `pagination` payload.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.list_uncrawled_crawler_ur_ls(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Legacy workspace path segment. The legacy Next.js route ignored this value, and the Rust migration preserves that behavior until crawler workspace ownership is redesigned.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**domain:** `typing.Optional[str]` — Optional URL substring filter. The `all` sentinel disables this filter.
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Optional URL substring search filter.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2431-L2466">get_crawled_url_status</a>(...) -> GetApiV1WorkspacesWsIdCrawlersStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/crawlers/status/route.ts. Validates the required `url` query parameter, reads the exact `crawled_urls.url` row through the server-owned Supabase REST adapter, and returns the raw `crawledUrl` plus raw `crawled_url_next_urls` rows ordered by `created_at.desc`. Missing crawled URLs return `crawledUrl: null` and `relatedUrls: []`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.get_crawled_url_status(
    ws_id="wsId",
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

**ws_id:** `str` — Legacy workspace path segment. The legacy Next.js route ignored this value, and the Rust migration preserves that behavior until crawler workspace ownership is redesigned.
    
</dd>
</dl>

<dl>
<dd>

**url:** `str` — Exact crawled URL to look up.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2468-L2498">blocked_well_known_probe_path</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/.well-known/[...slug]/route.ts. Returns the same cacheable empty 404 response used to suppress unsupported browser/tooling probes.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.blocked_well_known_probe_path(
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

**slug:** `str` — Well-known path segment or catch-all slug.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2500-L2530">blocked_well_known_probe_path_headers</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Header-only variant of the migrated cacheable empty 404 well-known response.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.blocked_well_known_probe_path_headers(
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

**slug:** `str` — Well-known path segment or catch-all slug.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2532-L2558">legacy_browser_state_recovery_confirmation_page</a>() -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/~recover-browser-state/route.ts. Returns the same no-store HTML form used to clear cached browser state and recover from broken client sessions.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_browser_state_recovery_confirmation_page()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L2560-L2585">legacy_browser_state_recovery_reset_action</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requires same-origin confirmation through Origin or Referer, clears browser/site data and Supabase auth cookies, then redirects to login with browserStateReset=1.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_browser_state_recovery_reset_action()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L2587-L2620">legacy_serwist_service_worker_decommission_route</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/serwist/[path]/route.ts. The Rust backend owns the Cloudflare cutover route by serving a no-store service worker that unregisters the legacy Serwist registration; sw.js.map returns deterministic source-map metadata and unknown artifacts return an empty 404.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, GetSerwistPathRequestPath
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_serwist_service_worker_decommission_route(
    path=GetSerwistPathRequestPath.SW_JS,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**path:** `GetSerwistPathRequestPath` — Single Serwist artifact path segment.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2622-L2648">legacy_compatible_platform_health_probe</a>() -> LegacyHealth</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/health/route.ts. Returns the same body and no-store cache behavior through the Rust backend.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_platform_health_probe()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L2650-L2717">root_time_tracking_grouped_session_export</a>(...) -> TimeTrackingExportResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/time-tracking/export/route.ts GET. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token, requires a Tuturuuu root email and the root workspace, verifies workspace membership through the service-role Supabase REST adapter, preserves legacy query parsing and the 1000-row limit cap, forwards get_grouped_sessions_paginated through the caller Supabase token, and returns the legacy `{ data, pagination }` envelope. If the RPC path and JS-style recovery cannot produce rows, the backend returns the legacy empty-result shape.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.root_time_tracking_grouped_session_export(
    period="day",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `typing.Optional[str]` — Workspace UUID. The migrated route preserves the legacy root-workspace-only gate.
    
</dd>
</dl>

<dl>
<dd>

**period:** `typing.Optional[str]` — Grouping period forwarded to get_grouped_sessions_paginated.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page number parsed with legacy parseInt-style coercion.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Page size parsed with legacy parseInt-style coercion and capped at 1000.
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Optional search term forwarded to the grouped sessions RPC when non-empty.
    
</dd>
</dl>

<dl>
<dd>

**start_date:** `typing.Optional[str]` — Optional start date filter forwarded to the grouped sessions RPC when non-empty.
    
</dd>
</dl>

<dl>
<dd>

**end_date:** `typing.Optional[str]` — Optional end date filter forwarded to the grouped sessions RPC when non-empty.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2719-L2745">discord_daily_report_cron_proxy</a>() -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/cron/discord/daily-report/route.ts. Requires the cron bearer token, then proxies a POST request to DISCORD_APP_DEPLOYMENT_URL/daily-report with Content-Type application/json and the same bearer token. The Rust backend preserves upstream JSON body and status passthrough, and returns the legacy invalid-JSON fallback when the Discord app response is not JSON.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.discord_daily_report_cron_proxy()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L2747-L2773">discord_wol_daily_reminder_cron_proxy</a>() -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/cron/discord/wol/daily/remind/route.ts. Requires the cron bearer token, then proxies a POST request to DISCORD_APP_DEPLOYMENT_URL/wol-reminder with Content-Type application/json and the same bearer token. The Rust backend preserves upstream JSON body and status passthrough, and returns the legacy invalid-JSON fallback when the Discord app response is not JSON.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.discord_wol_daily_reminder_cron_proxy()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L2775-L2801">legacy_compatible_mock_calendar_events</a>() -> CalendarMockResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/calendar/mock/route.ts. Returns the same deterministic mock calendar payload through the Rust backend.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_mock_calendar_events()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L2803-L2842">public_otp_availability_settings</a>(...) -> OtpSettingsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/auth/otp/settings/route.ts. Validates the public client/platform query, reads WEB_OTP_ENABLED for web and tulearn clients, reads mobile OTP policy for mobile clients, preserves legacy wildcard CORS headers, fails open for non-mobile config failures, and fails closed for mobile policy failures.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, GetApiV1AuthOtpSettingsRequestClient
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.public_otp_availability_settings(
    client=GetApiV1AuthOtpSettingsRequestClient.WEB,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**client:** `GetApiV1AuthOtpSettingsRequestClient` 
    
</dd>
</dl>

<dl>
<dd>

**platform:** `typing.Optional[GetApiV1AuthOtpSettingsRequestPlatform]` — Required when client is mobile.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2844-L2882">legacy_compatible_abuse_intelligence_snapshot</a>(...) -> GetApiV1InfrastructureAbuseIntelligenceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Method-level migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/abuse-intelligence/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires root workspace view_infrastructure through the shared workspace permission helper, reads reputation subjects, activity signals, and step-up challenges through caller-token Supabase REST, reads active trust overrides through the service-role Supabase REST adapter, and preserves the legacy summary, topRiskySubjects sorting, limit/signalLimit parseInt-style caps, and auth/error bodies. POST remains legacy-owned until trust override mutations move behind Rust.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_abuse_intelligence_snapshot()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy parseInt-style reputation subject limit; values below 1 fall back to 100 and values above 250 cap at 250.
    
</dd>
</dl>

<dl>
<dd>

**signal_limit:** `typing.Optional[int]` — Legacy parseInt-style activity signal limit; values below 1 fall back to 100 and values above 250 cap at 250.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2884-L2934">legacy_compatible_abuse_event_list</a>(...) -> GetApiV1InfrastructureAbuseEventsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/abuse-events/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy root workspace membership gate through caller-token Supabase REST reads, queries abuse_events with the caller token so RLS remains active, and preserves the legacy ip/type/success filters, page/pageSize parseInt-style range behavior, exact-count pagination, raw row list response shape, and auth/error bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_abuse_event_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ip:** `typing.Optional[str]` — Optional substring filter for `ip_address`.
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[str]` — Optional exact filter for `event_type`.
    
</dd>
</dl>

<dl>
<dd>

**success:** `typing.Optional[str]` — Optional legacy boolean string filter; only `true` maps to true, every other present value maps to false.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Legacy parseInt-style one-based page number.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Legacy parseInt-style page size.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2936-L2982">legacy_compatible_blocked_ip_list</a>(...) -> GetApiV1InfrastructureBlockedIpsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Method-level migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/blocked-ips/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy root workspace membership gate through caller-token Supabase REST reads, queries blocked_ips with the legacy unblocked_by_user embed and caller token so RLS remains active, and preserves the legacy status/ip filters, page/pageSize parseInt-style range behavior, exact-count pagination, raw row list response shape, and auth/error bodies. POST and DELETE remain legacy-owned until Redis cache mutation parity moves to Rust.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_blocked_ip_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**status:** `typing.Optional[str]` — Optional blocked IP status filter; `all` disables the status filter.
    
</dd>
</dl>

<dl>
<dd>

**ip:** `typing.Optional[str]` — Optional substring filter for `ip_address`.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Legacy parseInt-style one-based page number.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Legacy parseInt-style page size.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L2984-L3010">legacy_compatible_active_suspension_list</a>() -> typing.List[typing.Dict[str, typing.Any]]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Method-level migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/suspensions/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, requires the root workspace manage_workspace_roles permission through has_workspace_permission with the caller token, reads active user_suspensions rows through the service-role Supabase REST adapter, and returns the legacy raw row array. POST remains legacy-owned until suspension mutations move to Rust.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_active_suspension_list()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L3012-L3038">legacy_compatible_email_blacklist_list</a>() -> typing.List[typing.Dict[str, typing.Any]]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/email-blacklist/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy root workspace membership gate through caller-token Supabase REST reads, and returns the raw email_blacklist rows ordered by created_at descending.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_email_blacklist_list()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L3040-L3082">legacy_compatible_email_blacklist_creation</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the POST export in apps/web/src/app/api/v1/infrastructure/email-blacklist/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy root workspace membership gate where unauthenticated callers receive 401 and authenticated non-root callers receive 403 with the Forbidden body, validates the legacy Zod-shaped entry_type/value/reason payload, preserves the shared email/domain blacklist regex behavior, inserts email_blacklist rows with added_by_user_id from the revalidated caller, writes with the caller token so RLS remains active, maps PostgREST 23505 duplicates to 409, and returns the inserted row with status 201.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, PostApiV1InfrastructureEmailBlacklistRequestEntryType
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_email_blacklist_creation(
    entry_type=PostApiV1InfrastructureEmailBlacklistRequestEntryType.EMAIL,
    value="value",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**entry_type:** `PostApiV1InfrastructureEmailBlacklistRequestEntryType` 
    
</dd>
</dl>

<dl>
<dd>

**value:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**reason:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3084-L3115">legacy_compatible_email_blacklist_detail</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/email-blacklist/[entryId]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy detail-route root workspace gate quirk where non-root authenticated callers receive 401, reads the singular email_blacklist row with caller-token Supabase REST, and maps PostgREST PGRST116 to the legacy 404 body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_email_blacklist_detail(
    entry_id="entryId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**entry_id:** `str` — Email blacklist row identifier.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3117-L3156">legacy_compatible_email_blacklist_detail_update</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the PUT export in apps/web/src/app/api/v1/infrastructure/email-blacklist/[entryId]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy detail-route root workspace gate where unauthenticated callers receive 401 and authenticated non-root callers receive 403 with the Unauthorized body, validates the legacy Zod-shaped optional reason payload, prefetches the singular email_blacklist row before updating, maps prefetch misses and errors to the legacy not-found body, updates with the caller token so RLS remains active, and returns the updated raw row.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_email_blacklist_detail_update(
    entry_id="entryId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**entry_id:** `str` — Email blacklist row identifier.
    
</dd>
</dl>

<dl>
<dd>

**reason:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3158-L3191">legacy_compatible_email_blacklist_detail_deletion</a>(...) -> DeleteApiV1InfrastructureEmailBlacklistEntryIdResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the DELETE export in apps/web/src/app/api/v1/infrastructure/email-blacklist/[entryId]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, preserves the legacy root workspace gate where unauthenticated callers receive 401 and authenticated non-root callers receive 403 with the Unauthorized body, prefetches the singular email_blacklist row with caller-token Supabase REST, maps prefetch misses and errors to the legacy not-found body, and deletes the row with the caller token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_email_blacklist_detail_deletion(
    entry_id="entryId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**entry_id:** `str` — Email blacklist row identifier.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3193-L3237">legacy_compatible_invoice_promotion_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/bill-coupons/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy finance_invoices inner select and finance_invoices.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_invoice_promotion_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3239-L3283">legacy_compatible_invoice_product_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/bill-packages/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy finance_invoices inner select and finance_invoices.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_invoice_product_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3285-L3329">legacy_compatible_class_attendance_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/class-attendance/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy workspace_user_groups!user_group_attendance_group_id_fkey inner select and workspace_user_groups.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_class_attendance_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3331-L3375">legacy_compatible_class_member_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/class-members/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy workspace_user_groups!workspace_user_roles_users_role_id_fkey inner select and workspace_user_groups.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_class_member_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3377-L3421">legacy_compatible_class_package_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/class-packages/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy workspace_user_groups inner select and workspace_user_groups.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_class_package_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3423-L3467">legacy_compatible_class_score_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/class-scores/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy workspace_users!user_indicators_user_id_fkey inner select and workspace_users.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_class_score_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3469-L3513">legacy_compatible_package_stock_change_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/package-stock-changes/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy workspace_products!product_id inner select and workspace_products.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_package_stock_change_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3515-L3559">legacy_compatible_student_feedback_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/student-feedbacks/route.ts. The Rust backend uses the shared caller-token paginated export helper with the legacy workspace_users!user_feedbacks_user_id_fkey inner select and workspace_users.ws_id filter, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_student_feedback_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3561-L3605">legacy_compatible_user_monthly_report_log_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/user-monthly-report-logs/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the manage_external_migrations workspace permission through the shared workspace permission resolver, reads private.external_user_monthly_report_logs_workspace_view through the server-owned Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_user_monthly_report_log_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3607-L3651">legacy_compatible_workspace_promotion_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/coupons/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the manage_external_migrations workspace permission through the shared workspace permission resolver, reads private.workspace_promotions through the server-owned Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_workspace_promotion_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3653-L3697">legacy_compatible_user_promotion_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/user-coupons/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the manage_external_migrations workspace permission through the shared workspace permission resolver, reads private.workspace_promotions to scope promotion ids, returns an empty `{ data, count }` page when the workspace has no promotions, reads private.user_linked_promotions through the server-owned Supabase REST adapter, reattaches the legacy `workspace_promotions: { ws_id }` relation object to each linked row, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_user_promotion_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3699-L3743">legacy_compatible_user_monthly_report_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/user-monthly-reports/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the manage_external_migrations workspace permission through the shared workspace permission resolver, reads private.external_user_monthly_reports_workspace_view through the server-owned Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_user_monthly_report_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3745-L3789">legacy_compatible_finance_invoice_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/bills/route.ts. The Rust backend uses the shared caller-token paginated export helper, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so finance_invoices row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_finance_invoice_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3791-L3835">legacy_compatible_class_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/classes/route.ts. The Rust backend uses the shared caller-token paginated export helper, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so workspace_user_groups row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_class_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3837-L3881">legacy_compatible_lesson_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/lessons/route.ts. The Rust backend preserves the legacy no-auth service-role export contract, reads private.user_group_posts with the workspace_user_groups inner ws_id filter, and preserves the required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_lesson_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3883-L3911">legacy_compatible_protected_mobile_version_policies</a>() -> MobileVersionPolicies</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/mobile-versions/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token with Supabase Auth, requires the root workspace manage_workspace_roles permission through the server-owned has_workspace_permission RPC, reads the fixed root workspace mobile policy config IDs through the server-owned Supabase REST adapter, validates the same policy invariants as the legacy helper, and returns the legacy admin policy snapshot. PUT is also Rust-owned for policy writes.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_protected_mobile_version_policies()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L3913-L3955">legacy_compatible_protected_mobile_version_policy_write</a>(...) -> MobileVersionPoliciesUpdateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the PUT export in apps/web/src/app/api/v1/infrastructure/mobile-versions/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token with Supabase Auth, requires the root workspace manage_workspace_roles permission through the server-owned has_workspace_permission RPC, validates and normalizes the legacy mobile policy payload, upserts the nine root workspace policy config rows through the server-owned Supabase REST adapter, and returns the legacy success, invalid body, invalid policy, and save failure bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, MobilePlatformVersionPolicyUpdate
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_protected_mobile_version_policy_write(
    ios=MobilePlatformVersionPolicyUpdate(),
    android=MobilePlatformVersionPolicyUpdate(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ios:** `MobilePlatformVersionPolicyUpdate` 
    
</dd>
</dl>

<dl>
<dd>

**android:** `MobilePlatformVersionPolicyUpdate` 
    
</dd>
</dl>

<dl>
<dd>

**web_otp_enabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L3957-L4001">legacy_compatible_package_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/packages/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the view_inventory workspace permission through the shared workspace permission resolver, reads workspace_products through the service-role Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy auth/error bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_package_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4003-L4047">legacy_compatible_inventory_product_price_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/product-prices/route.ts. The Rust backend accepts inventory app-session credentials or normal Supabase browser/non-app-session Bearer credentials, normalizes the requested workspace, requires inventory catalog/setup read permissions, reads private.inventory_products through the service-role Supabase REST adapter with the workspace_products inner workspace filter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy auth/error bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_inventory_product_price_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4049-L4093">legacy_compatible_inventory_unit_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/product-units/route.ts. The Rust backend accepts inventory app-session credentials or normal Supabase browser/non-app-session Bearer credentials, normalizes the requested workspace, requires inventory catalog/setup read permissions, reads private.inventory_units through the service-role Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy auth/error bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_inventory_unit_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4095-L4139">legacy_compatible_warehouse_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/warehouses/route.ts. The Rust backend accepts inventory app-session credentials or normal Supabase browser/non-app-session Bearer credentials, normalizes the requested workspace, requires inventory catalog/setup read permissions, reads private.inventory_warehouses through the service-role Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy auth/error bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_warehouse_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4141-L4185">legacy_compatible_product_category_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/product-categories/route.ts. The Rust backend uses the shared caller-token paginated export helper, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so product_categories row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_product_category_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4187-L4231">legacy_compatible_role_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/roles/route.ts. The Rust backend uses the shared caller-token paginated export helper, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so workspace_user_groups row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_role_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4233-L4277">legacy_compatible_score_name_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/score-names/route.ts. The Rust backend uses the shared caller-token paginated export helper, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so user_group_metrics row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_score_name_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4279-L4323">legacy_compatible_transaction_category_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/transaction-categories/route.ts. The Rust backend uses the shared caller-token paginated export helper, forwards a normal Supabase browser session or non-app-session Bearer token to Supabase REST so transaction_categories row-level security remains active, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_transaction_category_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4325-L4351">legacy_compatible_protected_timezone_list</a>() -> typing.List[TimezoneRow]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/timezones/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token with Supabase Auth, requires the root workspace manage_workspace_roles permission through the server-owned has_workspace_permission RPC, reads private.timezones through the server-owned private-schema Supabase REST adapter, preserves value ordering, and returns the legacy raw timezone row array.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_protected_timezone_list()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L4353-L4412">legacy_compatible_protected_timezone_creation</a>(...) -> TimezonesMessage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the POST export in apps/web/src/app/api/v1/infrastructure/timezones/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token with Supabase Auth, requires the root workspace manage_workspace_roles permission through the server-owned has_workspace_permission RPC, normalizes the legacy writable timezone fields, omits missing or null IDs so the database default generates a UUID, inserts private.timezones through the server-owned private-schema Supabase REST adapter, and preserves the legacy success and create failure bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_protected_timezone_creation()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `typing.Optional[str]` — Optional timezone UUID. Missing or null values use the database UUID default.
    
</dd>
</dl>

<dl>
<dd>

**value:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**abbr:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**isdst:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**text:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**utc:** `typing.Optional[TimezoneCreateRequestUtc]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4414-L4474">legacy_compatible_protected_timezone_update</a>(...) -> TimezonesMessage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the PUT export in apps/web/src/app/api/v1/infrastructure/timezones/[timezoneId]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token with Supabase Auth, requires the root workspace manage_workspace_roles permission through the server-owned has_workspace_permission RPC, normalizes the legacy writable timezone fields, patches private.timezones through the server-owned private-schema Supabase REST adapter, and preserves the legacy success and update failure bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_protected_timezone_update(
    timezone_id="timezoneId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**timezone_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**value:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**abbr:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**isdst:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**text:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**utc:** `typing.Optional[TimezoneWriteRequestUtc]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4476-L4508">legacy_compatible_protected_timezone_deletion</a>(...) -> TimezonesMessage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the DELETE export in apps/web/src/app/api/v1/infrastructure/timezones/[timezoneId]/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token with Supabase Auth, requires the root workspace manage_workspace_roles permission through the server-owned has_workspace_permission RPC, deletes private.timezones through the server-owned private-schema Supabase REST adapter, and preserves the legacy success and delete failure bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_protected_timezone_deletion(
    timezone_id="timezoneId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**timezone_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4510-L4554">legacy_compatible_payment_method_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/payment-methods/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the view_transactions workspace permission through the shared workspace permission resolver, reads private.workspace_wallets through the server-owned Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_payment_method_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4556-L4600">legacy_compatible_wallet_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/wallets/route.ts. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, normalizes the requested workspace, requires the view_transactions workspace permission through the shared workspace permission resolver, reads private.workspace_wallets through the server-owned Supabase REST adapter, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy error bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_wallet_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4602-L4646">legacy_compatible_wallet_transaction_export_list</a>(...) -> InfrastructurePaginatedRowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/wallet-transactions/route.ts. The Rust backend requires a normal Supabase browser session or non-app-session Bearer token, forwards that caller token to the get_wallet_transactions_with_permissions RPC with the legacy p_ws_id, p_limit, p_offset, p_order_by=taken_at, p_order_direction=DESC, and p_include_count=true payload, and preserves the legacy required ws_id query parameter, parseInt-style limit/offset behavior, raw RPC row list, first-row total_count extraction, and legacy error body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_wallet_transaction_export_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter the legacy infrastructure export table.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4648-L4692">legacy_compatible_workspace_user_status_change_list</a>(...) -> UserStatusChangesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/user-status-changes/route.ts. The Rust backend requires a normal Supabase browser session or non-app-session Bearer token, forwards that caller token to Supabase REST so workspace_user_status_changes row-level security remains active, preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body. The server-owned service-role credential is used only as the PostgREST apikey and is never exposed to browsers.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_workspace_user_status_change_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter workspace_user_status_changes rows.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4694-L4738">legacy_compatible_workspace_users_list</a>(...) -> WorkspaceUsersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/infrastructure/users/route.ts. The Rust backend requires a normal Supabase browser session or non-app-session Bearer token, forwards that caller token to Supabase REST so workspace_users row-level security remains active, preserves the legacy required ws_id query parameter, parseInt-style limit/offset range behavior, exact-count pagination, raw row list response, and legacy Supabase error body. The server-owned service-role credential is used only as the PostgREST apikey and is never exposed to browsers.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_workspace_users_list(
    ws_id="ws_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier used to filter workspace_users rows.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Legacy page size parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Legacy zero-based row offset parsed with Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4740-L4780">mobile_version_policy_check</a>(...) -> MobileVersionCheck</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for the GET export in apps/web/src/app/api/v1/mobile/version-check/route.ts. This public endpoint validates platform/version query parameters, reads the fixed root workspace mobile policy config IDs through the server-owned Supabase REST adapter, and returns the legacy mobile update recommendation payload with wildcard CORS headers.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, GetApiV1MobileVersionCheckRequestPlatform
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.mobile_version_policy_check(
    platform=GetApiV1MobileVersionCheckRequestPlatform.IOS,
    version="version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**platform:** `GetApiV1MobileVersionCheckRequestPlatform` 
    
</dd>
</dl>

<dl>
<dd>

**version:** `str` — Strict x.y.z semantic version without prerelease or build metadata.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4782-L4813">legacy_compatible_vietnamese_holiday_list</a>(...) -> typing.List[VietnameseHoliday]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Prepared Rust counterpart for apps/infrastructure/src/app/api/v1/internal/holidays/route.ts GET. The Rust backend reads Vietnamese holiday rows through the server-owned Supabase REST adapter, preserves the optional parseInt-style year filter, and orders rows by date ascending.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_vietnamese_holiday_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**year:** `typing.Optional[str]` — Optional calendar year filter. The legacy route used JavaScript parseInt behavior, so numeric prefixes such as 2026abc still filter year 2026.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4815-L4850">legacy_compatible_vietnamese_holiday_create</a>(...) -> VietnameseHoliday</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Prepared Rust counterpart for apps/infrastructure/src/app/api/v1/internal/holidays/route.ts POST. The Rust backend revalidates the browser Supabase auth cookie or bearer token, requires a root workspace MEMBER row, preserves the holiday date/name validation and duplicate-date response, and inserts with the caller's Supabase token so vietnamese_holidays RLS stays active while the server-held Supabase key remains limited to the apikey header.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_vietnamese_holiday_create(
    date="2026-01-01",
    name="New Year",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**date:** `str` 
    
</dd>
</dl>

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

<details><summary><code>client.<a href="src/fern/client.py#L4852-L4895">legacy_compatible_vietnamese_holiday_bulk_import</a>(...) -> HolidayBulkImportResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Prepared Rust counterpart for apps/infrastructure/src/app/api/v1/internal/holidays/bulk/route.ts POST. The Rust backend revalidates the browser Supabase auth cookie or bearer token, requires a root workspace MEMBER row, validates 1-100 holiday date/name rows and the optional replaceExisting flag, deletes existing holidays for affected years when requested, then upserts with the caller's Supabase token so vietnamese_holidays RLS stays active while the server-held Supabase key remains limited to the apikey header.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, HolidayBulkImportItem
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_vietnamese_holiday_bulk_import(
    holidays=[
        HolidayBulkImportItem(
            date="2026-01-01",
            name="New Year",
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

**holidays:** `typing.List[HolidayBulkImportItem]` 
    
</dd>
</dl>

<dl>
<dd>

**replace_existing:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4897-L4939">legacy_compatible_vietnamese_holiday_update</a>(...) -> VietnameseHoliday</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Prepared Rust counterpart for apps/infrastructure/src/app/api/v1/internal/holidays/[holidayId]/route.ts PUT. The Rust backend revalidates the browser Supabase auth cookie or bearer token, requires a root workspace MEMBER row, validates optional date/name updates, checks row existence and duplicate-date conflicts, and updates with the caller's Supabase token so vietnamese_holidays RLS stays active while the server-held Supabase key remains limited to the apikey header.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_vietnamese_holiday_update(
    holiday_id="holidayId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**holiday_id:** `str` — Vietnamese holiday row id.
    
</dd>
</dl>

<dl>
<dd>

**date:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4941-L4974">legacy_compatible_vietnamese_holiday_delete</a>(...) -> HolidayDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Prepared Rust counterpart for apps/infrastructure/src/app/api/v1/internal/holidays/[holidayId]/route.ts DELETE. The Rust backend revalidates the browser Supabase auth cookie or bearer token, requires a root workspace MEMBER row, and deletes with the caller's Supabase token so vietnamese_holidays RLS stays active. A successful Supabase delete preserves the satellite response even when no row matched.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_vietnamese_holiday_delete(
    holiday_id="holidayId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**holiday_id:** `str` — Vietnamese holiday row id.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L4976-L5003">disabled_grouped_score_names_infrastructure_migration</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/infrastructure/migrate/grouped-score-names/route.ts. The legacy migration is no longer available because the backing user_group_indicators table was removed; the Rust route preserves the development-only guard and disabled 410 response.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.disabled_grouped_score_names_infrastructure_migration()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L5005-L5037">disabled_infrastructure_batch_migration_read</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminal decommission replacement for legacy apps/web/src/app/api/v1/infrastructure/migrate/* routes that exported GET. The Rust backend keeps the development-only guard and returns a disabled migration response instead of preserving broad admin batch-fetch behavior.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.disabled_infrastructure_batch_migration_read(
    migration="migration",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**migration:** `str` — Legacy infrastructure batch migration slug.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5039-L5071">disabled_infrastructure_batch_migration_action</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminal decommission replacement for legacy apps/web/src/app/api/v1/infrastructure/migrate/* routes that exported POST. The Rust backend keeps the development-only guard and returns a disabled migration response instead of preserving one-off admin migration actions.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.disabled_infrastructure_batch_migration_action(
    migration="migration",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**migration:** `str` — Legacy infrastructure batch migration slug.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5073-L5105">disabled_infrastructure_batch_migration_write</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminal decommission replacement for legacy apps/web/src/app/api/v1/infrastructure/migrate/* routes that exported PUT. The Rust backend keeps the development-only guard and returns a disabled migration response instead of preserving broad admin batch-upsert behavior.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.disabled_infrastructure_batch_migration_write(
    migration="migration",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**migration:** `str` — Legacy infrastructure batch migration slug.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5107-L5139">disabled_infrastructure_batch_migration_patch</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminal decommission replacement for legacy apps/web/src/app/api/v1/infrastructure/migrate/* routes that exported PATCH. The Rust backend keeps the development-only guard and returns a disabled migration response instead of preserving broad admin batch-update behavior.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.disabled_infrastructure_batch_migration_patch(
    migration="migration",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**migration:** `str` — Legacy infrastructure batch migration slug.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5141-L5173">disabled_workspace_product_category_migration</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/products/categories/migrate/route.ts. The legacy Supabase write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.disabled_workspace_product_category_migration(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier or alias.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5175-L5205">disabled_workspace_product_unit_migration</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/products/units/migrate/route.ts. The legacy private inventory write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.disabled_workspace_product_unit_migration(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier or alias.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5207-L5239">disabled_workspace_transaction_category_migration</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/transactions/categories/migrate/route.ts. The legacy Supabase write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.disabled_workspace_transaction_category_migration(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier or alias.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5241-L5271">disabled_workspace_user_indicator_migration</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/users/indicators/migrate/route.ts. The legacy Supabase write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.disabled_workspace_user_indicator_migration(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier or alias.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5273-L5305">disabled_workspace_user_indicator_group_migration</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/users/indicators/groups/migrate/route.ts. The legacy private RPC write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.disabled_workspace_user_indicator_group_migration(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier or alias.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5307-L5337">disabled_workspace_wallet_migration</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/wallets/migrate/route.ts. The legacy private wallet write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.disabled_workspace_wallet_migration(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier or alias.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5339-L5371">disabled_workspace_wallet_transaction_migration</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminal decommission replacement for apps/web/src/app/api/workspaces/[wsId]/wallets/transactions/migrate/route.ts. The legacy finance write migration is intentionally unavailable in the Rust backend and returns 410 in development/local E2E only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.disabled_workspace_wallet_transaction_migration(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier or alias.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5373-L5405">retired_workspace_encryption_migration_status</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminal decommission replacement for apps/web/src/app/api/v1/workspaces/[wsId]/encryption/migrate/route.ts. The legacy admin calendar-event encryption status reader is intentionally unavailable in the Rust backend and returns 410 in all environments.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.retired_workspace_encryption_migration_status(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier or alias.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5407-L5439">retired_workspace_encryption_event_migration</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminal decommission replacement for apps/web/src/app/api/v1/workspaces/[wsId]/encryption/migrate/route.ts. The legacy admin calendar-event encryption mutation is intentionally unavailable in the Rust backend and returns 410 in all environments.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.retired_workspace_encryption_event_migration(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier or alias.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5441-L5473">retired_workspace_storage_provider_migration</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminal decommission replacement for apps/web/src/app/api/v1/workspaces/[wsId]/storage/migrate/route.ts. The legacy provider-to-provider storage migration mutation is intentionally unavailable in the Rust backend and returns 410 in all environments.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.retired_workspace_storage_provider_migration(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier or alias.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5475-L5511">retired_workspace_api_key_migration_export</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminal decommission replacement for apps/web/src/app/api/v2/workspaces/[wsId]/migrate/[module]/route.ts. The legacy broad Supabase admin export reader is intentionally unavailable in the Rust backend and returns 410 in all environments.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.retired_workspace_api_key_migration_export(
    ws_id="wsId",
    module="module",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` — Workspace identifier.
    
</dd>
</dl>

<dl>
<dd>

**module:** `str` — Legacy migration export module slug.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5513-L5539">legacy_compatible_user_field_type_list</a>() -> UserFieldTypes</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/infrastructure/users/fields/types/route.ts. The effective legacy behavior is a deterministic static list, so the Rust route returns the same ordered payload without opening a Supabase admin client.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_user_field_type_list()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L5541-L5567">legacy_compatible_devbox_cache_list</a>() -> DevboxCacheListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/devboxes/cache/route.ts GET. The Rust backend accepts Tuturuuu CLI app-session Bearer tokens targeting platform with both internal-app:session and cli:access scopes, or browser/non-app-session Supabase credentials revalidated with Supabase Auth. Callers must be root workspace MEMBERs. The route currently preserves the legacy empty cache list body while other devbox mutation routes remain legacy-owned.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_devbox_cache_list()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L5569-L5595">legacy_compatible_devbox_cache_prune_request</a>() -> DevboxCachePruneResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/devboxes/cache/prune/route.ts POST. The Rust backend uses the same auth boundary as the cache list route: platform CLI app-session Bearer tokens with cli:access, or browser/non-app-session Supabase credentials revalidated with Supabase Auth, followed by a root workspace MEMBER check. The current legacy behavior only acknowledges the prune request and does not mutate private devbox tables.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.legacy_compatible_devbox_cache_prune_request()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L5597-L5623">current_user_default_workspace</a>() -> typing.Optional[CurrentUserDefaultWorkspaceResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/users/me/default-workspace/route.ts GET. The Rust backend accepts current-user app-session tokens or revalidated browser Supabase sessions, reads the authenticated user's default workspace through Supabase REST, falls back to the personal workspace when the saved default is missing or inaccessible, and preserves the legacy read-side fallback that returns null when workspace data cannot be resolved.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.current_user_default_workspace()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L5625-L5656">update_current_user_default_workspace</a>(...) -> CurrentUserDefaultWorkspacePatchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/users/me/default-workspace/route.ts PATCH. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, accepts `{ workspaceId: uuid | null }`, verifies workspace membership before setting a UUID, clears the default workspace when the value is null, and writes user_private_details with the caller token so RLS stays active.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.update_current_user_default_workspace(
    workspace_id=None,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `typing.Optional[str]` — Set a workspace UUID that the caller belongs to, or null to clear the saved default workspace.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5658-L5684">current_user_calendar_settings</a>() -> CurrentUserCalendarSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/users/calendar-settings/route.ts GET. The Rust backend accepts calendar app-session tokens or revalidated browser Supabase sessions, reads timezone, first_day_of_week, and time_format from user_private_details, defaults missing values to `auto`, and preserves the legacy private success cache directive.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.current_user_calendar_settings()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L5686-L5728">update_current_user_calendar_settings</a>(...) -> CurrentUserCalendarSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/users/calendar-settings/route.ts PATCH. The Rust backend accepts calendar app-session tokens or revalidated browser Supabase sessions, validates the legacy timezone, first_day_of_week, and time_format payload fields, ignores unknown fields, updates only the authenticated user's user_private_details row, and returns the selected calendar settings with missing values defaulted to `auto`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.update_current_user_calendar_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**timezone:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**first_day_of_week:** `typing.Optional[CurrentUserCalendarSettingsPatchRequestFirstDayOfWeek]` 
    
</dd>
</dl>

<dl>
<dd>

**time_format:** `typing.Optional[CurrentUserCalendarSettingsPatchRequestTimeFormat]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5730-L5756">current_user_linked_identities</a>() -> UserIdentitiesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/users/me/identities/route.ts GET. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, intentionally ignores Tuturuuu app-session tokens, extracts the Auth JS-compatible `identities` array from the revalidated Supabase user JSON, and returns the legacy `{ identities, canUnlink }` payload with the private cache directive.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.current_user_linked_identities()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L5758-L5789">update_current_user_full_name</a>(...) -> CurrentUserFullNamePatchMessage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/users/me/full-name/route.ts PATCH. The Rust backend revalidates the browser Supabase session cookie or non-app-session Bearer token with Supabase Auth, requires a JSON full_name string whose trimmed length is 1 to 100 UTF-16 code units, and upserts user_private_details with user_id fixed to the authenticated user through Supabase REST using the caller token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.update_current_user_full_name(
    full_name="Ada Lovelace",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**full_name:** `str` — The Rust route trims this value before validating and persisting it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5791-L5815">current_user_profile</a>() -> CurrentUserProfile</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/users/me/profile/route.ts. The Rust backend verifies Tuturuuu app-session JWTs in native and Cloudflare Worker runtimes, then reads users and user_private_details through the server-owned Supabase REST adapter with the service-role key.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.current_user_profile()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L5817-L5856">update_current_user_profile</a>(...) -> ProfileUpdateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated profile mutation. Authenticates the same app-session sources as GET, enforces same-origin confirmation for cookie-authenticated mutations, validates the legacy display_name/bio/avatar_url JSON shape, and updates the users row through the server-owned Supabase REST adapter.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.update_current_user_profile()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**display_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**bio:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**avatar_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5858-L5923">create_support_inquiry</a>(...) -> CreateSupportInquiryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/inquiries/route.ts. The Rust backend verifies Tuturuuu app-session JWTs, enforces same-origin confirmation for cookie-authenticated mutations, validates the legacy inquiry JSON shape and field limits, then inserts support_inquiries with creator_id from the resolved app-session user through the server-owned Supabase REST adapter.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CreateSupportInquiryRequestType, CreateSupportInquiryRequestProduct
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.create_support_inquiry(
    name="name",
    email="email",
    type=CreateSupportInquiryRequestType.BUG,
    product=CreateSupportInquiryRequestProduct.WEB,
    subject="subject",
    message="message",
)

```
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

**email:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `CreateSupportInquiryRequestType` 
    
</dd>
</dl>

<dl>
<dd>

**product:** `CreateSupportInquiryRequestProduct` 
    
</dd>
</dl>

<dl>
<dd>

**subject:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**message:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5925-L5967">update_support_inquiry_flags</a>(...) -> UpdateSupportInquiryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/inquiries/[id]/route.ts. The Rust backend validates the legacy `is_read` and `is_resolved` boolean update payload, revalidates the browser Supabase session, requires a Tuturuuu or XWF email domain, and updates support_inquiries through the server-owned Supabase REST adapter with service-role authority.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.update_support_inquiry_flags(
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

**id:** `str` — Support inquiry identifier.
    
</dd>
</dl>

<dl>
<dd>

**is_read:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**is_resolved:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L5969-L6002">set_locale_preference_cookie</a>(...) -> PreferenceSuccess</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/infrastructure/languages/route.ts. Preserves legacy validation responses and sets NEXT_LOCALE for supported locales.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, PostApiV1InfrastructureLanguagesRequestLocale
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.set_locale_preference_cookie(
    locale=PostApiV1InfrastructureLanguagesRequestLocale.EN,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**locale:** `PostApiV1InfrastructureLanguagesRequestLocale` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6004-L6028">clear_locale_preference_cookie</a>() -> PreferenceSuccess</code></summary>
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

client.clear_locale_preference_cookie()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L6030-L6062">set_sidebar_collapsed_preference_cookie</a>(...) -> PreferenceSuccess</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/infrastructure/sidebar/route.ts. Preserves the legacy permissive JSON value behavior for sidebar-collapsed.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.set_sidebar_collapsed_preference_cookie(
    collapsed={"key": "value"},
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**collapsed:** `typing.Any` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6064-L6088">clear_sidebar_collapsed_preference_cookie</a>() -> PreferenceSuccess</code></summary>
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

client.clear_sidebar_collapsed_preference_cookie()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L6090-L6125">set_sidebar_size_preference_cookies</a>(...) -> PreferenceSuccess</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/infrastructure/sidebar/sizes/route.ts. Preserves legacy validation and writes sidebar-size plus main-content-size cookies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.set_sidebar_size_preference_cookies(
    sidebar={"key": "value"},
    main={"key": "value"},
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sidebar:** `typing.Any` 
    
</dd>
</dl>

<dl>
<dd>

**main:** `typing.Any` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6127-L6153">clear_sidebar_size_preference_cookie</a>() -> PreferenceSuccess</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Preserves the legacy DELETE behavior, which clears sidebar-size only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.clear_sidebar_size_preference_cookie()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L6155-L6185">workspace_mention_emails</a>(...) -> WorkspaceMentionEmailsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/Mention/route.ts GET. The Rust backend preserves the legacy path casing, revalidates a normal Supabase browser session or non-app-session Bearer token, requires the caller to be a `MEMBER` in the exact requested workspace, reads `workspace_users.email` with the caller token, and keeps the legacy `{ error }` response bodies for auth, membership, and Supabase failures.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace_mention_emails(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6187-L6217">workspace_habits_feature_access</a>(...) -> WorkspaceHabitsAccessResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/habits/access/route.ts GET. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, resolves `internal`, `personal`, UUID, and direct handle workspace identifiers, requires exact `MEMBER` workspace membership through the service-role Supabase REST adapter, reads `ENABLE_HABITS` from `workspace_secrets`, and preserves the legacy exact `value === "true"` enabled contract.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace_habits_feature_access(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6219-L6249">workspace_mobile_module_flags</a>(...) -> WorkspaceMobileModuleFlagsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/mobile/module-flags/route.ts GET. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, resolves the legacy `internal` workspace slug, requires workspace membership through a caller-token `workspace_members` read, reads `MOBILE_HIDE_EXPERIMENTAL_MODULES` and `MOBILE_HIDDEN_MODULES` from `workspace_secrets` through the server-owned Supabase REST adapter, preserves JSON-array and comma-separated hidden-module parsing, and returns the sorted legacy `hiddenModuleIds` payload with the private cache directive.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace_mobile_module_flags(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6251-L6281">workspace_post_permissions</a>(...) -> WorkspacePostPermissionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/posts/permissions/route.ts GET. The Rust backend keeps the legacy quiet-failure contract by returning `{ canApprovePosts: false, canForceSendPosts: false }` for missing auth, inaccessible workspaces, permission RPC failures, or missing permissions. When a Supabase browser session or non-app-session Bearer token resolves, it calls the server-owned `has_workspace_permission` RPC for the workspace `approve_posts` permission and the root workspace `manage_workspace_roles` permission.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace_post_permissions(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6283-L6328">workspace_course_modules</a>(...) -> EducationCourseModuleListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/course-modules/route.ts GET. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, resolves the workspace with the shared permission helper, requires the `ai_lab` permission and enabled `ENABLE_EDUCATION` workspace secret, then reads workspace course modules through the server-owned Supabase REST adapter with legacy page, pageSize, and q query parsing.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace_course_modules(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Optional case-insensitive module-name search.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6330-L6379">quiz_set_linked_course_modules</a>(...) -> EducationCourseModuleListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/quiz-sets/[setId]/linked-modules/route.ts GET. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, resolves `ai_lab` workspace access, requires the enabled `ENABLE_EDUCATION` secret, verifies the quiz set belongs to the resolved workspace before reading links, and returns the legacy paginated linked-module envelope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.quiz_set_linked_course_modules(
    ws_id="wsId",
    set_id="setId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**set_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Optional case-insensitive linked-module name search.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6381-L6411">workspace_education_access</a>(...) -> WorkspaceEducationAccessResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/education/access/route.ts GET. The Rust backend revalidates a normal Supabase browser session or non-app-session Bearer token, mirrors getPermissions-compatible workspace permission resolution for `ai_lab`, reads the `ENABLE_EDUCATION` workspace secret through the server-owned Supabase REST adapter, and preserves the legacy access-probe contract: invalid workspaces, missing workspace access, disabled education secrets, missing permission, permission lookup failures, and secret lookup failures all return `{ enabled: false }` with HTTP 200.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace_education_access(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6413-L6443">workspace_finance_budget_status</a>(...) -> FinanceBudgetStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/finance/budgets/status/route.ts GET. The Rust backend accepts finance/platform app-session tokens and CLI app-session tokens before falling back to a normal Supabase browser session or non-app-session Bearer token, normalizes internal, personal, handle, and UUID workspace identifiers, requires `manage_finance` through `has_workspace_permission`, calls `get_budget_status` with the server-owned service-role credential, returns the raw legacy RPC payload, and preserves the legacy Unauthorized, Insufficient permissions, and Error fetching budget status bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace_finance_budget_status(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6445-L6490">workspace_finance_balance_chart_point</a>(...) -> FinanceChartBalanceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/workspaces/[wsId]/finance/charts/balance/route.ts GET. The Rust backend accepts finance/platform app-session tokens and CLI app-session tokens before falling back to a normal Supabase browser session or non-app-session Bearer token, normalizes internal, personal, handle, and UUID workspace identifiers, requires `view_finance_stats` through `has_workspace_permission`, preserves the legacy required `date` query and `includeConfidential` boolean parsing, calls `get_wallet_balance_at_date`, returns the legacy `{ balance, date }` shape, and preserves the legacy Unauthorized, Forbidden, invalid query, and balance lookup error bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace_finance_balance_chart_point(
    ws_id="wsId",
    date="date",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**date:** `str` — Date passed through to `get_wallet_balance_at_date`.
    
</dd>
</dl>

<dl>
<dd>

**include_confidential:** `typing.Optional[GetApiWorkspacesWsIdFinanceChartsBalanceRequestIncludeConfidential]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6492-L6522">workspace_finance_debt_and_loan_summary</a>(...) -> FinanceDebtSummaryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/finance/debts/summary/route.ts GET. The Rust backend accepts finance/platform app-session tokens and CLI app-session tokens before falling back to a normal Supabase browser session or non-app-session Bearer token, normalizes internal, personal, handle, and UUID workspace identifiers, requires `manage_finance` through `has_workspace_permission`, calls private-schema `get_debt_loan_summary` with `_actor_id` and `_ws_id` using the server-owned service-role credential, returns the first legacy RPC row or the legacy zero summary, and preserves the legacy Unauthorized, Insufficient permissions, and Error fetching debt/loan summary bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace_finance_debt_and_loan_summary(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6524-L6561">workspace_finance_filter_users</a>(...) -> FinanceFilterUsersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/finance/filter-users/route.ts GET. The Rust backend accepts finance/platform app-session tokens and CLI app-session tokens before falling back to a normal Supabase browser session or non-app-session Bearer token, normalizes internal, personal, handle, and UUID workspace identifiers, requires `view_transactions` through `has_workspace_permission`, preserves the legacy `type` query branch behavior, reads transaction and invoice creator filters with the server-owned service-role credential, keeps normal workspace user reads on the caller token when present, and preserves the legacy Unauthorized and branch-specific failure bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace_finance_filter_users(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[GetApiV1WorkspacesWsIdFinanceFilterUsersRequestType]` — Filter source. Unknown values fall back to workspace users.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6563-L6610">workspace_finance_subscription_invoice_context</a>(...) -> FinanceSubscriptionInvoiceContextResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/finance/invoices/subscription/context/route.ts GET. The Rust backend accepts finance/platform app-session tokens and CLI app-session tokens before falling back to a normal Supabase browser session or non-app-session Bearer token, normalizes internal, personal, handle, and UUID workspace identifiers, requires `create_invoices` through `has_workspace_permission`, preserves the legacy query short-circuit for missing `userId`, `month`, or `groupIds`, validates requested student groups inside the workspace, reads month-scoped attendance and completed subscription invoice coverage with the server-owned service-role credential, returns the legacy attendance and latest paid invoice context shape, and preserves the legacy Unauthorized and Error fetching subscription invoice context bodies.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace_finance_subscription_invoice_context(
    ws_id="wsId",
    month="2026-06",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**month:** `typing.Optional[str]` — Month identifier used to build the attendance date range.
    
</dd>
</dl>

<dl>
<dd>

**group_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Repeated group IDs to validate and inspect for subscription context.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6612-L6651">workspace_upcoming_recurring_finance_transactions</a>(...) -> FinanceUpcomingRecurringTransactionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/finance/recurring-transactions/upcoming/route.ts GET. The Rust backend accepts finance/platform app-session tokens and CLI app-session tokens before falling back to a normal Supabase browser session or non-app-session Bearer token, normalizes internal, personal, handle, and UUID workspace identifiers, requires `view_transactions` through `has_workspace_permission`, preserves JavaScript `Number.parseInt(..., 10)` handling for `daysAhead` with a fallback of 30, calls `get_upcoming_recurring_transactions`, and preserves the legacy `{ upcomingTransactions }`, Unauthorized, and Failed to fetch upcoming recurring transactions bodies. This migrates only the upcoming transactions route; recurring transaction collection and detail mutations remain legacy-owned.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace_upcoming_recurring_finance_transactions(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**days_ahead:** `typing.Optional[int]` — Number of days ahead parsed with JavaScript Number.parseInt semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6653-L6683">workspace_settings_permission_flags</a>(...) -> WorkspaceSettingsPermissionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/settings/permissions/route.ts GET. The Rust backend accepts current-user satellite app sessions or revalidates a normal Supabase browser session with Supabase Auth, resolves personal and workspace handles, verifies workspace access, mirrors getPermissions-style role/default/creator/admin behavior, and returns the four shared settings permission flags.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace_settings_permission_flags(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6685-L6721">workspace_setting_permission_check</a>(...) -> WorkspacePermissionCheckResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/settings/permissions/check/route.ts GET. The Rust backend accepts current-user satellite app sessions or revalidates a normal Supabase browser session with Supabase Auth, ignores the legacy userId query parameter, resolves personal and workspace handles, verifies workspace access, and mirrors getPermissions-style role/default/creator/admin behavior before returning `{ hasPermission }`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace_setting_permission_check(
    ws_id="wsId",
    permission="permission",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**permission:** `str` — Workspace permission identifier to check.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6723-L6760">removed_direct_group_check_email_sender</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/user-groups/[groupId]/group-checks/[postId]/email/route.ts. Direct post email sending was removed; emails are sent by the system queue after approval.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.removed_direct_group_check_email_sender(
    ws_id="wsId",
    group_id="groupId",
    post_id="postId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**group_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**post_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6762-L6791">workspace_slides_collection_placeholder</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/slides/route.ts. Preserves the current placeholder contract while protected slide data access remains unimplemented.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace_slides_collection_placeholder(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6793-L6820">workspace_slides_create_placeholder</a>(...)</code></summary>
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

client.workspace_slides_create_placeholder(
    ws_id="wsId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6822-L6856">workspace_slide_update_placeholder</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Migrated replacement for apps/web/src/app/api/v1/workspaces/[wsId]/slides/[slideId]/route.ts. Preserves the current placeholder contract while protected slide data access remains unimplemented.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace_slide_update_placeholder(
    ws_id="wsId",
    slide_id="slideId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**slide_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6858-L6890">workspace_slide_delete_placeholder</a>(...)</code></summary>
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

client.workspace_slide_delete_placeholder(
    ws_id="wsId",
    slide_id="slideId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ws_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**slide_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L6892-L6913">backend_liveness_probe</a>()</code></summary>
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

client.backend_liveness_probe()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L6915-L6936">backend_readiness_probe</a>()</code></summary>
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

client.backend_readiness_probe()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L6938-L6964">tan_stack_migration_backend_status</a>() -> MigrationStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the Rust-owned status contract consumed by apps/tanstack-web. Requires the internal backend bearer token because the response discloses deployment and route-ownership metadata.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tan_stack_migration_backend_status()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L6966-L6992">checked_tan_stack_route_migration_manifest</a>() -> RouteMigrationManifest</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the checked route inventory from apps/tanstack-web/migration/route-manifest.json. Requires the internal backend bearer token because entries include legacy source file paths.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.checked_tan_stack_route_migration_manifest()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L6994-L7020">tan_stack_and_rust_cutover_gates</a>() -> MigrationCutoverGates</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns backend-owned cutover gates derived from the route migration manifest plus required external evidence placeholders. Requires the internal backend bearer token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tan_stack_and_rust_cutover_gates()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L7022-L7048">tan_stack_and_rust_route_ownership_progress</a>() -> MigrationProgress</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns migration progress grouped by target owner and route kind, with representative remaining legacy artifacts. Requires the internal backend bearer token because entries include legacy source file paths.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tan_stack_and_rust_route_ownership_progress()

```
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

