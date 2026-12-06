# Reference
## snapshot
<details><summary><code>client.snapshot.<a href="src/fern/snapshot/client.py#L27-L49">get_snapshot</a>() -> SimSnapshot</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

One self-consistent projection of the entire published frame.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.snapshot.get_snapshot()

```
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

<details><summary><code>client.snapshot.<a href="src/fern/snapshot/client.py#L51-L71">get_time</a>() -> Time</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.snapshot.get_time()

```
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

## streams
<details><summary><code>client.streams.<a href="src/fern/streams/client.py#L27-L57">wait_for_time</a>(...) -> WaitForTimeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Blocks the request until the simulation's universal time (`ut`) reaches `until`, then
returns. Useful for "wake me at this burn time" without polling.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.streams.wait_for_time(
    until=1.1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**until:** `float` — Target universal sim time, seconds.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.streams.<a href="src/fern/streams/client.py#L59-L92">stream_vessel</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Server-Sent Events; one `data:` line per published frame carrying the compact stream record
(the HTTP twin of the 9p growing-log `stream` file). The stream pauses while the vessel is
absent and resumes when it reappears.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.streams.stream_vessel(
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

**id:** `str` — The stable vehicle id (or `active` for the controlled vessel, where accepted).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.streams.<a href="src/fern/streams/client.py#L94-L120">stream_events</a>() -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Server-Sent Events; one `data:` line per `SimEvent` (situation changes, staging, docking,
flameouts, battery depletion, …) as they occur. The MQTT twin is the non-retained
`gatos/events` topic.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.streams.stream_events()

```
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

## meta
<details><summary><code>client.meta.<a href="src/fern/meta/client.py#L26-L46">get_status</a>() -> Status</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.meta.get_status()

```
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

<details><summary><code>client.meta.<a href="src/fern/meta/client.py#L48-L70">get_open_api</a>() -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The running server serves its own OpenAPI 3.1 document here for codegen.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.meta.get_open_api()

```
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

## world
<details><summary><code>client.world.<a href="src/fern/world/client.py#L27-L47">get_system</a>() -> typing.Optional[SystemSnapshot]</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.world.get_system()

```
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

<details><summary><code>client.world.<a href="src/fern/world/client.py#L49-L69">list_bodies</a>() -> typing.List[BodySnapshot]</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.world.list_bodies()

```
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

<details><summary><code>client.world.<a href="src/fern/world/client.py#L71-L96">get_body</a>(...) -> BodySnapshot</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.world.get_body(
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

**id:** `str` — The celestial body id.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## vessels
<details><summary><code>client.vessels.<a href="src/fern/vessels/client.py#L27-L47">list_vessels</a>() -> typing.List[str]</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.vessels.list_vessels()

```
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

<details><summary><code>client.vessels.<a href="src/fern/vessels/client.py#L49-L74">get_vessel</a>(...) -> VesselSnapshot</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.vessels.get_vessel(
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

**id:** `str` — The stable vehicle id (or `active` for the controlled vessel, where accepted).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vessels.<a href="src/fern/vessels/client.py#L76-L107">get_vessel_telemetry</a>(...) -> VesselTelemetry</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The curated, short-key telemetry doc — frozen as the SDK surface and byte-identical to the
MQTT `gatos/vessels/{id}/telemetry` topic and the 9p `telemetry` file (minus the file's
trailing newline).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.vessels.get_vessel_telemetry(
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

**id:** `str` — The stable vehicle id (or `active` for the controlled vessel, where accepted).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## fields
<details><summary><code>client.fields.<a href="src/fern/fields/client.py#L27-L67">read_field</a>(...) -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the raw value of one field as `text/plain` (with a trailing newline, mirroring the
`/sim` file convention). With `?stream=1`, instead returns a `text/event-stream` that emits
the value whenever it changes.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.fields.read_field(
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

**path:** `str` 

The `/sim`-relative path of a single field, e.g. `time/ut`,
`vessels/by-id/{id}/altitude/radar`, or `vessels/active/ctl/throttle`. The `active` alias
resolves to the controlled vessel. May contain slashes.
    
</dd>
</dl>

<dl>
<dd>

**stream:** `typing.Optional[ReadFieldRequestStream]` — When `1`, return an SSE feed of the value on change instead of a single read.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.fields.<a href="src/fern/fields/client.py#L69-L100">write_field</a>(...) -> WriteFieldResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Writes one field — the `echo value > file` shape. Control and debug fields actuate
immediately; on failure the body's `write(2)`-equivalent errno is returned. Read-only fields
return `403 EACCES`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.fields.write_field(
    path="vessels/active/altitude/radar",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**path:** `str` 

The `/sim`-relative path of a single field, e.g. `time/ut`,
`vessels/by-id/{id}/altitude/radar`, or `vessels/active/ctl/throttle`. The `active` alias
resolves to the controlled vessel. May contain slashes.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## control
<details><summary><code>client.control.<a href="src/fern/control/client.py#L30-L100">submit_command</a>(...) -> SubmitCommandResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The single write endpoint for every action. The body is a `SimCommand`. The call is
synchronous: it submits the command to the game-thread queue and waits for the outcome
(subject to the configured command timeout). `debug.*` actions require the debug namespace to
be enabled in config, else `403 EACCES`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ActionKey
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.control.submit_command(
    vessel_id="Vessel-1",
    action=ActionKey.VESSEL_IGNITE,
    ordinal=-1,
    value=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vessel_id:** `str` — Target vehicle id. `vessel` is accepted as an alias key.
    
</dd>
</dl>

<dl>
<dd>

**action:** `ActionKey` 
    
</dd>
</dl>

<dl>
<dd>

**ordinal:** `typing.Optional[int]` — Module instance index, or `-1` for a vessel-level action.
    
</dd>
</dl>

<dl>
<dd>

**value:** `typing.Optional[float]` — Scalar argument — a `0`/`1` flag, a `0..1` fraction, an unbounded number, or a trigger token (conventionally `1`).
    
</dd>
</dl>

<dl>
<dd>

**values:** `typing.Optional[typing.List[float]]` — Vector argument (e.g. `attitude_target` quaternion `[x,y,z,w]`, `color` `[r,g,b]`, `teleport` `[x,y,z,vx,vy,vz]`, `impulse` `[x,y,z]`).
    
</dd>
</dl>

<dl>
<dd>

**token:** `typing.Optional[str]` — Symbolic-token argument (e.g. an `attitude_mode`/`attitude_frame` name, a `camera.focus`/`control_vessel` target id, the audio clip/channel target, or the `debug.impulse` frame keyword `cci`/`body` — omit for `cci`).
    
</dd>
</dl>

<dl>
<dd>

**aux:** `typing.Optional[str]` — Secondary symbolic argument — `audio.play` uses it for the caller-chosen channel `id=` (omit for an auto `#N` id); `debug.impulse` for the unit keyword `ns`/`dv` (omit for `ns`).
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.audio.<a href="src/fern/audio/client.py#L31-L56">list_audio_clips</a>() -> typing.List[ListAudioClipsResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The `/sim/audio/file/` store as JSON (requires `audio_enabled=true` — otherwise `404`).
`ready=false` marks a clip whose upload has not committed yet.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.audio.list_audio_clips()

```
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

<details><summary><code>client.audio.<a href="src/fern/audio/client.py#L58-L89">upload_audio_clip_post</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.audio.upload_audio_clip_post(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — The clip name (single component, ≤ 64 chars, `[A-Za-z0-9._-]`).
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**complete:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.audio.<a href="src/fern/audio/client.py#L91-L132">upload_audio_clip</a>(...) -> UploadAudioClipResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The one deliberately transport-specific route — the `/v1/fs` field write is UTF-8 text and
bodies cap at 1 MiB, so binary clip bytes get a raw-body route. A plain upload (no query)
replaces the clip and commits immediately. Files over the 1 MiB request cap upload in
chunks: every chunk passes `complete=0` except the last, and each chunk's `offset` must
equal the bytes sent so far (append-by-position; out-of-order → `400 EINVAL`). The commit
(`complete=1`, the default) mirrors the 9p clunk: only then does the clip become playable.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.audio.upload_audio_clip(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — The clip name (single component, ≤ 64 chars, `[A-Za-z0-9._-]`).
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Byte position of this chunk; `0` starts a fresh (truncated) upload.
    
</dd>
</dl>

<dl>
<dd>

**complete:** `typing.Optional[int]` — `0` keeps the upload open for more chunks; `1` (default) commits.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.audio.<a href="src/fern/audio/client.py#L134-L163">delete_audio_clip</a>(...) -> DeleteAudioClipResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The name frees immediately; channels already playing it finish naturally.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.audio.delete_audio_clip(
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

**name:** `str` — The clip name (single component, ≤ 64 chars, `[A-Za-z0-9._-]`).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## textures
<details><summary><code>client.textures.<a href="src/fern/textures/client.py#L31-L61">list_clutter_textures</a>() -> typing.List[ListClutterTexturesResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The `/sim/paint/textures/file/` store as JSON (requires `paint_textures_enabled=true` —
otherwise `404`). `kind` is the container sniffed from the magic bytes (`png`, `jpeg`,
`bmp`, `hdr`, `dds`, `ktx`, `ktx2`, or `unknown`); `ready=false` marks an upload that has
not committed yet. `/v1/paint/textures/files` is accepted as an alias.

This listing is also what sticker decals draw from: `/v1/fs/paint/stickers/place` and
`.../spray` name an image by the `name` column here.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.textures.list_clutter_textures()

```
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

<details><summary><code>client.textures.<a href="src/fern/textures/client.py#L63-L94">upload_clutter_texture_post</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.textures.upload_clutter_texture_post(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — The image name (single component, ≤ 64 chars, `[A-Za-z0-9._-]`).
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**complete:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.textures.<a href="src/fern/textures/client.py#L96-L143">upload_clutter_texture</a>(...) -> UploadClutterTextureResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The second deliberately transport-specific route, for the same reason as audio: the
`/v1/fs` field write is UTF-8 text and bodies cap at 1 MiB, so image bytes get a raw-body
route. Chunking works exactly as the audio route: every chunk passes `complete=0` except
the last, and each chunk's `offset` must equal the bytes sent so far (append-by-position;
out-of-order → `400 EINVAL`). The commit (`complete=1`, the default) mirrors the 9p clunk:
only then is the container sniffed and the image bindable.

**This route differs from `/audio/file/{name}` in one way.** A request whose
`Content-Length` exceeds the server's 1 MiB request cap is answered `413 EFBIG` up front —
the body is never read, so an oversized single-shot upload is refused instead of silently
committing an empty file. PNGs routinely exceed 1 MiB, so chunking is the normal path, not
the exception. `/v1/paint/textures/file/{name}` is accepted as an alias.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.textures.upload_clutter_texture(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — The image name (single component, ≤ 64 chars, `[A-Za-z0-9._-]`).
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Byte position of this chunk; `0` starts a fresh (truncated) upload.
    
</dd>
</dl>

<dl>
<dd>

**complete:** `typing.Optional[int]` — `0` keeps the upload open for more chunks; `1` (default) commits.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.textures.<a href="src/fern/textures/client.py#L145-L177">delete_clutter_texture</a>(...) -> DeleteClutterTextureResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The name frees immediately; any binding using it is unbound first, so the stock texture is
restored rather than left pointing at freed bytes. Sticker decals drawing this image go
**dormant** (`live=0`, `texture=missing` in `/v1/fs/paint/stickers/status`) rather than being
deleted, and come back if the same name is re-uploaded.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.textures.delete_clutter_texture(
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

**name:** `str` — The image name (single component, ≤ 64 chars, `[A-Za-z0-9._-]`).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

