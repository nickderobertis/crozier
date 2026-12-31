# Reference
## Autoscale Settings
<details><summary><code>client.autoscale_settings.<a href="src/fern/autoscale_settings/client.py#L29-L72">get_autoscale_settings</a>(...) -> Autoscale</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the device autoscale (virtualization) settings for the
specified location.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.autoscale_settings.get_autoscale_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**folder:** `typing.Optional[str]` — The folder in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**snippet:** `typing.Optional[str]` — The snippet in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**device:** `typing.Optional[str]` — The device in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.autoscale_settings.<a href="src/fern/autoscale_settings/client.py#L74-L106">create_autoscale_settings</a>(...) -> Autoscale</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create new device autoscale (virtualization) settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AutoscaleFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.autoscale_settings.create_autoscale_settings(
    request=AutoscaleFolder(
        folder="My Folder",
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

**request:** `Autoscale` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.autoscale_settings.<a href="src/fern/autoscale_settings/client.py#L108-L140">update_autoscale_settings</a>(...) -> Autoscale</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the device autoscale (virtualization) settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AutoscaleFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.autoscale_settings.update_autoscale_settings(
    request=AutoscaleFolder(
        folder="My Folder",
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

**request:** `Autoscale` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.autoscale_settings.<a href="src/fern/autoscale_settings/client.py#L142-L183">delete_autoscale_settings</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the device autoscale (virtualization) settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.autoscale_settings.delete_autoscale_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**folder:** `typing.Optional[str]` — The folder in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**snippet:** `typing.Optional[str]` — The snippet in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**device:** `typing.Optional[str]` — The device in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Authentication Settings
<details><summary><code>client.authentication_settings.<a href="src/fern/authentication_settings/client.py#L29-L71">list_authentication_settings</a>(...) -> typing.List[AuthenticationSettings]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of device authentication settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.authentication_settings.list_authentication_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**folder:** `typing.Optional[str]` — The folder in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**snippet:** `typing.Optional[str]` — The snippet in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**device:** `typing.Optional[str]` — The device in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authentication_settings.<a href="src/fern/authentication_settings/client.py#L73-L105">create_authentication_settings</a>(...) -> AuthenticationSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create new device authentication settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AuthenticationSettingsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.authentication_settings.create_authentication_settings(
    request=AuthenticationSettingsFolder(
        folder="My Folder",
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

**request:** `AuthenticationSettings` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authentication_settings.<a href="src/fern/authentication_settings/client.py#L107-L138">get_authentication_settings_by_id</a>(...) -> AuthenticationSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve existing device authentication settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.authentication_settings.get_authentication_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authentication_settings.<a href="src/fern/authentication_settings/client.py#L140-L178">update_authentication_settings_by_id</a>(...) -> AuthenticationSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the device authentication settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AuthenticationSettingsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.authentication_settings.update_authentication_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
    request=AuthenticationSettingsFolder(
        folder="My Folder",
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

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request:** `AuthenticationSettings` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authentication_settings.<a href="src/fern/authentication_settings/client.py#L180-L210">delete_authentication_settings_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the device authentication settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.authentication_settings.delete_authentication_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Content-ID Settings
<details><summary><code>client.content_id_settings.<a href="src/fern/content_id_settings/client.py#L29-L71">list_content_id_settings</a>(...) -> typing.List[ContentIdSettings]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of Content-ID settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.content_id_settings.list_content_id_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**folder:** `typing.Optional[str]` — The folder in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**snippet:** `typing.Optional[str]` — The snippet in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**device:** `typing.Optional[str]` — The device in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.content_id_settings.<a href="src/fern/content_id_settings/client.py#L73-L105">create_content_id_settings</a>(...) -> ContentIdSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create new Content-ID settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ContentIdSettingsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.content_id_settings.create_content_id_settings(
    request=ContentIdSettingsFolder(
        folder="My Folder",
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

**request:** `ContentIdSettings` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.content_id_settings.<a href="src/fern/content_id_settings/client.py#L107-L138">get_content_id_settings_by_id</a>(...) -> ContentIdSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve existing Content-ID settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.content_id_settings.get_content_id_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.content_id_settings.<a href="src/fern/content_id_settings/client.py#L140-L178">update_content_id_settings_by_id</a>(...) -> ContentIdSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the Content-ID settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ContentIdSettingsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.content_id_settings.update_content_id_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
    request=ContentIdSettingsFolder(
        folder="My Folder",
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

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request:** `ContentIdSettings` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.content_id_settings.<a href="src/fern/content_id_settings/client.py#L180-L210">delete_content_id_settings_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the Content-ID settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.content_id_settings.delete_content_id_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Content Cloud Settings
<details><summary><code>client.content_cloud_settings.<a href="src/fern/content_cloud_settings/client.py#L29-L71">list_content_cloud_settings</a>(...) -> typing.List[ContentCloudSettings]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of Content Cloud settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.content_cloud_settings.list_content_cloud_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**folder:** `typing.Optional[str]` — The folder in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**snippet:** `typing.Optional[str]` — The snippet in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**device:** `typing.Optional[str]` — The device in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.content_cloud_settings.<a href="src/fern/content_cloud_settings/client.py#L73-L105">create_content_cloud_settings</a>(...) -> ContentCloudSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create new Content Cloud settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ContentCloudSettingsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.content_cloud_settings.create_content_cloud_settings(
    request=ContentCloudSettingsFolder(
        folder="My Folder",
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

**request:** `ContentCloudSettings` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.content_cloud_settings.<a href="src/fern/content_cloud_settings/client.py#L107-L138">get_content_cloud_settings_by_id</a>(...) -> ContentCloudSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve existing Content Cloud settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.content_cloud_settings.get_content_cloud_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.content_cloud_settings.<a href="src/fern/content_cloud_settings/client.py#L140-L178">update_content_cloud_settings_by_id</a>(...) -> ContentCloudSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the Content Cloud settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ContentCloudSettingsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.content_cloud_settings.update_content_cloud_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
    request=ContentCloudSettingsFolder(
        folder="My Folder",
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

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request:** `ContentCloudSettings` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.content_cloud_settings.<a href="src/fern/content_cloud_settings/client.py#L180-L210">delete_content_cloud_settings_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the Content Cloud settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.content_cloud_settings.delete_content_cloud_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Device Context Segment Association
<details><summary><code>client.device_context_segment_association.<a href="src/fern/device_context_segment_association/client.py#L30-L72">list_device_context_segment_association</a>(...) -> ListDeviceContextSegmentAssociationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of device context segment associations.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.device_context_segment_association.list_device_context_segment_association()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[str]` — The name of the resource
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — The offset into the list of results returned
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of results per page
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.device_context_segment_association.<a href="src/fern/device_context_segment_association/client.py#L74-L108">create_device_context_segment_association</a>(...) -> DeviceContextSegmentAssociation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new device context segment association.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, DeviceContextSegmentAssociationFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.device_context_segment_association.create_device_context_segment_association(
    request=DeviceContextSegmentAssociationFolder(
        folder="My Folder",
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

**request:** `DeviceContextSegmentAssociation` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.device_context_segment_association.<a href="src/fern/device_context_segment_association/client.py#L110-L145">delete_device_context_segment_association_by_name</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete one or more device context segment associations by name.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.device_context_segment_association.delete_device_context_segment_association_by_name(
    name=[
        "name"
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

**name:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — The name of the device context segment associations to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.device_context_segment_association.<a href="src/fern/device_context_segment_association/client.py#L147-L178">get_device_context_segment_association_by_id</a>(...) -> DeviceContextSegmentAssociation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve an existing device context segment association by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.device_context_segment_association.get_device_context_segment_association_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.device_context_segment_association.<a href="src/fern/device_context_segment_association/client.py#L180-L222">update_device_context_segment_association_by_id</a>(...) -> DeviceContextSegmentAssociation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update an existing device context segment association.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, DeviceContextSegmentAssociationFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.device_context_segment_association.update_device_context_segment_association_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
    request=DeviceContextSegmentAssociationFolder(
        folder="My Folder",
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

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request:** `DeviceContextSegmentAssociation` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.device_context_segment_association.<a href="src/fern/device_context_segment_association/client.py#L224-L256">delete_device_context_segment_association_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a device context segment association by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.device_context_segment_association.delete_device_context_segment_association_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Device Redistribution Collector Settings
<details><summary><code>client.device_redistribution_collector_settings.<a href="src/fern/device_redistribution_collector_settings/client.py#L32-L74">list_device_redistribution_collector_settings</a>(...) -> typing.List[DeviceRedistributionCollector]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of device redistribution collector settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.device_redistribution_collector_settings.list_device_redistribution_collector_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**folder:** `typing.Optional[str]` — The folder in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**snippet:** `typing.Optional[str]` — The snippet in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**device:** `typing.Optional[str]` — The device in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.device_redistribution_collector_settings.<a href="src/fern/device_redistribution_collector_settings/client.py#L76-L110">create_device_redistribution_collector_settings</a>(...) -> DeviceRedistributionCollector</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create new device redistribution collector settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, DeviceRedistributionCollectorFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.device_redistribution_collector_settings.create_device_redistribution_collector_settings(
    request=DeviceRedistributionCollectorFolder(
        folder="My Folder",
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

**request:** `DeviceRedistributionCollector` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.device_redistribution_collector_settings.<a href="src/fern/device_redistribution_collector_settings/client.py#L112-L145">get_device_redistribution_collector_settings_by_id</a>(...) -> DeviceRedistributionCollector</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve existing device redistribution collector settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.device_redistribution_collector_settings.get_device_redistribution_collector_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.device_redistribution_collector_settings.<a href="src/fern/device_redistribution_collector_settings/client.py#L147-L189">update_device_redistribution_collector_settings_by_id</a>(...) -> DeviceRedistributionCollector</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the device redistribution collector settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, DeviceRedistributionCollectorFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.device_redistribution_collector_settings.update_device_redistribution_collector_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
    request=DeviceRedistributionCollectorFolder(
        folder="My Folder",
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

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request:** `DeviceRedistributionCollector` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.device_redistribution_collector_settings.<a href="src/fern/device_redistribution_collector_settings/client.py#L191-L223">delete_device_redistribution_collector_settings_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the device redistribution collector settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.device_redistribution_collector_settings.delete_device_redistribution_collector_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## General Settings
<details><summary><code>client.general_settings.<a href="src/fern/general_settings/client.py#L29-L71">list_general_settings</a>(...) -> typing.List[GeneralSettings]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of general settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.general_settings.list_general_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**folder:** `typing.Optional[str]` — The folder in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**snippet:** `typing.Optional[str]` — The snippet in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**device:** `typing.Optional[str]` — The device in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.general_settings.<a href="src/fern/general_settings/client.py#L73-L105">create_general_settings</a>(...) -> GeneralSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create new general settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, GeneralSettingsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.general_settings.create_general_settings(
    request=GeneralSettingsFolder(
        folder="My Folder",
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

**request:** `GeneralSettings` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.general_settings.<a href="src/fern/general_settings/client.py#L107-L138">get_general_settings_by_id</a>(...) -> GeneralSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve existing general settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.general_settings.get_general_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.general_settings.<a href="src/fern/general_settings/client.py#L140-L176">update_general_settings_by_id</a>(...) -> GeneralSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the device redistribution collector settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, GeneralSettingsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.general_settings.update_general_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
    request=GeneralSettingsFolder(
        folder="My Folder",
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

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request:** `GeneralSettings` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.general_settings.<a href="src/fern/general_settings/client.py#L178-L208">delete_general_settings_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the general settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.general_settings.delete_general_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## High Availability Configurations
<details><summary><code>client.high_availability_configurations.<a href="src/fern/high_availability_configurations/client.py#L37-L68">get_ha_configuration</a>(...) -> HaConfigurations</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve high availability configuration for a device.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.high_availability_configurations.get_ha_configuration(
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

**device:** `str` — Device ID (numeric only)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.high_availability_configurations.<a href="src/fern/high_availability_configurations/client.py#L70-L151">create_ha_configuration</a>(...) -> HaConfigurations</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create high availability configuration for a device.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, HaConfigurationsInterface, HaConfigurationsInterfaceHa1, HaConfigurationsInterfaceHa2, HaConfigurationsGroup, HaConfigurationsGroupElectionOption, HaConfigurationsGroupElectionOptionHaRole, HaConfigurationsGroupMode
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.high_availability_configurations.create_ha_configuration(
    interface=HaConfigurationsInterface(
        ha1=HaConfigurationsInterfaceHa1(
            port="management",
        ),
        ha2=HaConfigurationsInterfaceHa2(
            port="port",
            ip_address="ip_address",
            netmask="netmask",
        ),
    ),
    group=HaConfigurationsGroup(
        group_id="1",
        election_option=HaConfigurationsGroupElectionOption(
            ha_role=HaConfigurationsGroupElectionOptionHaRole.PRIMARY,
        ),
        peer_ip="peer_ip",
        peer_serial="peer_serial",
        mode=HaConfigurationsGroupMode(),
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

**request:** `HaConfigurations` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.high_availability_configurations.<a href="src/fern/high_availability_configurations/client.py#L153-L234">update_ha_configuration</a>(...) -> HaConfigurations</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update high availability configuration for a device.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, HaConfigurationsInterface, HaConfigurationsInterfaceHa1, HaConfigurationsInterfaceHa2, HaConfigurationsGroup, HaConfigurationsGroupElectionOption, HaConfigurationsGroupElectionOptionHaRole, HaConfigurationsGroupMode
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.high_availability_configurations.update_ha_configuration(
    interface=HaConfigurationsInterface(
        ha1=HaConfigurationsInterfaceHa1(
            port="management",
        ),
        ha2=HaConfigurationsInterfaceHa2(
            port="port",
            ip_address="ip_address",
            netmask="netmask",
        ),
    ),
    group=HaConfigurationsGroup(
        group_id="1",
        election_option=HaConfigurationsGroupElectionOption(
            ha_role=HaConfigurationsGroupElectionOptionHaRole.PRIMARY,
        ),
        peer_ip="peer_ip",
        peer_serial="peer_serial",
        mode=HaConfigurationsGroupMode(),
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

**request:** `HaConfigurations` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.high_availability_configurations.<a href="src/fern/high_availability_configurations/client.py#L236-L267">delete_ha_configuration</a>(...) -> DeleteHaConfigurationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete high availability configuration for a device.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.high_availability_configurations.delete_ha_configuration(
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

**device:** `str` — Device ID (numeric only)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.high_availability_configurations.<a href="src/fern/high_availability_configurations/client.py#L269-L326">autocomplete_ha_ports</a>(...) -> HaConfigurationsAutocomplete</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get available port options for HA configuration.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.high_availability_configurations import AutocompleteHaPortsRequestInterfaceType

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.high_availability_configurations.autocomplete_ha_ports(
    device_id="device_id",
    interface_type=AutocompleteHaPortsRequestInterfaceType.HA1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**device_id:** `str` — Device ID
    
</dd>
</dl>

<dl>
<dd>

**interface_type:** `AutocompleteHaPortsRequestInterfaceType` — HA interface type
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of results per page
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — The offset into the list of results returned
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.high_availability_configurations.<a href="src/fern/high_availability_configurations/client.py#L328-L385">autocomplete_haip_addresses</a>(...) -> HaConfigurationsAutocomplete</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get available IP address options for HA configuration.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.high_availability_configurations import AutocompleteHaipAddressesRequestInterfaceType

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.high_availability_configurations.autocomplete_haip_addresses(
    device_id="device_id",
    interface_type=AutocompleteHaipAddressesRequestInterfaceType.HA1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**device_id:** `str` — Device ID
    
</dd>
</dl>

<dl>
<dd>

**interface_type:** `AutocompleteHaipAddressesRequestInterfaceType` — HA interface type
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of results per page
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — The offset into the list of results returned
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.high_availability_configurations.<a href="src/fern/high_availability_configurations/client.py#L387-L444">autocomplete_ha_netmasks</a>(...) -> HaConfigurationsAutocomplete</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get available netmask options for HA configuration.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.high_availability_configurations import AutocompleteHaNetmasksRequestInterfaceType

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.high_availability_configurations.autocomplete_ha_netmasks(
    device_id="device_id",
    interface_type=AutocompleteHaNetmasksRequestInterfaceType.HA1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**device_id:** `str` — Device ID
    
</dd>
</dl>

<dl>
<dd>

**interface_type:** `AutocompleteHaNetmasksRequestInterfaceType` — HA interface type
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of results per page
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — The offset into the list of results returned
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.high_availability_configurations.<a href="src/fern/high_availability_configurations/client.py#L446-L503">autocomplete_ha_gateways</a>(...) -> HaConfigurationsAutocomplete</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get available gateway options for HA configuration.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.high_availability_configurations import AutocompleteHaGatewaysRequestInterfaceType

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.high_availability_configurations.autocomplete_ha_gateways(
    device_id="device_id",
    interface_type=AutocompleteHaGatewaysRequestInterfaceType.HA1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**device_id:** `str` — Device ID
    
</dd>
</dl>

<dl>
<dd>

**interface_type:** `AutocompleteHaGatewaysRequestInterfaceType` — HA interface type
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of results per page
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — The offset into the list of results returned
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## High Availability Devices
<details><summary><code>client.high_availability_devices.<a href="src/fern/high_availability_devices/client.py#L26-L68">list_ha_devices</a>(...) -> ListHaDevicesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of high availability devices.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.high_availability_devices.list_ha_devices()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**folder:** `typing.Optional[str]` — The folder in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**snippet:** `typing.Optional[str]` — The snippet in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**device:** `typing.Optional[str]` — The device in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Management Interface Settings
<details><summary><code>client.management_interface_settings.<a href="src/fern/management_interface_settings/client.py#L29-L71">list_management_interface_settings</a>(...) -> typing.List[ManagementInterface]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of management interface settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.management_interface_settings.list_management_interface_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**folder:** `typing.Optional[str]` — The folder in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**snippet:** `typing.Optional[str]` — The snippet in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**device:** `typing.Optional[str]` — The device in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_interface_settings.<a href="src/fern/management_interface_settings/client.py#L73-L107">create_management_interface_settings</a>(...) -> ManagementInterface</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create new management interface settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ManagementInterfaceFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.management_interface_settings.create_management_interface_settings(
    request=ManagementInterfaceFolder(
        folder="My Folder",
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

**request:** `ManagementInterface` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_interface_settings.<a href="src/fern/management_interface_settings/client.py#L109-L140">get_management_interface_settings_by_id</a>(...) -> ManagementInterface</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve existing management interface settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.management_interface_settings.get_management_interface_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_interface_settings.<a href="src/fern/management_interface_settings/client.py#L142-L180">update_management_interface_settings_by_id</a>(...) -> ManagementInterface</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the management interface settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ManagementInterfaceFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.management_interface_settings.update_management_interface_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
    request=ManagementInterfaceFolder(
        folder="My Folder",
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

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request:** `ManagementInterface` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.management_interface_settings.<a href="src/fern/management_interface_settings/client.py#L182-L212">delete_management_interface_settings_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the management interface settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.management_interface_settings.delete_management_interface_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Login Banner Settings
<details><summary><code>client.login_banner_settings.<a href="src/fern/login_banner_settings/client.py#L29-L71">list_login_banner_settings</a>(...) -> typing.List[MotdBannerSettings]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of login banner settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.login_banner_settings.list_login_banner_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**folder:** `typing.Optional[str]` — The folder in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**snippet:** `typing.Optional[str]` — The snippet in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**device:** `typing.Optional[str]` — The device in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.login_banner_settings.<a href="src/fern/login_banner_settings/client.py#L73-L105">create_login_banner_settings</a>(...) -> MotdBannerSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create new login banner settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, MotdBannerSettingsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.login_banner_settings.create_login_banner_settings(
    request=MotdBannerSettingsFolder(
        folder="My Folder",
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

**request:** `MotdBannerSettings` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.login_banner_settings.<a href="src/fern/login_banner_settings/client.py#L107-L138">get_login_banner_settings_by_id</a>(...) -> MotdBannerSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve existing login banner settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.login_banner_settings.get_login_banner_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.login_banner_settings.<a href="src/fern/login_banner_settings/client.py#L140-L178">update_login_banner_settings_by_id</a>(...) -> MotdBannerSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the login banner settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, MotdBannerSettingsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.login_banner_settings.update_login_banner_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
    request=MotdBannerSettingsFolder(
        folder="My Folder",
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

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request:** `MotdBannerSettings` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.login_banner_settings.<a href="src/fern/login_banner_settings/client.py#L180-L210">delete_login_banner_settings_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the login banner settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.login_banner_settings.delete_login_banner_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Service Route Settings
<details><summary><code>client.service_route_settings.<a href="src/fern/service_route_settings/client.py#L29-L71">list_service_route_settings</a>(...) -> typing.List[ServiceRoute]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of service route settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.service_route_settings.list_service_route_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**folder:** `typing.Optional[str]` — The folder in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**snippet:** `typing.Optional[str]` — The snippet in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**device:** `typing.Optional[str]` — The device in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.service_route_settings.<a href="src/fern/service_route_settings/client.py#L73-L105">create_service_route_settings</a>(...) -> ServiceRoute</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create new service route settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ServiceRouteFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.service_route_settings.create_service_route_settings(
    request=ServiceRouteFolder(
        folder="My Folder",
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

**request:** `ServiceRoute` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.service_route_settings.<a href="src/fern/service_route_settings/client.py#L107-L138">get_service_route_settings_by_id</a>(...) -> ServiceRoute</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve existing service route settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.service_route_settings.get_service_route_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.service_route_settings.<a href="src/fern/service_route_settings/client.py#L140-L178">update_service_route_settings_by_id</a>(...) -> ServiceRoute</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the service route settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ServiceRouteFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.service_route_settings.update_service_route_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
    request=ServiceRouteFolder(
        folder="My Folder",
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

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request:** `ServiceRoute` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.service_route_settings.<a href="src/fern/service_route_settings/client.py#L180-L210">delete_service_route_settings_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the service route settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.service_route_settings.delete_service_route_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Service Settings
<details><summary><code>client.service_settings.<a href="src/fern/service_settings/client.py#L29-L71">list_service_settings</a>(...) -> typing.List[ServiceSettings]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of service settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.service_settings.list_service_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**folder:** `typing.Optional[str]` — The folder in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**snippet:** `typing.Optional[str]` — The snippet in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**device:** `typing.Optional[str]` — The device in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.service_settings.<a href="src/fern/service_settings/client.py#L73-L105">create_service_settings</a>(...) -> ServiceSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create new service settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ServiceSettingsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.service_settings.create_service_settings(
    request=ServiceSettingsFolder(
        folder="My Folder",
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

**request:** `ServiceSettings` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.service_settings.<a href="src/fern/service_settings/client.py#L107-L138">get_service_settings_by_id</a>(...) -> ServiceSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve existing service settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.service_settings.get_service_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.service_settings.<a href="src/fern/service_settings/client.py#L140-L176">update_service_settings_by_id</a>(...) -> ServiceSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the service settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ServiceSettingsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.service_settings.update_service_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
    request=ServiceSettingsFolder(
        folder="My Folder",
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

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request:** `ServiceSettings` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.service_settings.<a href="src/fern/service_settings/client.py#L178-L208">delete_service_settings_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the service settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.service_settings.delete_service_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Session Settings
<details><summary><code>client.session_settings.<a href="src/fern/session_settings/client.py#L29-L71">list_session_settings</a>(...) -> typing.List[SessionSettings]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of session settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.session_settings.list_session_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**folder:** `typing.Optional[str]` — The folder in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**snippet:** `typing.Optional[str]` — The snippet in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**device:** `typing.Optional[str]` — The device in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.session_settings.<a href="src/fern/session_settings/client.py#L73-L105">create_session_settings</a>(...) -> SessionSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create new session settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SessionSettingsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.session_settings.create_session_settings(
    request=SessionSettingsFolder(
        folder="My Folder",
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

**request:** `SessionSettings` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.session_settings.<a href="src/fern/session_settings/client.py#L107-L138">get_session_settings_by_id</a>(...) -> SessionSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve existing session settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.session_settings.get_session_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.session_settings.<a href="src/fern/session_settings/client.py#L140-L176">update_session_settings_by_id</a>(...) -> SessionSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the session settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SessionSettingsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.session_settings.update_session_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
    request=SessionSettingsFolder(
        folder="My Folder",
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

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request:** `SessionSettings` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.session_settings.<a href="src/fern/session_settings/client.py#L178-L208">delete_session_settings_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the session settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.session_settings.delete_session_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Session Timeouts Settings
<details><summary><code>client.session_timeouts_settings.<a href="src/fern/session_timeouts_settings/client.py#L29-L71">list_session_timeouts_settings</a>(...) -> typing.List[SessionTimeouts]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of session timeouts settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.session_timeouts_settings.list_session_timeouts_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**folder:** `typing.Optional[str]` — The folder in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**snippet:** `typing.Optional[str]` — The snippet in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**device:** `typing.Optional[str]` — The device in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.session_timeouts_settings.<a href="src/fern/session_timeouts_settings/client.py#L73-L105">create_session_timeouts_settings</a>(...) -> SessionTimeouts</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create new session timeouts settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SessionTimeoutsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.session_timeouts_settings.create_session_timeouts_settings(
    request=SessionTimeoutsFolder(
        folder="My Folder",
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

**request:** `SessionTimeouts` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.session_timeouts_settings.<a href="src/fern/session_timeouts_settings/client.py#L107-L138">get_session_timeouts_settings_by_id</a>(...) -> SessionTimeouts</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve existing session settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.session_timeouts_settings.get_session_timeouts_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.session_timeouts_settings.<a href="src/fern/session_timeouts_settings/client.py#L140-L178">update_session_timeouts_settings_by_id</a>(...) -> SessionTimeouts</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the session settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SessionTimeoutsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.session_timeouts_settings.update_session_timeouts_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
    request=SessionTimeoutsFolder(
        folder="My Folder",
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

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request:** `SessionTimeouts` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.session_timeouts_settings.<a href="src/fern/session_timeouts_settings/client.py#L180-L210">delete_session_timeouts_settings_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the session settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.session_timeouts_settings.delete_session_timeouts_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## TCP Settings
<details><summary><code>client.tcp_settings.<a href="src/fern/tcp_settings/client.py#L29-L71">list_tcp_settings</a>(...) -> typing.List[TcpSettings]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of TCP settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.tcp_settings.list_tcp_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**folder:** `typing.Optional[str]` — The folder in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**snippet:** `typing.Optional[str]` — The snippet in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**device:** `typing.Optional[str]` — The device in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tcp_settings.<a href="src/fern/tcp_settings/client.py#L73-L105">create_tcp_settings</a>(...) -> TcpSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create new TCP settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, TcpSettingsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.tcp_settings.create_tcp_settings(
    request=TcpSettingsFolder(
        folder="My Folder",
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

**request:** `TcpSettings` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tcp_settings.<a href="src/fern/tcp_settings/client.py#L107-L138">get_tcp_settings_by_id</a>(...) -> TcpSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve existing TCP settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.tcp_settings.get_tcp_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tcp_settings.<a href="src/fern/tcp_settings/client.py#L140-L176">update_tcp_settings_by_id</a>(...) -> TcpSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the TCP settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, TcpSettingsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.tcp_settings.update_tcp_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
    request=TcpSettingsFolder(
        folder="My Folder",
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

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request:** `TcpSettings` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tcp_settings.<a href="src/fern/tcp_settings/client.py#L178-L206">delete_tcp_settings_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the TCP settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.tcp_settings.delete_tcp_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Update Schedule Settings
<details><summary><code>client.update_schedule_settings.<a href="src/fern/update_schedule_settings/client.py#L29-L71">list_update_schedule_settings</a>(...) -> typing.List[UpdateSchedule]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of update schedule settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.update_schedule_settings.list_update_schedule_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**folder:** `typing.Optional[str]` — The folder in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**snippet:** `typing.Optional[str]` — The snippet in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**device:** `typing.Optional[str]` — The device in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.update_schedule_settings.<a href="src/fern/update_schedule_settings/client.py#L73-L105">create_update_schedule_settings</a>(...) -> UpdateSchedule</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create new update schedule settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, UpdateScheduleFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.update_schedule_settings.create_update_schedule_settings(
    request=UpdateScheduleFolder(
        folder="My Folder",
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

**request:** `UpdateSchedule` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.update_schedule_settings.<a href="src/fern/update_schedule_settings/client.py#L107-L138">get_update_schedule_settings_by_id</a>(...) -> UpdateSchedule</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve existing update schedule settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.update_schedule_settings.get_update_schedule_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.update_schedule_settings.<a href="src/fern/update_schedule_settings/client.py#L140-L178">update_update_schedule_settings_by_id</a>(...) -> UpdateSchedule</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the update schedule settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, UpdateScheduleFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.update_schedule_settings.update_update_schedule_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
    request=UpdateScheduleFolder(
        folder="My Folder",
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

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request:** `UpdateSchedule` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.update_schedule_settings.<a href="src/fern/update_schedule_settings/client.py#L180-L210">delete_update_schedule_settings_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the update schedule settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.update_schedule_settings.delete_update_schedule_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## VPN Settings
<details><summary><code>client.vpn_settings.<a href="src/fern/vpn_settings/client.py#L29-L71">list_vpn_settings</a>(...) -> typing.List[VpnSettings]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of VPN settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.vpn_settings.list_vpn_settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**folder:** `typing.Optional[str]` — The folder in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**snippet:** `typing.Optional[str]` — The snippet in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**device:** `typing.Optional[str]` — The device in which the resource is defined
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vpn_settings.<a href="src/fern/vpn_settings/client.py#L73-L105">create_vpn_settings</a>(...) -> VpnSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create new VPN settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, VpnSettingsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.vpn_settings.create_vpn_settings(
    request=VpnSettingsFolder(
        folder="My Folder",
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

**request:** `VpnSettings` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vpn_settings.<a href="src/fern/vpn_settings/client.py#L107-L138">get_vpn_settings_by_id</a>(...) -> VpnSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve existing VPN settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.vpn_settings.get_vpn_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vpn_settings.<a href="src/fern/vpn_settings/client.py#L140-L176">update_vpn_settings_by_id</a>(...) -> VpnSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the VPN settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, VpnSettingsFolder
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.vpn_settings.update_vpn_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
    request=VpnSettingsFolder(
        folder="My Folder",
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

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request:** `VpnSettings` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.vpn_settings.<a href="src/fern/vpn_settings/client.py#L178-L206">delete_vpn_settings_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the VPN settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.PRODUCTION,
)

client.vpn_settings.delete_vpn_settings_by_id(
    id="123e4567-e89b-12d3-a456-426655440000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The UUID of the configuration resource
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

