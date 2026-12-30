# Reference
## Robot
<details><summary><code>client.robot.<a href="src/fern/robot/client.py#L30-L56">get_robot_supported_capabilities</a>() -> typing.List[str]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.robot.get_robot_supported_capabilities()

```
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

<details><summary><code>client.robot.<a href="src/fern/robot/client.py#L58-L82">get_robot_info</a>() -> GetApiV2RobotResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.robot.get_robot_info()

```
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

<details><summary><code>client.robot.<a href="src/fern/robot/client.py#L84-L112">get_robot_specific_properties</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.robot.get_robot_specific_properties()

```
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

<details><summary><code>client.robot.<a href="src/fern/robot/client.py#L114-L143">get_robot_state</a>() -> GetApiV2RobotStateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the robot state.

Note! If the map is available, trying this out on Swagger will likely **use lots of RAM and hang your
browser tab.**
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.robot.get_robot_state()

```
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

<details><summary><code>client.robot.<a href="src/fern/robot/client.py#L145-L171">get_robot_state_attributes</a>() -> typing.List[GetApiV2RobotStateAttributesResponseItem]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.robot.get_robot_state_attributes()

```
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

<details><summary><code>client.robot.<a href="src/fern/robot/client.py#L173-L204">get_robot_map</a>() -> GetApiV2RobotStateMapResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the robot map.

Note! If the map is available, trying this out on Swagger will likely **use lots of RAM and hang your
browser tab.**
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.robot.get_robot_map()

```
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

<details><summary><code>client.robot.<a href="src/fern/robot/client.py#L206-L238">get_robot_state_sse_events</a>() -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the robot state.

Note! This endpoint provides SSE events. Swagger does not support it.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.robot.get_robot_state_sse_events()

```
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

<details><summary><code>client.robot.<a href="src/fern/robot/client.py#L240-L272">get_robot_state_attributes_sse_events</a>() -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the robot state attributes.

Note! This endpoint provides SSE events. Swagger does not support it.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.robot.get_robot_state_attributes_sse_events()

```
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

<details><summary><code>client.robot.<a href="src/fern/robot/client.py#L274-L306">get_robot_map_sse_events</a>() -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the robot map

Note! This endpoint provides SSE events. Swagger does not support it.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.robot.get_robot_map_sse_events()

```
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

## Mqtt
<details><summary><code>client.mqtt.<a href="src/fern/mqtt/client.py#L27-L53">get_mqtt_controller_status</a>() -> GetApiV2MqttStatusResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.mqtt.get_mqtt_controller_status()

```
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

<details><summary><code>client.mqtt.<a href="src/fern/mqtt/client.py#L55-L83">get_mqtt_properties_such_as_the_default_config_values</a>() -> GetApiV2MqttPropertiesResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.mqtt.get_mqtt_properties_such_as_the_default_config_values()

```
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

## NetworkAdvertisement
<details><summary><code>client.network_advertisement.<a href="src/fern/network_advertisement/client.py#L30-L56">get_network_advertisement_manager_configuration</a>() -> GetApiV2NetworkadvertisementConfigResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.network_advertisement.get_network_advertisement_manager_configuration()

```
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

<details><summary><code>client.network_advertisement.<a href="src/fern/network_advertisement/client.py#L58-L89">update_network_advertisement_manager_configuration</a>(...)</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.network_advertisement.update_network_advertisement_manager_configuration(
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

<details><summary><code>client.network_advertisement.<a href="src/fern/network_advertisement/client.py#L91-L117">get_network_advertisement_properties</a>() -> GetApiV2NetworkadvertisementPropertiesResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.network_advertisement.get_network_advertisement_properties()

```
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

## Ntp
<details><summary><code>client.ntp.<a href="src/fern/ntp/client.py#L30-L56">get_ntp_client_status</a>() -> GetApiV2NtpclientStatusResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.ntp.get_ntp_client_status()

```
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

<details><summary><code>client.ntp.<a href="src/fern/ntp/client.py#L58-L84">get_ntp_client_configuration</a>() -> GetApiV2NtpclientConfigResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.ntp.get_ntp_client_configuration()

```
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

<details><summary><code>client.ntp.<a href="src/fern/ntp/client.py#L86-L144">update_ntp_client_configuration</a>(...)</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.ntp.update_ntp_client_configuration(
    enabled=True,
    server="ntp_host_or_ip",
    port=123,
    interval=7200000,
    timeout=10000,
)

```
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

**server:** `str` — Can be either an IP or a Domain Name
    
</dd>
</dl>

<dl>
<dd>

**port:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**interval:** `float` — NTP Sync Interval in Milliseconds
    
</dd>
</dl>

<dl>
<dd>

**timeout:** `float` — NTP Sync Timeout in Milliseconds
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.system.<a href="src/fern/system/client.py#L26-L54">information_about_the_underlying_host_valetudo_is_running_on</a>() -> GetApiV2SystemRuntimeInfoResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.system.information_about_the_underlying_host_valetudo_is_running_on()

```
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

## Timers
<details><summary><code>client.timers.<a href="src/fern/timers/client.py#L35-L61">get_all_timers</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.timers.get_all_timers()

```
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

<details><summary><code>client.timers.<a href="src/fern/timers/client.py#L63-L141">add_new_timer</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.timers import PostApiV2TimersRequestAction, PostApiV2TimersRequestActionType

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.timers.add_new_timer(
    enabled=True,
    dow=[
        1
    ],
    hour=9,
    minute=0,
    action=PostApiV2TimersRequestAction(
        type=PostApiV2TimersRequestActionType.FULL_CLEANUP,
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

**enabled:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**dow:** `typing.List[float]` 

Day of Week
Sunday = 0, Monday = 1, ... Saturday = 6
    
</dd>
</dl>

<dl>
<dd>

**hour:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**minute:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**action:** `PostApiV2TimersRequestAction` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**label:** `typing.Optional[str]` — An optional user-defined label for the timer
    
</dd>
</dl>

<dl>
<dd>

**pre_actions:** `typing.Optional[typing.List[PostApiV2TimersRequestPreActionsItem]]` — Actions to run before the main action (e.g. set fan speed to x)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.timers.<a href="src/fern/timers/client.py#L143-L174">get_timer_by_id</a>(...) -> GetApiV2TimersIdResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.timers.get_timer_by_id(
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

**id:** `str` — Timer UUID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.timers.<a href="src/fern/timers/client.py#L176-L255">edit_existing_timer_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.timers import PutApiV2TimersIdRequestAction

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.timers.edit_existing_timer_by_id(
    id_path_param="id",
    enabled=True,
    dow=[
        1.1
    ],
    hour=1.1,
    minute=1.1,
    action=PutApiV2TimersIdRequestAction(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id_path_param:** `str` — Timer UUID
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**dow:** `typing.List[float]` 

Day of Week
Sunday = 0, Monday = 1, ... Saturday = 6
    
</dd>
</dl>

<dl>
<dd>

**hour:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**minute:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**action:** `PutApiV2TimersIdRequestAction` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**label:** `typing.Optional[str]` — An optional user-defined label for the timer
    
</dd>
</dl>

<dl>
<dd>

**pre_actions:** `typing.Optional[typing.List[PutApiV2TimersIdRequestPreActionsItem]]` — Actions to run before the main action (e.g. set fan speed to x)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.timers.<a href="src/fern/timers/client.py#L257-L285">delete_timer_by_id</a>(...)</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.timers.delete_timer_by_id(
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

**id:** `str` — Timer UUID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.timers.<a href="src/fern/timers/client.py#L287-L325">execute_an_action_on_an_existing_timer</a>(...)</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.timers.execute_an_action_on_an_existing_timer(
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

**id:** `str` — Timer UUID
    
</dd>
</dl>

<dl>
<dd>

**action:** `typing.Optional[PutApiV2TimersIdActionRequestAction]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.timers.<a href="src/fern/timers/client.py#L327-L353">get_various_timer_related_properties</a>() -> GetApiV2TimersPropertiesResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.timers.get_various_timer_related_properties()

```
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

## Updater
<details><summary><code>client.updater.<a href="src/fern/updater/client.py#L32-L58">get_updater_state</a>() -> GetApiV2UpdaterStateResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.updater.get_updater_state()

```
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

<details><summary><code>client.updater.<a href="src/fern/updater/client.py#L60-L94">request_and_execute_an_update_of_valetudo</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Please do keep in mind that this is a potentially dangerous operation.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.updater.request_and_execute_an_update_of_valetudo()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**action:** `typing.Optional[PutApiV2UpdaterRequestAction]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.updater.<a href="src/fern/updater/client.py#L96-L122">get_updater_configuration</a>() -> GetApiV2UpdaterConfigResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.updater.get_updater_configuration()

```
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

<details><summary><code>client.updater.<a href="src/fern/updater/client.py#L124-L160">update_updater_configuration</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.updater import PutApiV2UpdaterConfigRequestUpdateProvider

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.updater.update_updater_configuration(
    update_provider=PutApiV2UpdaterConfigRequestUpdateProvider.GITHUB,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**update_provider:** `typing.Optional[PutApiV2UpdaterConfigRequestUpdateProvider]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ValetudoEvents
<details><summary><code>client.valetudo_events.<a href="src/fern/valetudo_events/client.py#L29-L55">get_all_valetudo_events_that_are_currently_stored</a>() -> typing.List[typing.Dict[str, typing.Any]]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.valetudo_events.get_all_valetudo_events_that_are_currently_stored()

```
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

<details><summary><code>client.valetudo_events.<a href="src/fern/valetudo_events/client.py#L57-L88">get_valetudo_event_by_id</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.valetudo_events.get_valetudo_event_by_id(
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

**id:** `str` — ValetudoEvent ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.valetudo_events.<a href="src/fern/valetudo_events/client.py#L90-L129">interact_with_a_valetudo_event</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.valetudo_events.interact_with_a_valetudo_event(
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

**id:** `str` — ValetudoEvent ID
    
</dd>
</dl>

<dl>
<dd>

**interaction:** `typing.Optional[PutApiV2EventsIdInteractRequestInteraction]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Valetudo
<details><summary><code>client.valetudo.<a href="src/fern/valetudo/client.py#L53-L79">get_basic_valetudo_info</a>() -> GetApiV2ValetudoResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.valetudo.get_basic_valetudo_info()

```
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

<details><summary><code>client.valetudo.<a href="src/fern/valetudo/client.py#L81-L116">interact_with_valetudo</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.valetudo import PutApiV2ValetudoActionRequestAction

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.valetudo.interact_with_valetudo(
    action=PutApiV2ValetudoActionRequestAction.DISMISS_WELCOME_DIALOG,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**action:** `typing.Optional[PutApiV2ValetudoActionRequestAction]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.valetudo.<a href="src/fern/valetudo/client.py#L118-L144">get_valetudo_version</a>() -> GetApiV2ValetudoVersionResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.valetudo.get_valetudo_version()

```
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

<details><summary><code>client.valetudo.<a href="src/fern/valetudo/client.py#L146-L170">get_full_log</a>() -> str</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.valetudo.get_full_log()

```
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

<details><summary><code>client.valetudo.<a href="src/fern/valetudo/client.py#L172-L205">get_new_log_lines_sse_events</a>() -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve new log lines.

Note! This endpoint provides SSE events. Swagger does not support it.
Note! This endpoint provides raw text, do not try to decode it as JSON.
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.valetudo.get_new_log_lines_sse_events()

```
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

<details><summary><code>client.valetudo.<a href="src/fern/valetudo/client.py#L207-L233">get_log_level</a>() -> GetApiV2ValetudoLogLevelResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.valetudo.get_log_level()

```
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

<details><summary><code>client.valetudo.<a href="src/fern/valetudo/client.py#L235-L267">set_log_level</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Log level retrieved from GET presets
</dd>
</dl>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.valetudo.set_log_level()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**level:** `typing.Optional[PutApiV2ValetudoLogLevelRequestLevel]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.valetudo.<a href="src/fern/valetudo/client.py#L269-L295">get_mqtt_configuration</a>() -> GetApiV2ValetudoConfigInterfacesMqttResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.valetudo.get_mqtt_configuration()

```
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

<details><summary><code>client.valetudo.<a href="src/fern/valetudo/client.py#L297-L380">update_mqtt_configuration</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.valetudo import PutApiV2ValetudoConfigInterfacesMqttRequestConnection, PutApiV2ValetudoConfigInterfacesMqttRequestIdentity, PutApiV2ValetudoConfigInterfacesMqttRequestCustomizations, PutApiV2ValetudoConfigInterfacesMqttRequestInterfaces, PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomie, PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomeassistant

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.valetudo.update_mqtt_configuration(
    enabled=True,
    connection=PutApiV2ValetudoConfigInterfacesMqttRequestConnection(
        host="host",
        port=1,
    ),
    identity=PutApiV2ValetudoConfigInterfacesMqttRequestIdentity(),
    customizations=PutApiV2ValetudoConfigInterfacesMqttRequestCustomizations(),
    interfaces=PutApiV2ValetudoConfigInterfacesMqttRequestInterfaces(
        homie=PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomie(
            enabled=True,
            add_icbinv_map_property=True,
            clean_attributes_on_shutdown=True,
        ),
        homeassistant=PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomeassistant(
            enabled=True,
            clean_autoconf_on_shutdown=True,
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

**enabled:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**connection:** `PutApiV2ValetudoConfigInterfacesMqttRequestConnection` 
    
</dd>
</dl>

<dl>
<dd>

**identity:** `PutApiV2ValetudoConfigInterfacesMqttRequestIdentity` 
    
</dd>
</dl>

<dl>
<dd>

**customizations:** `PutApiV2ValetudoConfigInterfacesMqttRequestCustomizations` 
    
</dd>
</dl>

<dl>
<dd>

**interfaces:** `PutApiV2ValetudoConfigInterfacesMqttRequestInterfaces` 
    
</dd>
</dl>

<dl>
<dd>

**optional_exposed_capabilities:** `typing.Optional[typing.List[PutApiV2ValetudoConfigInterfacesMqttRequestOptionalExposedCapabilitiesItem]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.valetudo.<a href="src/fern/valetudo/client.py#L382-L408">get_http_basic_auth_configuration</a>() -> GetApiV2ValetudoConfigInterfacesHttpAuthBasicResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.valetudo.get_http_basic_auth_configuration()

```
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

<details><summary><code>client.valetudo.<a href="src/fern/valetudo/client.py#L410-L447">update_http_basic_auth_configuration</a>(...)</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.valetudo.update_http_basic_auth_configuration(
    enabled=True,
    username="username",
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

**enabled:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**username:** `str` 
    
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

<details><summary><code>client.valetudo.<a href="src/fern/valetudo/client.py#L449-L475">get_valetudo_customizations</a>() -> GetApiV2ValetudoConfigCustomizationsResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.valetudo.get_valetudo_customizations()

```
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

<details><summary><code>client.valetudo.<a href="src/fern/valetudo/client.py#L477-L507">update_valetudo_customizations</a>(...)</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.valetudo.update_valetudo_customizations()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**friendly_name:** `typing.Optional[str]` — An optional user-defined friendly name for the Valetudo instance
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.valetudo.<a href="src/fern/valetudo/client.py#L509-L535">list_available_api_endpoints</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.valetudo.list_available_api_endpoints()

```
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

## BasicControlCapability
<details><summary><code>client.basic_control_capability.<a href="src/fern/basic_control_capability/client.py#L31-L75">basic_robot_control</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Allowed actions:

- `start`
- `stop`
- `pause`
- `home`
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.basic_control_capability import PutApiV2RobotCapabilitiesBasicControlCapabilityRequestAction

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.basic_control_capability.basic_robot_control(
    action=PutApiV2RobotCapabilitiesBasicControlCapabilityRequestAction.START,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**action:** `typing.Optional[PutApiV2RobotCapabilitiesBasicControlCapabilityRequestAction]` — Robot action to perform
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.basic_control_capability.<a href="src/fern/basic_control_capability/client.py#L77-L103">get_various_capability_related_properties</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.basic_control_capability.get_various_capability_related_properties()

```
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

## CombinedVirtualRestrictionsCapability
<details><summary><code>client.combined_virtual_restrictions_capability.<a href="src/fern/combined_virtual_restrictions_capability/client.py#L40-L66">get_virtual_restrictions</a>() -> GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.combined_virtual_restrictions_capability.get_virtual_restrictions()

```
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

<details><summary><code>client.combined_virtual_restrictions_capability.<a href="src/fern/combined_virtual_restrictions_capability/client.py#L68-L180">set_virtual_restrictions</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.combined_virtual_restrictions_capability import PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItem, PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPoints, PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPa, PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPb, PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItem, PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemType, PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPoints, PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPa, PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPb, PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPc, PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPd

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.combined_virtual_restrictions_capability.set_virtual_restrictions(
    virtual_walls=[
        PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItem(
            points=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPoints(
                p_a=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPa(
                    x=3390,
                    y=3330,
                ),
                p_b=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPb(
                    x=3538,
                    y=3478,
                ),
            ),
        )
    ],
    restricted_zones=[
        PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItem(
            type=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemType.REGULAR,
            points=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPoints(
                p_a=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPa(
                    x=3175,
                    y=2670,
                ),
                p_b=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPb(
                    x=3350,
                    y=2670,
                ),
                p_c=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPc(
                    x=3350,
                    y=2925,
                ),
                p_d=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPd(
                    x=3175,
                    y=2925,
                ),
            ),
        ),
        PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItem(
            type=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemType.MOP,
            points=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPoints(
                p_a=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPa(
                    x=3140,
                    y=3415,
                ),
                p_b=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPb(
                    x=3290,
                    y=3415,
                ),
                p_c=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPc(
                    x=3290,
                    y=3565,
                ),
                p_d=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPd(
                    x=3140,
                    y=3565,
                ),
            ),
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

**virtual_walls:** `typing.Optional[typing.List[PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItem]]` 
    
</dd>
</dl>

<dl>
<dd>

**restricted_zones:** `typing.Optional[typing.List[PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItem]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.combined_virtual_restrictions_capability.<a href="src/fern/combined_virtual_restrictions_capability/client.py#L182-L208">get_various_capability_related_properties</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.combined_virtual_restrictions_capability.get_various_capability_related_properties()

```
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

## ConsumableMonitoringCapability
<details><summary><code>client.consumable_monitoring_capability.<a href="src/fern/consumable_monitoring_capability/client.py#L37-L63">get_consumables_status</a>() -> typing.List[GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityResponseItem]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.consumable_monitoring_capability.get_consumables_status()

```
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

<details><summary><code>client.consumable_monitoring_capability.<a href="src/fern/consumable_monitoring_capability/client.py#L65-L106">reset_consumable</a>(...)</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.consumable_monitoring_capability.reset_consumable(
    type="type",
    sub_type="sub_type",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `str` — Consumable type
    
</dd>
</dl>

<dl>
<dd>

**sub_type:** `str` — Consumable sub-type
    
</dd>
</dl>

<dl>
<dd>

**action:** `typing.Optional[PutApiV2RobotCapabilitiesConsumableMonitoringCapabilityTypeSubTypeRequestAction]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.consumable_monitoring_capability.<a href="src/fern/consumable_monitoring_capability/client.py#L108-L134">get_various_capability_related_properties</a>() -> GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityPropertiesResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.consumable_monitoring_capability.get_various_capability_related_properties()

```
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

## DoNotDisturbCapability
<details><summary><code>client.do_not_disturb_capability.<a href="src/fern/do_not_disturb_capability/client.py#L37-L63">get_do_not_disturb_configuration</a>() -> GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.do_not_disturb_capability.get_do_not_disturb_configuration()

```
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

<details><summary><code>client.do_not_disturb_capability.<a href="src/fern/do_not_disturb_capability/client.py#L65-L122">set_do_not_disturb_configuration</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.do_not_disturb_capability import PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestStart, PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestEnd

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.do_not_disturb_capability.set_do_not_disturb_configuration(
    enabled=True,
    start=PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestStart(
        hour=22,
        minute=0,
    ),
    end=PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestEnd(
        hour=8,
        minute=0,
    ),
    meta_data={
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

**enabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**start:** `typing.Optional[PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestStart]` 
    
</dd>
</dl>

<dl>
<dd>

**end:** `typing.Optional[PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestEnd]` 
    
</dd>
</dl>

<dl>
<dd>

**meta_data:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.do_not_disturb_capability.<a href="src/fern/do_not_disturb_capability/client.py#L124-L150">get_various_capability_related_properties</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.do_not_disturb_capability.get_various_capability_related_properties()

```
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

## LocateCapability
<details><summary><code>client.locate_capability.<a href="src/fern/locate_capability/client.py#L31-L61">locate_robot</a>(...)</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.locate_capability.locate_robot()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**action:** `typing.Optional[PutApiV2RobotCapabilitiesLocateCapabilityRequestAction]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.locate_capability.<a href="src/fern/locate_capability/client.py#L63-L89">get_various_capability_related_properties</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.locate_capability.get_various_capability_related_properties()

```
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

## ManualControlCapability
<details><summary><code>client.manual_control_capability.<a href="src/fern/manual_control_capability/client.py#L40-L66">get_manual_control_status</a>() -> GetApiV2RobotCapabilitiesManualControlCapabilityResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.manual_control_capability.get_manual_control_status()

```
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

<details><summary><code>client.manual_control_capability.<a href="src/fern/manual_control_capability/client.py#L68-L119">control_robot</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

To perform manual control you must enable manual control mode by sending `action: "enable"` (and then
`disable` when you're done).

Once in manual control mode you can send movement commands.

The amount of time taken to perform each movement and the exact movement types depend on the robot
implementation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.manual_control_capability import PutApiV2RobotCapabilitiesManualControlCapabilityRequestAction

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.manual_control_capability.control_robot(
    action=PutApiV2RobotCapabilitiesManualControlCapabilityRequestAction.ENABLE,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**action:** `typing.Optional[PutApiV2RobotCapabilitiesManualControlCapabilityRequestAction]` 
    
</dd>
</dl>

<dl>
<dd>

**movement_command:** `typing.Optional[PutApiV2RobotCapabilitiesManualControlCapabilityRequestMovementCommand]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.manual_control_capability.<a href="src/fern/manual_control_capability/client.py#L121-L147">get_various_capability_related_properties</a>() -> GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.manual_control_capability.get_various_capability_related_properties()

```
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

## MapResetCapability
<details><summary><code>client.map_reset_capability.<a href="src/fern/map_reset_capability/client.py#L31-L61">reset_map</a>(...)</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.map_reset_capability.reset_map()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**action:** `typing.Optional[PutApiV2RobotCapabilitiesMapResetCapabilityRequestAction]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.map_reset_capability.<a href="src/fern/map_reset_capability/client.py#L63-L89">get_various_capability_related_properties</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.map_reset_capability.get_various_capability_related_properties()

```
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

## MapSegmentationCapability
<details><summary><code>client.map_segmentation_capability.<a href="src/fern/map_segmentation_capability/client.py#L37-L63">get_available_map_segments</a>() -> typing.List[GetApiV2RobotCapabilitiesMapSegmentationCapabilityResponseItem]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.map_segmentation_capability.get_available_map_segments()

```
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

<details><summary><code>client.map_segmentation_capability.<a href="src/fern/map_segmentation_capability/client.py#L65-L120">clean_map_segments</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.map_segmentation_capability import PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.map_segmentation_capability.clean_map_segments(
    action=PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction.START_SEGMENT_ACTION,
    segment_ids=[
        "3",
        "2",
        "1"
    ],
    iterations=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**segment_ids:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**action:** `typing.Optional[PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction]` 
    
</dd>
</dl>

<dl>
<dd>

**iterations:** `typing.Optional[float]` — The iteration value applies to all specified Segment IDs. Defaults to 1.
    
</dd>
</dl>

<dl>
<dd>

**custom_order:** `typing.Optional[bool]` — Whether or not Segments should be cleaned in order of ID appearance in the Array. Defaults to false. (Needs firmware support)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.map_segmentation_capability.<a href="src/fern/map_segmentation_capability/client.py#L122-L148">get_various_capability_related_properties</a>() -> GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.map_segmentation_capability.get_various_capability_related_properties()

```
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

## MapSegmentEditCapability
<details><summary><code>client.map_segment_edit_capability.<a href="src/fern/map_segment_edit_capability/client.py#L31-L79">edit_map_segments</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.map_segment_edit_capability import PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest_SplitSegment, PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPa, PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPb

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.map_segment_edit_capability.edit_map_segments(
    request=PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest_SplitSegment(
        segment_id="1",
        p_a=PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPa(
            x=3305,
            y=2905,
        ),
        p_b=PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPb(
            x=3305,
            y=3050,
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

**request:** `PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.map_segment_edit_capability.<a href="src/fern/map_segment_edit_capability/client.py#L81-L107">get_various_capability_related_properties</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.map_segment_edit_capability.get_various_capability_related_properties()

```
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

## MapSegmentRenameCapability
<details><summary><code>client.map_segment_rename_capability.<a href="src/fern/map_segment_rename_capability/client.py#L31-L69">rename_map_segment</a>(...)</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.map_segment_rename_capability.rename_map_segment()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**action:** `typing.Optional[PutApiV2RobotCapabilitiesMapSegmentRenameCapabilityRequestAction]` 
    
</dd>
</dl>

<dl>
<dd>

**segment_id:** `typing.Optional[str]` 
    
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

<details><summary><code>client.map_segment_rename_capability.<a href="src/fern/map_segment_rename_capability/client.py#L71-L97">get_various_capability_related_properties</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.map_segment_rename_capability.get_various_capability_related_properties()

```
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

## FanSpeedControlCapability
<details><summary><code>client.fan_speed_control_capability.<a href="src/fern/fan_speed_control_capability/client.py#L28-L52">get_available_presets</a>() -> typing.List[str]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.fan_speed_control_capability.get_available_presets()

```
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

<details><summary><code>client.fan_speed_control_capability.<a href="src/fern/fan_speed_control_capability/client.py#L54-L84">set_preset_value</a>(...)</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.fan_speed_control_capability.set_preset_value(
    name="medium",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[str]` — Preset name retrieved from the same capability
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.fan_speed_control_capability.<a href="src/fern/fan_speed_control_capability/client.py#L86-L112">get_various_capability_related_properties</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.fan_speed_control_capability.get_various_capability_related_properties()

```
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

## WaterUsageControlCapability
<details><summary><code>client.water_usage_control_capability.<a href="src/fern/water_usage_control_capability/client.py#L28-L52">get_available_presets</a>() -> typing.List[str]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.water_usage_control_capability.get_available_presets()

```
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

<details><summary><code>client.water_usage_control_capability.<a href="src/fern/water_usage_control_capability/client.py#L54-L84">set_preset_value</a>(...)</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.water_usage_control_capability.set_preset_value(
    name="medium",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[str]` — Preset name retrieved from the same capability
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.water_usage_control_capability.<a href="src/fern/water_usage_control_capability/client.py#L86-L112">get_various_capability_related_properties</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.water_usage_control_capability.get_various_capability_related_properties()

```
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

## OperationModeControlCapability
<details><summary><code>client.operation_mode_control_capability.<a href="src/fern/operation_mode_control_capability/client.py#L28-L52">get_available_presets</a>() -> typing.List[str]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.operation_mode_control_capability.get_available_presets()

```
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

<details><summary><code>client.operation_mode_control_capability.<a href="src/fern/operation_mode_control_capability/client.py#L54-L84">set_preset_value</a>(...)</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.operation_mode_control_capability.set_preset_value(
    name="mop",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[str]` — Preset name retrieved from the same capability
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.operation_mode_control_capability.<a href="src/fern/operation_mode_control_capability/client.py#L86-L112">get_various_capability_related_properties</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.operation_mode_control_capability.get_various_capability_related_properties()

```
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

## QuirksCapability
<details><summary><code>client.quirks_capability.<a href="src/fern/quirks_capability/client.py#L31-L57">get_quirks</a>() -> GetApiV2RobotCapabilitiesQuirksCapabilityResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.quirks_capability.get_quirks()

```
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

<details><summary><code>client.quirks_capability.<a href="src/fern/quirks_capability/client.py#L59-L89">set_quirk_values</a>(...)</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.quirks_capability.set_quirk_values(
    id="id",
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**value:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.quirks_capability.<a href="src/fern/quirks_capability/client.py#L91-L117">get_various_capability_related_properties</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.quirks_capability.get_various_capability_related_properties()

```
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

## CarpetModeControlCapability
<details><summary><code>client.carpet_mode_control_capability.<a href="src/fern/carpet_mode_control_capability/client.py#L34-L60">get_carpet_mode_settings</a>() -> GetApiV2RobotCapabilitiesCarpetModeControlCapabilityResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.carpet_mode_control_capability.get_carpet_mode_settings()

```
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

<details><summary><code>client.carpet_mode_control_capability.<a href="src/fern/carpet_mode_control_capability/client.py#L62-L92">set_carpet_mode_settings</a>(...)</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.carpet_mode_control_capability.set_carpet_mode_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**action:** `typing.Optional[PutApiV2RobotCapabilitiesCarpetModeControlCapabilityRequestAction]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.carpet_mode_control_capability.<a href="src/fern/carpet_mode_control_capability/client.py#L94-L120">get_various_capability_related_properties</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.carpet_mode_control_capability.get_various_capability_related_properties()

```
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

## PersistentMapControlCapability
<details><summary><code>client.persistent_map_control_capability.<a href="src/fern/persistent_map_control_capability/client.py#L34-L60">get_persistent_map_setting</a>() -> GetApiV2RobotCapabilitiesPersistentMapControlCapabilityResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.persistent_map_control_capability.get_persistent_map_setting()

```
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

<details><summary><code>client.persistent_map_control_capability.<a href="src/fern/persistent_map_control_capability/client.py#L62-L92">set_persistent_map_setting</a>(...)</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.persistent_map_control_capability.set_persistent_map_setting()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**action:** `typing.Optional[PutApiV2RobotCapabilitiesPersistentMapControlCapabilityRequestAction]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.persistent_map_control_capability.<a href="src/fern/persistent_map_control_capability/client.py#L94-L120">get_various_capability_related_properties</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.persistent_map_control_capability.get_various_capability_related_properties()

```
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

## SpeakerTestCapability
<details><summary><code>client.speaker_test_capability.<a href="src/fern/speaker_test_capability/client.py#L31-L61">test_speaker</a>(...)</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.speaker_test_capability.test_speaker()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**action:** `typing.Optional[PutApiV2RobotCapabilitiesSpeakerTestCapabilityRequestAction]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.speaker_test_capability.<a href="src/fern/speaker_test_capability/client.py#L63-L89">get_various_capability_related_properties</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.speaker_test_capability.get_various_capability_related_properties()

```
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

## SpeakerVolumeControlCapability
<details><summary><code>client.speaker_volume_control_capability.<a href="src/fern/speaker_volume_control_capability/client.py#L34-L60">get_speaker_volume</a>() -> GetApiV2RobotCapabilitiesSpeakerVolumeControlCapabilityResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.speaker_volume_control_capability.get_speaker_volume()

```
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

<details><summary><code>client.speaker_volume_control_capability.<a href="src/fern/speaker_volume_control_capability/client.py#L62-L96">set_speaker_volume</a>(...)</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.speaker_volume_control_capability.set_speaker_volume()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**action:** `typing.Optional[PutApiV2RobotCapabilitiesSpeakerVolumeControlCapabilityRequestAction]` 
    
</dd>
</dl>

<dl>
<dd>

**value:** `typing.Optional[float]` — Percentage
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.speaker_volume_control_capability.<a href="src/fern/speaker_volume_control_capability/client.py#L98-L124">get_various_capability_related_properties</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.speaker_volume_control_capability.get_various_capability_related_properties()

```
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

## CurrentStatisticsCapability
<details><summary><code>client.current_statistics_capability.<a href="src/fern/current_statistics_capability/client.py#L31-L57">get_statistics_about_the_current_or_last_task</a>() -> typing.List[GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItem]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.current_statistics_capability.get_statistics_about_the_current_or_last_task()

```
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

<details><summary><code>client.current_statistics_capability.<a href="src/fern/current_statistics_capability/client.py#L59-L85">get_various_capability_related_properties</a>() -> GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.current_statistics_capability.get_various_capability_related_properties()

```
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

## VoicePackManagementCapability
<details><summary><code>client.voice_pack_management_capability.<a href="src/fern/voice_pack_management_capability/client.py#L34-L60">get_current_voice_pack_and_operation_status_if_any</a>() -> GetApiV2RobotCapabilitiesVoicePackManagementCapabilityResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.voice_pack_management_capability.get_current_voice_pack_and_operation_status_if_any()

```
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

<details><summary><code>client.voice_pack_management_capability.<a href="src/fern/voice_pack_management_capability/client.py#L62-L114">set_voice_pack</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

**Note:** the actual parameters and the voice pack format are highly dependent on the specific robot model.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.voice_pack_management_capability import PutApiV2RobotCapabilitiesVoicePackManagementCapabilityRequestAction

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.voice_pack_management_capability.set_voice_pack(
    action=PutApiV2RobotCapabilitiesVoicePackManagementCapabilityRequestAction.DOWNLOAD,
    url="http://host_or_ip/custom.tar.gz",
    language="cu",
    hash="md5md5md5md5md5md5md5md5md5md5md",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**action:** `typing.Optional[PutApiV2RobotCapabilitiesVoicePackManagementCapabilityRequestAction]` 
    
</dd>
</dl>

<dl>
<dd>

**url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**language:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**hash:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.voice_pack_management_capability.<a href="src/fern/voice_pack_management_capability/client.py#L116-L142">get_various_capability_related_properties</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.voice_pack_management_capability.get_various_capability_related_properties()

```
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

## WifiConfigurationCapability
<details><summary><code>client.wifi_configuration_capability.<a href="src/fern/wifi_configuration_capability/client.py#L37-L63">get_current_wireless_radio_status</a>() -> GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.wifi_configuration_capability.get_current_wireless_radio_status()

```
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

<details><summary><code>client.wifi_configuration_capability.<a href="src/fern/wifi_configuration_capability/client.py#L65-L114">set_new_wireless_radio_configuration</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.wifi_configuration_capability import PutApiV2RobotCapabilitiesWifiConfigurationCapabilityRequestCredentials

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.wifi_configuration_capability.set_new_wireless_radio_configuration(
    ssid="MySSID",
    credentials=PutApiV2RobotCapabilitiesWifiConfigurationCapabilityRequestCredentials(
        type="wpa2_psk",
        type_specific_settings={
            "password": "MyPassword"
        },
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

**ssid:** `typing.Optional[str]` — Wireless network name
    
</dd>
</dl>

<dl>
<dd>

**credentials:** `typing.Optional[PutApiV2RobotCapabilitiesWifiConfigurationCapabilityRequestCredentials]` 
    
</dd>
</dl>

<dl>
<dd>

**meta_data:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.wifi_configuration_capability.<a href="src/fern/wifi_configuration_capability/client.py#L116-L142">get_various_capability_related_properties</a>() -> GetApiV2RobotCapabilitiesWifiConfigurationCapabilityPropertiesResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.wifi_configuration_capability.get_various_capability_related_properties()

```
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

## WifiScanCapability
<details><summary><code>client.wifi_scan_capability.<a href="src/fern/wifi_scan_capability/client.py#L28-L54">scan_for_wi_fi_networks_may_return_cached_data</a>() -> typing.List[GetApiV2RobotCapabilitiesWifiScanCapabilityResponseItem]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.wifi_scan_capability.scan_for_wi_fi_networks_may_return_cached_data()

```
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

<details><summary><code>client.wifi_scan_capability.<a href="src/fern/wifi_scan_capability/client.py#L56-L82">get_various_capability_related_properties</a>() -> typing.Dict[str, typing.Any]</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.wifi_scan_capability.get_various_capability_related_properties()

```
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

## ZoneCleaningCapability
<details><summary><code>client.zone_cleaning_capability.<a href="src/fern/zone_cleaning_capability/client.py#L37-L111">clean_one_or_more_zones</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.zone_cleaning_capability import PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction, PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem, PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPoints, PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPa, PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPb, PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPc, PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPd

client = FernApi(
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.zone_cleaning_capability.clean_one_or_more_zones(
    action=PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction.CLEAN,
    zones=[
        PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem(
            points=PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPoints(
                p_a=PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPa(
                    x=2720,
                    y=3655,
                ),
                p_b=PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPb(
                    x=2850,
                    y=3655,
                ),
                p_c=PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPc(
                    x=2850,
                    y=3705,
                ),
                p_d=PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPd(
                    x=2720,
                    y=3705,
                ),
            ),
        )
    ],
    iterations=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**action:** `typing.Optional[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction]` 
    
</dd>
</dl>

<dl>
<dd>

**zones:** `typing.Optional[typing.List[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem]]` — Zones clean
    
</dd>
</dl>

<dl>
<dd>

**iterations:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.zone_cleaning_capability.<a href="src/fern/zone_cleaning_capability/client.py#L113-L139">get_various_capability_related_properties</a>() -> GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse</code></summary>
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
    username="<username>",
    password="<password>",
    base_url="https://yourhost.com/path/to/api",
)

client.zone_cleaning_capability.get_various_capability_related_properties()

```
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

