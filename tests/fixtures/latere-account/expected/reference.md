# Reference
## agents
<details><summary><code>client.agents.<a href="src/fern/agents/client.py#L26-L67">apply_managed_agent</a>(...) -> AppliedAgent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Makes the caller's copy of the managed agent `id` exist in the context the token names and carry the live version, then answers it. The copy is an agent of the Agents API named `id`, which a product then starts sessions of with `POST /v1/agents/sessions` and `"agent": id`. A missing copy is created, and a copy the platform manages is brought to the live version; an agent of that name the caller made themselves is never changed. The platform applies the copy with the caller's own token, so the Agents API decides it as the caller. A session keeps the version it started with. In the caller's personal context the apply also gives the person, once, the Always on item Tidy memory, which tidies their memory at night in the time zone `Latere-Time-Zone` names; a person who deletes it is not given it again. The body is empty.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.agents.apply_managed_agent(
    id="id",
    latere_time_zone="Europe/Berlin",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The managed agent's id, which is also the copy's name, such as `latere-chat`.
    
</dd>
</dl>

<dl>
<dd>

**latere_time_zone:** `typing.Optional[str]` — The person's time zone, an IANA name such as `Europe/Berlin`, which the Always on items Latere gives them run in. Absent, or a name that is not one, is UTC. An item given in UTC because the call that gave it named no zone moves to the zone a later call names, unless the person changed it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## apps
<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L31-L60">get_app_access</a>(...) -> AppAccess</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The people the caller invited to the app, oldest first. An invite no one has accepted yet shows its address alone, in state `pending`; once a person signs in at the app with the invited address it is `active`, and names their account. `organization` is set on an organization's app, whose members always open it. `password` says when the app's password was set, and is null when it has none: a private app with a password also opens for anyone who types it, with no Latere account. `actions` are what the caller may do here: `set_password` is among them where the installation offers app passwords. Where it is absent no password can be set, and one that is set opens nothing until it is offered again; `password` still says it is there, and it can still be removed. `limits` are the bounds of the list and of a password. The list is answered only to those who may change the app's settings: its owner, or an organization's owners and admins. Who may open the app is its general access, set on the app itself: these people are let in when it is private, and anyone with its address when it is public or unlisted.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.get_app_access(
    app_id="app_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app_id:** `str` — An app's id, as the Apps API answers it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L62-L106">invite_to_app</a>(...) -> AppInvites</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds addresses to the app's list as viewers, who open the app at its address when it is private, and nothing else of it. A person is let in when they sign in at the app with the invited address, and from then on by their account, whatever address it holds later. Nothing is mailed: the caller sends the app's address to the people they invited. At most 20 addresses a call. The caller's own address and an address already on the list are skipped and listed in `skipped`; when every address is skipped the answer is 200. An app has at most 50 people with access, pending invites included, and a person makes at most 100 invites in 24 hours across their apps.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.apps import InviteToAppRequestRole

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.invite_to_app(
    app_id="app_id",
    emails=[
        "pilot@harbor.example"
    ],
    role=InviteToAppRequestRole.VIEWER,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app_id:** `str` — An app's id, as the Apps API answers it.
    
</dd>
</dl>

<dl>
<dd>

**emails:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**role:** `typing.Optional[InviteToAppRequestRole]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L108-L141">set_app_password</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the app's password, or replaces the one it has. While the app is private, anyone who opens its address and types the password opens the app and its previews, with no Latere account and no sign-in; its owner, an organization's members and the people invited still sign in. A password is `limits.min_password` to `limits.max_password` characters of the access read, 8 to 128, each Unicode code point counted and nothing trimmed, so spaces count. It is kept as a slow hash and is in no answer afterwards: the caller is the only one who holds it. Replacing a password ends every visit made with the old one within a minute. A password on an app that is public or unlisted opens nothing more, since anyone with the address opens such an app already. A private app that is made unlisted or public loses its password, however the change is made, and the visits made with it end within a minute. Offered where the access read's `actions` name `set_password`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.set_app_password(
    app_id="app_id",
    password="harbor-wall-at-low-tide",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app_id:** `str` — An app's id, as the Apps API answers it.
    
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

<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L143-L171">remove_app_password</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes the app's password at once: the app then opens only for its owner, an organization's members and the people invited, each signed in, and every visit made with the password ends within a minute. Removing a password that is not set is no error. A password is removed whether or not the installation still offers setting one.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.remove_app_password(
    app_id="app_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app_id:** `str` — An app's id, as the Apps API answers it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/fern/apps/client.py#L173-L207">revoke_app_access</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes the row at once: a pending invite stops matching, and a person already in is refused at their next visit, within a minute. Removing a row that is not there is no error.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.apps.revoke_app_access(
    app_id="app_id",
    access_id="access_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app_id:** `str` — An app's id, as the Apps API answers it.
    
</dd>
</dl>

<dl>
<dd>

**access_id:** `str` — A row's id, `inv_` and 26 characters, as the list answers it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## arrival
<details><summary><code>client.arrival.<a href="src/fern/arrival/client.py#L28-L66">record_arrival</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A product where a person signs in records the website that referred them and the page they first landed on, once. `source_host` is a host name and `landing_path` a path on the product, with no query and no fragment; a value of any other form is dropped, and either may be empty. The person's record is written only when they have none, so the first sign-in that carried a source is the one kept, and the answer is 204 whatever was kept. The platform shows it only when it was written within ten minutes of the account's creation. Only a person's own sign-in records an arrival: a hosted agent's, a service account's and a key's token are refused.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.arrival.record_arrival(
    landing_path="/blog/why-latere",
    source_host="news.ycombinator.com",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**landing_path:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**source_host:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## data
<details><summary><code>client.data.<a href="src/fern/data/client.py#L27-L51">read_data_places</a>() -> DataPlaces</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Where the installation keeps sessions and where it runs a session's machine, as its operator states them. Each is a country code and a place. A place the operator has not stated is left out, and a client then says it is not stated rather than deriving one.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data.read_data_places()

```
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

<details><summary><code>client.data.<a href="src/fern/data/client.py#L53-L85">read_model_data_terms</a>(...) -> ModelDataTerms</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The data terms of the models the request names, and the name a person reads for each and its price: whether a request to the model can be kept by a provider that serves it, and the providers that serve it with the countries each states. Name each model once with a `name` parameter, as a session's log names the model that ran a turn. The answer holds one entry per name, in the order asked, and no model the request did not name. A name the catalog does not hold is answered with the name alone, and a model whose terms have not been read yet with its names alone. A model served by several providers does not say which one answered a given request, and the terms are the ones listed today, not those of the day a turn ran.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data.read_model_data_terms()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — A model's name, `<vendor>/<model>`. Repeat the parameter for each model, at most 20.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## devices
<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L30-L54">list_devices</a>() -> ListDevicesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The caller's computers that are not removed, oldest first, each with what it reports while it is connected: whether it is online, when it was last heard from, its operating system and architecture, the folders it lets a session use and the network it allows. A computer is the caller's in every context, so the list is the same whichever context the token names. `limit` is how many computers one person may hold. A token minted from a key, or a hosted agent's, is refused `person_required`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.devices.list_devices()

```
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

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L56-L84">remove_device</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes one of the caller's computers for good: its keys are revoked, its connection is closed and its sessions' work there ends. Connecting the computer again makes a new one. A computer that is removed is not found.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.devices.remove_device(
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

**id:** `str` — A computer's id, `dev-` and 16 characters, as the list answers it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L86-L118">rename_device</a>(...) -> Device</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gives one of the caller's computers a new name, trimmed, of 1 to 64 characters. The body is `{"name": "..."}` and nothing else.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.devices.rename_device(
    id="id",
    name="Work laptop",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A computer's id, `dev-` and 16 characters, as the list answers it.
    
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

## effort
<details><summary><code>client.effort.<a href="src/fern/effort/client.py#L26-L50">list_effort_levels</a>() -> EffortLevels</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The three Effort levels, least effort first, as the caller would be answered on each now. A level is asked for by its routed name wherever a session's model is named: an agent's `spec.model.name`, or the `model.name` of a session's model change. `available` says whether a message sent on the level now would be routed for the caller; when it would not, `reason` is the refusal that message would get. `next` says what the next turn on an available level costs: nothing while the level runs a free model, and credit from the wallet of the caller's context otherwise. In a person's own context Quick runs its free models first and, when none can answer, its cheapest model with a price, charged to the caller's wallet like any other level, so its `next.charge` there is `none` while a free model would run and `credit` otherwise; that model is among its `models`. `models` lists the models the level may run for the caller, in its order of preference; a session runs one of them alone when its model is given the routed name `tier/<id>/<model>`, for example `tier/thorough/deepseek/deepseek-v4-flash`, which keeps the level's reasoning and free turns and is refused `model_tier_model_not_in_level` for a model the level does not list for the caller. The name a person reads for a model is the one `GET /v1/account/data/models` declares. `auto` is present while the installation offers Auto, the routed name `tier/auto`, which picks Quick or Thorough for each message that starts a turn. With `reads` `shape` it picks by length: Quick for a message under 600 characters with no file and no link after a turn that ran no tool, Thorough otherwise. With `reads` `message` it picks by what the message asks, and by length wherever that cannot be read in time. A message with a file or an image, any message after one in the same session, and a message after a turn that ran a tool run at least at Thorough. With `reads` `message`, so does a message that names a service the person connected, such as Gmail or GitHub, and a message that reads or acts on a connected service counts as Thorough work whether or not it names it. Auto never runs Sustained by itself: with `asks` holding `sustained`, a message that looks like a long task and says its client can ask (`askable: true` on the message) is refused `auto_asks_before_sustained` with `limits.suggest`, `tier/sustained`, and `limits.ask`, a token; the client runs it on Sustained by changing the session's model to `tier/sustained` and sending it again, or on Auto, at Thorough, by sending it again with `answers` set to the token. Any other such message runs at Thorough; a session moves down from Thorough only once it has been quiet for a few minutes, and a level that cannot run for the sender is passed over for the other. Each answer on Auto records the level it ran at: the session's model carries it as `route`, in the session and in `session.model_changed`. `tier/auto/<model>` is refused `model_tier_unknown`, since Auto names no model. The answer is computed for each call, counts no turn and posts no credit. Two calls a moment apart may differ. Members are only ever added to a level.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.effort.list_effort_levels()

```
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

## environments
<details><summary><code>client.environments.<a href="src/fern/environments/client.py#L26-L52">read_environments_context</a>() -> EnvironmentsContext</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The labels a workload or a Secret you create in Environments must carry in the context the token names, and the environment a manifest that names none runs in. Environments refuses a create without these labels, or with another account's, with `403` `forbidden`, so write `tenant.labels` into the `metadata.labels` of every manifest you create, beside labels of your own: `platform.latere.ai/tenant`, `platform.latere.ai/principal` and, in an organization's context, `platform.latere.ai/org`. They change with the context and with nothing else, so one read serves every create in that context. An update to an object keeps the labels it was created with. Any token for the audience reads them, a key narrowed to Environments included.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.environments.read_environments_context()

```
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

## memory
<details><summary><code>client.memory.<a href="src/fern/memory/client.py#L43-L67">list_memory</a>() -> MemoryList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

What Latere remembers about the caller, and their memory settings. `memories` holds every memory of the person's own scope, `you`, and of each of their projects, `project` with the project's id, without bodies; group them by `type` in the order of `limits.types`: Preferences, Profile, Topics, Areas and People. `projects` names the person's projects, for the Projects group. `more` is true when the folder holds more than one list reads, 2000 files. `limits` are the bounds a memory is held to and `import_prompt` the words a person runs in another assistant before an import, so no client restates either. Memory is kept for a person in their personal context; an organization's context is refused `memory_personal_only`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memory.list_memory()

```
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

<details><summary><code>client.memory.<a href="src/fern/memory/client.py#L69-L129">add_memory</a>(...) -> Memory</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Saves one memory as the person typed it, with `source` `you`, in their own scope or, with `scope` `project` and `project`, in one of their projects. `type` is preference when absent. `name` is made from the description's first words when absent, and `id` from the name, the first one free in the scope. The scope's list is rebuilt before the answer.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.memory import MemoryAddType

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memory.add_memory(
    description="Keep lists under five things.",
    type=MemoryAddType.PREFERENCE,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**description:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**body:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` — The project's id, with `scope` `project`.
    
</dd>
</dl>

<dl>
<dd>

**scope:** `typing.Optional[MemoryAddScope]` 
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[MemoryAddType]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.memory.<a href="src/fern/memory/client.py#L131-L154">forget_all_memory</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes every memory of the person and of their projects for good, with what the trash held of them. A client asks the person to confirm first. The settings stay as they are.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memory.forget_all_memory()

```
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

<details><summary><code>client.memory.<a href="src/fern/memory/client.py#L156-L180">export_memory</a>() -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A zip of every memory as Markdown files: `latere-memory/you/` and `latere-memory/projects/<project name>-<project id>/`, each with its `MEMORY.md` list and one file per memory, as Latere keeps them. A zip that stops before its end did not finish; ask again.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memory.export_memory()

```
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

<details><summary><code>client.memory.<a href="src/fern/memory/client.py#L182-L206">list_forgotten_memory</a>() -> MemoryForgottenList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

What conversations forgot in the last 30 days, newest first, each until `purges_at`. A memory the person deleted is gone for good and is not listed.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memory.list_forgotten_memory()

```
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

<details><summary><code>client.memory.<a href="src/fern/memory/client.py#L208-L252">restore_memory</a>(...) -> Memory</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Brings a forgotten memory back where it was, and answers it. A memory of the same id saved since is `409` `memory_taken`: rename or delete it first.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.memory import MemoryRefScope

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memory.restore_memory(
    id="trains",
    scope=MemoryRefScope.YOU,
)

```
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

**project:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**scope:** `typing.Optional[MemoryRefScope]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.memory.<a href="src/fern/memory/client.py#L254-L296">import_memory</a>(...) -> MemoryImported</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Saves what another assistant remembers, pasted as it answered `import_prompt`: one memory per line, `Group: what you remember`, where Group is Preference, Profile, Topic, Area, Person or Project; a group's label after the end of a sentence starts another memory, as a new line does, and a code block's fences are dropped. A line with no group is a topic, and a Project line a topic of the scope imported into. Each is saved with `source` `import`; a line the scope already holds is left out and counted in `skipped`. At most `limits.max_import_lines` lines are read.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memory.import_memory(
    text="Preference: Keep lists under five things.\nPerson: Mia is my sister.",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**text:** `str` — The other assistant's answer.
    
</dd>
</dl>

<dl>
<dd>

**project:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**scope:** `typing.Optional[MemoryImportScope]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.memory.<a href="src/fern/memory/client.py#L298-L333">read_project_memory</a>(...) -> Memory</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

One memory of a project the person holds, with its body and its `checksum`, which `ETag` carries too. Only that project's conversations read it.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memory.read_project_memory(
    project="project",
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

**project:** `str` — The id of the project whose memory it is, `prj_` and 26 characters.
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — A memory's id in its scope, its file name without `.md`: lower-case letters, digits and `-`, at most 64 characters, as the list answers it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.memory.<a href="src/fern/memory/client.py#L335-L379">delete_project_memory</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the memory for good, under `If-Match` when it is sent. Deleting a project deletes all of its memory.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memory.delete_project_memory(
    project="project",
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

**project:** `str` — The id of the project whose memory it is, `prj_` and 26 characters.
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — A memory's id in its scope, its file name without `.md`: lower-case letters, digits and `-`, at most 64 characters, as the list answers it.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — The checksum the memory had when you read it, quoted or bare. The change is refused `412` `memory_changed` when it has another.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.memory.<a href="src/fern/memory/client.py#L381-L456">update_project_memory</a>(...) -> Memory</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

As a change of a memory of the person's own scope; `scope` `you` moves it out of the project to the person, where every conversation reads it.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, MemoryChangeScope
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memory.update_project_memory(
    project_="project",
    id="id",
    scope=MemoryChangeScope.YOU,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project:** `str` — The id of the project whose memory it is, `prj_` and 26 characters.
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — A memory's id in its scope, its file name without `.md`: lower-case letters, digits and `-`, at most 64 characters, as the list answers it.
    
</dd>
</dl>

<dl>
<dd>

**request:** `MemoryChange` 
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — The checksum the memory had when you read it, quoted or bare. The change is refused `412` `memory_changed` when it has another.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.memory.<a href="src/fern/memory/client.py#L458-L502">update_memory_settings</a>(...) -> MemorySettingsChanged</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Turns Remember new things, Include sensitive topics and Search past chats on or off, and sets what happens to what tidying memory changes at night, `review`: `apply` to apply it and show the person, `ask` to hold it for their OK. A member left out stays as it is. With Remember new things off, conversations still use what is remembered and save nothing new, from their next save on. Sensitive topics are health conditions, religious beliefs, political opinions, sexual orientation, racial or ethnic origin, and union membership. Turning them off deletes, for good, every memory marked sensitive, and the answer says how many; a client asks the person to confirm first. With Search past chats on, a conversation can search and read the person's other conversations: in a project, only that project's, and outside one, only those in no project. Turning it off stops a conversation that is running from reading any more of them within a second.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memory.update_memory_settings(
    remember=False,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**chats:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**remember:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**review:** `typing.Optional[MemorySettingsChangeReview]` 
    
</dd>
</dl>

<dl>
<dd>

**sensitive:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.memory.<a href="src/fern/memory/client.py#L504-L533">read_memory</a>(...) -> Memory</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

One memory of the person's own scope, with its body and its `checksum`, which `ETag` carries too.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memory.read_memory(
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

**id:** `str` — A memory's id in its scope, its file name without `.md`: lower-case letters, digits and `-`, at most 64 characters, as the list answers it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.memory.<a href="src/fern/memory/client.py#L535-L568">delete_memory</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the memory for good, under `If-Match` when it is sent.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memory.delete_memory(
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

**id:** `str` — A memory's id in its scope, its file name without `.md`: lower-case letters, digits and `-`, at most 64 characters, as the list answers it.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — The checksum the memory had when you read it, quoted or bare. The change is refused `412` `memory_changed` when it has another.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.memory.<a href="src/fern/memory/client.py#L570-L639">update_memory</a>(...) -> Memory</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes a memory's name, description, type or body, or moves it to a project with `scope` `project` and `project`; a member left out stays as it is. Send `If-Match` with the checksum you read to refuse the change, `412` `memory_changed`, when the memory changed since. A move gives the memory the first free id in its new scope and deletes it where it was.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memory.update_memory(
    id="id",
    description="Keep lists under four things.",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A memory's id in its scope, its file name without `.md`: lower-case letters, digits and `-`, at most 64 characters, as the list answers it.
    
</dd>
</dl>

<dl>
<dd>

**request:** `MemoryChange` 
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `typing.Optional[str]` — The checksum the memory had when you read it, quoted or bare. The change is refused `412` `memory_changed` when it has another.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.memory.<a href="src/fern/memory/client.py#L641-L665">list_runs</a>() -> RunList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The runs of the caller's Always on items that change their memory, newest first, at most 50. Tidy memory runs at night, once for the person's own memory and once for each project with something new, and changes each scope's memory: it combines memories that say the same thing, settles ones that contradict each other, and removes ones that only recorded a finished task. `counts` are the memories each run added, updated and removed, applied or waiting, and how many wait for the person. A run under Ask me first, `review` `ask`, waits until the person applies or declines it; a change to a memory the person wrote waits under either mode. What still waits at `expires_at`, 7 days after the run ended, is declined. `state` is `running` until the run ends, then `applied`, `waiting`, `partly_applied`, `declined` or `undone`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memory.list_runs()

```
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

<details><summary><code>client.memory.<a href="src/fern/memory/client.py#L667-L696">get_run</a>(...) -> Run</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

One run with each memory it changed: `before` is the memory's file as it was and `after` as the run left it, each absent for a side there is none of, for a client to show the difference. `name` and `description` are the memory's after the change, or before it for one removed. `held` is `yours` for a change to a memory the person wrote, which waits for their OK whatever the review mode. A change's `state` is `applied`, `waiting`, `declined`, `changed_since` for one whose memory the person changed after the run read it, which was left as it is, or `undone`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memory.get_run(
    run="run",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**run:** `str` — A run's id, the id of the session it ran in, as the list answers it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.memory.<a href="src/fern/memory/client.py#L698-L737">apply_run</a>(...) -> Run</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The person's OK of the waiting changes `changes` names, every waiting one when it names none, a change to a memory they wrote included. A memory the person changed since the run read it is left as it is, its change `changed_since`. The scope's list is rebuilt before the answer.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memory.apply_run(
    run="run",
    changes=[
        "trains"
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

**run:** `str` — A run's id, the id of the session it ran in, as the list answers it.
    
</dd>
</dl>

<dl>
<dd>

**request:** `RunDecision` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.memory.<a href="src/fern/memory/client.py#L739-L777">decline_run</a>(...) -> Run</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The person's no to the waiting changes `changes` names, every waiting one when it names none. Nothing of the memory changes.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memory.decline_run(
    run="run",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**run:** `str` — A run's id, the id of the session it ran in, as the list answers it.
    
</dd>
</dl>

<dl>
<dd>

**request:** `RunDecision` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.memory.<a href="src/fern/memory/client.py#L779-L818">undo_run</a>(...) -> RunUndone</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Takes back the applied changes `changes` names, every applied one when it names none, from Storage's versions and trash: an added memory is removed, an updated one gets its text before the run back, and a removed one is restored. A memory the person changed after the run is left as it is and named in `moved_on`. The scope's list is rebuilt before the answer.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.memory.undo_run(
    run="run",
    changes=[
        "short-lists"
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

**run:** `str` — A run's id, the id of the session it ran in, as the list answers it.
    
</dd>
</dl>

<dl>
<dd>

**request:** `RunDecision` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## preferences
<details><summary><code>client.preferences.<a href="src/fern/preferences/client.py#L37-L61">read_preferences</a>() -> Preferences</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

What the caller set for themselves, and which sites a session's machine may reach in the context the token names. `network` is the context's: the person's own in their personal context, the organization's in an organization's, which its owners and admins set and every member reads (`editable` is false for a member). `modes` lists only the settings the context's plan allows, narrowest first; an organization is never offered `open`. `package_managers` are the registries the two wider settings reach. `profile` and `instructions` are the person's own in every context, and are given to the sessions they start in their personal context. `sharing` is the context's too: whether a person may make a read-only link to a conversation they started, which a person's context always allows and an organization's owners and admins turn on. `pins` are the sessions, apps and projects the person pinned in the token's context, each in the order they pinned them, and `bookmarks` the turns they marked in each session there; a pin or a bookmark of something deleted, or that the person no longer reads, is dropped as they are read. A deployment that keeps no record of sessions answers no `pins` and no `bookmarks`. A member not set reads as an empty string.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.preferences.read_preferences()

```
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

<details><summary><code>client.preferences.<a href="src/fern/preferences/client.py#L63-L126">update_preferences</a>(...) -> Preferences</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A JSON merge patch (RFC 7396) of the members a caller sets: `network.mode`, `sharing.mode`, `profile.call_me`, `profile.work`, `instructions.text` and `data.zero_retention`. `null` returns a member to its default, and a section set to `null` returns each of those members in it. Every value is checked before anything is written, so a patch is applied whole or refused whole, and the answer is the whole document as a read answers it. Sites, pins and bookmarks are not set here: a patch replaces an array whole, so two writers would drop each other's; add and remove them one at a time. The body is `application/merge-patch+json`; `application/json` is read the same way.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.preferences import PreferencesPatchNetwork, PreferencesPatchNetworkMode, PreferencesPatchProfile

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.preferences.update_preferences(
    network=PreferencesPatchNetwork(
        mode=PreferencesPatchNetworkMode.LISTED,
    ),
    profile=PreferencesPatchProfile(
        call_me="Mara",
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

**data:** `typing.Optional[PreferencesPatchData]` 
    
</dd>
</dl>

<dl>
<dd>

**instructions:** `typing.Optional[PreferencesPatchInstructions]` 
    
</dd>
</dl>

<dl>
<dd>

**network:** `typing.Optional[PreferencesPatchNetwork]` 
    
</dd>
</dl>

<dl>
<dd>

**profile:** `typing.Optional[PreferencesPatchProfile]` 
    
</dd>
</dl>

<dl>
<dd>

**sharing:** `typing.Optional[PreferencesPatchSharing]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.preferences.<a href="src/fern/preferences/client.py#L128-L163">bookmark_turn</a>(...) -> Bookmarks</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Marks the turn at `seq` of a session in the token's context, so a client shows it in the session's outline on every device. Marking a turn already marked changes nothing, so two clients mark without reading the bookmarks first. Only a session the caller reads in the token's context is marked. A session holds at most 50 bookmarks, and a context bookmarks turns in at most 100 sessions.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.preferences.bookmark_turn(
    session_id="session_id",
    seq=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**session_id:** `str` — A session's id, as the Agents API answers it: letters, digits, `_` and `-`, at most 128 characters.
    
</dd>
</dl>

<dl>
<dd>

**seq:** `int` — The sequence of a turn's first event in the session's log, a positive integer.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.preferences.<a href="src/fern/preferences/client.py#L165-L199">unbookmark_turn</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes the bookmark of the turn at `seq` of a session in the token's context. Removing one that is not there is no error.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.preferences.unbookmark_turn(
    session_id="session_id",
    seq=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**session_id:** `str` — A session's id, as the Agents API answers it: letters, digits, `_` and `-`, at most 128 characters.
    
</dd>
</dl>

<dl>
<dd>

**seq:** `int` — The sequence of a turn's first event in the session's log, a positive integer.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.preferences.<a href="src/fern/preferences/client.py#L201-L230">add_site</a>(...) -> Network</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a site to the context's list, which every session in the context reaches. Adding a site already there changes nothing, so a confirmation's Always allow and the settings may each add one without reading the list first. The context holds at most 200 sites. In an organization's context only its owners and admins add one.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.preferences.add_site(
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

**domain:** `str` — A site: an exact host name such as `example.com`, or one with a single leading `*.`, such as `*.example.com`, which covers every name under it and not the name itself. Letters are read lower-cased and one trailing dot is dropped. At most 253 bytes; no address, port, scheme, path or single label.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.preferences.<a href="src/fern/preferences/client.py#L232-L260">remove_site</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes a site from the context's list. Removing a site that is not there is no error. In an organization's context only its owners and admins remove one.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.preferences.remove_site(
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

**domain:** `str` — A site: an exact host name such as `example.com`, or one with a single leading `*.`, such as `*.example.com`, which covers every name under it and not the name itself. Letters are read lower-cased and one trailing dot is dropped. At most 253 bytes; no address, port, scheme, path or single label.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.preferences.<a href="src/fern/preferences/client.py#L262-L291">pin_app</a>(...) -> Pins</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Pins an app in the token's context, after the ones pinned before it. Only an app of the token's context that the caller can open is pinned: the person's own in their personal context, the organization's in an organization's. Pinning an app already pinned changes nothing. A context holds at most 20 pinned apps.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.preferences.pin_app(
    app_id="app_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app_id:** `str` — An app's id, as the Apps API answers it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.preferences.<a href="src/fern/preferences/client.py#L293-L321">unpin_app</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Unpins an app in the token's context. Unpinning an app that is not pinned is no error.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.preferences.unpin_app(
    app_id="app_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app_id:** `str` — An app's id, as the Apps API answers it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.preferences.<a href="src/fern/preferences/client.py#L323-L352">pin_project</a>(...) -> Pins</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Pins a project in the token's context, after the ones pinned before it. Only a project the caller reads in the token's context is pinned. Pinning a project already pinned changes nothing. A context holds at most 20 pinned projects.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.preferences.pin_project(
    project_id="project_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `str` — A project's id, `prj_` and 26 characters, as the create and the list answer it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.preferences.<a href="src/fern/preferences/client.py#L354-L382">unpin_project</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Unpins a project in the token's context. Unpinning a project that is not pinned is no error.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.preferences.unpin_project(
    project_id="project_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `str` — A project's id, `prj_` and 26 characters, as the create and the list answer it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.preferences.<a href="src/fern/preferences/client.py#L384-L413">pin_session</a>(...) -> Pins</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Pins a session in the token's context, after the ones pinned before it, so a client lists it at the top. Pinning a session already pinned changes nothing, so two clients pin without reading the pins first. Only a session the caller reads in the token's context is pinned. A context holds at most 20 pins.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.preferences.pin_session(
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

**session_id:** `str` — A session's id, as the Agents API answers it: letters, digits, `_` and `-`, at most 128 characters.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.preferences.<a href="src/fern/preferences/client.py#L415-L443">unpin_session</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Unpins a session in the token's context. Unpinning a session that is not pinned is no error.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.preferences.unpin_session(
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

**session_id:** `str` — A session's id, as the Agents API answers it: letters, digits, `_` and `-`, at most 128 characters.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## projects
<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L30-L70">list_projects</a>(...) -> ListProjectsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The projects of the context the token names, the one worked in most recently first: a conversation started in a project, and any change of it, moves it to the top. Every member of an organization lists the organization's projects. With `app`, only the projects that hold that app, the ones a client offers when a person starts a conversation from an app's page.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.projects.list_projects()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app:** `typing.Optional[str]` — An app's id: only the projects that hold it.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The most projects a page holds, 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The `next_cursor` of the page before.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L72-L118">create_project</a>(...) -> Project</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Makes a project in the context the token names: the person's own in their personal context, the organization's in an organization's, where every member creates one. A project groups conversations, which name it when they start, and holds apps, whose source each conversation in it works on. `name` is one line of 1 to 100 characters, and need not be unique. `instructions` are what every conversation started in the project reads, at most 8192 bytes. `apps` are up to 5 app ids, each an app of the same context the caller can open, held in the order given. A context holds at most 100 projects.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.projects.create_project(
    apps=[
        "5c1e7a2b-3d4f-4a6b-8c9d-0e1f2a3b4c5d"
    ],
    instructions="Keep the site static. Use the harbor\'s own data when it is newer.",
    name="Tide tables",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — One line; surrounding spaces are trimmed.
    
</dd>
</dl>

<dl>
<dd>

**apps:** `typing.Optional[typing.List[str]]` — App ids, held in this order.
    
</dd>
</dl>

<dl>
<dd>

**instructions:** `typing.Optional[str]` — At most 8192 bytes.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L120-L149">read_project</a>(...) -> Project</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

One project of the context the token names. `apps` are the apps it holds, in the order they were added, with each one's address and name now. `actions` is what the caller may do with it now, so a client offers nothing that would be refused: in an organization, the project's creator and the organization's owners and admins change and delete it, and every other member reads it and starts conversations in it.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.projects.read_project(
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

**id:** `str` — A project's id, `prj_` and 26 characters, as the create and the list answer it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L151-L179">delete_project</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the project. Its apps stay as they are, and so do its conversations, which then list without a project; their agents no longer reach the project's apps. A pin of the project is dropped when the pins are next read.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.projects.delete_project(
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

**id:** `str` — A project's id, `prj_` and 26 characters, as the create and the list answer it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L181-L224">update_project</a>(...) -> Project</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes any of `name` and `instructions`, each by the create's rule, and leaves the rest. A conversation already started keeps the instructions it started with; the next one reads the new ones.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.projects.update_project(
    id="id",
    name="Tide tables, 2027",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A project's id, `prj_` and 26 characters, as the create and the list answer it.
    
</dd>
</dl>

<dl>
<dd>

**instructions:** `typing.Optional[str]` 
    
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

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L226-L261">add_project_app</a>(...) -> Project</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds an app, after the ones added before. The app must be one of the project's context that the caller can open: the person's own app in a personal project, the organization's in an organization's. An app may be in several projects, and a project holds at most 5. Adding an app the project holds already changes nothing. Every conversation started in the project afterwards begins with the app's source checked out at what the app serves now.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.projects.add_project_app(
    id="id",
    app_id="app_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A project's id, `prj_` and 26 characters, as the create and the list answer it.
    
</dd>
</dl>

<dl>
<dd>

**app_id:** `str` — An app's id, as the Apps API answers it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L263-L297">remove_project_app</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes an app from the project; the app itself stays as it is. A conversation started in the project no longer pushes to it. Removing an app the project does not hold is no error.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.projects.remove_project_app(
    id="id",
    app_id="app_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A project's id, `prj_` and 26 characters, as the create and the list answer it.
    
</dd>
</dl>

<dl>
<dd>

**app_id:** `str` — An app's id, as the Apps API answers it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## shares
<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L31-L77">list_shares</a>(...) -> ListSharesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The caller's links in the context the token names, newest first, each with its link, the session's title at the last event the link shows, the session's last event now, and its state. A link is `suspended` while its read is refused, with `reason`: `sharing_off` while the context does not allow sharing, `audience_narrowed` while its setting no longer admits the link's audience, `session_unreachable` when the session was deleted. A suspended link works again once the reason is gone; delete it to stop it for good. An organization's owner or admin reads every link of the organization's sessions with `all=true`. A key's token lists the links of the sessions its grants cover `topos:session.read` on, and no others.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.list_shares()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**session_id:** `typing.Optional[str]` — The links of one session alone.
    
</dd>
</dl>

<dl>
<dd>

**all:** `typing.Optional[bool]` — `true` lists every link of the organization's sessions, for its owners and admins.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The most links a page holds, 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The `next_cursor` of the page before.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L79-L107">create_share</a>(...) -> Share</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Makes a read-only link to a session the caller started, in the context the token names, up to its last finished turn: the session's last event while it is idle or ended, and the turn before while it runs. Anyone holding the link reads that part of the conversation, signed out, and never what follows; moving the link to a later turn is an update. A reader sees the messages, the answers, a summary of each step, the pictures an answer showed and the files it linked, each of which the reader can download, and never the person's own images or files, a command or its output, the contents of any other file or the sharer's name. A person's context always shares; an organization's shares once its owners and admins turn sharing on. A person makes at most 30 links an hour and holds at most 1,000. A key's token shares a session its grants cover `topos:session.read` on. The body names `session_id` and nothing else.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.create_share(
    session_id="ses_01M34G2JF01B91B8399CD1G6YP",
)

```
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

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L109-L137">delete_share</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the link, so it stops working for everyone at once. Its creator deletes it, and an organization's owner or admin deletes any link of the organization's sessions. Deleting a link that is not there is no error.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.delete_share(
    share_id="share_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**share_id:** `str` — A link's id, `shr_` and 26 characters, as the create and the list answer it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L139-L175">update_share</a>(...) -> Share</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Moves the link to the session's last finished turn now, so its readers see what followed. The link itself does not change. Only its creator moves it, while it is not suspended. The body is `{"up_to": "latest"}`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.shares import UpdateShareRequestUpTo

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.update_share(
    share_id="share_id",
    up_to=UpdateShareRequestUpTo.LATEST,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**share_id:** `str` — A link's id, `shr_` and 26 characters, as the create and the list answer it.
    
</dd>
</dl>

<dl>
<dd>

**up_to:** `UpdateShareRequestUpTo` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## storage
<details><summary><code>client.storage.<a href="src/fern/storage/client.py#L26-L50">read_reserved_folders</a>() -> ReservedFolders</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The folders the platform keeps at the top of every space of Storage, in the order a client shows them. Each is the folder `files/<name>` of a space, with `name` compared without regard to the case of its letters. Anyone who reads the space opens, downloads and shares what is inside one, and nobody renames, writes or deletes there: Storage refuses such a change with `403` and the reason `reserved_folder` in the detail of its answer. `children` says what a folder directly inside is named after: `session` for a conversation's id, `project` for a project's, and `scope` for memory, whose folders are `you` and `projects`. `readers` says who reads inside one of those: `space` for everyone who reads the rest of the space, and `session` for the people who read that conversation, its starter and the owners and admins of the organization it runs in. A member of an organization who is neither is never listed a `session` folder by Storage, so a client shows them the conversations they read and opens each folder by its own path. `versions` and `trash` say whether a file inside keeps earlier versions and whether a delete inside can be undone. The answer names no space and no person and is the same for every caller. Any token for the audience reads it, a key narrowed to Storage included.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.storage.read_reserved_folders()

```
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

## triggers
<details><summary><code>client.triggers.<a href="src/fern/triggers/client.py#L28-L54">list_trigger_inbound</a>() -> ListTriggerInboundResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Whether a trigger can be started by email on this installation, and the caller's triggers that have a link or an address. A link is listed without its secret, which is answered once, when it is issued. An address is listed whole, since a person forwards to it again. A key's token lists the triggers its grants cover `topos:trigger.update` on. The personal context only, where every trigger is applied.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.triggers.list_trigger_inbound()

```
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

<details><summary><code>client.triggers.<a href="src/fern/triggers/client.py#L56-L87">issue_trigger_address</a>(...) -> IssueTriggerAddressResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gives the caller's trigger its own email address, replacing the one it had, which stops working. The trigger fires on events of product `mail` and verb `received`. A message sent or forwarded to the address starts the trigger with its sender as the event's `actor`, and `payload.from`, `payload.subject`, `payload.text`, the message without its quoted reply, at most 16 KiB, and `payload.attachments`: the first 5 files by name, type and size, and a text file's first 2 KiB. An address starts at most 30 runs a day.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.triggers.issue_trigger_address(
    trigger_id="trigger_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**trigger_id:** `str` — A trigger's id, `trg_` and the rest, as the Agents API answers it in the trigger's `status.id`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.triggers.<a href="src/fern/triggers/client.py#L89-L119">remove_trigger_address</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Turns the trigger's address off, so mail to it starts nothing. Turning off an address that is not there is no error.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.triggers.remove_trigger_address(
    trigger_id="trigger_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**trigger_id:** `str` — A trigger's id, `trg_` and the rest, as the Agents API answers it in the trigger's `status.id`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.triggers.<a href="src/fern/triggers/client.py#L121-L152">issue_trigger_hook</a>(...) -> IssueTriggerHookResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gives the caller's trigger its own link, replacing the one it had, which stops working. The trigger fires on events of product `webhook` and verb `received`. The link is answered here alone: the platform keeps a hash of its secret. A `POST` to the link, signed out, starts the trigger with what was sent: JSON, text or a form of at most 16 KiB, as the event's `payload.body`, and its type as `payload.content_type`. An `Idempotency-Key` on the post is the event's id, so a retry starts one run. A link starts at most 10 runs a minute and answers `429` past that; it answers `202` once the trigger took the post, `404` for a link that is not there, `409` for a paused trigger, `413` past the size, `415` for another type, and `503` when the run could not start, to be sent again.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.triggers.issue_trigger_hook(
    trigger_id="trigger_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**trigger_id:** `str` — A trigger's id, `trg_` and the rest, as the Agents API answers it in the trigger's `status.id`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.triggers.<a href="src/fern/triggers/client.py#L154-L182">remove_trigger_hook</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Turns the trigger's link off, so a post to it starts nothing. Turning off a link that is not there is no error.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.triggers.remove_trigger_hook(
    trigger_id="trigger_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**trigger_id:** `str` — A trigger's id, `trg_` and the rest, as the Agents API answers it in the trigger's `status.id`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## wallet
<details><summary><code>client.wallet.<a href="src/fern/wallet/client.py#L32-L56">read_wallet</a>() -> Wallet</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The wallet of the caller's context, which every turn priced above zero is charged to: its state, the credit left, whether it has ever held bought credit, the person's next recurring grant, and what adding credit takes where the caller may add it, or, for an organization that pays after it spends, when its monthly limit opens again. A member of an organization reads the state alone, and that date. The read posts no recurring grant.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.wallet.read_wallet()

```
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

<details><summary><code>client.wallet.<a href="src/fern/wallet/client.py#L58-L104">start_checkout</a>(...) -> Checkout</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Opens a payment page for credit in the wallet of the caller's context and answers its address, which the product sends the person to. The person's own wallet in the personal context; an organization's, which its owners and admins add to, in an organization's. The amount is rounded down to whole cents and is at least the wallet read's `top_up.min_micro`; what it adds is fixed when the page opens, under the spread in force then. The page returns the person to `success_url` once they paid and to `cancel_url` when they leave without paying, each an address of a Latere product. The credit arrives once the payment processor confirms the payment, usually within a minute of the return, and each payment adds credit once. A page left unpaid adds nothing, and two requests open two pages.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.wallet.start_checkout(
    amount_micro=10000000,
    cancel_url="https://chat.latere.ai/",
    success_url="https://chat.latere.ai/?credit=added",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**amount_micro:** `int` — What the person pays, in micro-USD.
    
</dd>
</dl>

<dl>
<dd>

**cancel_url:** `str` — Where the payment page sends the person when they leave without paying, on the origin of a Latere product.
    
</dd>
</dl>

<dl>
<dd>

**success_url:** `str` — Where the payment page sends the person once they paid: an absolute address on the origin of a Latere product.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.wallet.<a href="src/fern/wallet/client.py#L106-L135">read_forecast</a>(...) -> Forecast</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

What the caller will have spent by the end of the calendar month in their time zone, and whether their credit lasts that long. Their own conversations are expected to cost their average a day over the last 28 days, and each trigger of theirs is simulated run by run to the month's end: a schedule at its fire times, a trigger on events at its runs a day over the last 28 days, a follow-up at its time, each run at the mean cost of its latest five. A run is skipped where the trigger's weekly allowance is at or past over the 7 days before it, and where the proactive pool is spent then, the pool being today's share of the credit left at that moment and the week's proactive spend; with no credit left, nothing priced runs. A follow-up in a conversation the person started is billed as their own spending, so it is counted in their half (`half` is `person_led`); one in a conversation another trigger started is inside that trigger's month (`counted_in`). For every day ahead, `expected_proactive_micro` is the expected cost of the items whose `half` is `proactive` and that name no `counted_in`, so those items' months and `unlisted_proactive_micro` add up to the proactive half. The pause of every trigger at once is not applied. The days are the zone's; each hour of spending is counted on the day its start falls on there. The personal context only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.wallet.read_forecast()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tz:** `typing.Optional[str]` — The IANA time zone the month is read in, such as `Europe/Berlin`: the zone the person's schedules run in. UTC when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.wallet.<a href="src/fern/wallet/client.py#L137-L166">read_spend</a>(...) -> Spend</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The caller's spending by day, and where their share for proactive work stands. Proactive work is what runs with nobody watching, counted here by session: what a session a trigger's firing started spends is proactive, and what a session the person started spends is theirs, a turn a wake begins in it included. Each entry of `days` is a UTC day, oldest first and today last, in micro-USD. A share of the person's credit goes to proactive work: `share_bps` is a fifth until the person has spent for 28 days, and then moves once a week halfway toward one less the part of their credit they spent themselves over the last 28 days, between a twentieth and a half. `pool_micro` is that share of `spendable_micro` and `proactive_week_micro`, what proactive work spent in the last 7 days, so what it spent does not shrink its own pool. Once the week's proactive spend reaches the pool, a trigger's firing and a wake start nothing (`proactive_share_spent`) until the oldest spend leaves the 7 days, and a trigger an agent proposes names a weekly allowance no larger than the pool. Spending reaches this read a few minutes after the turn that spent it. Reading it may move the share, when its week is due. The personal context only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.wallet.read_spend()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**days:** `typing.Optional[int]` — How many UTC days to answer, today's included: 1 to 90, 28 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

