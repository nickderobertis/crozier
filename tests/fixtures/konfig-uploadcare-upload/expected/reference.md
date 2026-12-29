# Reference
## Upload
<details><summary><code>client.upload.<a href="src/fern/upload/client.py#L41-L107">base_upload</a>(...) -> BaseUploadResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Direct file uploads comply with the [RFC 7578](https://www.rfc-editor.org/rfc/rfc7578) standard.
In other words, you can perform a direct upload by making an HTTP POST request with the Content-Type
header set to `multipart/form-data`.

**Note**: Direct file uploads support files smaller than 100 megabytes only.
If you would like to upload larger files, please use [Multipart Uploads](/api-refs/upload-api/#operation/multipartFileUploadStart) instead.

File upload example with curl:

```
curl -F "UPLOADCARE_PUB_KEY=YOUR_PUBLIC_KEY" -F "my_file.jpg=@my_file.jpg" "https://upload.uploadcare.com/base/"
```
</dd>
</dl>
</dd>
</dl>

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

client.upload.base_upload(
    filename=["example_{filename}"],
    uploadcare_pub_key="caa9d29da887ee88ffe6",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uploadcare_pub_key:** `ProjectPublicKeyType` 
    
</dd>
</dl>

<dl>
<dd>

**filename:** `typing.List[core.File]` — File's content
    
</dd>
</dl>

<dl>
<dd>

**uploadcare_store:** `typing.Optional[StoreType]` 
    
</dd>
</dl>

<dl>
<dd>

**metadata_key:** `typing.Optional[MetadataValue]` 
    
</dd>
</dl>

<dl>
<dd>

**signature:** `typing.Optional[SignatureType]` 
    
</dd>
</dl>

<dl>
<dd>

**expire:** `typing.Optional[ExpireType]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.upload.<a href="src/fern/upload/client.py#L109-L198">multipart_file_upload_start</a>(...) -> MultipartFileUploadStartResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Multipart uploads should be used if you need to upload files larger than 100 megabytes or if you want to
explicitly trigger [AWS S3 Transfer Acceleration](https://aws.amazon.com/s3/transfer-acceleration/).
When you use Multipart Uploads your files go straight to AWS S3 bypassing our upload instances.

To upload large files, 3 requests are sent in sequence:
1. `/multipart/start/`
2. `<presigned-url-x>`
3. `/multipart/complete/`.

**Note**: Multipart uploads support files larger than 10 megabytes only.
</dd>
</dl>
</dd>
</dl>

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

client.upload.multipart_file_upload_start(
    uploadcare_pub_key="caa9d29da887ee88ffe6",
    filename="filename",
    size=1,
    content_type="content_type",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uploadcare_pub_key:** `ProjectPublicKeyType` 
    
</dd>
</dl>

<dl>
<dd>

**filename:** `str` — Original file name of the uploaded file
    
</dd>
</dl>

<dl>
<dd>

**size:** `int` 

Precise file size of the uploaded file (in bytes).
**Note**: The size should not exceed max file size cap for your project.
    
</dd>
</dl>

<dl>
<dd>

**content_type:** `str` — File's MIME-type.
    
</dd>
</dl>

<dl>
<dd>

**uploadcare_store:** `typing.Optional[StoreType]` 
    
</dd>
</dl>

<dl>
<dd>

**part_size:** `typing.Optional[int]` 

Multipart Uploads expect that you will split the uploaded file into equally sized
parts (except for the last part) and then will upload them to AWS S3 (possibly in parallel).
By default, we assume that you will upload the files in 5 megabyte chunks,
so we return a list of presigned AWS S3 URLs accordingly.
If you intend to upload large files (for example, larger than a gigabyte),
we recommend to bump the part size and to pass the expected chunk size
to us as a value of the `part_size` parameter (in bytes).
    
</dd>
</dl>

<dl>
<dd>

**metadata_key:** `typing.Optional[MetadataValue]` 
    
</dd>
</dl>

<dl>
<dd>

**signature:** `typing.Optional[SignatureType]` 
    
</dd>
</dl>

<dl>
<dd>

**expire:** `typing.Optional[ExpireType]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.upload.<a href="src/fern/upload/client.py#L200-L234">multipart_file_upload_part</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The second phase is about uploading the file parts to the presigned upload URLs returned from the
`/multipart/start/` endpoint.

Each uploaded part should be at least 5 MiB (5242880 bytes) in size except for the last one, which can be smaller.
You can upload the file parts in parallel provided that the byte order stays unchanged.

**Note**: You MUST define `Content-Type` header for your data.
</dd>
</dl>
</dd>
</dl>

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

client.upload.multipart_file_upload_part()

```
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

<details><summary><code>client.upload.<a href="src/fern/upload/client.py#L236-L275">multipart_file_upload_complete</a>(...) -> FileUploadInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Once all the file parts have been uploaded successfully, complete the
upload session to assemble all the file parts into a single resulting file.
</dd>
</dl>
</dd>
</dl>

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

client.upload.multipart_file_upload_complete(
    uploadcare_pub_key="caa9d29da887ee88ffe6",
    uuid_="uuid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**uploadcare_pub_key:** `ProjectPublicKeyType` 
    
</dd>
</dl>

<dl>
<dd>

**uuid:** `str` — File's UUID from the `/multipart/start/` endpoint.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.upload.<a href="src/fern/upload/client.py#L277-L375">from_url_upload</a>(...) -> FromUrlUploadResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Uploadcare can fetch a file from a publicly available URL and then automatically upload the
fetched file to your project.

#### Upload tokens
Requests to the endpoint return a JSON dictionary with a `token` that can be further used
to [check the status](/api-refs/upload-api/#operation/fromURLUploadStatus) of the upload
request.

**Note:** The token is not a file ID and can't be used to address the file directly.
The actual file ID should be retrieved by calling the `/from_url/status/` endpoint.

#### Duplicates prevention
By default, every call to the `/from_url/` endpoint with the same `source_url` results in
a new upload leading to file duplication.

If you would like Uploadcare to keep track of the requested URLs and avoid the duplicate
uploads, pass the `save_URL_duplicates` and `check_URL_duplicates` parameters described below.
</dd>
</dl>
</dd>
</dl>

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

client.upload.from_url_upload(
    pub_key="caa9d29da887ee88ffe6",
    source_url="source_url",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pub_key:** `ProjectPublicKeyType` 
    
</dd>
</dl>

<dl>
<dd>

**source_url:** `str` 

Source URL of the file to fetch and upload.

**Note**: The URL should point to a resource publicly available via HTTP/HTTPS.
    
</dd>
</dl>

<dl>
<dd>

**store:** `typing.Optional[StoreType]` 
    
</dd>
</dl>

<dl>
<dd>

**filename:** `typing.Optional[str]` 

Sets the file name of the resource fetched from the source URL.
If not defined, the file name is obtained from either HTTP
response headers or the `source_url`'s path.

**Note:** The filename will be sanitized to only contain the following symbols:
`abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._`.
    
</dd>
</dl>

<dl>
<dd>

**check_url_duplicates:** `typing.Optional[FromUrlUploadRequestCheckUrlDuplicates]` 

If set to "1", enables the `source_url` duplicates prevention.
Specifically, if the `source_url` had already been fetched and uploaded previously,
this request will return information about the already uploaded file.
    
</dd>
</dl>

<dl>
<dd>

**save_url_duplicates:** `typing.Optional[FromUrlUploadRequestSaveUrlDuplicates]` 

Determines if the requested `source_url` should be kept in the history of
fetched/uploaded URLs. If the value is not defined explicitly, it is set
to the value of the `check_URL_duplicates` parameter.
    
</dd>
</dl>

<dl>
<dd>

**metadata_key:** `typing.Optional[MetadataValue]` 
    
</dd>
</dl>

<dl>
<dd>

**signature:** `typing.Optional[SignatureType]` 
    
</dd>
</dl>

<dl>
<dd>

**expire:** `typing.Optional[ExpireType]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.upload.<a href="src/fern/upload/client.py#L377-L412">from_url_upload_status</a>(...) -> FromUrlUploadStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The endpoint notifies about the progress of the task by changing the value of the `status` field:
  * the field is set to `waiting` initially
  * once the system starts processing the request, the field is set to `progress`
  * if the file is fetched and uploaded successfully, the `status` field is set to `success`
    and the endpoint returns a JSON object holding information about the uploaded file
  * if the system fails to fetch/upload the file, the `status` field is set to `error` and
    the `error` field is set to the cause of the error.
</dd>
</dl>
</dd>
</dl>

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

client.upload.from_url_upload_status(
    token="945ebb27-1fd6-46c6-a859-b9893712d650",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**token:** `str` — Token returned by the `/from_url/` endpoint that identifies a request to fetch/upload a file from a URL.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.upload.<a href="src/fern/upload/client.py#L414-L446">file_upload_info</a>(...) -> FileUploadInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a JSON object with information about an uploaded file (file size, MIME type, metadata, etc).
</dd>
</dl>
</dd>
</dl>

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

client.upload.file_upload_info(
    pub_key="caa9d29da887ee88ffe6",
    file_id="67947755-1584-4e3f-902b-d4e2bf76a841",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pub_key:** `ProjectPublicKeyType` 
    
</dd>
</dl>

<dl>
<dd>

**file_id:** `str` — File's unique ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Groups
<details><summary><code>client.groups.<a href="src/fern/groups/client.py#L32-L86">create_files_group</a>(...) -> GroupInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a file group from a set of already uploaded files.

The most common use case for creating a file group is when a user uploads
multiple files at once and then wants to display them together.

**Note:** A group itself and files within it MUST belong to the same project.

**Note:** Groups are immutable and the only way to add/remove a file to a group
is to create a new one.
</dd>
</dl>
</dd>
</dl>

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

client.groups.create_files_group(
    pub_key="caa9d29da887ee88ffe6",
    files_array=[
        "files[]"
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

**pub_key:** `ProjectPublicKeyType` 
    
</dd>
</dl>

<dl>
<dd>

**files_array:** `typing.List[str]` 

Set of files you want to add to the group.
Each element can be a file UUID with or without the applied image
processing operations.
    
</dd>
</dl>

<dl>
<dd>

**signature:** `typing.Optional[SignatureType]` 
    
</dd>
</dl>

<dl>
<dd>

**expire:** `typing.Optional[ExpireType]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.groups.<a href="src/fern/groups/client.py#L88-L123">files_group_info</a>(...) -> GroupInfo</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a JSON object with information about a file group (when the group was created,
number of the files in the group, etc).
</dd>
</dl>
</dd>
</dl>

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

client.groups.files_group_info(
    pub_key="caa9d29da887ee88ffe6",
    group_id="d52d7136-a2e5-4338-9f45-affbf83b857d~2",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**pub_key:** `ProjectPublicKeyType` 
    
</dd>
</dl>

<dl>
<dd>

**group_id:** `str` — Group's unique ID. Group IDs look like `UUID~N`, where the `~N` part reflects the number of the files in the group.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

