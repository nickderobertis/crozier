# Reference
## authinfo
<details><summary><code>client.authinfo.<a href="src/fern/authinfo/client.py#L26-L48">get_authinfo</a>() -> GetAuthinfoResponse</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authinfo.get_authinfo()

```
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

## blobs
<details><summary><code>client.blobs.<a href="src/fern/blobs/client.py#L38-L190">get_blobs</a>(...) -> GetBlobsResponse</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.blobs.get_blobs(
    after_id="56a88364e783152127d15340",
    before_id="56a88364e783152127d15340",
    from_id="56a88364e783152127d15340",
    populate="location,item",
    select="type,location.label",
    sort="-move_count,technology",
    until_id="56a88364e783152127d15340",
    id="5b7d6cbd7503c445552a1664",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**after:** `typing.Optional[datetime.datetime]` — Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**after_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**before_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**from_id:** `typing.Optional[str]` — Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**id_only:** `typing.Optional[bool]` — Removes `url` fields from output and shows `_id` instead of `_url` in references.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.
    
</dd>
</dl>

<dl>
<dd>

**populate:** `typing.Optional[str]` — Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.
    
</dd>
</dl>

<dl>
<dd>

**results_only:** `typing.Optional[bool]` — Removes response envelope with information about query, only sends back a JSON array with the applicable resources.
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[str]` — Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).
    
</dd>
</dl>

<dl>
<dd>

**until:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**until_id:** `typing.Optional[str]` — Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**timeout_s:** `typing.Optional[float]` — Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[IdReadOnly]` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**time_created:** `typing.Optional[TimeCreated]` — Filter on the time the resource was created.
    
</dd>
</dl>

<dl>
<dd>

**time_updated:** `typing.Optional[TimeUpdated]` — Filter on the time the resource was last updated
    
</dd>
</dl>

<dl>
<dd>

**hash:** `typing.Optional[str]` — Filter based on the hash of the blob.
    
</dd>
</dl>

<dl>
<dd>

**blob_key:** `typing.Optional[str]` — Filter based on the unique blob_key
    
</dd>
</dl>

<dl>
<dd>

**content_type:** `typing.Optional[str]` — Filter based on the content type of the blob.
    
</dd>
</dl>

<dl>
<dd>

**filename:** `typing.Optional[str]` — Filter based on the filename of the blob.
    
</dd>
</dl>

<dl>
<dd>

**time_last_accessed:** `typing.Optional[str]` — Filter based on the last time the blob was accessed
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blobs.<a href="src/fern/blobs/client.py#L192-L268">add_blob</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.blobs.add_blob()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `Blob` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blobs.<a href="src/fern/blobs/client.py#L270-L297">get_blob_metadata_by_id</a>(...) -> Blob</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.blobs.get_blob_metadata_by_id(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blobs.<a href="src/fern/blobs/client.py#L299-L328">delete_blob</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.blobs.delete_blob(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blobs.<a href="src/fern/blobs/client.py#L330-L351">get_blob_by_id</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
client.blobs.get_blob_by_id(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**filename:** `str` — Filename of the blob.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.blobs.<a href="src/fern/blobs/client.py#L353-L388">upload_blob_by_id</a>(...)</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.blobs.upload_blob_by_id(
    id="5b8d0b717503c445552a1865",
    file="example_file",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**file:** `typing.Optional[core.File]` 
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.events.<a href="src/fern/events/client.py#L33-L175">get_events</a>(...) -> GetEventsResponse</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.get_events(
    after_id="56a88364e783152127d15340",
    before_id="56a88364e783152127d15340",
    from_id="56a88364e783152127d15340",
    populate="location,item",
    sort="-move_count,technology",
    until_id="56a88364e783152127d15340",
    id="5b7d6cbd7503c445552a1664",
    topic_resource="5b7d6cbd7503c445552a1664",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**after:** `typing.Optional[datetime.datetime]` — Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**after_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**before_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**from_id:** `typing.Optional[str]` — Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**id_only:** `typing.Optional[bool]` — Removes `url` fields from output and shows `_id` instead of `_url` in references.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.
    
</dd>
</dl>

<dl>
<dd>

**populate:** `typing.Optional[str]` — Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.
    
</dd>
</dl>

<dl>
<dd>

**results_only:** `typing.Optional[bool]` — Removes response envelope with information about query, only sends back a JSON array with the applicable resources.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).
    
</dd>
</dl>

<dl>
<dd>

**until:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**until_id:** `typing.Optional[str]` — Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**timeout_s:** `typing.Optional[float]` — Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[IdReadOnly]` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**time_created:** `typing.Optional[TimeCreated]` — Filter on the time the resource was created.
    
</dd>
</dl>

<dl>
<dd>

**topic_resource_type:** `typing.Optional[EventTopicResourceType]` — Filter on the topic resource type
    
</dd>
</dl>

<dl>
<dd>

**topic_action:** `typing.Optional[EventTopicAction]` — Filter on the topic action
    
</dd>
</dl>

<dl>
<dd>

**topic_resource:** `typing.Optional[IdReadOnly]` — Filter on the topic resource id
    
</dd>
</dl>

<dl>
<dd>

**time_event:** `typing.Optional[TimeExpire]` — Filter on the time the event was generated on the device.
    
</dd>
</dl>

<dl>
<dd>

**time_expire:** `typing.Optional[TimeExpire]` — Filter on the time the event will expire.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.events.<a href="src/fern/events/client.py#L177-L204">get_event_by_id</a>(...) -> Event</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.events.get_event_by_id(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## items
<details><summary><code>client.items.<a href="src/fern/items/client.py#L50-L272">get_items</a>(...) -> GetItemsResponse</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.items.get_items(
    after_id="56a88364e783152127d15340",
    after_code="e20000000000000000000000",
    before_id="56a88364e783152127d15340",
    before_code="e20000000000000000001fff",
    from_id="56a88364e783152127d15340",
    from_code="e20000000000000000000000",
    populate="location,item",
    select="type,location.label",
    sort="-move_count,technology",
    until_id="56a88364e783152127d15340",
    until_code="e20000000000000000001ffff",
    id="5b7d6cbd7503c445552a1664",
    code_hex="deadbeef",
    label="Foo Bar",
    location="5b7d6cbd7503c445552a1664",
    move_count=4523,
    sets="5b7d6cbd7503c445552a1664",
    text="penguin",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**after:** `typing.Optional[datetime.datetime]` — Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**after_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**after_code:** `typing.Optional[str]` — Limits directly on `code_hex`. Marks the start of a range, optionally use `before_code` to set the end. Result output excludes the given `code_hex` value.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**before_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**before_code:** `typing.Optional[str]` — Limits directly on `code_hex`. Marks the end of a range, optionally use `after_code` to set the start. Result output excludes the given `code_hex` value.
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**from_id:** `typing.Optional[str]` — Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**from_code:** `typing.Optional[str]` — Limits on `code_hex`. Marks the start of a range, optionally use `until_code` to set the end. Result output includes the given `code_hex` value.
    
</dd>
</dl>

<dl>
<dd>

**id_only:** `typing.Optional[bool]` — Removes `url` fields from output and shows `_id` instead of `_url` in references.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.
    
</dd>
</dl>

<dl>
<dd>

**populate:** `typing.Optional[str]` — Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.
    
</dd>
</dl>

<dl>
<dd>

**results_only:** `typing.Optional[bool]` — Removes response envelope with information about query, only sends back a JSON array with the applicable resources.
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[str]` — Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).
    
</dd>
</dl>

<dl>
<dd>

**until:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**until_id:** `typing.Optional[str]` — Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**timeout_s:** `typing.Optional[float]` — Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.
    
</dd>
</dl>

<dl>
<dd>

**until_code:** `typing.Optional[str]` — Limits on `code_hex`. Marks the end of a range, optionally use `from_code` to set the start. Result output includes the given `code_hex` value.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[IdReadOnly]` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**time_created:** `typing.Optional[TimeCreated]` — Filter on the time the resource was created.
    
</dd>
</dl>

<dl>
<dd>

**time_updated:** `typing.Optional[TimeUpdated]` — Filter on the time the resource was last updated
    
</dd>
</dl>

<dl>
<dd>

**code_hex:** `typing.Optional[CodeHex]` — Filter based on the hexadecimal string representation of the item. Supports wildcards: `*`.
    
</dd>
</dl>

<dl>
<dd>

**is_present:** `typing.Optional[bool]` — Only show items which are present of not.
    
</dd>
</dl>

<dl>
<dd>

**label:** `typing.Optional[Label]` — Filter based on the label value. Supports wildcards: `*`
    
</dd>
</dl>

<dl>
<dd>

**location:** `typing.Optional[IdReadOnly]` — Filter based on the location
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[str]` — Filter based on metadata. Does a partial match on any value in the metadata object. It is also possible to do an exact/wildcard match on specific properties, e.g. `metadata.foo=bar`
    
</dd>
</dl>

<dl>
<dd>

**move_count:** `typing.Optional[MoveCount]` — Filter based on move count
    
</dd>
</dl>

<dl>
<dd>

**protocol:** `typing.Optional[ItemProtocol]` — Filter based on the detected protocol of an item.
    
</dd>
</dl>

<dl>
<dd>

**sets:** `typing.Optional[IdReadOnly]` — Filter based on the set the resource is in.
    
</dd>
</dl>

<dl>
<dd>

**technology:** `typing.Optional[Technology]` — Filter based on the detected technology of an item.
    
</dd>
</dl>

<dl>
<dd>

**text:** `typing.Optional[str]` — Filter based on a full text search. Searched properties depend on the resource type. Matches on any of the given words. Supports quote (exact words) and minus (exclude) operators.
    
</dd>
</dl>

<dl>
<dd>

**time_last_present:** `typing.Optional[str]` — Filter based on the time last present
    
</dd>
</dl>

<dl>
<dd>

**time_moved:** `typing.Optional[TimeMoved]` — Filter based on time last moved
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[ItemType]` — Filter based on the type of an item.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.items.<a href="src/fern/items/client.py#L274-L393">add_item</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.items.add_item()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `Item` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.items.<a href="src/fern/items/client.py#L395-L422">get_item_by_id</a>(...) -> Item</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.items.get_item_by_id(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.items.<a href="src/fern/items/client.py#L424-L479">update_item</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.items.update_item(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `ItemUpdate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.items.<a href="src/fern/items/client.py#L481-L510">delete_item</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.items.delete_item(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## keys
<details><summary><code>client.keys.<a href="src/fern/keys/client.py#L36-L180">get_keys</a>(...) -> GetKeysResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Can only be used by an **administrative** user.
</dd>
</dl>
</dd>
</dl>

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

client.keys.get_keys(
    after_id="56a88364e783152127d15340",
    before_id="56a88364e783152127d15340",
    from_id="56a88364e783152127d15340",
    populate="location,item",
    select="type,location.label",
    sort="-move_count,technology",
    until_id="56a88364e783152127d15340",
    id="5b7d6cbd7503c445552a1664",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**after:** `typing.Optional[datetime.datetime]` — Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**after_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**before_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**from_id:** `typing.Optional[str]` — Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**id_only:** `typing.Optional[bool]` — Removes `url` fields from output and shows `_id` instead of `_url` in references.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.
    
</dd>
</dl>

<dl>
<dd>

**populate:** `typing.Optional[str]` — Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.
    
</dd>
</dl>

<dl>
<dd>

**results_only:** `typing.Optional[bool]` — Removes response envelope with information about query, only sends back a JSON array with the applicable resources.
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[str]` — Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).
    
</dd>
</dl>

<dl>
<dd>

**until:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**until_id:** `typing.Optional[str]` — Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**timeout_s:** `typing.Optional[float]` — Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[IdReadOnly]` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**time_created:** `typing.Optional[TimeCreated]` — Filter on the time the resource was created.
    
</dd>
</dl>

<dl>
<dd>

**time_updated:** `typing.Optional[TimeUpdated]` — Filter on the time the resource was last updated
    
</dd>
</dl>

<dl>
<dd>

**secret:** `typing.Optional[str]` — Filter on the secret token.
    
</dd>
</dl>

<dl>
<dd>

**label:** `typing.Optional[str]` — Filter on the label.
    
</dd>
</dl>

<dl>
<dd>

**is_read_only:** `typing.Optional[bool]` — Filter on read only status.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.keys.<a href="src/fern/keys/client.py#L182-L243">add_key</a>(...) -> ResponseDefaultResource</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Can only be used by an **administrative** user.
</dd>
</dl>
</dd>
</dl>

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

client.keys.add_key()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `Key` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.keys.<a href="src/fern/keys/client.py#L245-L274">get_key_by_id</a>(...) -> Key</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Can only be used by an **administrative** user.
</dd>
</dl>
</dd>
</dl>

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

client.keys.get_key_by_id(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.keys.<a href="src/fern/keys/client.py#L276-L344">update_key</a>(...) -> ResponseDefaultResource</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Can only be used by an **administrative** user.
</dd>
</dl>
</dd>
</dl>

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

client.keys.update_key(
    id_="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `Key` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.keys.<a href="src/fern/keys/client.py#L346-L377">delete_key</a>(...) -> ResponseDefaultResource</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Can only be used by an **administrative** user.
</dd>
</dl>
</dd>
</dl>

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

client.keys.delete_key(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## kvpairs
<details><summary><code>client.kvpairs.<a href="src/fern/kvpairs/client.py#L36-L168">get_kv_pairs</a>(...) -> GetKvPairsResponse</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.kvpairs.get_kv_pairs(
    after_id="56a88364e783152127d15340",
    before_id="56a88364e783152127d15340",
    from_id="56a88364e783152127d15340",
    populate="location,item",
    select="type,location.label",
    sort="-move_count,technology",
    until_id="56a88364e783152127d15340",
    id="5b7d6cbd7503c445552a1664",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**after:** `typing.Optional[datetime.datetime]` — Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**after_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**before_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**from_id:** `typing.Optional[str]` — Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**id_only:** `typing.Optional[bool]` — Removes `url` fields from output and shows `_id` instead of `_url` in references.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.
    
</dd>
</dl>

<dl>
<dd>

**populate:** `typing.Optional[str]` — Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.
    
</dd>
</dl>

<dl>
<dd>

**results_only:** `typing.Optional[bool]` — Removes response envelope with information about query, only sends back a JSON array with the applicable resources.
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[str]` — Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).
    
</dd>
</dl>

<dl>
<dd>

**until:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**until_id:** `typing.Optional[str]` — Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**timeout_s:** `typing.Optional[float]` — Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[IdReadOnly]` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**time_created:** `typing.Optional[TimeCreated]` — Filter on the time the resource was created.
    
</dd>
</dl>

<dl>
<dd>

**time_updated:** `typing.Optional[TimeUpdated]` — Filter on the time the resource was last updated
    
</dd>
</dl>

<dl>
<dd>

**kv_key:** `typing.Optional[str]` — Filter on the key-value pair key value.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.kvpairs.<a href="src/fern/kvpairs/client.py#L170-L224">add_kv_pairs</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.kvpairs.add_kv_pairs()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `KeyValuePair` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.kvpairs.<a href="src/fern/kvpairs/client.py#L226-L253">get_kv_pairs_by_id</a>(...) -> KeyValuePair</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.kvpairs.get_kv_pairs_by_id(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.kvpairs.<a href="src/fern/kvpairs/client.py#L255-L291">update_kv_pair</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.kvpairs.update_kv_pair(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `KeyValuePairUpdate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.kvpairs.<a href="src/fern/kvpairs/client.py#L293-L322">delete_kv_pair</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.kvpairs.delete_kv_pair(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## locationrules
<details><summary><code>client.locationrules.<a href="src/fern/locationrules/client.py#L40-L184">get_location_rules</a>(...) -> GetLocationRulesResponse</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.locationrules.get_location_rules(
    after_id="56a88364e783152127d15340",
    before_id="56a88364e783152127d15340",
    from_id="56a88364e783152127d15340",
    populate="location,item",
    select="type,location.label",
    sort="-move_count,technology",
    until_id="56a88364e783152127d15340",
    id="5b7d6cbd7503c445552a1664",
    label="Foo Bar",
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

**after:** `typing.Optional[datetime.datetime]` — Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**after_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**before_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**from_id:** `typing.Optional[str]` — Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**id_only:** `typing.Optional[bool]` — Removes `url` fields from output and shows `_id` instead of `_url` in references.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.
    
</dd>
</dl>

<dl>
<dd>

**populate:** `typing.Optional[str]` — Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.
    
</dd>
</dl>

<dl>
<dd>

**results_only:** `typing.Optional[bool]` — Removes response envelope with information about query, only sends back a JSON array with the applicable resources.
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[str]` — Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).
    
</dd>
</dl>

<dl>
<dd>

**until:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**until_id:** `typing.Optional[str]` — Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**timeout_s:** `typing.Optional[float]` — Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[IdReadOnly]` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**time_created:** `typing.Optional[TimeCreated]` — Filter on the time the resource was created.
    
</dd>
</dl>

<dl>
<dd>

**time_updated:** `typing.Optional[TimeUpdated]` — Filter on the time the resource was last updated
    
</dd>
</dl>

<dl>
<dd>

**label:** `typing.Optional[Label]` — Filter based on the label value. Supports wildcards: `*`
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[LocationRuleType]` — Filter based on the type of location rule.
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[RuleEnabled]` — Filter based on the `enabled` property.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.locationrules.<a href="src/fern/locationrules/client.py#L186-L235">add_location_rule</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.locationrules.add_location_rule()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `LocationRuleUpdate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.locationrules.<a href="src/fern/locationrules/client.py#L237-L266">get_location_rule_by_id</a>(...) -> LocationRule</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.locationrules.get_location_rule_by_id(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.locationrules.<a href="src/fern/locationrules/client.py#L268-L324">update_location_rule</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.locationrules.update_location_rule(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `LocationRuleUpdate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.locationrules.<a href="src/fern/locationrules/client.py#L326-L355">delete_location_rule</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.locationrules.delete_location_rule(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## locations
<details><summary><code>client.locations.<a href="src/fern/locations/client.py#L39-L183">get_locations</a>(...) -> GetLocationsResponse</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.locations.get_locations(
    after_id="56a88364e783152127d15340",
    before_id="56a88364e783152127d15340",
    from_id="56a88364e783152127d15340",
    populate="location,item",
    select="type,location.label",
    sort="-move_count,technology",
    until_id="56a88364e783152127d15340",
    id="5b7d6cbd7503c445552a1664",
    label="Foo Bar",
    text="penguin",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**after:** `typing.Optional[datetime.datetime]` — Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**after_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**before_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**from_id:** `typing.Optional[str]` — Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**id_only:** `typing.Optional[bool]` — Removes `url` fields from output and shows `_id` instead of `_url` in references.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.
    
</dd>
</dl>

<dl>
<dd>

**populate:** `typing.Optional[str]` — Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.
    
</dd>
</dl>

<dl>
<dd>

**results_only:** `typing.Optional[bool]` — Removes response envelope with information about query, only sends back a JSON array with the applicable resources.
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[str]` — Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).
    
</dd>
</dl>

<dl>
<dd>

**until:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**until_id:** `typing.Optional[str]` — Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**timeout_s:** `typing.Optional[float]` — Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[IdReadOnly]` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**time_created:** `typing.Optional[TimeCreated]` — Filter on the time the resource was created.
    
</dd>
</dl>

<dl>
<dd>

**time_updated:** `typing.Optional[TimeUpdated]` — Filter on the time the resource was last updated
    
</dd>
</dl>

<dl>
<dd>

**label:** `typing.Optional[Label]` — Filter based on the label value. Supports wildcards: `*`
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[str]` — Filter based on metadata. Does a partial match on any value in the metadata object. It is also possible to do an exact/wildcard match on specific properties, e.g. `metadata.foo=bar`
    
</dd>
</dl>

<dl>
<dd>

**text:** `typing.Optional[str]` — Filter based on a full text search. Searched properties depend on the resource type. Matches on any of the given words. Supports quote (exact words) and minus (exclude) operators.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.locations.<a href="src/fern/locations/client.py#L185-L241">add_location</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.locations.add_location()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `Location` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.locations.<a href="src/fern/locations/client.py#L243-L270">get_location_by_id</a>(...) -> Location</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.locations.get_location_by_id(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.locations.<a href="src/fern/locations/client.py#L272-L335">update_location</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.locations.update_location(
    id_="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `Location` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.locations.<a href="src/fern/locations/client.py#L337-L366">delete_location</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.locations.delete_location(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## presences
<details><summary><code>client.presences.<a href="src/fern/presences/client.py#L33-L182">get_presences</a>(...) -> GetPresencesResponse</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.presences.get_presences(
    after_id="56a88364e783152127d15340",
    before_id="56a88364e783152127d15340",
    from_id="56a88364e783152127d15340",
    populate="location,item",
    select="type,location.label",
    sort="-move_count,technology",
    until_id="56a88364e783152127d15340",
    id="5b7d6cbd7503c445552a1664",
    item="5b7d6cbd7503c445552a1664",
    location="5b7d6cbd7503c445552a1664",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**after:** `typing.Optional[datetime.datetime]` — Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**after_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**before_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**from_id:** `typing.Optional[str]` — Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**id_only:** `typing.Optional[bool]` — Removes `url` fields from output and shows `_id` instead of `_url` in references.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.
    
</dd>
</dl>

<dl>
<dd>

**populate:** `typing.Optional[str]` — Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.
    
</dd>
</dl>

<dl>
<dd>

**results_only:** `typing.Optional[bool]` — Removes response envelope with information about query, only sends back a JSON array with the applicable resources.
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[str]` — Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).
    
</dd>
</dl>

<dl>
<dd>

**until:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**until_id:** `typing.Optional[str]` — Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**timeout_s:** `typing.Optional[float]` — Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[IdReadOnly]` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**time_created:** `typing.Optional[TimeCreated]` — Filter on the time the resource was created.
    
</dd>
</dl>

<dl>
<dd>

**time_updated:** `typing.Optional[TimeUpdated]` — Filter on the time the resource was last updated
    
</dd>
</dl>

<dl>
<dd>

**item:** `typing.Optional[IdReadOnly]` — Filter based on the item
    
</dd>
</dl>

<dl>
<dd>

**location:** `typing.Optional[IdReadOnly]` — Filter based on the location
    
</dd>
</dl>

<dl>
<dd>

**proximity:** `typing.Optional[Proximity]` — Filter based on the proximity.
    
</dd>
</dl>

<dl>
<dd>

**technology:** `typing.Optional[Technology]` — Filter based on the detected technology of an item.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.presences.<a href="src/fern/presences/client.py#L184-L211">get_presence_by_id</a>(...) -> Presence</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.presences.get_presence_by_id(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## services
<details><summary><code>client.services.<a href="src/fern/services/client.py#L42-L175">get_services</a>(...) -> GetServicesResponse</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.services.get_services(
    after_id="56a88364e783152127d15340",
    before_id="56a88364e783152127d15340",
    from_id="56a88364e783152127d15340",
    populate="location,item",
    select="type,location.label",
    sort="-move_count,technology",
    until_id="56a88364e783152127d15340",
    id="5b7d6cbd7503c445552a1664",
    name="Foo Bar",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**after:** `typing.Optional[datetime.datetime]` — Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**after_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**before_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**from_id:** `typing.Optional[str]` — Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**id_only:** `typing.Optional[bool]` — Removes `url` fields from output and shows `_id` instead of `_url` in references.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.
    
</dd>
</dl>

<dl>
<dd>

**populate:** `typing.Optional[str]` — Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.
    
</dd>
</dl>

<dl>
<dd>

**results_only:** `typing.Optional[bool]` — Removes response envelope with information about query, only sends back a JSON array with the applicable resources.
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[str]` — Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).
    
</dd>
</dl>

<dl>
<dd>

**until:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**until_id:** `typing.Optional[str]` — Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**timeout_s:** `typing.Optional[float]` — Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[IdReadOnly]` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**time_created:** `typing.Optional[TimeCreated]` — Filter on the time the resource was created.
    
</dd>
</dl>

<dl>
<dd>

**time_updated:** `typing.Optional[TimeUpdated]` — Filter on the time the resource was last updated
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[Name]` — Filter based on the name of the resource. Supports wildcards: `*`
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.services.<a href="src/fern/services/client.py#L177-L204">get_service_by_id</a>(...) -> Service</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.services.get_service_by_id(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.services.<a href="src/fern/services/client.py#L206-L281">update_service</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.services.update_service(
    id_="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `Service` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## sets
<details><summary><code>client.sets.<a href="src/fern/sets/client.py#L43-L198">get_item_lists</a>(...) -> GetItemListsResponse</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sets.get_item_lists(
    after_id="56a88364e783152127d15340",
    before_id="56a88364e783152127d15340",
    from_id="56a88364e783152127d15340",
    populate="location,item",
    select="type,location.label",
    sort="-move_count,technology",
    until_id="56a88364e783152127d15340",
    id="5b7d6cbd7503c445552a1664",
    label="Foo Bar",
    text="penguin",
    sha1="92cfceb39d57d914ed8b14d0e37643de0797ae56",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**after:** `typing.Optional[datetime.datetime]` — Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**after_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**before_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**from_id:** `typing.Optional[str]` — Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**id_only:** `typing.Optional[bool]` — Removes `url` fields from output and shows `_id` instead of `_url` in references.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.
    
</dd>
</dl>

<dl>
<dd>

**populate:** `typing.Optional[str]` — Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.
    
</dd>
</dl>

<dl>
<dd>

**results_only:** `typing.Optional[bool]` — Removes response envelope with information about query, only sends back a JSON array with the applicable resources.
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[str]` — Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).
    
</dd>
</dl>

<dl>
<dd>

**until:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**until_id:** `typing.Optional[str]` — Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**timeout_s:** `typing.Optional[float]` — Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[IdReadOnly]` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**time_created:** `typing.Optional[TimeCreated]` — Filter on the time the resource was created.
    
</dd>
</dl>

<dl>
<dd>

**time_updated:** `typing.Optional[TimeUpdated]` — Filter on the time the resource was last updated
    
</dd>
</dl>

<dl>
<dd>

**label:** `typing.Optional[Label]` — Filter based on the label value. Supports wildcards: `*`
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[str]` — Filter based on metadata. Does a partial match on any value in the metadata object. It is also possible to do an exact/wildcard match on specific properties, e.g. `metadata.foo=bar`
    
</dd>
</dl>

<dl>
<dd>

**text:** `typing.Optional[str]` — Filter based on a full text search. Searched properties depend on the resource type. Matches on any of the given words. Supports quote (exact words) and minus (exclude) operators.
    
</dd>
</dl>

<dl>
<dd>

**total:** `typing.Optional[int]` — Filter based on the total amount of items in the list
    
</dd>
</dl>

<dl>
<dd>

**sha1:** `typing.Optional[str]` — The sha1 checksum of the list. This will change when the list is mutated.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sets.<a href="src/fern/sets/client.py#L200-L266">add_item_list</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sets.add_item_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `ItemList` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sets.<a href="src/fern/sets/client.py#L268-L295">get_item_list_by_id</a>(...) -> ItemList</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sets.get_item_list_by_id(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sets.<a href="src/fern/sets/client.py#L297-L370">update_item_list</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sets.update_item_list(
    id_="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `ItemList` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sets.<a href="src/fern/sets/client.py#L372-L401">delete_item_set</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sets.delete_item_set(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sets.<a href="src/fern/sets/client.py#L403-L432">get_item_list_ids_by_id</a>(...) -> ListOfItemIds</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sets.get_item_list_ids_by_id(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sets.<a href="src/fern/sets/client.py#L434-L466">add_item_ids_list</a>(...) -> ResponseListResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sets.add_item_ids_list(
    id="5b8d0b717503c445552a1865",
    request=[
        "5b7d6cbd7503c445552a1664"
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

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `ListOfItemIds` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sets.<a href="src/fern/sets/client.py#L468-L501">delete_item_id_from_item_list</a>(...) -> ResponseListResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sets.delete_item_id_from_item_list(
    id="5b8d0b717503c445552a1865",
    item_id="itemId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**item_id:** `str` — Item ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sets.<a href="src/fern/sets/client.py#L503-L652">get_spot_lists</a>(...) -> GetSpotListsResponse</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sets.get_spot_lists(
    after_id="56a88364e783152127d15340",
    before_id="56a88364e783152127d15340",
    from_id="56a88364e783152127d15340",
    populate="location,item",
    select="type,location.label",
    sort="-move_count,technology",
    until_id="56a88364e783152127d15340",
    id="5b7d6cbd7503c445552a1664",
    label="Foo Bar",
    text="penguin",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**after:** `typing.Optional[datetime.datetime]` — Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**after_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**before_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**from_id:** `typing.Optional[str]` — Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**id_only:** `typing.Optional[bool]` — Removes `url` fields from output and shows `_id` instead of `_url` in references.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.
    
</dd>
</dl>

<dl>
<dd>

**populate:** `typing.Optional[str]` — Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.
    
</dd>
</dl>

<dl>
<dd>

**results_only:** `typing.Optional[bool]` — Removes response envelope with information about query, only sends back a JSON array with the applicable resources.
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[str]` — Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).
    
</dd>
</dl>

<dl>
<dd>

**until:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**until_id:** `typing.Optional[str]` — Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**timeout_s:** `typing.Optional[float]` — Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[IdReadOnly]` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**time_created:** `typing.Optional[TimeCreated]` — Filter on the time the resource was created.
    
</dd>
</dl>

<dl>
<dd>

**time_updated:** `typing.Optional[TimeUpdated]` — Filter on the time the resource was last updated
    
</dd>
</dl>

<dl>
<dd>

**label:** `typing.Optional[Label]` — Filter based on the label value. Supports wildcards: `*`
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[str]` — Filter based on metadata. Does a partial match on any value in the metadata object. It is also possible to do an exact/wildcard match on specific properties, e.g. `metadata.foo=bar`
    
</dd>
</dl>

<dl>
<dd>

**text:** `typing.Optional[str]` — Filter based on a full text search. Searched properties depend on the resource type. Matches on any of the given words. Supports quote (exact words) and minus (exclude) operators.
    
</dd>
</dl>

<dl>
<dd>

**total:** `typing.Optional[int]` — Filter based on the total amount of spots in the list
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sets.<a href="src/fern/sets/client.py#L654-L720">add_spot_list</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sets.add_spot_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `ItemList` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sets.<a href="src/fern/sets/client.py#L722-L749">get_spot_list_by_id</a>(...) -> SpotList</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sets.get_spot_list_by_id(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sets.<a href="src/fern/sets/client.py#L751-L819">update_spot_list</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sets.update_spot_list(
    id_="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `SpotList` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sets.<a href="src/fern/sets/client.py#L821-L850">delete_spot_list</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sets.delete_spot_list(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sets.<a href="src/fern/sets/client.py#L852-L881">get_spot_list_ids_by_id</a>(...) -> ListOfItemIds</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sets.get_spot_list_ids_by_id(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sets.<a href="src/fern/sets/client.py#L883-L915">add_item_ids_spot_list</a>(...) -> ResponseListResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sets.add_item_ids_spot_list(
    id="5b8d0b717503c445552a1865",
    request=[
        "5b7d6cbd7503c445552a1664"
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

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `ListOfItemIds` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sets.<a href="src/fern/sets/client.py#L917-L950">delete_item_id_from_spot_list</a>(...) -> ResponseListResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.sets.delete_item_id_from_spot_list(
    id="5b8d0b717503c445552a1865",
    item_id="itemId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**item_id:** `str` — Item ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## spots
<details><summary><code>client.spots.<a href="src/fern/spots/client.py#L54-L199">get_spots</a>(...) -> GetSpotsResponse</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.spots.get_spots(
    after_id="56a88364e783152127d15340",
    before_id="56a88364e783152127d15340",
    from_id="56a88364e783152127d15340",
    populate="location,item",
    select="type,location.label",
    sort="-move_count,technology",
    until_id="56a88364e783152127d15340",
    id="5b7d6cbd7503c445552a1664",
    is_online=True,
    request_counter=73807,
    serial_number=1337,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**after:** `typing.Optional[datetime.datetime]` — Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**after_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**before_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**from_id:** `typing.Optional[str]` — Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**id_only:** `typing.Optional[bool]` — Removes `url` fields from output and shows `_id` instead of `_url` in references.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.
    
</dd>
</dl>

<dl>
<dd>

**populate:** `typing.Optional[str]` — Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.
    
</dd>
</dl>

<dl>
<dd>

**results_only:** `typing.Optional[bool]` — Removes response envelope with information about query, only sends back a JSON array with the applicable resources.
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[str]` — Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).
    
</dd>
</dl>

<dl>
<dd>

**until:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**until_id:** `typing.Optional[str]` — Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**timeout_s:** `typing.Optional[float]` — Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[IdReadOnly]` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**time_created:** `typing.Optional[TimeCreated]` — Filter on the time the resource was created.
    
</dd>
</dl>

<dl>
<dd>

**time_updated:** `typing.Optional[TimeUpdated]` — Filter on the time the resource was last updated
    
</dd>
</dl>

<dl>
<dd>

**is_online:** `typing.Optional[IsOnline]` — Filter based on the online status.
    
</dd>
</dl>

<dl>
<dd>

**request_counter:** `typing.Optional[RequestCounter]` — Filter based on the amount of request made
    
</dd>
</dl>

<dl>
<dd>

**serial_number:** `typing.Optional[SerialNumber]` — Filter based on the serial number.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.spots.<a href="src/fern/spots/client.py#L201-L228">get_spot_by_id</a>(...) -> SpotGet</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.spots.get_spot_by_id(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.spots.<a href="src/fern/spots/client.py#L230-L327">update_spot</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.spots.update_spot(
    id_path_param="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id_path_param:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**antenna_report_locations:** `typing.Optional[typing.List[SpotBaseAntennaReportLocationsItem]]` — You may configure this field to an object which couples individual antenna ports to locations.
    
</dd>
</dl>

<dl>
<dd>

**config:** `typing.Optional[Config]` 
    
</dd>
</dl>

<dl>
<dd>

**config_request:** `typing.Optional[ConfigRequest]` 
    
</dd>
</dl>

<dl>
<dd>

**geo_coords:** `typing.Optional[GeoCoords]` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[IdReadOnly]` 
    
</dd>
</dl>

<dl>
<dd>

**is_online:** `typing.Optional[IsOnline]` 
    
</dd>
</dl>

<dl>
<dd>

**request_counter:** `typing.Optional[RequestCounter]` 
    
</dd>
</dl>

<dl>
<dd>

**senses:** `typing.Optional[Senses]` 
    
</dd>
</dl>

<dl>
<dd>

**senses_request:** `typing.Optional[SensesRequest]` 
    
</dd>
</dl>

<dl>
<dd>

**serial_number:** `typing.Optional[SerialNumber]` 
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[typing.Any]` — An object with specific information about the spot, directly send by the spot itself when the connection is created.
    
</dd>
</dl>

<dl>
<dd>

**time_created:** `typing.Optional[TimeCreated]` 
    
</dd>
</dl>

<dl>
<dd>

**time_updated:** `typing.Optional[TimeUpdated]` 
    
</dd>
</dl>

<dl>
<dd>

**url:** `typing.Optional[Url]` 
    
</dd>
</dl>

<dl>
<dd>

**report_location:** `typing.Optional[Id]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.spots.<a href="src/fern/spots/client.py#L329-L356">get_spot_sets_by_id</a>(...) -> SpotSet</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.spots.get_spot_sets_by_id(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.spots.<a href="src/fern/spots/client.py#L358-L510">add_spot_set</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.spots.add_spot_set(
    id_="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `SpotSetCreate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.spots.<a href="src/fern/spots/client.py#L512-L545">get_spot_set_by_id</a>(...) -> SpotSet</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.spots.get_spot_set_by_id(
    id="5b8d0b717503c445552a1865",
    set_id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**set_id:** `str` — Unique spot set identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.spots.<a href="src/fern/spots/client.py#L547-L588">update_spot_set</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.spots.update_spot_set(
    id="5b8d0b717503c445552a1865",
    set_id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**set_id:** `str` — Unique spot set identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `SpotSetUpdate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Spotsets
<details><summary><code>client.spotsets.<a href="src/fern/spotsets/client.py#L41-L63">get_spotsets</a>() -> SpotSet</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.spotsets.get_spotsets()

```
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

<details><summary><code>client.spotsets.<a href="src/fern/spotsets/client.py#L65-L210">create_spotset</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.spotsets.create_spotset()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `SpotSetCreate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.spotsets.<a href="src/fern/spotsets/client.py#L212-L239">get_spotset</a>(...) -> SpotSet</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.spotsets.get_spotset(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.spotsets.<a href="src/fern/spotsets/client.py#L241-L273">update_existing_spotset</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.spotsets.update_existing_spotset(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `SpotSetUpdate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## subscriptions
<details><summary><code>client.subscriptions.<a href="src/fern/subscriptions/client.py#L41-L193">get_subscriptions</a>(...) -> GetSubscriptionsResponse</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.subscriptions.get_subscriptions(
    after_id="56a88364e783152127d15340",
    before_id="56a88364e783152127d15340",
    from_id="56a88364e783152127d15340",
    populate="location,item",
    select="type,location.label",
    sort="-move_count,technology",
    until_id="56a88364e783152127d15340",
    id="5b7d6cbd7503c445552a1664",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**after:** `typing.Optional[datetime.datetime]` — Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**after_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**before_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**from_id:** `typing.Optional[str]` — Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**id_only:** `typing.Optional[bool]` — Removes `url` fields from output and shows `_id` instead of `_url` in references.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.
    
</dd>
</dl>

<dl>
<dd>

**populate:** `typing.Optional[str]` — Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.
    
</dd>
</dl>

<dl>
<dd>

**results_only:** `typing.Optional[bool]` — Removes response envelope with information about query, only sends back a JSON array with the applicable resources.
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[str]` — Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).
    
</dd>
</dl>

<dl>
<dd>

**until:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**until_id:** `typing.Optional[str]` — Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**timeout_s:** `typing.Optional[float]` — Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[IdReadOnly]` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**time_created:** `typing.Optional[TimeCreated]` — Filter on the time the resource was created.
    
</dd>
</dl>

<dl>
<dd>

**time_updated:** `typing.Optional[TimeUpdated]` — Filter on the time the resource was last updated
    
</dd>
</dl>

<dl>
<dd>

**topic_filter:** `typing.Optional[str]` — Filter on the topic filter. Make sure to use [percent-encoding](https://en.wikipedia.org/wiki/Percent-encoding) in the query parameter.
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Filter based on the description.
    
</dd>
</dl>

<dl>
<dd>

**database_hold_time_h:** `typing.Optional[int]` — Filter based on the number of hours events are retained in the database.
    
</dd>
</dl>

<dl>
<dd>

**populate_events:** `typing.Optional[bool]` — Filter based on subscriptions that populate the events
    
</dd>
</dl>

<dl>
<dd>

**verify_target_certificate:** `typing.Optional[bool]` — Filter on the verification of the target certificate.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.subscriptions.<a href="src/fern/subscriptions/client.py#L195-L292">add_subscription</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.subscriptions.add_subscription()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `Subscription` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.subscriptions.<a href="src/fern/subscriptions/client.py#L294-L323">get_subscription_by_id</a>(...) -> Subscription</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.subscriptions.get_subscription_by_id(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.subscriptions.<a href="src/fern/subscriptions/client.py#L325-L429">update_subscription</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.subscriptions.update_subscription(
    id_="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request:** `Subscription` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.subscriptions.<a href="src/fern/subscriptions/client.py#L431-L460">delete_subscription</a>(...) -> ResponseDefaultResource</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.subscriptions.delete_subscription(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.subscriptions.<a href="src/fern/subscriptions/client.py#L462-L616">get_events_for_subscription_by_id</a>(...) -> GetEventsForSubscriptionByIdResponse</code></summary>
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
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.subscriptions.get_events_for_subscription_by_id(
    id_path_param="5b8d0b717503c445552a1865",
    after_id="56a88364e783152127d15340",
    before_id="56a88364e783152127d15340",
    from_id="56a88364e783152127d15340",
    populate="location,item",
    select="type,location.label",
    sort="-move_count,technology",
    until_id="56a88364e783152127d15340",
    id="5b7d6cbd7503c445552a1664",
    topic_resource="5b7d6cbd7503c445552a1664",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id_path_param:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[datetime.datetime]` — Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**after_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**before_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**from_id:** `typing.Optional[str]` — Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**id_only:** `typing.Optional[bool]` — Removes `url` fields from output and shows `_id` instead of `_url` in references.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.
    
</dd>
</dl>

<dl>
<dd>

**populate:** `typing.Optional[str]` — Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.
    
</dd>
</dl>

<dl>
<dd>

**results_only:** `typing.Optional[bool]` — Removes response envelope with information about query, only sends back a JSON array with the applicable resources.
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[str]` — Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).
    
</dd>
</dl>

<dl>
<dd>

**until:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**until_id:** `typing.Optional[str]` — Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**timeout_s:** `typing.Optional[float]` — Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[IdReadOnly]` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**time_created:** `typing.Optional[TimeCreated]` — Filter on the time the resource was created.
    
</dd>
</dl>

<dl>
<dd>

**topic_resource_type:** `typing.Optional[EventTopicResourceType]` — Filter on the topic resource type
    
</dd>
</dl>

<dl>
<dd>

**topic_action:** `typing.Optional[EventTopicAction]` — Filter on the topic action
    
</dd>
</dl>

<dl>
<dd>

**topic_resource:** `typing.Optional[IdReadOnly]` — Filter on the topic resource id
    
</dd>
</dl>

<dl>
<dd>

**time_event:** `typing.Optional[TimeExpire]` — Filter on the time the event was generated on the device.
    
</dd>
</dl>

<dl>
<dd>

**time_expire:** `typing.Optional[TimeExpire]` — Filter on the time the event will expire.
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.users.<a href="src/fern/users/client.py#L36-L190">get_users</a>(...) -> GetUsersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Can only be used by an **administrative** user.
</dd>
</dl>
</dd>
</dl>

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

client.users.get_users(
    after_id="56a88364e783152127d15340",
    before_id="56a88364e783152127d15340",
    from_id="56a88364e783152127d15340",
    populate="location,item",
    select="type,location.label",
    sort="-move_count,technology",
    until_id="56a88364e783152127d15340",
    id="5b7d6cbd7503c445552a1664",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**after:** `typing.Optional[datetime.datetime]` — Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**after_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**before_id:** `typing.Optional[str]` — Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**from_id:** `typing.Optional[str]` — Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**id_only:** `typing.Optional[bool]` — Removes `url` fields from output and shows `_id` instead of `_url` in references.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.
    
</dd>
</dl>

<dl>
<dd>

**populate:** `typing.Optional[str]` — Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.
    
</dd>
</dl>

<dl>
<dd>

**results_only:** `typing.Optional[bool]` — Removes response envelope with information about query, only sends back a JSON array with the applicable resources.
    
</dd>
</dl>

<dl>
<dd>

**select:** `typing.Optional[str]` — Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).
    
</dd>
</dl>

<dl>
<dd>

**until:** `typing.Optional[str]` — Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.
    
</dd>
</dl>

<dl>
<dd>

**until_id:** `typing.Optional[str]` — Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.
    
</dd>
</dl>

<dl>
<dd>

**timeout_s:** `typing.Optional[float]` — Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[IdReadOnly]` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**time_created:** `typing.Optional[TimeCreated]` — Filter on the time the resource was created.
    
</dd>
</dl>

<dl>
<dd>

**time_updated:** `typing.Optional[TimeUpdated]` — Filter on the time the resource was last updated
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[str]` — Filter on the email address.
    
</dd>
</dl>

<dl>
<dd>

**first_name:** `typing.Optional[str]` — Filter on the first name.
    
</dd>
</dl>

<dl>
<dd>

**last_name:** `typing.Optional[str]` — Filter on the last name.
    
</dd>
</dl>

<dl>
<dd>

**is_admin:** `typing.Optional[bool]` — Filter on the administrator status.
    
</dd>
</dl>

<dl>
<dd>

**is_locked:** `typing.Optional[bool]` — Filter on the locked status.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L192-L268">add_user</a>(...) -> ResponseDefaultResource</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Can only be used by an **administrative** user.
</dd>
</dl>
</dd>
</dl>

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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L270-L299">get_user_by_id</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Can only be used by an **administrative** user.
</dd>
</dl>
</dd>
</dl>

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

client.users.get_user_by_id(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/fern/users/client.py#L301-L384">update_user</a>(...) -> ResponseDefaultResource</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Can only be used by an **administrative** user.
</dd>
</dl>
</dd>
</dl>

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

client.users.update_user(
    id_="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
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

<details><summary><code>client.users.<a href="src/fern/users/client.py#L386-L417">delete_user</a>(...) -> ResponseDefaultResource</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Can only be used by an **administrative** user.
</dd>
</dl>
</dd>
</dl>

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

client.users.delete_user(
    id="5b8d0b717503c445552a1865",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unique identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

