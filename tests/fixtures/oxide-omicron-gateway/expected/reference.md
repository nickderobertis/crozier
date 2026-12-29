# Reference
<details><summary><code>client.<a href="src/fern/client.py#L124-L148">ignition_list</a>() -> typing.List[SpIgnitionInfo]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retreive information for all SPs via the Ignition controller. This is lower latency and has fewer possible failure modes than querying the SP over the management network.
</dd>
</dl>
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

client.ignition_list()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L150-L183">ignition_get</a>(...) -> SpIgnitionInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retreive information for an SP via the Ignition controller. This is lower latency and has fewer possible failure modes than querying the SP over the management network.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.ignition_get(
    type=SpType.SLED,
    slot=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L185-L228">ignition_command</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint can be used to transition a target between A2 and A3 (via power-on / power-off) or reset it.

The management network traffic caused by requests to this endpoint is between this MGS instance and its local ignition controller, _not_ the SP targeted by the command.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType, IgnitionCommand

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.ignition_command(
    type=SpType.SLED,
    slot=1,
    command=IgnitionCommand.POWER_ON,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**command:** `IgnitionCommand` — Ignition command to perform on the targeted SP.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L230-L256">sp_all_ids</a>() -> typing.List[SpIdentifier]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

find and communicate with.

Note that unlike most MGS endpoints, this endpoint does not send any communication on the management network.
</dd>
</dl>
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

client.sp_all_ids()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L258-L282">sp_local_switch_id</a>() -> SpIdentifier</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Note that most MGS endpoints behave identically regardless of which scrimlet the MGS instance is running on; this one, however, is intentionally different. This endpoint is _probably_ only useful for clients communicating with MGS over localhost (i.e., other services in the switch zone) who need to know which sidecar they are connected to.
</dd>
</dl>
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

client.sp_local_switch_id()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L284-L308">recovery_host_phase2upload</a>(...) -> HostPhase2RecoveryImageId</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

host/SP control uart.

MGS caches this image in memory and is limited to a small, fixed number of images (potentially 1). Uploading a new image may evict the least-recently-requested image if our cache is already full.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.recovery_host_phase2upload(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L310-L339">sp_get</a>(...) -> SpState</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_get(
    type=SpType.SLED,
    slot=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L341-L374">sp_component_list</a>(...) -> SpComponentList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A component is a distinct entity under an SP's direct control. This lists all those components for a given SP.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_component_list(
    type=SpType.SLED,
    slot=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L376-L413">sp_component_get</a>(...) -> typing.List[SpComponentDetails]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This can be useful, for example, to poll the state of a component if another interface has changed the power state of a component or updated a component.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_component_get(
    type=SpType.SLED,
    slot=1,
    component="component",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**component:** `str` — ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L415-L454">sp_component_active_slot_get</a>(...) -> SpComponentFirmwareSlot</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Note that the meaning of "current" in "currently-active" may vary depending on the component: for example, it may mean "the actively-running slot" or "the slot that will become active the next time the component is booted".
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_component_active_slot_get(
    type=SpType.SLED,
    slot=1,
    component="component",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**component:** `str` — ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L456-L508">sp_component_active_slot_set</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Note that the meaning of "current" in "currently-active" may vary depending on the component: for example, it may mean "the actively-running slot" or "the slot that will become active the next time the component is booted".
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_component_active_slot_set(
    type=SpType.SLED,
    slot_=1,
    component="component",
    persist=True,
    slot=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**component:** `str` — ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.
    
</dd>
</dl>

<dl>
<dd>

**persist:** `bool` — Persist this choice of active slot.
    
</dd>
</dl>

<dl>
<dd>

**request:** `SpComponentFirmwareSlot` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L510-L559">sp_component_caboose_get</a>(...) -> SpComponentCaboose</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Not all components have a caboose.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_component_caboose_get(
    type=SpType.SLED,
    slot=1,
    component="component",
    firmware_slot=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**component:** `str` — ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.
    
</dd>
</dl>

<dl>
<dd>

**firmware_slot:** `int` — The firmware slot to for which we want to request caboose information.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L561-L598">sp_rot_cfpa_get</a>(...) -> RotCfpa</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint is only valid for the `rot` component.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_rot_cfpa_get(
    type=SpType.SLED,
    slot=1,
    component="component",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**component:** `str` — ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L600-L636">sp_component_clear_status</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

For components that maintain event counters (e.g., the sidecar `monorail`), this will reset the event counters to zero.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_component_clear_status(
    type=SpType.SLED,
    slot=1,
    component="component",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**component:** `str` — ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L638-L675">sp_rot_cmpa_get</a>(...) -> RotCmpa</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint is only valid for the `rot` component.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_rot_cmpa_get(
    type=SpType.SLED,
    slot=1,
    component="component",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**component:** `str` — ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L677-L728">sp_component_hash_firmware_get</a>(...) -> ComponentFirmwareHashStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint is only valid for the `host-boot-flash` component.

Computing the hash takes several seconds; this endpoint returns the current status. If the status is `HashNotStarted`, callers should start hashing using `sp_component_hash_firmware_start()`. If the status is `HashInProgress`, callers should wait a bit then call this endpoint again.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_component_hash_firmware_get(
    type=SpType.SLED,
    slot=1,
    component="component",
    firmware_slot=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**component:** `str` — ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.
    
</dd>
</dl>

<dl>
<dd>

**firmware_slot:** `int` — Firmware slot of the component.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L730-L780">sp_component_hash_firmware_start</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint is only valid for the `host-boot-flash` component.

Computing the hash takes several seconds; callers should poll for results using `sp_component_hash_firmware_get()`. In general they should call `sp_component_hash_firmware_get()` first anyway, as the hashes are cached in the SP and may already be ready.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_component_hash_firmware_start(
    type=SpType.SLED,
    slot=1,
    component="component",
    firmware_slot=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**component:** `str` — ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.
    
</dd>
</dl>

<dl>
<dd>

**firmware_slot:** `int` — Firmware slot of the component.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L782-L816">sp_component_reset</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_component_reset(
    type=SpType.SLED,
    slot=1,
    component="component",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**component:** `str` — ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L818-L855">sp_rot_boot_info</a>(...) -> RotState</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint is only valid for the `rot` component.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_rot_boot_info(
    type=SpType.SLED,
    slot=1,
    component="component",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**component:** `str` — ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L857-L895">sp_component_serial_console_attach</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

component's serial console.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_component_serial_console_attach(
    type=SpType.SLED,
    slot=1,
    component="component",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**component:** `str` — ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L897-L935">sp_component_serial_console_detach</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

serial console, if such a connection exists.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_component_serial_console_detach(
    type=SpType.SLED,
    slot=1,
    component="component",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**component:** `str` — ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L937-L984">sp_component_update</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a component of an SP according to its specific update mechanism. This interface is generic for all component types, but resolves to a mechanism specific to the given component type. This may fail for a variety of reasons including the update bundle being invalid or improperly specified or due to an error originating from the SP itself.

Note that not all components may be updated; components without known update mechanisms will return an error without any inspection of the update bundle.

Updating the SP itself is done via the component name `sp`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.sp_component_update(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**component:** `str` — ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.
    
</dd>
</dl>

<dl>
<dd>

**firmware_slot:** `int` — The update slot to apply this image to. Supply 0 if the component only has one update slot.
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` 

An identifier for this update.

This ID applies to this single instance of the API call; it is not an ID of `image` itself. Multiple API calls with the same `image` should use different IDs.
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L986-L1042">sp_component_update_abort</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Aborting an update to the SP itself is done via the component name `sp`.

On a successful return, the update corresponding to the given UUID will no longer be in progress (either aborted or applied).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_component_update_abort(
    type=SpType.SLED,
    slot=1,
    component="component",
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

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**component:** `str` — ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` 

The ID of the update to abort.

If the SP is currently receiving an update with this ID, it will be aborted.

If the SP is currently receiving an update with a different ID, the abort request will fail.

If the SP is not currently receiving any update, the request to abort should succeed but will not have actually done anything.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1044-L1081">sp_component_update_status</a>(...) -> SpUpdateStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Getting the status of an update to the SP itself is done via the component name `sp`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_component_update_status(
    type=SpType.SLED,
    slot=1,
    component="component",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**component:** `str` — ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1083-L1120">sp_component_vpd_get</a>(...) -> ComponentVpd</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Not all components have VPD. This endpoint will return an error if the requested component does not advertise the `HAS_VPD` DeviceCapability bit.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_component_vpd_get(
    type=SpType.SLED,
    slot=1,
    component="component",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**component:** `str` — ID for the component of the SP; this is the internal identifier used by the SP itself to identify its components.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1122-L1189">sp_ereports_ingest</a>(...) -> Ereports</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Query parameters provide the ENAs of the initial ereport in the returned tranche, the SP's restart ID that the control plane believes is current, and the (optional) last committed ENA.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_ereports_ingest(
    type=SpType.SLED,
    slot=1,
    limit=1,
    restart_id="restart_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `int` — Maximum number of ereports to return in this tranche.
    
</dd>
</dl>

<dl>
<dd>

**restart_id:** `EreporterRestartUuid` 

The restart ID of the reporter at which all other query parameters are valid.

If this value does not match the reporter's restart ID, the reporter's response will include the current generation, and will start at the earliest known ENA, rather than the provided `start_at` ENA.
    
</dd>
</dl>

<dl>
<dd>

**committed:** `typing.Optional[Ena]` 

The ENA of the last ereport committed to persistent storage from the requested reporter restart generation.

If the restart ID parameter matches the reporter's current restart ID, it is permitted to discard any ereports with ENAs up to and including this value. If the restart ID has changed from the provided one, the reporter will not discard data.
    
</dd>
</dl>

<dl>
<dd>

**start_at:** `typing.Optional[Ena]` — If present, the reporter should not include ENAs earlier than this one in its response, provided that the query's requested restart ID matches the current restart ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1191-L1224">sp_host_phase2progress_get</a>(...) -> HostPhase2Progress</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This method can be used as an indirect progress report for how far along a host is when it is booting via the MGS -> SP -> UART recovery path. This path is used to install the trampoline image containing installinator to recover a sled.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_host_phase2progress_get(
    type=SpType.SLED,
    slot=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1226-L1256">sp_host_phase2progress_delete</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_host_phase2progress_delete(
    type=SpType.SLED,
    slot=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1258-L1313">sp_installinator_image_id_set</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This value can be read by the host via IPCC; see the `ipcc` crate.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_installinator_image_id_set(
    type=SpType.SLED,
    slot=1,
    control_plane="control_plane",
    host_phase2="host_phase_2",
    update_id="update_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**control_plane:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**host_phase2:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**update_id:** `MupdateUuid` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1315-L1345">sp_installinator_image_id_delete</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_installinator_image_id_delete(
    type=SpType.SLED,
    slot=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1347-L1380">sp_power_state_get</a>(...) -> PowerState</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Note that if the sled is in A3, the SP is powered off and will not be able to respond; use the ignition control endpoints for those cases.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_power_state_get(
    type=SpType.SLED,
    slot=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1382-L1417">sp_power_state_set</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Note that if the sled is in A3, the SP is powered off and will not be able to respond; use the ignition control endpoints for those cases.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType, PowerState

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_power_state_set(
    type=SpType.SLED,
    slot=1,
    request=PowerState.A0,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `PowerState` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1419-L1456">sp_sensor_read_value</a>(...) -> SpSensorReading</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sensor IDs come from the host topo tree.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_sensor_read_value(
    type=SpType.SLED,
    slot=1,
    sensor_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**sensor_id:** `int` — ID for the sensor on the SP.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1458-L1491">sp_startup_options_get</a>(...) -> HostStartupOptions</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint will currently fail for any `SpType` other than `SpType::Sled`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_startup_options_get(
    type=SpType.SLED,
    slot=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1493-L1578">sp_startup_options_set</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint will currently fail for any `SpType` other than `SpType::Sled`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_startup_options_set(
    type=SpType.SLED,
    slot=1,
    boot_net=True,
    boot_ramdisk=True,
    bootrd=True,
    kbm=True,
    kmdb=True,
    kmdb_boot=True,
    phase2recovery_mode=True,
    prom=True,
    verbose=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `HostStartupOptions` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1580-L1611">sp_task_dump_count</a>(...) -> int</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_task_dump_count(
    type=SpType.SLED,
    slot=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L1613-L1648">sp_task_dump_get</a>(...) -> TaskDump</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SpType

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.sp_task_dump_get(
    type=SpType.SLED,
    slot=1,
    task_dump_index=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SpType` 
    
</dd>
</dl>

<dl>
<dd>

**slot:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**task_dump_index:** `int` — The index of the task dump to be read.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

