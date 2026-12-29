# Reference
## Operations
<details><summary><code>client.operations.<a href="src/fern/operations/client.py#L26-L53">list</a>(...) -> OperationsList</code></summary>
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

client.operations.list(
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L38-L83">listbysubscription</a>(...) -> DataBoxEdgeDeviceList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets all the data box edge/gateway devices in a subscription.
</dd>
</dl>
</dd>
</dl>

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

client.devices.listbysubscription(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[str]` — Specify $expand=details to populate additional fields related to the resource or Specify $skipToken=<token> to populate the next page in the list.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L85-L139">listbyresourcegroup</a>(...) -> DataBoxEdgeDeviceList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets all the data box edge/gateway devices in a resource group.
</dd>
</dl>
</dd>
</dl>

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

client.devices.listbyresourcegroup(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[str]` — Specify $expand=details to populate additional fields related to the resource or Specify $skipToken=<token> to populate the next page in the list.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L141-L192">get</a>(...) -> DataBoxEdgeDevice</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the properties of the data box edge/gateway device.
</dd>
</dl>
</dd>
</dl>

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

client.devices.get(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L194-L288">createorupdate</a>(...) -> DataBoxEdgeDevice</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates or updates a Data Box Edge/Gateway resource.
</dd>
</dl>
</dd>
</dl>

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

client.devices.createorupdate(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
    location="location",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request:** `DataBoxEdgeDevice` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L290-L340">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the data box edge/gateway device.
</dd>
</dl>
</dd>
</dl>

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

client.devices.delete(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L342-L402">update</a>(...) -> DataBoxEdgeDevice</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Modifies a Data Box Edge/Gateway resource.
</dd>
</dl>
</dd>
</dl>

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

client.devices.update(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**tags:** `typing.Optional[typing.Dict[str, str]]` — The tags attached to the Data Box Edge/Gateway resource.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L404-L452">downloadupdates</a>(...)</code></summary>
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

client.devices.downloadupdates(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L454-L505">getextendedinformation</a>(...) -> DataBoxEdgeDeviceExtendedInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets additional information for the specified data box edge/gateway device.
</dd>
</dl>
</dd>
</dl>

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

client.devices.getextendedinformation(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L507-L555">installupdates</a>(...)</code></summary>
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

client.devices.installupdates(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L557-L608">getnetworksettings</a>(...) -> NetworkSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the network settings of the specified data box edge/gateway device.
</dd>
</dl>
</dd>
</dl>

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

client.devices.getnetworksettings(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L610-L658">scanforupdates</a>(...)</code></summary>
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

client.devices.scanforupdates(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L660-L744">createorupdatesecuritysettings</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the security settings on a data box edge/gateway device.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SecuritySettingsProperties, AsymmetricEncryptedSecret, AsymmetricEncryptedSecretEncryptionAlgorithm
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.devices.createorupdatesecuritysettings(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
    properties=SecuritySettingsProperties(
        device_admin_password=AsymmetricEncryptedSecret(
            encryption_algorithm=AsymmetricEncryptedSecretEncryptionAlgorithm.NONE,
            value="value",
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

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**properties:** `SecuritySettingsProperties` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` — The path ID that uniquely identifies the object.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The object name.
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[str]` — The hierarchical type of the object.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L746-L795">getupdatesummary</a>(...) -> UpdateSummary</code></summary>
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

client.devices.getupdatesummary(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.devices.<a href="src/fern/devices/client.py#L797-L859">uploadcertificate</a>(...) -> UploadCertificateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Uploads registration certificate for the device.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RawCertificateData
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.devices.uploadcertificate(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
    properties=RawCertificateData(
        certificate="certificate",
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

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**properties:** `RawCertificateData` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Alerts
<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L27-L78">listbydataboxedgedevice</a>(...) -> AlertList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets all the alerts for a data box edge/gateway device.
</dd>
</dl>
</dd>
</dl>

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

client.alerts.listbydataboxedgedevice(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alerts.<a href="src/fern/alerts/client.py#L80-L139">get</a>(...) -> Alert</code></summary>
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

client.alerts.get(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name="159a00c7-8543-4343-9435-263ac87df3bb",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The alert name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Bandwidthschedules
<details><summary><code>client.bandwidthschedules.<a href="src/fern/bandwidthschedules/client.py#L31-L82">listbydataboxedgedevice</a>(...) -> BandwidthSchedulesList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets all the bandwidth schedules for a data box edge/gateway device.
</dd>
</dl>
</dd>
</dl>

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

client.bandwidthschedules.listbydataboxedgedevice(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.bandwidthschedules.<a href="src/fern/bandwidthschedules/client.py#L84-L145">get</a>(...) -> BandwidthSchedule</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the properties of the specified bandwidth schedule.
</dd>
</dl>
</dd>
</dl>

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

client.bandwidthschedules.get(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name="bandwidth-1",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The bandwidth schedule name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.bandwidthschedules.<a href="src/fern/bandwidthschedules/client.py#L147-L237">createorupdate</a>(...) -> BandwidthSchedule</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates or updates a bandwidth schedule.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, BandwidthScheduleProperties, BandwidthSchedulePropertiesDaysItem
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.bandwidthschedules.createorupdate(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name_="bandwidth-1",
    api_version="api-version",
    properties=BandwidthScheduleProperties(
        days=[
            BandwidthSchedulePropertiesDaysItem.SUNDAY
        ],
        rate_in_mbps=1,
        start="start",
        stop="stop",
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

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The bandwidth schedule name which needs to be added/updated.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request:** `BandwidthSchedule` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.bandwidthschedules.<a href="src/fern/bandwidthschedules/client.py#L239-L299">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the specified bandwidth schedule.
</dd>
</dl>
</dd>
</dl>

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

client.bandwidthschedules.delete(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name="bandwidth-1",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The bandwidth schedule name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Jobs
<details><summary><code>client.jobs.<a href="src/fern/jobs/client.py#L26-L85">get</a>(...) -> Job</code></summary>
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

client.jobs.get(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name="159a00c7-8543-4343-9435-263ac87df3bb",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The job name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Operationsstatus
<details><summary><code>client.operationsstatus.<a href="src/fern/operationsstatus/client.py#L26-L85">get</a>(...) -> Job</code></summary>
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

client.operationsstatus.get(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name="159a00c7-8543-4343-9435-263ac87df3bb",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The job name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Orders
<details><summary><code>client.orders.<a href="src/fern/orders/client.py#L31-L80">listbydataboxedgedevice</a>(...) -> OrderList</code></summary>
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

client.orders.listbydataboxedgedevice(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.orders.<a href="src/fern/orders/client.py#L82-L131">get</a>(...) -> Order</code></summary>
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

client.orders.get(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.orders.<a href="src/fern/orders/client.py#L133-L205">createorupdate</a>(...) -> Order</code></summary>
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

client.orders.createorupdate(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Order` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.orders.<a href="src/fern/orders/client.py#L207-L255">delete</a>(...)</code></summary>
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

client.orders.delete(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Roles
<details><summary><code>client.roles.<a href="src/fern/roles/client.py#L31-L82">listbydataboxedgedevice</a>(...) -> RoleList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists all the roles configured in a data box edge/gateway device.
</dd>
</dl>
</dd>
</dl>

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

client.roles.listbydataboxedgedevice(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.roles.<a href="src/fern/roles/client.py#L84-L145">get</a>(...) -> Role</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a specific role by name.
</dd>
</dl>
</dd>
</dl>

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

client.roles.get(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name="IoTRole1",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The role name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.roles.<a href="src/fern/roles/client.py#L147-L229">createorupdate</a>(...) -> Role</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create or update a role.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, RoleKind
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.roles.createorupdate(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name_="IoTRole1",
    api_version="api-version",
    kind=RoleKind.IOT,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The role name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Role` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.roles.<a href="src/fern/roles/client.py#L231-L291">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the role on the data box edge device.
</dd>
</dl>
</dd>
</dl>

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

client.roles.delete(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name="IoTRole1",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The role name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L31-L80">listbydataboxedgedevice</a>(...) -> ShareList</code></summary>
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

client.shares.listbydataboxedgedevice(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L82-L141">get</a>(...) -> Share</code></summary>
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

client.shares.get(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name="smbshare",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The share name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L143-L232">createorupdate</a>(...) -> Share</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ShareProperties, SharePropertiesAccessProtocol, SharePropertiesMonitoringStatus, SharePropertiesShareStatus
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.shares.createorupdate(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name_="smbshare",
    api_version="api-version",
    properties=ShareProperties(
        access_protocol=SharePropertiesAccessProtocol.SMB,
        monitoring_status=SharePropertiesMonitoringStatus.ENABLED,
        share_status=SharePropertiesShareStatus.ONLINE,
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

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The share name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Share` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L234-L294">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the share on the data box edge/gateway device.
</dd>
</dl>
</dd>
</dl>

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

client.shares.delete(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name="smbshare",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The share name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.shares.<a href="src/fern/shares/client.py#L296-L354">refresh</a>(...)</code></summary>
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

client.shares.refresh(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name="smbshare",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The share name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Storageaccountcredentials
<details><summary><code>client.storageaccountcredentials.<a href="src/fern/storageaccountcredentials/client.py#L31-L80">listbydataboxedgedevice</a>(...) -> StorageAccountCredentialList</code></summary>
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

client.storageaccountcredentials.listbydataboxedgedevice(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.storageaccountcredentials.<a href="src/fern/storageaccountcredentials/client.py#L82-L143">get</a>(...) -> StorageAccountCredential</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the properties of the specified storage account credential.
</dd>
</dl>
</dd>
</dl>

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

client.storageaccountcredentials.get(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name="sac1",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The storage account credential name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.storageaccountcredentials.<a href="src/fern/storageaccountcredentials/client.py#L145-L235">createorupdate</a>(...) -> StorageAccountCredential</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates or updates the storage account credential.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, StorageAccountCredentialProperties, StorageAccountCredentialPropertiesAccountType, StorageAccountCredentialPropertiesSslStatus
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.storageaccountcredentials.createorupdate(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name_="sac1",
    api_version="api-version",
    properties=StorageAccountCredentialProperties(
        account_type=StorageAccountCredentialPropertiesAccountType.GENERAL_PURPOSE_STORAGE,
        alias="alias",
        ssl_status=StorageAccountCredentialPropertiesSslStatus.ENABLED,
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

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The storage account credential name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request:** `StorageAccountCredential` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.storageaccountcredentials.<a href="src/fern/storageaccountcredentials/client.py#L237-L297">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the storage account credential.
</dd>
</dl>
</dd>
</dl>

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

client.storageaccountcredentials.delete(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name="sac1",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The storage account credential name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Triggers
<details><summary><code>client.triggers.<a href="src/fern/triggers/client.py#L31-L91">listbydataboxedgedevice</a>(...) -> TriggerList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists all the triggers configured in the device.
</dd>
</dl>
</dd>
</dl>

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

client.triggers.listbydataboxedgedevice(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[str]` — Specify $filter='CustomContextTag eq <tag>' to filter on custom context tag property
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.triggers.<a href="src/fern/triggers/client.py#L93-L154">get</a>(...) -> Trigger</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a specific trigger by name.
</dd>
</dl>
</dd>
</dl>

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

client.triggers.get(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name="trigger1",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The trigger name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.triggers.<a href="src/fern/triggers/client.py#L156-L238">createorupdate</a>(...) -> Trigger</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates or updates a trigger.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, TriggerKind
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.triggers.createorupdate(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name_="trigger1",
    api_version="api-version",
    kind=TriggerKind.FILE_EVENT,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — Creates or updates a trigger
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The trigger name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Trigger` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.triggers.<a href="src/fern/triggers/client.py#L240-L300">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the trigger on the gateway device.
</dd>
</dl>
</dd>
</dl>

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

client.triggers.delete(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name="trigger1",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The trigger name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.users.<a href="src/fern/users/client.py#L31-L82">listbydataboxedgedevice</a>(...) -> UserList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets all the users registered on a data box edge/gateway device.
</dd>
</dl>
</dd>
</dl>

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

client.users.listbydataboxedgedevice(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L84-L145">get</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the properties of the specified user.
</dd>
</dl>
</dd>
</dl>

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

client.users.get(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name="user1",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The user name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L147-L228">createorupdate</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new user or updates an existing user's information on a data box edge/gateway device.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, UserProperties
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.createorupdate(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name_="user1",
    api_version="api-version",
    properties=UserProperties(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The user name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request:** `User` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L230-L290">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the user on a databox edge/gateway device.
</dd>
</dl>
</dd>
</dl>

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

client.users.delete(
    subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
    resource_group_name="GroupForEdgeAutomation",
    device_name="testedgedevice",
    name="user1",
    api_version="api-version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**subscription_id:** `str` — The subscription ID.
    
</dd>
</dl>

<dl>
<dd>

**resource_group_name:** `str` — The resource group name.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `str` — The device name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The user name.
    
</dd>
</dl>

<dl>
<dd>

**api_version:** `str` — The API version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

