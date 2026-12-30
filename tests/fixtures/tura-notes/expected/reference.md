# Reference
<details><summary><code>client.<a href="src/fern/client.py#L132-L156">health</a>() -> Health</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Liveness only; no version or data.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.health()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L158-L182">openapi</a>() -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Authenticated OpenAPI contract.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.openapi()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L184-L208">workspaces</a>() -> Workspaces</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Only the credential workspace; no host filesystem paths.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workspaces()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L210-L256">list_notes</a>(...) -> ListNotesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requires read. Sorted authorized paths only. With detail=true, each note is listed with its size and ETag.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.list_notes(
    workspace="workspace",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[int]` — Offset in current authorized results. Follow next_cursor; concurrent edits can shift pages.
    
</dd>
</dl>

<dl>
<dd>

**detail:** `typing.Optional[bool]` — true lists {path, size, etag} per note (DetailedPage) so a client can compare content without reading every note. Refused on any other route.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L258-L315">create_note</a>(...) -> Note</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requires create. Exclusive creation; the parent directory must exist unless parents is true.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, CreateNoteRequestIfNoneMatch
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.create_note(
    workspace="workspace",
    if_none_match=CreateNoteRequestIfNoneMatch.ALL,
    path="path",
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

**workspace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `CreateNoteRequestIfNoneMatch` 
    
</dd>
</dl>

<dl>
<dd>

**path:** `str` — Workspace-relative Markdown path; slash-separated.
    
</dd>
</dl>

<dl>
<dd>

**text:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**parents:** `typing.Optional[bool]` — Create missing folders above the note, under the same scope, hidden-name and portable-name rules as the note.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L317-L349">read_note</a>(...) -> Note</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requires read. Unsupported encodings return read_only and an empty text.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.read_note(
    workspace="workspace",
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

**workspace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**path:** `str` — Workspace-relative Markdown path, including subfolders. Encode special characters; do not use note IDs.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L351-L401">update_note</a>(...) -> Write</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requires update. Preserves original BOM and line ending policy.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.update_note(
    workspace="workspace",
    path="path",
    if_match="If-Match",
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

**workspace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**path:** `str` — Workspace-relative Markdown path, including subfolders. Encode special characters; do not use note IDs.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Copy the exact quoted ETag returned by GET or the previous write. Weak tags, lists and * are not accepted. Append retries reuse the same ETag and text.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Text` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L403-L441">delete_note</a>(...) -> Deleted</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requires delete. Outcome explicitly distinguishes trash from permanent removal.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.delete_note(
    workspace="workspace",
    path="path",
    if_match="If-Match",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**path:** `str` — Workspace-relative Markdown path, including subfolders. Encode special characters; do not use note IDs.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Copy the exact quoted ETag returned by GET or the previous write. Weak tags, lists and * are not accepted. Append retries reuse the same ETag and text.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L443-L493">append_note</a>(...) -> Write</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requires update. Durable retry deduplication by note identity, revision and identical appended text.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.append_note(
    workspace="workspace",
    path="path",
    if_match="If-Match",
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

**workspace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**path:** `str` — Workspace-relative Markdown path, including subfolders. Encode special characters; do not use note IDs.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Copy the exact quoted ETag returned by GET or the previous write. Weak tags, lists and * are not accepted. Append retries reuse the same ETag and text.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Text` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L495-L543">move_note</a>(...) -> Moved</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requires move on both paths; never overwrites destination. Links are not rewritten. GET destination for its current ETag.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.move_note(
    workspace="workspace",
    if_match="If-Match",
    from_="from",
    to="to",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Copy the exact quoted ETag returned by GET or the previous write. Weak tags, lists and * are not accepted. Append retries reuse the same ETag and text.
    
</dd>
</dl>

<dl>
<dd>

**from:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**to:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L545-L591">search_notes</a>(...) -> Search</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requires search. Literal saved-content search within scope; does not search drafts.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.search_notes(
    workspace="workspace",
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

**workspace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**q:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[int]` — Offset in current authorized results. Follow next_cursor; concurrent edits can shift pages.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L593-L634">sync_revisions</a>(...) -> SyncPage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Read-only incremental metadata inventory, requiring Read. First use creates a private empty inbox UUID. Cursor counts append-log entries, including filtered entries; retain next_cursor even on an empty page. limit bounds scanned entries. Fetch bytes separately. Histories containing any out-of-scope or hidden path are omitted in full. No snapshot isolation, no application acknowledgment and no source files changed. Restart cursor at zero when repairing from an older server backup.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sync_revisions(
    workspace="workspace",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[int]` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L636-L714">publish_sync_revision</a>(...) -> PublishSyncRevisionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Store one revision and its exact bytes atomically. Requires Read plus Create for genesis/resurrection, Update for a live successor, Move for a changed path, Delete for a tombstone. Review writes remain under proposals, including parent paths. Parents must already exist or be retained in the optional bounded branches envelope. Imported history requires authorization for each edge and is accepted only with its explicit two-parent resolution; only the resolution advances the head. Head conflicts return 409; the device retains its conflicting revision locally. Exact retries of accepted publication UUIDs succeed without rewinding heads, including a pre-prune retry after the operator has compacted acknowledged branch payloads. Response acknowledges inbox storage only, never source application. Limits per workspace: 10,000 revisions, 32 MiB cumulative decoded content and 64 MiB serialized state. Pruning is an offline operator action, never an HTTP permission.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SyncRevision
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.publish_sync_revision(
    workspace_="workspace",
    workspace="workspace",
    expected=None,
    revision=SyncRevision(
        id="id",
        note="note",
        parents=[
            "parents"
        ],
        device="device",
        path="path",
        content=None,
    ),
    content_base64=None,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `SyncPublication` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L716-L744">sync_capacity</a>(...) -> SyncCapacity</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

How full this workspace's sync inbox is against the server's limits, requiring Read. Decoded content bytes and revisions, each with its ceiling. Nothing is purged automatically; a client should warn from 80% and not wait for the 507 that refuses a publication at 100%. Servers before 1.8.42 answer 404.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sync_capacity(
    workspace="workspace",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L746-L779">fetch_sync_revision</a>(...) -> SyncPublication</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetch original bytes for an authorized immutable revision. Requires Read and visibility of the note entire history. UUID knowledge never grants access.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.fetch_sync_revision(
    workspace="workspace",
    revision="revision",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**revision:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L781-L828">acknowledge_sync_application</a>(...) -> ApplicationAcknowledgment</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Report one durable historical device application receipt. Requires Read and visibility of the entire note history. Workspace UUID must match; device UUID must be non-nil and is bound to the first authenticated credential that acknowledges it. A different credential cannot reuse that device. Exact retries are idempotent; backward acknowledgments are refused. At most 1024 devices. No source writes, retention or pruning is authorized. Response echoes the validated request only after atomic persistence.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.acknowledge_sync_application(
    workspace_="workspace",
    workspace="workspace",
    device="device",
    revision="revision",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `ApplicationAcknowledgment` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L830-L860">sync_devices</a>(...) -> SyncDevicesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The sync devices of this workspace, requiring Devices (ADR-096): each device, the label of the credential that owns it, the application receipts it holds, whether that credential is revoked, and whether it is the caller's own. Servers before 1.8.66 answer 404.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sync_devices(
    workspace="workspace",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L862-L895">sync_device_revoke</a>(...) -> SyncDevice</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Revoke the credential that owns another sync device of this workspace, requiring Devices (ADR-096). The caller's own device is refused with 409; revoking an already revoked credential answers the same row. Nothing is deleted: the device's receipts stay until the operator retires it on the host. Audited as sync_device_revoke with the device as target.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sync_device_revoke(
    workspace="workspace",
    device="device",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**device:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

