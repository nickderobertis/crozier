# Reference
## Well-known - General API Information
<details><summary><code>client.well_known_general_api_information.<a href="src/fern/well_known_general_api_information/client.py#L26-L54">well_known_get</a>() -> WellKnown</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The `.well-known` endpoint provides information about the device.

Following the well-known URI guidelines according to RFC 5785, it is always accessible under the identical path {baseUrl}/.well-known/eltako/devices, regardless of the REST API version.

This request does not require any authorization as it is supposed to be public and reachable without having to know anything about the server.
</dd>
</dl>
</dd>
</dl>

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

client.well_known_general_api_information.well_known_get()

```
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

## Devices
<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L37-L109">get</a>(...) -> typing.List[DeviceInfo]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a list of all available devices.

A device is controlled by its characteristics. Each characteristic consists of an `identifier`, the current `value` and a corresponding `type`.

Further information about how to request possible values (ranges), enum cases and more can be found in the `/products` endpoint description.

## Devices
A device in the context of an SERIES 64-IPM is defined as a generic container of atomic characteristics tied to a product.
It does not necessarily have to be attached to a physical device.
Attachement to a physical device is always realized through the linkage to a service device.
For more information about service devices please refer to the API: Services section.

A device can be used to drive the automation system of the SERIES 64-IPM device.
For more information please refer to the API: ELTAKO Basic Automation section.
At the root level a device consists of three elements:
- `deviceGuid` is used to globally identify the device.
- `productGuid` describes the structure of a device along with the required characteristics. For more information please refer to the `/products` endpoint.
- `displayName` MAY be used to identify the device with a human-readable string.

Multiple automations or service devices MAY be related to a single device entity.
In addition to these elements, a device consists of characteristics that are divided into the categories `Infos`, `Settings` and `Functions`.

### Characteristics
A characteristic describes an atomic partial functionality of a device. Characteristics can be of type number (Integers or floating point numbers (signed and unsigned)) or enumeration.
Booleans are represented as enumerations to ensure extensibility.
Other characteristic types MAY be included in future versions of this API.
In addition, each characteristic contains an identifier and a value field.
The identifier field can be used in combination with the product database (please refer to the API: Products section of this documentation to obtain meta information such as valid ranges, unit description, default values or enumeration values).
The value property contains the characteristic type specific value of the characteristic.
It can be of type string for enumeration typed characteristics or number for number typed characteristics.

#### Functions
Function characteristics represent the core functionality of the device. They MAY be read only.

#### Infos
Info characteristics provide non editable information about a device that do not represent the core functionality of the device, but instead additional information such as meta data.

#### Settings
Some devices can be configured.
Setting characteristics configure the behavior of a device.
They MUST always be editable.
Possible options (like min and max values) appear in this list and can be altered.
</dd>
</dl>
</dd>
</dl>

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

client.devices.get(
    connection="connected",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**connection:** `str` — The status of network connection.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L111-L156">post_devices</a>(...) -> DeviceInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add a new device
</dd>
</dl>
</dd>
</dl>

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

client.devices.post_devices(
    display_name="ELTAKO-W2T55E",
    product_guid="52d055e8-4bf4-4583-a9d8-5672bb36dbcf",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `DeviceCreationInfo` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L158-L182">delete_devices</a>() -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete all devices that are not linked to a service device.
</dd>
</dl>
</dd>
</dl>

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

client.devices.delete_devices()

```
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

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L184-L217">id_get</a>(...) -> DevicesIdGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a specific device by its `deviceGuid`.

Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.
</dd>
</dl>
</dd>
</dl>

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

client.devices.id_get(
    device_guid="123e4567-e89b-12d3-a456-426614174000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**device_guid:** `str` — A globally unique identifier for a device managed by the SERIES 64-IPM device.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L219-L260">id_put</a>(...) -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a device by its `deviceGuid`.

For changing the properties of a device, all fields have to be provided.

Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.
</dd>
</dl>
</dd>
</dl>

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

client.devices.id_put(
    device_guid="123e4567-e89b-12d3-a456-426614174000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**device_guid:** `str` — A globally unique identifier for a device managed by the SERIES 64-IPM device.
    
</dd>
</dl>

<dl>
<dd>

**device_info:** `typing.Optional[DeviceInfo]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L262-L293">delete_devices_device_guid</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a device.
This is only possible, if the device is not linked to a service device.
</dd>
</dl>
</dd>
</dl>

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

client.devices.delete_devices_device_guid(
    device_guid="123e4567-e89b-12d3-a456-426614174000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**device_guid:** `str` — A globally unique identifier for a device managed by the SERIES 64-IPM device.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L295-L330">functions_get</a>(...) -> typing.List[Characteristic]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a list of all available device functions.

See `/devices`endpoint for details on `infos`, `settings` and `functions`.

These functions are characteristics, which consist of an `identifier`, the current `value` and a corresponding `type`.
</dd>
</dl>
</dd>
</dl>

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

client.devices.functions_get(
    device_guid="123e4567-e89b-12d3-a456-426614174000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**device_guid:** `str` — A globally unique identifier for a device managed by the SERIES 64-IPM device.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L332-L380">functions_put</a>(...) -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update all functions of a specific device by it's `deviceGuid`.

All required function characteristics MUST be given for the entire device according to the provided productGuid specification found within the product database.

Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Characteristic
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.devices.functions_put(
    device_guid="123e4567-e89b-12d3-a456-426614174000",
    request=[
        Characteristic(
            identifier="targetPosition",
            type="number",
            value=0,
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

**device_guid:** `str` — A globally unique identifier for a device managed by the SERIES 64-IPM device.
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[Characteristic]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L382-L419">functions_id_get</a>(...) -> DevicesFunctionsIdGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a specific device function by its `deviceGuid` and `identifier`.

Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.
</dd>
</dl>
</dd>
</dl>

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

client.devices.functions_id_get(
    device_guid="123e4567-e89b-12d3-a456-426614174000",
    identifier="runtimeMode",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**device_guid:** `str` — A globally unique identifier for a device managed by the SERIES 64-IPM device.
    
</dd>
</dl>

<dl>
<dd>

**identifier:** `str` — An identifier used to identify a resource such as a characteristic.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L421-L479">functions_id_put</a>(...) -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a specific device function by its `deviceGuid` and `identifier`.

See `/devices`endpoint for details on `infos`, `settings` and `functions`.
</dd>
</dl>
</dd>
</dl>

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

client.devices.functions_id_put(
    device_guid="123e4567-e89b-12d3-a456-426614174000",
    identifier_="runtimeMode",
    identifier="targetPosition",
    type="number",
    value=45,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**device_guid:** `str` — A globally unique identifier for a device managed by the SERIES 64-IPM device.
    
</dd>
</dl>

<dl>
<dd>

**identifier:** `str` — An identifier used to identify a resource such as a characteristic.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Characteristic` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L481-L518">infos_get</a>(...) -> typing.List[Characteristic]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a list of all available device information.

Info characteristics provide non editable information about a device that do not represent the core functionality of the device, but instead additional information such as meta data.

These information are characteristics, which consist of an `identifier`, the current `value` and a corresponding `type`.

Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.
</dd>
</dl>
</dd>
</dl>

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

client.devices.infos_get(
    device_guid="123e4567-e89b-12d3-a456-426614174000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**device_guid:** `str` — A globally unique identifier for a device managed by the SERIES 64-IPM device.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L520-L561">infos_id_get</a>(...) -> Characteristic</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a specific device information by its `deviceGuid` and `identifier`.

Info characteristics provide non editable information about a device that do not represent the core functionality of the device, but instead additional information such as meta data.

These information are characteristics, which consist of an `identifier`, the current `value` and a corresponding `type`.

Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.
</dd>
</dl>
</dd>
</dl>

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

client.devices.infos_id_get(
    device_guid="123e4567-e89b-12d3-a456-426614174000",
    identifier="runtimeMode",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**device_guid:** `str` — A globally unique identifier for a device managed by the SERIES 64-IPM device.
    
</dd>
</dl>

<dl>
<dd>

**identifier:** `str` — An identifier used to identify a resource such as a characteristic.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L563-L600">settings_get</a>(...) -> typing.List[Characteristic]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a list of all available device settings.

Setting characteristics configure the behaviour of a device. They MUST always be editable.

See `/devices` endpoint for details on `infos`, `settings` and `functions`.

Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.
</dd>
</dl>
</dd>
</dl>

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

client.devices.settings_get(
    device_guid="123e4567-e89b-12d3-a456-426614174000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**device_guid:** `str` — A globally unique identifier for a device managed by the SERIES 64-IPM device.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L602-L665">settings_put</a>(...) -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update all settings of a specific device by it's `deviceGuid`.

Setting characteristics configure the behaviour of a device. They MUST always be editable.

Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Characteristic
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.devices.settings_put(
    device_guid="123e4567-e89b-12d3-a456-426614174000",
    request=[
        Characteristic(
            identifier="runtimeMode",
            type="enumeration",
            value="manual",
        ),
        Characteristic(
            identifier="runtime",
            type="number",
            value=16000,
        ),
        Characteristic(
            identifier="offset",
            type="number",
            value=2000,
        ),
        Characteristic(
            identifier="movementDirection",
            type="enumeration",
            value="asPrintedOnCase",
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

**device_guid:** `str` — A globally unique identifier for a device managed by the SERIES 64-IPM device.
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[Characteristic]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L667-L706">settings_id_get</a>(...) -> Characteristic</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a specific device setting by its `deviceGuid` and `identifier`.

Setting characteristics configure the behaviour of a device. They MUST always be editable.

Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.
</dd>
</dl>
</dd>
</dl>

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

client.devices.settings_id_get(
    device_guid="123e4567-e89b-12d3-a456-426614174000",
    identifier="runtimeMode",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**device_guid:** `str` — A globally unique identifier for a device managed by the SERIES 64-IPM device.
    
</dd>
</dl>

<dl>
<dd>

**identifier:** `str` — An identifier used to identify a resource such as a characteristic.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L708-L768">settings_id_put</a>(...) -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a specific device setting by its `deviceGuid` and `identifier`.

Setting characteristics configure the behaviour of a device. They MUST always be editable.

Additional information on the characteristics `infos`, `settings` and `functions` are provided in the `/devices` endpoint.
</dd>
</dl>
</dd>
</dl>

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

client.devices.settings_id_put(
    device_guid="123e4567-e89b-12d3-a456-426614174000",
    identifier_="runtimeMode",
    identifier="offset",
    type="number",
    value=2000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**device_guid:** `str` — A globally unique identifier for a device managed by the SERIES 64-IPM device.
    
</dd>
</dl>

<dl>
<dd>

**identifier:** `str` — An identifier used to identify a resource such as a characteristic.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Characteristic` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Develop
<details><summary><code>client.develop.<a href="src/fern/develop/client.py#L25-L49">swagger_ui_eltako_apidocs_api_get</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Provides the OpenAPI 3.1 specification of the API in YAML format.
This file can be used to generate client libraries or server stubs.
</dd>
</dl>
</dd>
</dl>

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

client.develop.swagger_ui_eltako_apidocs_api_get()

```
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

<details><summary><code>client.develop.<a href="src/fern/develop/client.py#L51-L75">swagger_ui_eltako_apidocs_index_get</a>() -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Provides a Swagger UI based OpenAPI documentation with the ability to do live requests.
</dd>
</dl>
</dd>
</dl>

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

client.develop.swagger_ui_eltako_apidocs_index_get()

```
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

## Apple Home
<details><summary><code>client.apple_home.<a href="src/fern/apple_home/client.py#L26-L53">identify_post</a>() -> IdentifyObject</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Identify device for Apple Home.

The response will be status code `204` for any unpaired device.
If the device is already paired it will responde a status code of `400`.
</dd>
</dl>
</dd>
</dl>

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

client.apple_home.identify_post()

```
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

## Login
<details><summary><code>client.login.<a href="src/fern/login/client.py#L29-L73">post</a>(...) -> ApiKeyResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

For security reasons, most endpoints require an API key for authorization.

**Such keys are reusable, and can not be deleted by the user (without resetting the device completely), so they should be treated as passwords!
Currently the device only supports up to 10 API keys.
If an 11th API key is requested, the first one is revoked and deleted!**

To create an API key the proof of possession (PoP) is required, which can be found on the ELTAKO code of the device.
For identification, a username must also be submitted, but currently the only valid user is `admin`.

After a successful login, it returns the `apiKey` a Json web token [RFC7519](https://datatracker.ietf.org/doc/html/rfc7519) that MUST be added to the Authentication Header of each request to authenticate the requesting user (`Authorization` as the key and the `apiKey` as the value).
</dd>
</dl>
</dd>
</dl>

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

client.login.post(
    password="proof_of_possession",
    user="admin",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**password:** `str` — Proof of possession (PoP)
    
</dd>
</dl>

<dl>
<dd>

**user:** `str` — Username (use `admin`)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Products
<details><summary><code>client.products.<a href="src/fern/products/client.py#L26-L79">get</a>() -> Products</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get structured meta data of all products that are supported on the SERIES 64-IPM.

The retrieved data as well as the schema of the open source product database are versioned using the [Semantic Versioning scheme](https://semver.org/).

### Products DB

The product database contains smart home products along with meta-data used to describe a product in conjunction with the SERIES 64-IPM REST API.
This section includes all necessary information from the product database required to work with the SERIES 64-IPM device.
Therefore it contains all necessary meta data around the devices, e.g. what the valid ranges of a characteristic are and what characteristics a certain product consist of.

#### FeatureObject Schema

Features are the grouped functions of a product.
They are defined by a unique, readable name that describes a specific combination of characteristics providing a specific functionality of the product.

#### CharacteristicObject Schema

Characteristics are atomic data values that provide functionality in conjunction with other characteristics of a feature.
They can be categorized into three groups.

**Infos** are characteristics holding non editable meta-data.

**Settings** are characteristics that can configure a specific product.

**Functions** are characteristics that contain the core functionality of a product.

Dependent on the type of a characteristic the characteristicObject can contain additional fields.

Each enum object is always specified by their string representation (key) and the corresponding numeric value (index).
Clients MUST provide the string representation (key) of a characteristic within a REST API request.
</dd>
</dl>
</dd>
</dl>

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

client.products.get()

```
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

## Actuator Service
<details><summary><code>client.actuator_service.<a href="src/fern/actuator_service/client.py#L34-L60">services_actuator_devices_get</a>() -> typing.List[ActuatorServiceDevice]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all actuator hardware configurations. This includes configurations that are currently blocked by active configurations. A hardware configuration becomes active by linking it to a device. Unlinking a device will make the associated hardware available again. The blockedBy field indicates which hardware configuration is blocking the current configuration. This can be used to deactivate the respective hardware configurations in order to activate the desired configuration.
</dd>
</dl>
</dd>
</dl>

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

client.actuator_service.services_actuator_devices_get()

```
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

<details><summary><code>client.actuator_service.<a href="src/fern/actuator_service/client.py#L62-L95">services_actuator_devices_id_get</a>(...) -> ActuatorServiceDevice</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get individual actuator service device
</dd>
</dl>
</dd>
</dl>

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

client.actuator_service.services_actuator_devices_id_get(
    hardware_configuration_guid="123e4567-e89b-12d3-a456-426614174000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**hardware_configuration_guid:** `str` — A hardware configuration guid.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.actuator_service.<a href="src/fern/actuator_service/client.py#L97-L168">services_actuator_device_put</a>(...) -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Link or unlink actuator device
</dd>
</dl>
</dd>
</dl>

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

client.actuator_service.services_actuator_device_put(
    hardware_configuration_guid_="123e4567-e89b-12d3-a456-426614174000",
    device_guid="d8829107-8584-4f3c-9749-758ad1d33cb3",
    hardware_configuration_guid="98c1f673-ea65-4596-890a-1d19f445d3b5",
    product_guid="ade276c9-a9a2-41cd-9114-631b8d1177b4",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**hardware_configuration_guid:** `str` — A hardware configuration guid.
    
</dd>
</dl>

<dl>
<dd>

**request:** `ActuatorServiceDevice` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.actuator_service.<a href="src/fern/actuator_service/client.py#L170-L203">services_actuator_device_delete</a>(...) -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deactivate the hardware configuration. This will unlink the device and free its associated hardware resource.
</dd>
</dl>
</dd>
</dl>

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

client.actuator_service.services_actuator_device_delete(
    hardware_configuration_guid="123e4567-e89b-12d3-a456-426614174000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**hardware_configuration_guid:** `str` — A hardware configuration guid.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.actuator_service.<a href="src/fern/actuator_service/client.py#L205-L276">services_actuator_device_patch</a>(...) -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Link or unlink actuator device
</dd>
</dl>
</dd>
</dl>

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

client.actuator_service.services_actuator_device_patch(
    hardware_configuration_guid_="123e4567-e89b-12d3-a456-426614174000",
    device_guid="1801ed7a-a927-4d74-ae86-f410b65994e2",
    hardware_configuration_guid="b9b08e4b-cbc8-4168-90d3-91cac4cf1869",
    product_guid="ade276c9-a9a2-41cd-9114-631b8d1177b4",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**hardware_configuration_guid:** `str` — A hardware configuration guid.
    
</dd>
</dl>

<dl>
<dd>

**request:** `ActuatorServiceDevice` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## EltakoAutomation Service
<details><summary><code>client.eltako_automation_service.<a href="src/fern/eltako_automation_service/client.py#L31-L177">services_automations_get</a>() -> typing.List[AutomationResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a list with all automations.

ELTAKO Basic Automations are used to add functionality to the devices managed by the SERIES 62-IP(M)- & 64-IPM devices.
Events of a sensor device such as a press of a button or the modification of a characteristic (e.g. motion detected) can trigger an automation resulting in an action for an actuator device.

The request will return an array of automations.
Since ESR62- & ESR64 device automations and ESB62- & ESB64 device automations differ from EUD62- & EUD64 device automations, the automations details below are listed separate.

## ESR62IP-, ESR64IPM- & ESB62IP & ESB64-IPM Automations
### Logic
The logic of an automation is a human-readable designator for a behavior between an input device and an output device.
For this purpose different logics have been introduced.
- **impulse switch**: On an impulse (f.e. the press of a button) of the input device, an action directed at the output device is triggered.
- **switch**: On an impulse or the release (f.e. the press or release of a button) of the input device, an action directed at the output device is triggered.
- **normally opened**: This logic assumes the output actuator is normally opened (inactive).
  The impulse of the input device leads to closing the output of the actuator, while the release of the input device leads to the reopening of the output of the actuator.
- **normally closed**: This logic assumes the output actuator is normally closed (active).
  The impulse of the input device leads to opening the output of the actuator, while the release of the input device leads to the reclosing of the output of the actuator.
- **target**: On an impulse (f.e. the press of a button) of the input device, the output device is requested to assume the target value of the automations addOn.
  If the target value is omitted from the automation, the target toggles between the maximum and minimum value after each impulse of the input device.

Please refer to the Workflows section for detailed use cases for the different SERIES 64-IPM device as not all device support all logics and some logics require different addOns for different devices.

### AddOns
AddOns provide additional information to extend the behavior of automations by different parameters.
These could instantiate timers, perform some exemptions or simply provide additional data.
For this purpose, the following addOns have been introduced:

| Addon | Supported Devices | Description |
| --- | --- | --- |
| `targetValue` | ESB62NP-IP, ESB64NP-IPM, ESR62-IP, ESR64-IPM | The targetValue addOn is used with target logic to provide a desired target value for automation. |
| `offTimer` | ESR62-IP, ESR64-IPM | A short button press turns off the device after the given time |
| `longPressOffTimer` | ESR62-IP, ESR64-IPM | A long button press turns off the device after the given time |
| `prewarning` | ESR62-IP, ESR64-IPM | Let the relay flicker 3 times at increasingly shorter intervals 30 seconds before turning off, this addon is to be combined with the offtimer addon or the longPressOffTimer addon |
| `shortPressNormallyOpened` | ESB62NP-IP, ESB64NP-IPM | The shortPressNormallyOpened addOn is used with targetValue addOn to control the ESB in GS4 mode |
| `extraLongPressNormallyOpened` | ESB64NP-IPM | The extraLongPressNormallyOpened addOn is used to tell the ESB if the last tilt angle shall be stored as new automaticSlat angle |
| `automaticReversal` | ESB64NP-IPM | The automaticReversal addOn is used in ESB to tilt the blind back to this angle, when the lower end position is reached |
| `automaticSlat` | ESB64NP-IPM | The automaticSlat addOn is used in ESB to tilt the blind back to this angle, when the motion of the blind is stopped |
| `sceneButton` | ESB64NP-IPM | The sceneButton addOn is used in ESB to indicate, that this button is a scene button. This is necessary, because the scene button has a slightly different behaviour as the other buttons |
| `sceneValueOverride` | ESB64NP-IPM | The sceneValueOverride addOn is used in ESB to override the configured target value, when the button is pressed for at least 3 sec and maximum of 10 sec |
| `sceneWithReferenceMovement` | ESB64NP-IPM | The sceneWithReferenceMovement addOn is used in ESB to indicate, if the shader shall move to the upper end position before the shader is moved to the targetValue |
| `targetAngle` | ESB64NP-IPM | The targetAngle addOn is used in ESB to tilt the shader to the configured angle, when the shader has reached the targetValue |

Not all devices support automations with all AddOns.

## EUD62IP(M)- & EUD64-IPM Automations
### EUD Automation Logic
The logic for EUD62IP(M)- & EUD64-IPM automations is slightly different from the device automations above.
The automation core builds the automation logic.
Each automation logic supports different logicConfigurations to unify the behavior of the device.
Some logics support additional extensions to the logic itself, which also can be configured in the logicConfiguration.
Overview of the different logics and their possible configurations below.

| Logic | Description | Required LogicConfiguration | [Supported Extensions](#logicconfiguration-extensions) |
| --- | --- | --- | --- |
| [`universalButtonDimmer`](#universalbuttondimmer) | The universalButtonDimmer logic is the default automation logic and used to control the EUD device with a single button. | `turnOnDuration`, `turnOffDuration`, `dimDuration` | `childrenRoomExtension`, `slumberExtension` |
| [`directionalUpButtonDimmer`](#directionalupbuttondimmer) | The directionalUpButtonDimmer logic is used to turn on and dim up the EUD device. | `turnOnDuration`, `dimDuration` | `childrenRoomExtension`, `lightAlarmExtension` |
| [`directionalDownButtonDimmer`](#directionaldownbuttondimmer) | The directionalDownButtonDimmer logic is used to turn off and dim down the EUD device. | `turnOffDuration`, `dimDuration` | `slumberExtension` |
| [`centralUpButtonDimmer`](#centralupbuttondimmer) | The centralUpButtonDimmer logic is used to turn on the EUD device to `maximumBrightness`. | `turnOnDuration` | |
| [`centralDownButtonDimmer`](#centraldownbuttondimmer) | The centralDownButtonDimmer logic is used to turn off the EUD device. | `turnOffDuration` | |
| [`sceneButtonDimmer`](#scenebuttondimmer) | The sceneButtonDimmer logic is used to link the currentBrightness to a scene and dim to the scene. | `turnOnDuration`, `turnOffDuration`, `dimDuration`, `targetBrightness` | `sceneValueOverrideExtension` |

### Button Press Behavior
#### universalButtonDimmer
[↑ top ↑](#eud-automation-logic)
- **Short Press**
  - If the device is off, it is switched on to `lastBrightness` with the provided `turnOnDuration`, without updating `lastBrightness`
  - If the device is on, the device is switched off with the provided `turnOffDuration`, without updating `lastBrightness`
- **Long Press**
  - If the device is off and the childrenRoomExtension is enabled, the device dims to the `childrenRoomExtension.targetBrightness` with the provided `childrenRoomExtension.dimDuration`, without updating `lastBrightness`
  - If the device is off and the childrenRoomExtension is disabled, the device dims to the `maximumBrightness` with the provided `dimDuration` and updates `lastBrightness`
  - If the device is on, the device dims up to the `minimumBrightness` or `maximumBrightness` with the provided `dimDuration` and updates `lastBrightness`
- **Double Click**
  - If the device is on and the slumberExtension is enabled, the device dims towards 0% with the provided `slumberExtension.dimDuration`, without updating `lastBrightness`

#### directionalUpButtonDimmer
[↑ top ↑](#eud-automation-logic)
- **Short Press**
  - If the device is off, it is switched on to `lastBrightness` with the provided `turnOnDuration`, without updating `lastBrightness`
- **Long Press**
  - If the device is off and the childrenRoomExtension is enabled, the device dims to the `childrenRoomExtension.targetBrightness` with the provided `childrenRoomExtension.dimDuration`, without updating `lastBrightness`
  - If the device is off and the childrenRoomExtension is disabled, the device dims to the `maximumBrightness` with the provided `dimDuration` and updates `lastBrightness`
  - If the device is on, the device dims up to the `maximumBrightness` with the provided `dimDuration` and updates `lastBrightness`
- **Double Click**
  - If the device is off and the lightAlarmExtension is enabled, the device dims to the `maximumBrightness` with the provided `lightAlarmExtension.dimDuration`, without updating `lastBrightness`

#### directionalDownButtonDimmer
[↑ top ↑](#eud-automation-logic)
- **Short Press**
  - If the device is on, the device is switched off with the provided `turnOffDuration`, without updating `lastBrightness`
- **Long Press**
  - If the device is on, the device dims down to the `minimumBrightness` with the provided `dimDuration` and updates `lastBrightness`
- **Double Click**
  - If the device is on and the slumberExtension is enabled, the device dims towards 0% with the provided `slumberExtension.dimDuration`, without updating `lastBrightness`

#### centralUpButtonDimmer
[↑ top ↑](#eud-automation-logic)
- **Short Press**
  - If the device is off, it is switched on to `maximumBrightness` with the provided `turnOnDuration`, without updating `lastBrightness`
  - If the device is on, it dims to `maximumBrightness` with the provided `turnOnDuration`, without updating `lastBrightness`

#### centralDownButtonDimmer
[↑ top ↑](#eud-automation-logic)
- **Short Press**
  - If the device is on, it is switched off with the provided `turnOffDuration`, without updating `lastBrightness`

#### sceneButtonDimmer
[↑ top ↑](#eud-automation-logic)
- **Short Press**
  - If the device is off, it is switched on to `sceneValue` with the provided `turnOnDuration`, without updating `lastBrightness`
  - If the device is on, it dims to the provided `sceneValue`, with the provided `dimDuration`, without updating `lastBrightness`
- **Long Press**
  - If the device is pressed for 3 seconds or more, but less than 10 seconds and the `sceneValueOverrideExtension` is enabled, the `sceneValue` is updated with the `currentBrightness` of the device

### LogicConfiguration Extensions
| Extension | Description | Configuration Parameter | Supported Logics |
| --- | --- | --- | --- |
| `childrenRoomExtension` | The childrenRoomExtension is used to dim the EUD device to a specific value. This can be set to a low `targetBrightness` and a low `dimDuration` in order to not wake up sleeping children. | `enabled`, `dimDuration`, `targetBrightness` | [`universalButtonDimmer`](#universalbuttondimmer), [`directionalUpButtonDimmer`](#directionalupbuttondimmer) |
| `slumberExtension` | The slumberExtension is used to gradually dim the EUD device to zero brightness. This can be set with a low `dimDuration` to create a soothing fade-out effect, helping to promote relaxation or sleep. | `enabled`, `dimDuration` | [`universalButtonDimmer`](#universalbuttondimmer), [`directionalDownButtonDimmer`](#directionaldownbuttondimmer) |
| `lightAlarmExtension` | The lightAlarmExtension is used to gradually increase the brightness of the EUD device to the `maximumBrightness`. This can be set with a longer dimDuration to simulate a sunrise effect, helping to gently wake up the user. | `enabled`, `dimDuration` | [`directionalUpButtonDimmer`](#directionalupbuttondimmer) |
| `sceneValueOverrideExtension` | The sceneValueOverrideExtension is used to override the `sceneValue` of the sceneButtonDimmer logic with the `currentBrightness` onto the scene. | `enabled` | [`sceneButtonDimmer`](#scenebuttondimmer) |
</dd>
</dl>
</dd>
</dl>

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

client.eltako_automation_service.services_automations_get()

```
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

<details><summary><code>client.eltako_automation_service.<a href="src/fern/eltako_automation_service/client.py#L179-L238">services_automations_post</a>(...) -> AutomationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new entity of an ELTAKO Basic Automation as specified within the body of the request.

The `automationGuid` is automatically generated by the device.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Configuration, ConfigurationAddOnsItem
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.eltako_automation_service.services_automations_post(
    configuration=Configuration(
        add_ons=[
            ConfigurationAddOnsItem(
                data=100,
                type="targetValue",
            )
        ],
        input_characteristic_identifier="inputChannel1",
        input_device_guid="e9a923b5-714d-4df2-8898-b3458ae54e3e",
        logic="buttonImpulseSwitch",
        output_characteristic_identifier="targetPosition",
        output_device_guid="ab7416ed-2947-4ea2-bbac-0d0370157816",
    ),
    description="ESB64NP-IPM: New automation",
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

**request:** `AutomationObject` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.eltako_automation_service.<a href="src/fern/eltako_automation_service/client.py#L240-L266">services_automations_delete</a>() -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Performs a soft reset of the eltako basic automaions.

All automations are removed, the default factory settings automation is recreated with a new `automationGuid`.
</dd>
</dl>
</dd>
</dl>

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

client.eltako_automation_service.services_automations_delete()

```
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

<details><summary><code>client.eltako_automation_service.<a href="src/fern/eltako_automation_service/client.py#L268-L301">services_automations_id_get</a>(...) -> AutomationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a specific automation.

For a detailed specification of the automation structured, please refer to the `services/eltako/automations:GET` endpoint.
</dd>
</dl>
</dd>
</dl>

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

client.eltako_automation_service.services_automations_id_get(
    automation_guid="323e4567-e89b-12d3-a456-426614174000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**automation_guid:** `str` — A globally unique identifier for an automation configuration within the SERIES 64-IPM device.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.eltako_automation_service.<a href="src/fern/eltako_automation_service/client.py#L303-L376">services_automations_id_put</a>(...) -> AutomationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an automation.

For a detailed specification of the automation structured, please refer to the `services/eltako/automations:GET` endpoint.

#### Hint:

Some of the examples for the ELTAKO device ESB62-IP and ESB64-IPM are using an `inputChannel1`, the same applies to `inputChannel2` and `inputBridged`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Configuration, ConfigurationAddOnsItem
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.eltako_automation_service.services_automations_id_put(
    automation_guid="323e4567-e89b-12d3-a456-426614174000",
    configuration=Configuration(
        add_ons=[
            ConfigurationAddOnsItem(
                data=0,
                type="targetValue",
            )
        ],
        automation_guid="9534038b-5786-4c11-99c7-5a83aa6d67e5",
        input_characteristic_identifier="inputChannel1",
        input_device_guid="f33ddc9d-0ddb-4a1a-ba18-3bb5708f628d",
        logic="buttonImpulseSwitch",
        output_characteristic_identifier="targetPosition",
        output_device_guid="f2765aae-55e8-4233-a7b0-3222c3566032",
    ),
    description="ESB62NP-IP/110-240V: Automation for inputChannel1",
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

**automation_guid:** `str` — A globally unique identifier for an automation configuration within the SERIES 64-IPM device.
    
</dd>
</dl>

<dl>
<dd>

**request:** `AutomationObject` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.eltako_automation_service.<a href="src/fern/eltako_automation_service/client.py#L378-L411">services_automations_id_delete</a>(...) -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a specific automation by the specified automationGuid provided through the uri of the request.

For a detailed specification of the automation structured, please refer to the `services/eltako/automations:GET` endpoint.
</dd>
</dl>
</dd>
</dl>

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

client.eltako_automation_service.services_automations_id_delete(
    automation_guid="323e4567-e89b-12d3-a456-426614174000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**automation_guid:** `str` — A globally unique identifier for an automation configuration within the SERIES 64-IPM device.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Update Service
<details><summary><code>client.update_service.<a href="src/fern/update_service/client.py#L32-L56">services_cert_get</a>() -> Certificate</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve certificate signing request from device.
</dd>
</dl>
</dd>
</dl>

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

client.update_service.services_cert_get()

```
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

<details><summary><code>client.update_service.<a href="src/fern/update_service/client.py#L58-L88">services_cert_post</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add a new device certificate.
</dd>
</dl>
</dd>
</dl>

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

client.update_service.services_cert_post(
    cert="example_cert_string",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cert:** `typing.Optional[str]` — Certificate TODO
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.update_service.<a href="src/fern/update_service/client.py#L90-L114">update_config_get</a>() -> UpdateConfigGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This request is used to obtain the necessary information of the update configuration.
</dd>
</dl>
</dd>
</dl>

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

client.update_service.update_config_get()

```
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

<details><summary><code>client.update_service.<a href="src/fern/update_service/client.py#L116-L140">update_config_put</a>() -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This request is used to update the necessary information of the update configuration.
</dd>
</dl>
</dd>
</dl>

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

client.update_service.update_config_put()

```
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

<details><summary><code>client.update_service.<a href="src/fern/update_service/client.py#L142-L165">update_config_delete</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This request is used to reset the update configuration.
</dd>
</dl>
</dd>
</dl>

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

client.update_service.update_config_delete()

```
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

<details><summary><code>client.update_service.<a href="src/fern/update_service/client.py#L167-L195">update_firmware_get</a>() -> FirmwareUpdateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This request is used to obtain the necessary information an update server requires to offer the binaries for the update.

After obtaining meta data and the firmware binary image from the update server please continue with `Prepare an update` request.

More details on the update steps including update server endpoints are available in the `Update Server API` documentation.
</dd>
</dl>
</dd>
</dl>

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

client.update_service.update_firmware_get()

```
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

<details><summary><code>client.update_service.<a href="src/fern/update_service/client.py#L197-L228">update_firmware_post</a>(...) -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This request is used to upload the binaries to perform an update of the SERIES 64-IPM firmware.
Prior to this request, the SERIES 64-IPM device must be prepared via API: Prepare an update request

The Content-Type must be set to `application/octet-stream`.
> Chunked transfer encoding is currently not supported.


Please select a file containing the binary data to update the SERIES 64-IPM from the update server.

More details on the update steps including update server endpoints are available in the `Update Server API` documentation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.update_service.update_firmware_post(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]` — Upload firmware update as binary data
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.update_service.<a href="src/fern/update_service/client.py#L230-L267">update_prepare_post</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Prepares the update mechanism on the SERIES 64-IPM device.

Contains a json string with meta information originating from the respective update server. This data is used on the SERIES 64-IPM to prepare the update mechanism.

To obtain the meta data information from the respective update server, users must first provide the necessary update information from the SERIES 64-IPM device.
This can be obtained via `Retrieve update information request`.

More details on the update steps including update server endpoints are available in the `Update Server API` documentation.
</dd>
</dl>
</dd>
</dl>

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

client.update_service.update_prepare_post(
    metadata="verylongmetadatastring",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**metadata:** `typing.Optional[str]` — Metadata string returned by Update Server endpoint `{{updateServerURL}}/update`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## EnOcean Service
<details><summary><code>client.en_ocean_service.<a href="src/fern/en_ocean_service/client.py#L40-L70">services_enocean_config_get</a>() -> EnOceanConfiguration</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get EnOcean configuration, which holds information about the enOcean repeater setting.

The `repeaterMode` can be `on` or `off`.

The `repeaterLevel` can be `off`, `oneLevel` or `twolevel`.
</dd>
</dl>
</dd>
</dl>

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

client.en_ocean_service.services_enocean_config_get()

```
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

<details><summary><code>client.en_ocean_service.<a href="src/fern/en_ocean_service/client.py#L72-L102">services_enocean_config_put</a>() -> EnOceanConfiguration</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update EnOcean configuration

The `repeaterMode` can be `on` or `off`.

The `repeaterLevel` can be `off`, `oneLevel` or `twolevel`.
</dd>
</dl>
</dd>
</dl>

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

client.en_ocean_service.services_enocean_config_put()

```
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

<details><summary><code>client.en_ocean_service.<a href="src/fern/en_ocean_service/client.py#L104-L127">services_enocean_config_delete</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reset EnOcean configuration.
</dd>
</dl>
</dd>
</dl>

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

client.en_ocean_service.services_enocean_config_delete()

```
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

<details><summary><code>client.en_ocean_service.<a href="src/fern/en_ocean_service/client.py#L129-L159">services_enocean_config_patch</a>() -> EnOceanConfiguration</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update EnOcean configuration

The `repeaterMode` can be `on` or `off`.

The `repeaterLevel` can be `off`, `oneLevel` or `twolevel`.
</dd>
</dl>
</dd>
</dl>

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

client.en_ocean_service.services_enocean_config_patch()

```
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

<details><summary><code>client.en_ocean_service.<a href="src/fern/en_ocean_service/client.py#L161-L189">services_enocean_devices_get</a>() -> typing.List[EnOceanServiceDevice]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all En0cean service devices

[EnOcean - Sustainable IoT](https://www.enocean.com/en/)
</dd>
</dl>
</dd>
</dl>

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

client.en_ocean_service.services_enocean_devices_get()

```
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

<details><summary><code>client.en_ocean_service.<a href="src/fern/en_ocean_service/client.py#L191-L237">services_enocean_devices_post</a>(...) -> EnOceanServiceDevice</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new EnOcean service device.
Currently up to 30 EnOcean Radio Ids can be paired.
See the /services/enocean/status endpoint for more information.
You will get a 400 response if you try to pair more than 30 devices.
</dd>
</dl>
</dd>
</dl>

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

client.en_ocean_service.services_enocean_devices_post(
    device_guid="",
    product_guid="656829b2-4120-4c46-8e6b-221e5de200af",
    eur_id=4276495684,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**product_guid:** `ProductGuid` 
    
</dd>
</dl>

<dl>
<dd>

**device_guid:** `typing.Optional[ServiceDeviceCreationInfoDeviceGuid]` 
    
</dd>
</dl>

<dl>
<dd>

**eur_id:** `typing.Optional[EnOceanEurId]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.en_ocean_service.<a href="src/fern/en_ocean_service/client.py#L239-L262">services_enocean_devices_delete</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete all EnOcean Service
</dd>
</dl>
</dd>
</dl>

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

client.en_ocean_service.services_enocean_devices_delete()

```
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

<details><summary><code>client.en_ocean_service.<a href="src/fern/en_ocean_service/client.py#L264-L297">services_enocean_devices_id_get</a>(...) -> EnOceanServiceDevice</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get individual enOcean service device
</dd>
</dl>
</dd>
</dl>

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

client.en_ocean_service.services_enocean_devices_id_get(
    service_device_guid="123e4567-e89b-12d3-a456-426614174000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**service_device_guid:** `str` — A virtual device guid.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.en_ocean_service.<a href="src/fern/en_ocean_service/client.py#L299-L391">services_enocean_device_put</a>(...) -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update enocean device

With the configuration "orientation", the enOcean device's orientation can be set.

Possible orientation values are:
* `"auto"`
* `"clockwise0"`
* `"clockwise90"`
* `"clockwise180"`
* `"clockwise270"`
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, EnOceanBridgeDirection
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.en_ocean_service.services_enocean_device_put(
    service_device_guid_="123e4567-e89b-12d3-a456-426614174000",
    device_guid="b72726c9-0a5c-409f-bde1-0a8bb7c205cd",
    product_guid="656829b2-4120-4c46-8e6b-221e5de200af",
    service_device_guid="f765f427-95c4-4e81-a37b-f78bf528193d",
    bridge_direction=EnOceanBridgeDirection.INGRESS,
    config={
        "orientation": "auto"
    },
    eur_id=4276495684,
    last_seen=datetime.datetime.fromisoformat("1970-01-01T00:00:00+00:00"),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**service_device_guid:** `str` — A virtual device guid.
    
</dd>
</dl>

<dl>
<dd>

**request:** `EnOceanServiceDevice` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.en_ocean_service.<a href="src/fern/en_ocean_service/client.py#L393-L425">services_enocean_devices_id_delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete an individual enOcean service device
</dd>
</dl>
</dd>
</dl>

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

client.en_ocean_service.services_enocean_devices_id_delete(
    service_device_guid="123e4567-e89b-12d3-a456-426614174000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**service_device_guid:** `str` — A virtual device guid.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.en_ocean_service.<a href="src/fern/en_ocean_service/client.py#L427-L460">services_enocean_devices_id_config_get</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get individual enOcean service device custom configuration
</dd>
</dl>
</dd>
</dl>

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

client.en_ocean_service.services_enocean_devices_id_config_get(
    service_device_guid="123e4567-e89b-12d3-a456-426614174000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**service_device_guid:** `str` — A virtual device guid.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.en_ocean_service.<a href="src/fern/en_ocean_service/client.py#L462-L502">services_enocean_device_config_put</a>(...) -> EnOceanServiceDevice</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update enocean device configuration
</dd>
</dl>
</dd>
</dl>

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

client.en_ocean_service.services_enocean_device_config_put(
    service_device_guid="123e4567-e89b-12d3-a456-426614174000",
    request={
        "orientation": "clockwise180"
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

**service_device_guid:** `str` — A virtual device guid.
    
</dd>
</dl>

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

<details><summary><code>client.en_ocean_service.<a href="src/fern/en_ocean_service/client.py#L504-L530">services_enocean_scan_get</a>() -> typing.List[EnOceanScanResult]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get results of scan procedure
</dd>
</dl>
</dd>
</dl>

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

client.en_ocean_service.services_enocean_scan_get()

```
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

<details><summary><code>client.en_ocean_service.<a href="src/fern/en_ocean_service/client.py#L532-L567">services_enocean_scan_post</a>(...) -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Initiate scan procedure for enocean teach-in devices

The request body contains the scan duration in seconds.

The minimum scan duration is 15 seconds.
</dd>
</dl>
</dd>
</dl>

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

client.en_ocean_service.services_enocean_scan_post(
    duration=60,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**duration:** `typing.Optional[int]` — Duration of the scan in seconds
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.en_ocean_service.<a href="src/fern/en_ocean_service/client.py#L569-L596">services_enocean_status_get</a>() -> EnOceanStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get EnOcean status

If the EnOcean module has been found, it's 200 "health": "ok".
Otherwise the EnOcean endpoint is deactivated and the response is 404.
</dd>
</dl>
</dd>
</dl>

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

client.en_ocean_service.services_enocean_status_get()

```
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

## Matter Service
<details><summary><code>client.matter_service.<a href="src/fern/matter_service/client.py#L36-L60">services_matter_get</a>() -> MatterService</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get matter infos
</dd>
</dl>
</dd>
</dl>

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

client.matter_service.services_matter_get()

```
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

<details><summary><code>client.matter_service.<a href="src/fern/matter_service/client.py#L62-L86">services_matter_delete</a>() -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

With this request, matter will be reset to factory settings. This includes resetting all devices
</dd>
</dl>
</dd>
</dl>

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

client.matter_service.services_matter_delete()

```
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

<details><summary><code>client.matter_service.<a href="src/fern/matter_service/client.py#L88-L114">services_matter_devices_get</a>() -> typing.List[MatterServiceDevice]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get Matter Service
</dd>
</dl>
</dd>
</dl>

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

client.matter_service.services_matter_devices_get()

```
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

<details><summary><code>client.matter_service.<a href="src/fern/matter_service/client.py#L116-L155">services_matter_devices_post</a>(...) -> MatterServiceDevice</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create Matter Service
</dd>
</dl>
</dd>
</dl>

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

client.matter_service.services_matter_devices_post(
    device_guid="d05e3d91-3dae-49b0-a386-5234449f9655",
    product_guid="2b046bb5-6bcd-4d41-9c5c-01bac63ebc1d",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `ServiceDeviceCreationInfo` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.matter_service.<a href="src/fern/matter_service/client.py#L157-L180">services_matter_devices_delete</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove all Matter Service
</dd>
</dl>
</dd>
</dl>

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

client.matter_service.services_matter_devices_delete()

```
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

<details><summary><code>client.matter_service.<a href="src/fern/matter_service/client.py#L182-L213">services_matter_device_get</a>(...) -> MatterServiceDevice</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get individual matter device
</dd>
</dl>
</dd>
</dl>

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

client.matter_service.services_matter_device_get(
    service_device_guid="123e4567-e89b-12d3-a456-426614174000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**service_device_guid:** `str` — A virtual device guid.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.matter_service.<a href="src/fern/matter_service/client.py#L215-L287">services_matter_device_put</a>(...) -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update matter device
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Channels
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.matter_service.services_matter_device_put(
    service_device_guid_="123e4567-e89b-12d3-a456-426614174000",
    device_guid="d05e3d91-3dae-49b0-a386-5234449f9655",
    product_guid="2b046bb5-6bcd-4d41-9c5c-01bac63ebc1d",
    service_device_guid="10ca150b-e2d8-47e6-a643-37e7a46d30d3",
    config=Channels(
        channels=[{"enabled": True, "endpointId": 13, "features": [{"lift": "enabled", "tilt": "enabled"}], "identifier": "targetPosition"}],
    ),
    endpoint_id=12,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**service_device_guid:** `str` — A virtual device guid.
    
</dd>
</dl>

<dl>
<dd>

**request:** `MatterServiceDevice` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.matter_service.<a href="src/fern/matter_service/client.py#L289-L320">services_matter_device_delete</a>(...) -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete matter device
</dd>
</dl>
</dd>
</dl>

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

client.matter_service.services_matter_device_delete(
    service_device_guid="123e4567-e89b-12d3-a456-426614174000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**service_device_guid:** `str` — A virtual device guid.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.matter_service.<a href="src/fern/matter_service/client.py#L322-L355">get_services_matter_devices_service_device_guid_config</a>(...) -> MatterConfig</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get config information about a specific matter service device.
</dd>
</dl>
</dd>
</dl>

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

client.matter_service.get_services_matter_devices_service_device_guid_config(
    service_device_guid="123e4567-e89b-12d3-a456-426614174000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**service_device_guid:** `str` — A virtual device guid.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.matter_service.<a href="src/fern/matter_service/client.py#L357-L417">put_services_matter_devices_service_device_guid_config</a>(...) -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Change the configuration about a specific matter service device, including the features like latching or momentarySwitch
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, Channels
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.matter_service.put_services_matter_devices_service_device_guid_config(
    service_device_guid="123e4567-e89b-12d3-a456-426614174000",
    request=Channels(
        channels=[{"enabled": True, "endpointId": 14, "feature": "latching", "identifier": "inputChannel2"}, {"enabled": False, "feature": "latching", "identifier": "inputBridged"}, {"enabled": True, "endpointId": 18, "feature": "latching", "identifier": "inputChannel1"}],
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

**service_device_guid:** `str` — A virtual device guid.
    
</dd>
</dl>

<dl>
<dd>

**request:** `MatterConfig` 
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.system.<a href="src/fern/system/client.py#L33-L57">get</a>() -> SystemGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get system information about the device.
</dd>
</dl>
</dd>
</dl>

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

client.system.get()

```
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

<details><summary><code>client.system.<a href="src/fern/system/client.py#L59-L111">put</a>(...) -> SystemPutResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes all writeable fields of the system structure

> Currently only the product.productName field is writeable. All other fields have to be added as well.

Successful requests will return the same response as the `Get system information` request.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, InfosObject, ProductObject, ManufacturerObject
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.system.put(
    infos=InfosObject(
        software_version="1.16.0-alpha.0",
    ),
    product=ProductObject(
        manufacturer=ManufacturerObject(
            name="Eltako",
            website="https://www.eltako.com/",
        ),
        product_guid="b7580625-4e9f-473b-afe4-29e0c073744a",
        product_name="EUD64-Kitchen",
        product_type="ELTAKO-EUD64NPN-IPM",
        serial_number="akpxrf9guk",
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

**infos:** `typing.Optional[InfosObject]` 
    
</dd>
</dl>

<dl>
<dd>

**product:** `typing.Optional[ProductObject]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.system.<a href="src/fern/system/client.py#L113-L141">delete</a>() -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Perform a factory reset.

**This will delete all user defined data from the device and cannot be undone!**

> A successful factory reset is indicated via beep signal (3x short and 3x long) after the device has rebooted. This procedure might take some time.
</dd>
</dl>
</dd>
</dl>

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

client.system.delete()

```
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

## User Management
<details><summary><code>client.user_management.<a href="src/fern/user_management/client.py#L31-L56">users_get</a>() -> typing.List[AutomationResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Information about all users.
This is only possible for the admin user
</dd>
</dl>
</dd>
</dl>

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

client.user_management.users_get()

```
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

<details><summary><code>client.user_management.<a href="src/fern/user_management/client.py#L58-L89">users_username_get</a>(...) -> UserInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Information about a user
</dd>
</dl>
</dd>
</dl>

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

client.user_management.users_username_get(
    user_name="admin",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_name:** `str` — A user name used for authentication.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_management.<a href="src/fern/user_management/client.py#L91-L140">users_username_password_put</a>(...) -> ResponseItem</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Change the password of the user.
The default password of the `admin` user is equal to the `proof_of_possession`.
For security reasons, the password should be changed after the first login.
API keys created beforehand will still work, but the new password is required for future API key creation.
</dd>
</dl>
</dd>
</dl>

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

client.user_management.users_username_password_put(
    user_name="admin",
    new_password="new_password",
    old_password="proof_of_possession",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_name:** `str` — A user name used for authentication.
    
</dd>
</dl>

<dl>
<dd>

**new_password:** `str` — The new password
    
</dd>
</dl>

<dl>
<dd>

**old_password:** `str` — The old password. Equal to the proof of possession by default.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

