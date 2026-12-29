# Reference
## CategoryService
<details><summary><code>client.categoryservice.<a href="src/fern/categoryservice/client.py#L32-L118">list</a>(...) -> ContentServiceV1ListCategoryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

获取类别列表
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.categoryservice.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` — 当前页码（从1开始，默认1）
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — 每页条数（默认10，建议设置上限如100）
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[str]` — 跳过的记录数（从0开始，默认0）
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — 最多返回的记录数（默认10，建议设置上限如100）
    
</dd>
</dl>

<dl>
<dd>

**token:** `typing.Optional[str]` — 上一页最后一条记录的游标（如ID/时间戳+ID，首次请求为空）
    
</dd>
</dl>

<dl>
<dd>

**no_paging:** `typing.Optional[bool]` — 是否不分页，如果为true，则page和pageSize参数无效。
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` — JSON字符串过滤条件，基础语法：{"field1":"val1", "field2___icontains":"val2"}，具体请参见：https://github.com/tx7do/go-crud/tree/main/pagination/filter/README.md
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Google AIP规范字符串过滤条件
    
</dd>
</dl>

<dl>
<dd>

**filter_expr_type:** `typing.Optional[CategoryServiceListRequestFilterExprType]` — 过滤表达式类型
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` — 排序条件
    
</dd>
</dl>

<dl>
<dd>

**field_mask:** `typing.Optional[str]` — 字段掩码，其作用为SELECT中的字段，其语法为使用逗号分隔字段名，例如：id,realName,userName。如果为空则选中所有字段，即SELECT *。
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.categoryservice.<a href="src/fern/categoryservice/client.py#L120-L152">create</a>(...) -> ContentServiceV1Category</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

创建类别
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.categoryservice.create()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.Optional[ContentServiceV1Category]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.categoryservice.<a href="src/fern/categoryservice/client.py#L154-L199">get</a>(...) -> ContentServiceV1Category</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

获取类别数据
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.categoryservice.get(
    id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**locale:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**view_mask:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.categoryservice.<a href="src/fern/categoryservice/client.py#L201-L256">update</a>(...) -> ContentServiceV1Category</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

更新类别
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.categoryservice.update(
    id_path_param=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id_path_param:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Optional[ContentServiceV1Category]` 
    
</dd>
</dl>

<dl>
<dd>

**update_mask:** `typing.Optional[str]` — 要更新的字段列表
    
</dd>
</dl>

<dl>
<dd>

**allow_missing:** `typing.Optional[bool]` — 如果设置为true的时候，资源不存在则会新增(插入)，并且在这种情况下`updateMask`字段将会被忽略。
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.categoryservice.<a href="src/fern/categoryservice/client.py#L258-L286">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

删除类别
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.categoryservice.delete(
    id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.categoryservice.<a href="src/fern/categoryservice/client.py#L288-L333">gettranslation</a>(...) -> ContentServiceV1CategoryTranslation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

获取翻译数据
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.categoryservice.gettranslation(
    id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**locale:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**view_mask:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## CommentService
<details><summary><code>client.commentservice.<a href="src/fern/commentservice/client.py#L31-L117">list</a>(...) -> CommentServiceV1ListCommentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

获取评论列表
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.commentservice.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` — 当前页码（从1开始，默认1）
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — 每页条数（默认10，建议设置上限如100）
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[str]` — 跳过的记录数（从0开始，默认0）
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — 最多返回的记录数（默认10，建议设置上限如100）
    
</dd>
</dl>

<dl>
<dd>

**token:** `typing.Optional[str]` — 上一页最后一条记录的游标（如ID/时间戳+ID，首次请求为空）
    
</dd>
</dl>

<dl>
<dd>

**no_paging:** `typing.Optional[bool]` — 是否不分页，如果为true，则page和pageSize参数无效。
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` — JSON字符串过滤条件，基础语法：{"field1":"val1", "field2___icontains":"val2"}，具体请参见：https://github.com/tx7do/go-crud/tree/main/pagination/filter/README.md
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Google AIP规范字符串过滤条件
    
</dd>
</dl>

<dl>
<dd>

**filter_expr_type:** `typing.Optional[CommentServiceListRequestFilterExprType]` — 过滤表达式类型
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` — 排序条件
    
</dd>
</dl>

<dl>
<dd>

**field_mask:** `typing.Optional[str]` — 字段掩码，其作用为SELECT中的字段，其语法为使用逗号分隔字段名，例如：id,realName,userName。如果为空则选中所有字段，即SELECT *。
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.commentservice.<a href="src/fern/commentservice/client.py#L119-L151">create</a>(...) -> CommentServiceV1Comment</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

创建评论
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.commentservice.create()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.Optional[CommentServiceV1Comment]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.commentservice.<a href="src/fern/commentservice/client.py#L153-L190">get</a>(...) -> CommentServiceV1Comment</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

获取评论数据
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.commentservice.get(
    id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**view_mask:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.commentservice.<a href="src/fern/commentservice/client.py#L192-L247">update</a>(...) -> CommentServiceV1Comment</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

更新评论
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.commentservice.update(
    id_path_param=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id_path_param:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Optional[CommentServiceV1Comment]` 
    
</dd>
</dl>

<dl>
<dd>

**update_mask:** `typing.Optional[str]` — 要更新的字段列表
    
</dd>
</dl>

<dl>
<dd>

**allow_missing:** `typing.Optional[bool]` — 如果设置为true的时候，资源不存在则会新增(插入)，并且在这种情况下`updateMask`字段将会被忽略。
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.commentservice.<a href="src/fern/commentservice/client.py#L249-L277">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

删除评论
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.commentservice.delete(
    id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## FileTransferService
<details><summary><code>client.filetransferservice.<a href="src/fern/filetransferservice/client.py#L32-L108">downloadfile</a>(...) -> StorageServiceV1DownloadFileResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

下载文件
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.filetransferservice.downloadfile()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**file_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**storage_object_bucket_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**storage_object_file_directory:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**storage_object_object_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**download_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**range_start:** `typing.Optional[str]` — 可选的分段下载范围（闭区间 start，开区间 end；为 0/0 表示全量）
    
</dd>
</dl>

<dl>
<dd>

**range_end:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**prefer_presigned_url:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**presign_expire_seconds:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**disposition:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**accept_mime:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.filetransferservice.<a href="src/fern/filetransferservice/client.py#L110-L179">postuploadfile</a>(...) -> StorageServiceV1UploadFileResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

上传文件 POST 方式
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.filetransferservice.postuploadfile()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `StorageServiceV1UploadFileRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.filetransferservice.<a href="src/fern/filetransferservice/client.py#L181-L250">putuploadfile</a>(...) -> StorageServiceV1UploadFileResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

上传文件 PUT 方式
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.filetransferservice.putuploadfile()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `StorageServiceV1UploadFileRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## InteractionService
<details><summary><code>client.interactionservice.<a href="src/fern/interactionservice/client.py#L44-L84">getcounts</a>(...) -> InteractionServiceV1GetCountsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

批量查询计数
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.interactionservice.getcounts()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**target_type:** `typing.Optional[InteractionServiceV1GetCountsRequestTargetType]` 
    
</dd>
</dl>

<dl>
<dd>

**target_ids:** `typing.Optional[typing.List[int]]` 
    
</dd>
</dl>

<dl>
<dd>

**metrics:** `typing.Optional[typing.List[InteractionServiceV1GetCountsRequestMetricsItem]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.interactionservice.<a href="src/fern/interactionservice/client.py#L86-L121">like</a>(...) -> InteractionServiceV1LikeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

点赞
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.interactionservice.like()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `InteractionServiceV1LikeRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.interactionservice.<a href="src/fern/interactionservice/client.py#L123-L160">getinteractionstatus</a>(...) -> InteractionServiceV1GetInteractionStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

批量查询交互状态
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.interactionservice.getinteractionstatus()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**target_type:** `typing.Optional[InteractionServiceV1GetInteractionStatusRequestTargetType]` 
    
</dd>
</dl>

<dl>
<dd>

**target_ids:** `typing.Optional[typing.List[int]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.interactionservice.<a href="src/fern/interactionservice/client.py#L162-L199">unlike</a>(...) -> InteractionServiceV1LikeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

取消点赞
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.interactionservice.unlike()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `InteractionServiceV1LikeRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.interactionservice.<a href="src/fern/interactionservice/client.py#L201-L230">unwatch</a>(...) -> InteractionServiceV1WatchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

取消收藏 post
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.interactionservice.unwatch()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `InteractionServiceV1WatchRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.interactionservice.<a href="src/fern/interactionservice/client.py#L232-L261">watch</a>(...) -> InteractionServiceV1WatchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

收藏 post
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.interactionservice.watch()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `InteractionServiceV1WatchRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.interactionservice.<a href="src/fern/interactionservice/client.py#L263-L349">listwatchedposts</a>(...) -> ContentServiceV1ListPostResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

列出当前 viewer 收藏的 post
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.interactionservice.listwatchedposts()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` — 当前页码（从1开始，默认1）
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — 每页条数（默认10，建议设置上限如100）
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[str]` — 跳过的记录数（从0开始，默认0）
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — 最多返回的记录数（默认10，建议设置上限如100）
    
</dd>
</dl>

<dl>
<dd>

**token:** `typing.Optional[str]` — 上一页最后一条记录的游标（如ID/时间戳+ID，首次请求为空）
    
</dd>
</dl>

<dl>
<dd>

**no_paging:** `typing.Optional[bool]` — 是否不分页，如果为true，则page和pageSize参数无效。
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` — JSON字符串过滤条件，基础语法：{"field1":"val1", "field2___icontains":"val2"}，具体请参见：https://github.com/tx7do/go-crud/tree/main/pagination/filter/README.md
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Google AIP规范字符串过滤条件
    
</dd>
</dl>

<dl>
<dd>

**filter_expr_type:** `typing.Optional[InteractionServiceListWatchedPostsRequestFilterExprType]` — 过滤表达式类型
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` — 排序条件
    
</dd>
</dl>

<dl>
<dd>

**field_mask:** `typing.Optional[str]` — 字段掩码，其作用为SELECT中的字段，其语法为使用逗号分隔字段名，例如：id,realName,userName。如果为空则选中所有字段，即SELECT *。
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AuthenticationService
<details><summary><code>client.authenticationservice.<a href="src/fern/authenticationservice/client.py#L31-L144">login</a>(...) -> AuthenticationServiceV1LoginResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

登录
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AuthenticationServiceV1LoginRequestGrantType

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.authenticationservice.login(
    grant_type=AuthenticationServiceV1LoginRequestGrantType.PASSWORD,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `AuthenticationServiceV1LoginRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.authenticationservice.<a href="src/fern/authenticationservice/client.py#L146-L170">logout</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

登出
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.authenticationservice.logout()

```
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

<details><summary><code>client.authenticationservice.<a href="src/fern/authenticationservice/client.py#L172-L285">refreshtoken</a>(...) -> AuthenticationServiceV1LoginResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

刷新认证令牌
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AuthenticationServiceV1LoginRequestGrantType

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.authenticationservice.refreshtoken(
    grant_type=AuthenticationServiceV1LoginRequestGrantType.PASSWORD,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `AuthenticationServiceV1LoginRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## UserProfileService
<details><summary><code>client.userprofileservice.<a href="src/fern/userprofileservice/client.py#L33-L58">getuser</a>() -> IdentityServiceV1User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

获取用户资料
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.userprofileservice.getuser()

```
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

<details><summary><code>client.userprofileservice.<a href="src/fern/userprofileservice/client.py#L60-L106">updateuser</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

更新用户资料
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, IdentityServiceV1User

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.userprofileservice.updateuser(
    data=IdentityServiceV1User(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `IdentityServiceV1User` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**update_mask:** `typing.Optional[str]` — 要更新的字段列表
    
</dd>
</dl>

<dl>
<dd>

**allow_missing:** `typing.Optional[bool]` — 如果设置为true的时候，资源不存在则会新增(插入)，并且在这种情况下`updateMask`字段将会被忽略。
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.userprofileservice.<a href="src/fern/userprofileservice/client.py#L108-L142">bindcontact</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

绑定手机号码/邮箱
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.userprofileservice.bindcontact()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**phone:** `typing.Optional[IdentityServiceV1BindPhoneRequest]` 
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[IdentityServiceV1BindEmailRequest]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.userprofileservice.<a href="src/fern/userprofileservice/client.py#L144-L184">verifycontact</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

验证手机号码/邮箱
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.userprofileservice.verifycontact()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**phone:** `typing.Optional[IdentityServiceV1PhoneVerification]` 
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[IdentityServiceV1EmailVerification]` 
    
</dd>
</dl>

<dl>
<dd>

**verification_id:** `typing.Optional[str]` — 服务端生成的验证码会话ID（可选）
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.userprofileservice.<a href="src/fern/userprofileservice/client.py#L186-L224">changepassword</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

修改用户密码
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.userprofileservice.changepassword()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**old_password:** `typing.Optional[str]` — 旧密码
    
</dd>
</dl>

<dl>
<dd>

**new_password:** `typing.Optional[str]` — 新密码
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## NavigationService
<details><summary><code>client.navigationservice.<a href="src/fern/navigationservice/client.py#L31-L117">list</a>(...) -> SiteServiceV1ListNavigationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

获取导航列表
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.navigationservice.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` — 当前页码（从1开始，默认1）
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — 每页条数（默认10，建议设置上限如100）
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[str]` — 跳过的记录数（从0开始，默认0）
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — 最多返回的记录数（默认10，建议设置上限如100）
    
</dd>
</dl>

<dl>
<dd>

**token:** `typing.Optional[str]` — 上一页最后一条记录的游标（如ID/时间戳+ID，首次请求为空）
    
</dd>
</dl>

<dl>
<dd>

**no_paging:** `typing.Optional[bool]` — 是否不分页，如果为true，则page和pageSize参数无效。
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` — JSON字符串过滤条件，基础语法：{"field1":"val1", "field2___icontains":"val2"}，具体请参见：https://github.com/tx7do/go-crud/tree/main/pagination/filter/README.md
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Google AIP规范字符串过滤条件
    
</dd>
</dl>

<dl>
<dd>

**filter_expr_type:** `typing.Optional[NavigationServiceListRequestFilterExprType]` — 过滤表达式类型
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` — 排序条件
    
</dd>
</dl>

<dl>
<dd>

**field_mask:** `typing.Optional[str]` — 字段掩码，其作用为SELECT中的字段，其语法为使用逗号分隔字段名，例如：id,realName,userName。如果为空则选中所有字段，即SELECT *。
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.navigationservice.<a href="src/fern/navigationservice/client.py#L119-L151">create</a>(...) -> SiteServiceV1Navigation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

创建导航
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.navigationservice.create()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.Optional[SiteServiceV1Navigation]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.navigationservice.<a href="src/fern/navigationservice/client.py#L153-L193">get</a>(...) -> SiteServiceV1Navigation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

获取导航数据
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.navigationservice.get(
    id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**view_mask:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.navigationservice.<a href="src/fern/navigationservice/client.py#L195-L250">update</a>(...) -> SiteServiceV1Navigation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

更新导航
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.navigationservice.update(
    id_path_param=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id_path_param:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Optional[SiteServiceV1Navigation]` 
    
</dd>
</dl>

<dl>
<dd>

**update_mask:** `typing.Optional[str]` — 要更新的字段列表
    
</dd>
</dl>

<dl>
<dd>

**allow_missing:** `typing.Optional[bool]` — 如果设置为true的时候，资源不存在则会新增(插入)，并且在这种情况下`updateMask`字段将会被忽略。
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.navigationservice.<a href="src/fern/navigationservice/client.py#L252-L280">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

删除导航
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.navigationservice.delete(
    id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## PageService
<details><summary><code>client.pageservice.<a href="src/fern/pageservice/client.py#L32-L118">list</a>(...) -> ContentServiceV1ListPageResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

获取页面列表
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pageservice.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` — 当前页码（从1开始，默认1）
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — 每页条数（默认10，建议设置上限如100）
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[str]` — 跳过的记录数（从0开始，默认0）
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — 最多返回的记录数（默认10，建议设置上限如100）
    
</dd>
</dl>

<dl>
<dd>

**token:** `typing.Optional[str]` — 上一页最后一条记录的游标（如ID/时间戳+ID，首次请求为空）
    
</dd>
</dl>

<dl>
<dd>

**no_paging:** `typing.Optional[bool]` — 是否不分页，如果为true，则page和pageSize参数无效。
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` — JSON字符串过滤条件，基础语法：{"field1":"val1", "field2___icontains":"val2"}，具体请参见：https://github.com/tx7do/go-crud/tree/main/pagination/filter/README.md
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Google AIP规范字符串过滤条件
    
</dd>
</dl>

<dl>
<dd>

**filter_expr_type:** `typing.Optional[PageServiceListRequestFilterExprType]` — 过滤表达式类型
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` — 排序条件
    
</dd>
</dl>

<dl>
<dd>

**field_mask:** `typing.Optional[str]` — 字段掩码，其作用为SELECT中的字段，其语法为使用逗号分隔字段名，例如：id,realName,userName。如果为空则选中所有字段，即SELECT *。
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pageservice.<a href="src/fern/pageservice/client.py#L120-L152">create</a>(...) -> ContentServiceV1Page</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

创建页面
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pageservice.create()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.Optional[ContentServiceV1Page]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pageservice.<a href="src/fern/pageservice/client.py#L154-L199">get</a>(...) -> ContentServiceV1Page</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

获取页面数据
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pageservice.get(
    id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**locale:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**view_mask:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pageservice.<a href="src/fern/pageservice/client.py#L201-L256">update</a>(...) -> ContentServiceV1Page</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

更新页面
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pageservice.update(
    id_path_param=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id_path_param:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Optional[ContentServiceV1Page]` 
    
</dd>
</dl>

<dl>
<dd>

**update_mask:** `typing.Optional[str]` — 要更新的字段列表
    
</dd>
</dl>

<dl>
<dd>

**allow_missing:** `typing.Optional[bool]` — 如果设置为true的时候，资源不存在则会新增(插入)，并且在这种情况下`updateMask`字段将会被忽略。
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pageservice.<a href="src/fern/pageservice/client.py#L258-L286">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

删除页面
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pageservice.delete(
    id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pageservice.<a href="src/fern/pageservice/client.py#L288-L333">gettranslation</a>(...) -> ContentServiceV1PageTranslation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

获取翻译数据
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.pageservice.gettranslation(
    id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**locale:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**view_mask:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## PostService
<details><summary><code>client.postservice.<a href="src/fern/postservice/client.py#L33-L119">list</a>(...) -> ContentServiceV1ListPostResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

获取帖子列表
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.postservice.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` — 当前页码（从1开始，默认1）
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — 每页条数（默认10，建议设置上限如100）
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[str]` — 跳过的记录数（从0开始，默认0）
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — 最多返回的记录数（默认10，建议设置上限如100）
    
</dd>
</dl>

<dl>
<dd>

**token:** `typing.Optional[str]` — 上一页最后一条记录的游标（如ID/时间戳+ID，首次请求为空）
    
</dd>
</dl>

<dl>
<dd>

**no_paging:** `typing.Optional[bool]` — 是否不分页，如果为true，则page和pageSize参数无效。
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` — JSON字符串过滤条件，基础语法：{"field1":"val1", "field2___icontains":"val2"}，具体请参见：https://github.com/tx7do/go-crud/tree/main/pagination/filter/README.md
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Google AIP规范字符串过滤条件
    
</dd>
</dl>

<dl>
<dd>

**filter_expr_type:** `typing.Optional[PostServiceListRequestFilterExprType]` — 过滤表达式类型
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` — 排序条件
    
</dd>
</dl>

<dl>
<dd>

**field_mask:** `typing.Optional[str]` — 字段掩码，其作用为SELECT中的字段，其语法为使用逗号分隔字段名，例如：id,realName,userName。如果为空则选中所有字段，即SELECT *。
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.postservice.<a href="src/fern/postservice/client.py#L121-L153">create</a>(...) -> ContentServiceV1Post</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

创建帖子
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.postservice.create()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.Optional[ContentServiceV1Post]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.postservice.<a href="src/fern/postservice/client.py#L155-L205">searchposts</a>(...) -> ContentServiceV1SearchPostsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

全文搜索帖子（前台，基于 OpenSearch）

 仅返回 PUBLISHED 状态内容；tenant_id 由服务端从登录用户上下文注入，
 客户端无法指定或绕过。故此端点不进鉴权白名单——必须登录后方可搜索。
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.postservice.searchposts()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**query:** `typing.Optional[str]` — 搜索查询词
    
</dd>
</dl>

<dl>
<dd>

**language:** `typing.Optional[str]` — 语言代码（必填，仅返回该语言的翻译命中）
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — 页码（0-based）
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — 每页条数（服务端封顶 50）
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.postservice.<a href="src/fern/postservice/client.py#L207-L252">get</a>(...) -> ContentServiceV1Post</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

获取帖子数据
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.postservice.get(
    id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**locale:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**view_mask:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.postservice.<a href="src/fern/postservice/client.py#L254-L309">update</a>(...) -> ContentServiceV1Post</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

更新帖子
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.postservice.update(
    id_path_param=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id_path_param:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Optional[ContentServiceV1Post]` 
    
</dd>
</dl>

<dl>
<dd>

**update_mask:** `typing.Optional[str]` — 要更新的字段列表
    
</dd>
</dl>

<dl>
<dd>

**allow_missing:** `typing.Optional[bool]` — 如果设置为true的时候，资源不存在则会新增(插入)，并且在这种情况下`updateMask`字段将会被忽略。
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.postservice.<a href="src/fern/postservice/client.py#L311-L339">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

删除帖子
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.postservice.delete(
    id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.postservice.<a href="src/fern/postservice/client.py#L341-L386">gettranslation</a>(...) -> ContentServiceV1PostTranslation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

获取翻译数据
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.postservice.gettranslation(
    id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**locale:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**view_mask:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## SiteService
<details><summary><code>client.siteservice.<a href="src/fern/siteservice/client.py#L31-L68">getsitebydomain</a>(...) -> SiteServiceV1Site</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

按域名获取当前站点配置（公开：domain 由 BFF 按 Host 填入，调用方不可指定）
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.siteservice.getsitebydomain()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**domain:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**view_mask:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.siteservice.<a href="src/fern/siteservice/client.py#L70-L156">list</a>(...) -> SiteServiceV1ListSiteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

获取站点列表（公开端点禁用）
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.siteservice.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` — 当前页码（从1开始，默认1）
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — 每页条数（默认10，建议设置上限如100）
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[str]` — 跳过的记录数（从0开始，默认0）
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — 最多返回的记录数（默认10，建议设置上限如100）
    
</dd>
</dl>

<dl>
<dd>

**token:** `typing.Optional[str]` — 上一页最后一条记录的游标（如ID/时间戳+ID，首次请求为空）
    
</dd>
</dl>

<dl>
<dd>

**no_paging:** `typing.Optional[bool]` — 是否不分页，如果为true，则page和pageSize参数无效。
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` — JSON字符串过滤条件，基础语法：{"field1":"val1", "field2___icontains":"val2"}，具体请参见：https://github.com/tx7do/go-crud/tree/main/pagination/filter/README.md
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Google AIP规范字符串过滤条件
    
</dd>
</dl>

<dl>
<dd>

**filter_expr_type:** `typing.Optional[SiteServiceListRequestFilterExprType]` — 过滤表达式类型
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` — 排序条件
    
</dd>
</dl>

<dl>
<dd>

**field_mask:** `typing.Optional[str]` — 字段掩码，其作用为SELECT中的字段，其语法为使用逗号分隔字段名，例如：id,realName,userName。如果为空则选中所有字段，即SELECT *。
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.siteservice.<a href="src/fern/siteservice/client.py#L158-L190">create</a>(...) -> SiteServiceV1Site</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

创建站点（公开端点禁用）
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.siteservice.create()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.Optional[SiteServiceV1Site]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.siteservice.<a href="src/fern/siteservice/client.py#L192-L247">update</a>(...) -> SiteServiceV1Site</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

更新站点（公开端点禁用）
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.siteservice.update(
    id_path_param=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id_path_param:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Optional[SiteServiceV1Site]` 
    
</dd>
</dl>

<dl>
<dd>

**update_mask:** `typing.Optional[str]` — 要更新的字段列表
    
</dd>
</dl>

<dl>
<dd>

**allow_missing:** `typing.Optional[bool]` — 如果设置为true的时候，资源不存在则会新增(插入)，并且在这种情况下`updateMask`字段将会被忽略。
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.siteservice.<a href="src/fern/siteservice/client.py#L249-L277">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

删除站点（公开端点禁用）
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.siteservice.delete(
    id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## TagService
<details><summary><code>client.tagservice.<a href="src/fern/tagservice/client.py#L32-L118">list</a>(...) -> ContentServiceV1ListTagResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

获取标签列表
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.tagservice.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` — 当前页码（从1开始，默认1）
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — 每页条数（默认10，建议设置上限如100）
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[str]` — 跳过的记录数（从0开始，默认0）
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — 最多返回的记录数（默认10，建议设置上限如100）
    
</dd>
</dl>

<dl>
<dd>

**token:** `typing.Optional[str]` — 上一页最后一条记录的游标（如ID/时间戳+ID，首次请求为空）
    
</dd>
</dl>

<dl>
<dd>

**no_paging:** `typing.Optional[bool]` — 是否不分页，如果为true，则page和pageSize参数无效。
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` — JSON字符串过滤条件，基础语法：{"field1":"val1", "field2___icontains":"val2"}，具体请参见：https://github.com/tx7do/go-crud/tree/main/pagination/filter/README.md
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[str]` — Google AIP规范字符串过滤条件
    
</dd>
</dl>

<dl>
<dd>

**filter_expr_type:** `typing.Optional[TagServiceListRequestFilterExprType]` — 过滤表达式类型
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[str]` — 排序条件
    
</dd>
</dl>

<dl>
<dd>

**field_mask:** `typing.Optional[str]` — 字段掩码，其作用为SELECT中的字段，其语法为使用逗号分隔字段名，例如：id,realName,userName。如果为空则选中所有字段，即SELECT *。
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tagservice.<a href="src/fern/tagservice/client.py#L120-L152">create</a>(...) -> ContentServiceV1Tag</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

创建标签
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.tagservice.create()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `typing.Optional[ContentServiceV1Tag]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tagservice.<a href="src/fern/tagservice/client.py#L154-L199">get</a>(...) -> ContentServiceV1Tag</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

获取标签数据
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.tagservice.get(
    id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**locale:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**view_mask:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tagservice.<a href="src/fern/tagservice/client.py#L201-L256">update</a>(...) -> ContentServiceV1Tag</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

更新标签
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.tagservice.update(
    id_path_param=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id_path_param:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Optional[ContentServiceV1Tag]` 
    
</dd>
</dl>

<dl>
<dd>

**update_mask:** `typing.Optional[str]` — 要更新的字段列表
    
</dd>
</dl>

<dl>
<dd>

**allow_missing:** `typing.Optional[bool]` — 如果设置为true的时候，资源不存在则会新增(插入)，并且在这种情况下`updateMask`字段将会被忽略。
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tagservice.<a href="src/fern/tagservice/client.py#L258-L286">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

删除标签
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.tagservice.delete(
    id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tagservice.<a href="src/fern/tagservice/client.py#L288-L333">gettranslation</a>(...) -> ContentServiceV1TagTranslation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

获取翻译数据
</dd>
</dl>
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
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.tagservice.gettranslation(
    id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**locale:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**view_mask:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

