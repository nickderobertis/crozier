# Reference
## healthcheck
<details><summary><code>client.healthcheck.<a href="src/fern/healthcheck/client.py#L25-L51">healthz</a>() -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint can be used to check if the application is running and responding to requests
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.healthcheck.healthz()

```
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

## public shares
<details><summary><code>client.public_shares.<a href="src/fern/public_shares/client.py#L30-L69">get_share</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A zip file, containing the shared files and folders, will be generated on the fly and returned as response body. Only folders and regular files will be included in the zip. The share must be defined with the read scope and the associated user must have list and download permissions
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.public_shares.get_share(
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

**id:** `str` — the share id
    
</dd>
</dl>

<dl>
<dd>

**compress:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.public_shares.<a href="src/fern/public_shares/client.py#L71-L111">upload_to_share</a>(...) -> typing.List[ApiResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The share must be defined with the write scope and the associated user must have the upload permission
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.public_shares.upload_to_share(
    id="id",
    filenames=["example_filenames"],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — the share id
    
</dd>
</dl>

<dl>
<dd>

**filenames:** `typing.Optional[typing.List[core.File]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.public_shares.<a href="src/fern/public_shares/client.py#L113-L145">upload_single_to_share</a>(...) -> typing.List[ApiResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The share must be defined with the write scope and the associated user must have the upload/overwrite permissions
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.public_shares.upload_single_to_share(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — the share id
    
</dd>
</dl>

<dl>
<dd>

**file_name:** `str` — the name of the new file. It must be path encoded. Sub directories are not accepted
    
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

## token
<details><summary><code>client.token.<a href="src/fern/token/client.py#L27-L58">get_token</a>(...) -> Token</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an access token and its expiration
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.token.get_token()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sftpgo_otp:** `typing.Optional[str]` — If you have 2FA configured for the admin attempting to log in you need to set the authentication code using this header parameter
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.token.<a href="src/fern/token/client.py#L60-L86">logout</a>() -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Allows to invalidate an admin token before its expiration
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.token.logout()

```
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

<details><summary><code>client.token.<a href="src/fern/token/client.py#L88-L119">get_user_token</a>(...) -> Token</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an access token and its expiration
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.token.get_user_token()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sftpgo_otp:** `typing.Optional[str]` — If you have 2FA configured, for the HTTP protocol, for the user attempting to log in you need to set the authentication code using this header parameter
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.token.<a href="src/fern/token/client.py#L121-L147">client_logout</a>() -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Allows to invalidate a client token before its expiration
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.token.client_logout()

```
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

## maintenance
<details><summary><code>client.maintenance.<a href="src/fern/maintenance/client.py#L37-L63">get_version</a>() -> VersionInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns version details such as the version number, build date, commit hash and enabled features
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.maintenance.get_version()

```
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

<details><summary><code>client.maintenance.<a href="src/fern/maintenance/client.py#L65-L91">get_status</a>() -> ServicesStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves the status of the active services
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.maintenance.get_status()

```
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

<details><summary><code>client.maintenance.<a href="src/fern/maintenance/client.py#L93-L141">dumpdata</a>(...) -> DumpdataResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Backups data as data provider independent JSON. The backup can be saved in a local file on the server, to avoid exposing sensitive data over the network, or returned as response body. The output of dumpdata can be used as input for loaddata
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.maintenance.dumpdata()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**output_file:** `typing.Optional[str]` — Path for the file to write the JSON serialized data to. This path is relative to the configured "backups_path". If this file already exists it will be overwritten. To return the backup as response body set `output_data` to true instead.
    
</dd>
</dl>

<dl>
<dd>

**output_data:** `typing.Optional[int]` 

output data:
  * `0` or any other value != 1, the backup will be saved to a file on the server, `output_file` is required
  * `1` the backup will be returned as response body
    
</dd>
</dl>

<dl>
<dd>

**indent:** `typing.Optional[int]` 

indent:
  * `0` no indentation. This is the default
  * `1` format the output JSON
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.maintenance.<a href="src/fern/maintenance/client.py#L143-L196">loaddata_from_file</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Restores SFTPGo data from a JSON backup file on the server. Objects will be restored one by one and the restore is stopped if a object cannot be added or updated, so it could happen a partial restore
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.maintenance.loaddata_from_file(
    input_file="input-file",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input_file:** `str` — Path for the file to read the JSON serialized data from. This can be an absolute path or a path relative to the configured "backups_path". The max allowed file size is 10MB
    
</dd>
</dl>

<dl>
<dd>

**scan_quota:** `typing.Optional[int]` 

Quota scan:
  * `0` no quota scan is done, the imported users/folders will have used_quota_size and used_quota_files = 0 or the existing values if they already exists. This is the default
  * `1` scan quota
  * `2` scan quota if the user has quota restrictions
required: false
    
</dd>
</dl>

<dl>
<dd>

**mode:** `typing.Optional[int]` 

Mode:
  * `0` New objects are added, existing ones are updated. This is the default
  * `1` New objects are added, existing ones are not modified
  * `2` New objects are added, existing ones are updated and connected users are disconnected and so forced to use the new configuration
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.maintenance.<a href="src/fern/maintenance/client.py#L198-L271">loaddata_from_request_body</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Restores SFTPGo data from a JSON backup. Objects will be restored one by one and the restore is stopped if a object cannot be added or updated, so it could happen a partial restore
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.maintenance.loaddata_from_request_body()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `BackupData` 
    
</dd>
</dl>

<dl>
<dd>

**scan_quota:** `typing.Optional[int]` 

Quota scan:
  * `0` no quota scan is done, the imported users/folders will have used_quota_size and used_quota_files = 0 or the existing values if they already exists. This is the default
  * `1` scan quota
  * `2` scan quota if the user has quota restrictions
required: false
    
</dd>
</dl>

<dl>
<dd>

**mode:** `typing.Optional[int]` 

Mode:
  * `0` New objects are added, existing ones are updated. This is the default
  * `1` New objects are added, existing ones are not modified
  * `2` New objects are added, existing ones are updated and connected users are disconnected and so forced to use the new configuration
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## admins
<details><summary><code>client.admins.<a href="src/fern/admins/client.py#L38-L76">change_admin_password_deprecated</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes the password for the logged in admin. Please use '/admin/changepwd' instead
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admins.change_admin_password_deprecated()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `PwdChange` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admins.<a href="src/fern/admins/client.py#L78-L116">change_admin_password</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes the password for the logged in admin
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admins.change_admin_password()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `PwdChange` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admins.<a href="src/fern/admins/client.py#L118-L144">get_admin_profile</a>() -> AdminProfile</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the profile for the logged in admin
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admins.get_admin_profile()

```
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

<details><summary><code>client.admins.<a href="src/fern/admins/client.py#L146-L188">update_admin_profile</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Allows to update the profile for the logged in admin
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admins.update_admin_profile()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `AdminProfile` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admins.<a href="src/fern/admins/client.py#L190-L218">get_admin_recovery_codes</a>() -> typing.List[RecoveryCode]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the recovery codes for the logged in admin. Recovery codes can be used if the admin loses access to their second factor auth device. Recovery codes are returned unencrypted
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admins.get_admin_recovery_codes()

```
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

<details><summary><code>client.admins.<a href="src/fern/admins/client.py#L220-L248">generate_admin_recovery_codes</a>() -> typing.List[str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generates new recovery codes for the logged in admin. Generating new recovery codes you automatically invalidate old ones
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admins.generate_admin_recovery_codes()

```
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

<details><summary><code>client.admins.<a href="src/fern/admins/client.py#L250-L278">get_admin_totp_configs</a>() -> typing.List[TotpConfig]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the available TOTP configurations for the logged in admin
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admins.get_admin_totp_configs()

```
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

<details><summary><code>client.admins.<a href="src/fern/admins/client.py#L280-L313">generate_admin_totp_secret</a>(...) -> GenerateAdminTotpSecretResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generates a new TOTP secret, including the QR code as png, using the specified configuration for the logged in admin
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admins.generate_admin_totp_secret()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**config_name:** `typing.Optional[str]` — name of the configuration to use to generate the secret
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admins.<a href="src/fern/admins/client.py#L315-L359">validate_admin_totp_secret</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Checks if the given authentication code can be validated using the specified secret and config name
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admins.validate_admin_totp_secret()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**config_name:** `typing.Optional[str]` — name of the configuration to use to validate the passcode
    
</dd>
</dl>

<dl>
<dd>

**passcode:** `typing.Optional[str]` — passcode to validate
    
</dd>
</dl>

<dl>
<dd>

**secret:** `typing.Optional[str]` — secret to use to validate the passcode
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admins.<a href="src/fern/admins/client.py#L361-L403">save_admin_totp_config</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Saves the specified TOTP config for the logged in admin
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admins.save_admin_totp_config()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `AdminTotpConfig` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admins.<a href="src/fern/admins/client.py#L405-L448">get_admins</a>(...) -> typing.List[Admin]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an array with one or more admins. For security reasons hashed passwords are omitted in the response
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admins.get_admins()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of items to return. Max value is 500, default is 100
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[GetAdminsRequestOrder]` — Ordering admins by username. Default ASC
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admins.<a href="src/fern/admins/client.py#L450-L552">add_admin</a>(...) -> Admin</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a new admin. Recovery codes and TOTP configuration cannot be set using this API: each admin must use the specific APIs
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AdminPermissions, AdminFilters
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admins.add_admin(
    id=1,
    status=0,
    username="string",
    description="string",
    password="pa$$word",
    email="user@example.com",
    permissions=[
        AdminPermissions.ALL
    ],
    filters=AdminFilters(
        allow_list=[
            "192.0.2.0/24",
            "2001:db8::/32"
        ],
    ),
    additional_info="string",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `Admin` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admins.<a href="src/fern/admins/client.py#L554-L585">get_admin_by_username</a>(...) -> Admin</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the admin with the given username, if it exists. For security reasons the hashed password is omitted in the response
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admins.get_admin_by_username(
    username="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — the admin username
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admins.<a href="src/fern/admins/client.py#L587-L684">update_admin</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates an existing admin. Recovery codes and TOTP configuration cannot be set/updated using this API: each admin must use the specific APIs. You are not allowed to update the admin impersonated using an API key
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admins.update_admin(
    username_="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — the admin username
    
</dd>
</dl>

<dl>
<dd>

**request:** `Admin` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admins.<a href="src/fern/admins/client.py#L686-L717">delete_admin</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an existing admin
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admins.delete_admin(
    username="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — the admin username
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admins.<a href="src/fern/admins/client.py#L719-L752">disable_admin2fa</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Disables second factor authentication for the given admin. This API must be used if the admin loses access to their second factor auth device and has no recovery codes
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admins.disable_admin2fa(
    username="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — the admin username
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admins.<a href="src/fern/admins/client.py#L754-L787">admin_forgot_password</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

You must set up an SMTP server and the account must have a valid email address, in which case SFTPGo will send a code via email to reset the password. If the specified admin does not exist, the request will be silently ignored (a success response will be returned) to avoid disclosing existing admins
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admins.admin_forgot_password(
    username="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — the admin username
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.admins.<a href="src/fern/admins/client.py#L789-L833">admin_reset_password</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Set a new password using the code received via email
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admins.admin_reset_password(
    username="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — the admin username
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**password:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## connections
<details><summary><code>client.connections.<a href="src/fern/connections/client.py#L27-L55">get_connections</a>() -> typing.List[ConnectionStatus]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the active users and info about their current uploads/downloads
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.connections.get_connections()

```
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

<details><summary><code>client.connections.<a href="src/fern/connections/client.py#L57-L90">close_connection</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Terminates an active connection
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.connections.close_connection(
    connection_id="connectionID",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**connection_id:** `str` — ID of the connection to close
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## defender
<details><summary><code>client.defender.<a href="src/fern/defender/client.py#L32-L60">get_defender_hosts</a>() -> typing.List[DefenderEntry]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns hosts that are banned or for which some violations have been detected
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.defender.get_defender_hosts()

```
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

<details><summary><code>client.defender.<a href="src/fern/defender/client.py#L62-L95">get_defender_host_by_id</a>(...) -> DefenderEntry</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the host with the given id, if it exists
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.defender.get_defender_host_by_id(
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

**id:** `str` — host id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.defender.<a href="src/fern/defender/client.py#L97-L130">delete_defender_host_by_id</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Unbans the specified host or clears its violations
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.defender.delete_defender_host_by_id(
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

**id:** `str` — host id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.defender.<a href="src/fern/defender/client.py#L132-L163">get_ban_time</a>(...) -> BanStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deprecated, please use '/defender/hosts', '/defender/hosts/{id}' instead
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.defender.get_ban_time(
    ip="ip",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ip:** `str` — IPv4/IPv6 address
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.defender.<a href="src/fern/defender/client.py#L165-L196">unban_host</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deprecated, please use '/defender/hosts/{id}' instead
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.defender.unban_host()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ip:** `typing.Optional[str]` — IPv4/IPv6 address to remove
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.defender.<a href="src/fern/defender/client.py#L198-L229">get_score</a>(...) -> ScoreStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deprecated, please use '/defender/hosts', '/defender/hosts/{id}' instead
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.defender.get_score(
    ip="ip",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ip:** `str` — IPv4/IPv6 address
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## metadata
<details><summary><code>client.metadata.<a href="src/fern/metadata/client.py#L27-L55">get_users_metadata_checks</a>() -> typing.List[MetadataCheck]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the active metadata checks
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.metadata.get_users_metadata_checks()

```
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

<details><summary><code>client.metadata.<a href="src/fern/metadata/client.py#L57-L90">start_user_metadata_check</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Starts a new metadata check for the given user. A metadata check requires a metadata plugin and removes the metadata associated to missing items (for example objects deleted outside SFTPGo). If a metadata check for this user is already active a 409 status code is returned. Metadata are stored for cloud storage backends. This API does nothing for other backends or if no metadata plugin is configured
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.metadata.start_user_metadata_check(
    username="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — the username
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## data retention
<details><summary><code>client.data_retention.<a href="src/fern/data_retention/client.py#L32-L60">get_users_retention_checks</a>() -> typing.List[RetentionCheck]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the active retention checks
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_retention.get_users_retention_checks()

```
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

<details><summary><code>client.data_retention.<a href="src/fern/data_retention/client.py#L62-L110">start_user_retention_check</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Starts a new retention check for the given user. If a retention check for this user is already active a 409 status code is returned
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, FolderRetention
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.data_retention.start_user_retention_check(
    username="username",
    request=[
        FolderRetention()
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

**username:** `str` — the username
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.List[FolderRetention]` 
    
</dd>
</dl>

<dl>
<dd>

**notifications:** `typing.Optional[typing.Union[RetentionCheckNotification, typing.Sequence[RetentionCheckNotification]]]` — specify how to notify results
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## quota
<details><summary><code>client.quota.<a href="src/fern/quota/client.py#L38-L66">get_users_quota_scans</a>() -> typing.List[QuotaScan]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the active user quota scans
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.quota.get_users_quota_scans()

```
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

<details><summary><code>client.quota.<a href="src/fern/quota/client.py#L68-L101">start_user_quota_scan</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Starts a new quota scan for the given user. A quota scan updates the number of files and their total size for the specified user and the virtual folders, if any, included in his quota
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.quota.start_user_quota_scan(
    username="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — the username
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.quota.<a href="src/fern/quota/client.py#L103-L155">user_quota_update_usage</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the current used quota limits for the given user
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.quota.user_quota_update_usage(
    username="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — the username
    
</dd>
</dl>

<dl>
<dd>

**request:** `QuotaUsage` 
    
</dd>
</dl>

<dl>
<dd>

**mode:** `typing.Optional[UserQuotaUpdateUsageRequestMode]` — the update mode specifies if the given quota usage values should be added or replace the current ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.quota.<a href="src/fern/quota/client.py#L157-L185">get_folders_quota_scans</a>() -> typing.List[FolderQuotaScan]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the active folder quota scans
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.quota.get_folders_quota_scans()

```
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

<details><summary><code>client.quota.<a href="src/fern/quota/client.py#L187-L220">start_folder_quota_scan</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Starts a new quota scan for the given folder. A quota scan update the number of files and their total size for the specified folder
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.quota.start_folder_quota_scan(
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

**name:** `str` — folder name
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.quota.<a href="src/fern/quota/client.py#L222-L274">folder_quota_update_usage</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the current used quota limits for the given folder
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.quota.folder_quota_update_usage(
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

**name:** `str` — folder name
    
</dd>
</dl>

<dl>
<dd>

**request:** `QuotaUsage` 
    
</dd>
</dl>

<dl>
<dd>

**mode:** `typing.Optional[FolderQuotaUpdateUsageRequestMode]` — the update mode specifies if the given quota usage values should be added or replace the current ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.quota.<a href="src/fern/quota/client.py#L276-L304">get_users_quota_scans_deprecated</a>() -> typing.List[QuotaScan]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deprecated, please use '/quotas/users/scans' instead
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.quota.get_users_quota_scans_deprecated()

```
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

<details><summary><code>client.quota.<a href="src/fern/quota/client.py#L306-L468">start_user_quota_scan_deprecated</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deprecated, please use '/quotas/users/{username}/scan' instead
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.quota.start_user_quota_scan_deprecated()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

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

<details><summary><code>client.quota.<a href="src/fern/quota/client.py#L470-L637">user_quota_update_usage_deprecated</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deprecated, please use '/quotas/users/{username}/usage' instead
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.quota.user_quota_update_usage_deprecated()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `User` 
    
</dd>
</dl>

<dl>
<dd>

**mode:** `typing.Optional[UserQuotaUpdateUsageDeprecatedRequestMode]` — the update mode specifies if the given quota usage values should be added or replace the current ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.quota.<a href="src/fern/quota/client.py#L639-L717">folder_quota_update_usage_deprecated</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deprecated, please use '/quotas/folders/{name}/usage' instead
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.quota.folder_quota_update_usage_deprecated()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `BaseVirtualFolder` 
    
</dd>
</dl>

<dl>
<dd>

**mode:** `typing.Optional[FolderQuotaUpdateUsageDeprecatedRequestMode]` — the update mode specifies if the given quota usage values should be added or replace the current ones
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.quota.<a href="src/fern/quota/client.py#L719-L747">get_folders_quota_scans_deprecated</a>() -> typing.List[FolderQuotaScan]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deprecated, please use '/quotas/folders/scans' instead
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.quota.get_folders_quota_scans_deprecated()

```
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

<details><summary><code>client.quota.<a href="src/fern/quota/client.py#L749-L822">start_folder_quota_scan_deprecated</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deprecated, please use '/quotas/folders/{name}/scan' instead
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.quota.start_folder_quota_scan_deprecated()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `BaseVirtualFolder` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## folders
<details><summary><code>client.folders.<a href="src/fern/folders/client.py#L32-L75">get_folders</a>(...) -> typing.List[BaseVirtualFolder]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an array with one or more folders
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.folders.get_folders()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of items to return. Max value is 500, default is 100
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[GetFoldersRequestOrder]` — Ordering folders by path. Default ASC
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.folders.<a href="src/fern/folders/client.py#L77-L150">add_folder</a>(...) -> BaseVirtualFolder</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a new folder. A quota scan is required to update the used files/size
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.folders.add_folder()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `BaseVirtualFolder` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.folders.<a href="src/fern/folders/client.py#L152-L185">get_folder_by_name</a>(...) -> BaseVirtualFolder</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the folder with the given name if it exists.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.folders.get_folder_by_name(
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

**name:** `str` — folder name
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.folders.<a href="src/fern/folders/client.py#L187-L267">update_folder</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates an existing folder
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.folders.update_folder(
    name_="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — folder name
    
</dd>
</dl>

<dl>
<dd>

**request:** `BaseVirtualFolder` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.folders.<a href="src/fern/folders/client.py#L269-L300">delete_folder</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an existing folder
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.folders.delete_folder(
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

**name:** `str` — folder name
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## events
<details><summary><code>client.events.<a href="src/fern/events/client.py#L34-L141">get_fs_events</a>(...) -> typing.List[FsEvent]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an array with one or more filesystem events applying the specified filters. This API is only available if you configure an "eventsearcher" plugin
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.get_fs_events()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_timestamp:** `typing.Optional[int]` — the event timestamp, unix timestamp in nanoseconds, must be greater than or equal to the specified one. 0 or missing means omit this filter
    
</dd>
</dl>

<dl>
<dd>

**end_timestamp:** `typing.Optional[int]` — the event timestamp, unix timestamp in nanoseconds, must be less than or equal to the specified one. 0 or missing means omit this filter
    
</dd>
</dl>

<dl>
<dd>

**actions:** `typing.Optional[typing.Union[FsEventAction, typing.Sequence[FsEventAction]]]` — the event action must be included among those specified. Empty or missing means omit this filter. Actions must be specified comma separated
    
</dd>
</dl>

<dl>
<dd>

**username:** `typing.Optional[str]` — the event username must be the same as the one specified. Empty or missing means omit this filter
    
</dd>
</dl>

<dl>
<dd>

**ip:** `typing.Optional[str]` — the event IP must be the same as the one specified. Empty or missing means omit this filter
    
</dd>
</dl>

<dl>
<dd>

**ssh_cmd:** `typing.Optional[str]` — the event SSH command must be the same as the one specified. Empty or missing means omit this filter
    
</dd>
</dl>

<dl>
<dd>

**fs_provider:** `typing.Optional[int]` — the event filesystem provider must be the same as the one specified. Empty or missing means omit this filter
    
</dd>
</dl>

<dl>
<dd>

**bucket:** `typing.Optional[str]` — the bucket must be the same as the one specified. Empty or missing means omit this filter
    
</dd>
</dl>

<dl>
<dd>

**endpoint:** `typing.Optional[str]` — the endpoint must be the same as the one specified. Empty or missing means omit this filter
    
</dd>
</dl>

<dl>
<dd>

**protocols:** `typing.Optional[typing.Union[EventProtocols, typing.Sequence[EventProtocols]]]` — the event protocol must be included among those specified. Empty or missing means omit this filter. Values must be specified comma separated
    
</dd>
</dl>

<dl>
<dd>

**statuses:** `typing.Optional[typing.Union[FsEventStatus, typing.Sequence[FsEventStatus]]]` — the event status must be included among those specified. Empty or missing means omit this filter. Values must be specified comma separated
    
</dd>
</dl>

<dl>
<dd>

**instance_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — the event instance id must be included among those specified. Empty or missing means omit this filter. Values must be specified comma separated
    
</dd>
</dl>

<dl>
<dd>

**exclude_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — the event id must not be included among those specified. This is useful for cursor based pagination. Empty or missing means omit this filter. Values must be specified comma separated
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of items to return. Max value is 500, default is 100
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[GetFsEventsRequestOrder]` — Ordering events by timestamp. Default DESC
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.events.<a href="src/fern/events/client.py#L143-L232">get_provider_events</a>(...) -> typing.List[ProviderEvent]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an array with one or more provider events applying the specified filters. This API is only available if you configure an "eventsearcher" plugin
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.get_provider_events()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_timestamp:** `typing.Optional[int]` — the event timestamp, unix timestamp in nanoseconds, must be greater than or equal to the specified one. 0 or missing means omit this filter
    
</dd>
</dl>

<dl>
<dd>

**end_timestamp:** `typing.Optional[int]` — the event timestamp, unix timestamp in nanoseconds, must be less than or equal to the specified one. 0 or missing means omit this filter
    
</dd>
</dl>

<dl>
<dd>

**actions:** `typing.Optional[typing.Union[ProviderEventAction, typing.Sequence[ProviderEventAction]]]` — the event action must be included among those specified. Empty or missing means omit this filter. Actions must be specified comma separated
    
</dd>
</dl>

<dl>
<dd>

**username:** `typing.Optional[str]` — the event username must be the same as the one specified. Empty or missing means omit this filter
    
</dd>
</dl>

<dl>
<dd>

**ip:** `typing.Optional[str]` — the event IP must be the same as the one specified. Empty or missing means omit this filter
    
</dd>
</dl>

<dl>
<dd>

**object_name:** `typing.Optional[str]` — the event object name must be the same as the one specified. Empty or missing means omit this filter
    
</dd>
</dl>

<dl>
<dd>

**object_types:** `typing.Optional[typing.Union[ProviderEventObjectType, typing.Sequence[ProviderEventObjectType]]]` — the event object type must be included among those specified. Empty or missing means omit this filter. Values must be specified comma separated
    
</dd>
</dl>

<dl>
<dd>

**instance_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — the event instance id must be included among those specified. Empty or missing means omit this filter. Values must be specified comma separated
    
</dd>
</dl>

<dl>
<dd>

**exclude_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — the event id must not be included among those specified. This is useful for cursor based pagination. Empty or missing means omit this filter. Values must be specified comma separated
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of items to return. Max value is 500, default is 100
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[GetProviderEventsRequestOrder]` — Ordering events by timestamp. Default DESC
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## API keys
<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L33-L76">get_api_keys</a>(...) -> typing.List[ApiKey]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an array with one or more API keys. For security reasons hashed keys are omitted in the response
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.get_api_keys()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of items to return. Max value is 500, default is 100
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[GetApiKeysRequestOrder]` — Ordering API keys by id. Default ASC
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L78-L164">add_api_key</a>(...) -> AddApiKeyResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a new API key
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.add_api_key()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `ApiKey` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L166-L197">get_api_key_by_id</a>(...) -> ApiKey</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the API key with the given id, if it exists. For security reasons the hashed key is omitted in the response
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.get_api_key_by_id(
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

**id:** `str` — the key id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L199-L292">update_api_key</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates an existing API key. You cannot update the key itself, the creation date and the last use
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.update_api_key(
    id_="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — the key id
    
</dd>
</dl>

<dl>
<dd>

**request:** `ApiKey` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.api_keys.<a href="src/fern/api_keys/client.py#L294-L325">delete_api_key</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an existing API key
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.api_keys.delete_api_key(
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

**id:** `str` — the key id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## users
<details><summary><code>client.users.<a href="src/fern/users/client.py#L34-L75">get_users</a>(...) -> typing.List[User]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an array with one or more users. For security reasons hashed passwords are omitted in the response
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.get_users()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of items to return. Max value is 500, default is 100
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[GetUsersRequestOrder]` — Ordering users by username. Default ASC
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L77-L239">add_user</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a new user.Recovery codes and TOTP configuration cannot be set using this API: each user must use the specific APIs
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.add_user()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L241-L272">get_user_by_username</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the user with the given username if it exists. For security reasons the hashed password is omitted in the response
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.get_user_by_username(
    username="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — the username
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L274-L450">update_user</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates an existing user and optionally disconnects it, if connected, to apply the new settings. Recovery codes and TOTP configuration cannot be set/updated using this API: each user must use the specific APIs
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.update_user(
    username_="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — the username
    
</dd>
</dl>

<dl>
<dd>

**request:** `User` 
    
</dd>
</dl>

<dl>
<dd>

**disconnect:** `typing.Optional[int]` 

Disconnect:
  * `0` The user will not be disconnected and it will continue to use the old configuration until connected. This is the default
  * `1` The user will be disconnected after a successful update. It must login again and so it will be forced to use the new configuration
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L452-L483">delete_user</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an existing user
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.delete_user(
    username="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — the username
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L485-L516">disable_user2fa</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Disables second factor authentication for the given user. This API must be used if the user loses access to their second factor auth device and has no recovery codes
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.disable_user2fa(
    username="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — the username
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L518-L551">user_forgot_password</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

You must configure an SMTP server, the account must have a valid email address and must not have the "reset-password-disabled" restriction, in which case SFTPGo will send a code via email to reset the password. If the specified user does not exist, the request will be silently ignored (a success response will be returned) to avoid disclosing existing users
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.user_forgot_password(
    username="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — the username
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L553-L597">user_reset_password</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Set a new password using the code received via email
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.users.user_reset_password(
    username="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `str` — the username
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**password:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## user APIs
<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L40-L78">change_user_password</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes the password for the logged in user
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.change_user_password()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `PwdChange` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L80-L106">get_user_public_keys</a>() -> typing.List[str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the public keys for the logged in user. Deprecated please use "/user/profile" instead
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.get_user_public_keys()

```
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

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L108-L142">set_user_public_keys</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the public keys for the logged in user. Public keys must be in OpenSSH format. Deprecated please use "/user/profile" instead
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.set_user_public_keys(
    request=[
        "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIPVILdH2u3yV5SAeE6XksD1z1vXRg0E4hJUov8ITDAZ2 user@host"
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

**request:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L144-L170">get_user_profile</a>() -> UserProfile</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the profile for the logged in user
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.get_user_profile()

```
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

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L172-L221">update_user_profile</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Allows to update the profile for the logged in user
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.update_user_profile()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `UserProfile` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L223-L251">get_user_recovery_codes</a>() -> typing.List[RecoveryCode]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the recovery codes for the logged in user. Recovery codes can be used if the user loses access to their second factor auth device. Recovery codes are returned unencrypted
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.get_user_recovery_codes()

```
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

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L253-L281">generate_user_recovery_codes</a>() -> typing.List[str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generates new recovery codes for the logged in user. Generating new recovery codes you automatically invalidate old ones
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.generate_user_recovery_codes()

```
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

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L283-L311">get_user_totp_configs</a>() -> typing.List[TotpConfig]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the available TOTP configurations for the logged in user
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.get_user_totp_configs()

```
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

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L313-L344">generate_user_totp_secret</a>(...) -> GenerateUserTotpSecretResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generates a new TOTP secret, including the QR code as png, using the specified configuration for the logged in user
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.generate_user_totp_secret()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**config_name:** `typing.Optional[str]` — name of the configuration to use to generate the secret
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L346-L390">validate_user_totp_secret</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Checks if the given authentication code can be validated using the specified secret and config name
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.validate_user_totp_secret()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**config_name:** `typing.Optional[str]` — name of the configuration to use to validate the passcode
    
</dd>
</dl>

<dl>
<dd>

**passcode:** `typing.Optional[str]` — passcode to validate
    
</dd>
</dl>

<dl>
<dd>

**secret:** `typing.Optional[str]` — secret to use to validate the passcode
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L392-L442">save_user_totp_config</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Saves the specified TOTP config for the logged in user
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.save_user_totp_config()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `UserTotpConfig` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L444-L487">get_user_shares</a>(...) -> typing.List[Share]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the share for the logged in user
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.get_user_shares()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of items to return. Max value is 500, default is 100
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[GetUserSharesRequestOrder]` — Ordering shares by ID. Default ASC
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L489-L587">add_share</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a new share. The share id will be auto-generated
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.add_share()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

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

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L589-L620">get_user_share_by_id</a>(...) -> Share</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a share by id for the logged in user
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.get_user_share_by_id(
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

**id:** `str` — the share id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L622-L727">update_user_share</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates an existing share belonging to the logged in user
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.update_user_share(
    id_="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — the share id
    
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

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L729-L760">delete_user_share</a>(...) -> ApiResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an existing share belonging to the logged in user
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.delete_user_share(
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

**id:** `str` — the share id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L762-L793">get_user_folder_contents</a>(...) -> typing.List[DirEntry]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the contents of the specified folder for the logged in user. Please use '/user/dirs' instead
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.get_user_folder_contents()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**path:** `typing.Optional[str]` — Path to the folder to read. It must be URL encoded, for example the path "my dir/àdir" must be sent as "my%20dir%2F%C3%A0dir". If empty or missing the root folder is assumed
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L795-L826">get_user_dir_contents</a>(...) -> typing.List[DirEntry]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the contents of the specified directory for the logged in user
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.get_user_dir_contents()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**path:** `typing.Optional[str]` — Path to the folder to read. It must be URL encoded, for example the path "my dir/àdir" must be sent as "my%20dir%2F%C3%A0dir". If empty or missing the root folder is assumed
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L828-L870">create_user_dir</a>(...) -> typing.List[ApiResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a directory for the logged in user
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.create_user_dir(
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

**path:** `str` — Path to the folder to create. It must be URL encoded, for example the path "my dir/àdir" must be sent as "my%20dir%2F%C3%A0dir"
    
</dd>
</dl>

<dl>
<dd>

**mkdir_parents:** `typing.Optional[bool]` — Create parent directories if they do not exist?
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L872-L905">delete_user_dir</a>(...) -> typing.List[ApiResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a directory for the logged in user. Only empty directories can be deleted
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.delete_user_dir(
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

**path:** `str` — Path to the folder to delete. It must be URL encoded, for example the path "my dir/àdir" must be sent as "my%20dir%2F%C3%A0dir"
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L907-L944">rename_user_dir</a>(...) -> typing.List[ApiResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Rename a directory for the logged in user. The rename is allowed for empty directory or for non empty local directories, with no virtual folders inside
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.rename_user_dir(
    path="path",
    target="target",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**path:** `str` — Path to the folder to rename. It must be URL encoded, for example the path "my dir/àdir" must be sent as "my%20dir%2F%C3%A0dir"
    
</dd>
</dl>

<dl>
<dd>

**target:** `str` — New name. It must be URL encoded, for example the path "my dir/àdir" must be sent as "my%20dir%2F%C3%A0dir"
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L946-L979">get_user_file</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the file contents as response body. Please use '/user/files' instead
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.get_user_file(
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

**path:** `str` — Path to the file to download. It must be URL encoded, for example the path "my dir/àdir/file.txt" must be sent as "my%20dir%2F%C3%A0dir%2Ffile.txt"
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L981-L1017">download_user_file</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the file contents as response body
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.download_user_file(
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

**path:** `str` — Path to the file to download. It must be URL encoded, for example the path "my dir/àdir/file.txt" must be sent as "my%20dir%2F%C3%A0dir%2Ffile.txt"
    
</dd>
</dl>

<dl>
<dd>

**inline:** `typing.Optional[str]` — If set, the response will not have the Content-Disposition header set to `attachment`
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L1019-L1063">create_user_files</a>(...) -> typing.List[ApiResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upload one or more files for the logged in user
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.create_user_files(
    filenames=["example_filenames"],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**path:** `typing.Optional[str]` — Parent directory for the uploaded files. It must be URL encoded, for example the path "my dir/àdir" must be sent as "my%20dir%2F%C3%A0dir". If empty or missing the root path is assumed. If a file with the same name already exists, it will be overwritten
    
</dd>
</dl>

<dl>
<dd>

**mkdir_parents:** `typing.Optional[bool]` — Create parent directories if they do not exist?
    
</dd>
</dl>

<dl>
<dd>

**filenames:** `typing.Optional[typing.List[core.File]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L1065-L1098">delete_user_file</a>(...) -> typing.List[ApiResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a file for the logged in user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.delete_user_file(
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

**path:** `str` — Path to the file to delete. It must be URL encoded
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L1100-L1137">rename_user_file</a>(...) -> typing.List[ApiResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Rename a file for the logged in user
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.rename_user_file(
    path="path",
    target="target",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**path:** `str` — Path to the file to rename. It must be URL encoded
    
</dd>
</dl>

<dl>
<dd>

**target:** `str` — New name. It must be URL encoded
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L1139-L1171">create_user_file</a>(...) -> typing.List[ApiResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upload a single file for the logged in user to an existing directory. This API does not use multipart/form-data and so no temporary files are created server side but only a single file can be uploaded as POST body
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.user_ap_is.create_user_file(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**path:** `str` — Full file path. It must be path encoded, for example the path "my dir/àdir/file.txt" must be sent as "my%20dir%2F%C3%A0dir%2Ffile.txt". The parent directory must exist. If a file with the same name already exists, it will be overwritten
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]` 
    
</dd>
</dl>

<dl>
<dd>

**mkdir_parents:** `typing.Optional[bool]` — Create parent directories if they do not exist?
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L1173-L1215">setprops_user_file</a>(...) -> typing.List[ApiResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Set supported metadata attributes for the specified file or directory
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.setprops_user_file(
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

**path:** `str` — Full file/directory path. It must be URL encoded, for example the path "my dir/àdir/file.txt" must be sent as "my%20dir%2F%C3%A0dir%2Ffile.txt"
    
</dd>
</dl>

<dl>
<dd>

**modification_time:** `typing.Optional[int]` — File modification time as unix timestamp in milliseconds
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.user_ap_is.<a href="src/fern/user_ap_is/client.py#L1217-L1249">streamzip</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A zip file, containing the specified files and folders, will be generated on the fly and returned as response body. Only folders and regular files will be included in the zip
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    username="<username>",
    password="<password>",
    sftpgo_api_key="<X-SFTPGO-API-KEY>",
    environment=FernApiEnvironment.DEFAULT,
)

client.user_ap_is.streamzip(
    request=[
        "string",
        "string"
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

**request:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

