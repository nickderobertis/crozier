# Reference
## pictures
<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L47-L246">list_pictures</a>(...) -> typing.List[GridPicture]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists pictures with filtering, sort, pagination, and optional grid field projection.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.list_pictures(
    sort="DATE",
    limit=200,
    fields="grid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Sort mechanism. One of: DATE, IMPORTED_AT, SCORE, SMART_SCORE, IMAGE_SIZE, TEXT_CONTENT, CHARACTER_LIKENESS. Omit for natural (id) order.
    
</dd>
</dl>

<dl>
<dd>

**descending:** `typing.Optional[bool]` — Sort direction; true = newest/highest first.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of rows to skip (pagination).
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum rows to return.
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Field projection: 'grid' for the minimal grid set, a comma-separated field list, or omit for full metadata.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` — Filter by project id or 'UNASSIGNED'
    
</dd>
</dl>

<dl>
<dd>

**only_deleted:** `typing.Optional[bool]` — Return only deleted (scrapheap) pictures. Replaces the deprecated character_id=SCRAPHEAP.
    
</dd>
</dl>

<dl>
<dd>

**character_id:** `typing.Optional[str]` — Character filter: a character id, or 'UNASSIGNED'.
    
</dd>
</dl>

<dl>
<dd>

**character_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Multi-character filter (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**character_mode:** `typing.Optional[str]` — union | intersection | difference | xor
    
</dd>
</dl>

<dl>
<dd>

**set_id:** `typing.Optional[str]` — Single picture-set filter.
    
</dd>
</dl>

<dl>
<dd>

**set_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Multi-set filter (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**set_mode:** `typing.Optional[str]` — union | intersection | difference
    
</dd>
</dl>

<dl>
<dd>

**base_set_id:** `typing.Optional[str]` — Base set for set_mode=difference.
    
</dd>
</dl>

<dl>
<dd>

**reference_character_id:** `typing.Optional[str]` — Required reference for sort=CHARACTER_LIKENESS.
    
</dd>
</dl>

<dl>
<dd>

**min_score:** `typing.Optional[int]` — Minimum star score.
    
</dd>
</dl>

<dl>
<dd>

**max_score:** `typing.Optional[int]` — Maximum star score.
    
</dd>
</dl>

<dl>
<dd>

**smart_score_bucket:** `typing.Optional[str]` — unscored | 1-2 | 2-3 | 3-4 | 4-5
    
</dd>
</dl>

<dl>
<dd>

**resolution_bucket:** `typing.Optional[str]` — unknown | lt1mp | 1-4mp | 4-8mp | 8-16mp | 16plus
    
</dd>
</dl>

<dl>
<dd>

**file_path_prefix:** `typing.Optional[str]` — Restrict to file paths starting with this prefix.
    
</dd>
</dl>

<dl>
<dd>

**face_filter:** `typing.Optional[str]` — with_face | without_face
    
</dd>
</dl>

<dl>
<dd>

**shared_only:** `typing.Optional[bool]` — Only pictures shared with the current user.
    
</dd>
</dl>

<dl>
<dd>

**apply_tag_filter:** `typing.Optional[bool]` — Apply the user's hidden-tag filter.
    
</dd>
</dl>

<dl>
<dd>

**format:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by file format (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Require these tags (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**rejected_tag:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Exclude these tags (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**tag_confidence_above:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — 'tag:threshold' prediction filter (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**tag_confidence_below:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — 'tag:threshold' prediction filter (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**comfyui_model:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by ComfyUI model (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**comfyui_lora:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by ComfyUI LoRA (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**reference_folder_id:** `typing.Optional[str]` — Filter by reference-folder id.
    
</dd>
</dl>

<dl>
<dd>

**import_source_folder:** `typing.Optional[str]` — Filter by import source folder.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Restrict to specific picture ids (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L248-L274">get_pictures_sort_mechanisms</a>() -> typing.List[SortMechanismResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all available sorting keys and direction semantics supported by picture listing and search endpoints.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.get_pictures_sort_mechanisms()

```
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

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L276-L306">get_thumbnail</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a WebP thumbnail for a picture id, generating and caching it on demand when needed.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.get_thumbnail(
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

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L308-L338">get_thumbnails</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns thumbnail URLs and mapped face/hand overlays for a list of picture ids, including penalised-tag hints.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.get_thumbnails(
    request={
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

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L340-L406">export_pictures_zip</a>(...) -> ExportStartResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Queues an asynchronous export task and returns a task id for polling status and downloading the generated archive.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.export_pictures_zip()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**query:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**set_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**threshold:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**caption_mode:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**include_character_name:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**use_original_file_names:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**resolution:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**export_type:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**tag_format:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L408-L438">export_status</a>(...) -> ExportStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns current progress for an export task id, including completion state and download URL when ready.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.export_status(
    task_id="task_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**task_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L440-L467">download_export</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Downloads the generated export file for a completed task id.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.download_export(
    task_id="1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**task_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L469-L513">search_pictures</a>(...) -> typing.List[PictureMetadataResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Performs semantic text search across pictures with optional sort, filtering, and candidate scoping.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.search_pictures(
    query="query",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**query:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**threshold:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L515-L625">search_by_image_likeness</a>(...) -> typing.List[ImageLikenessMatchResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upload one or more images and retrieve vault pictures ranked by visual similarity (cosine similarity on CLIP embeddings).

When multiple query images are provided, per-candidate scores from each image are combined using the ``combine`` strategy before ranking.

**Combine modes**
- `mean` (default): arithmetic mean across query images.
- `max`: best match to any query image.
- `min`: must match all query images.
- `harmonic_mean`: emphasises the worst-matching query.
- `geometric_mean`: product-like balance.

**Random modes**
- `random=false` (default): returns the top `top_n` most similar pictures.
- `random=true`: selects `top_n` pictures at random from the `pool_m` most similar candidates.

Results are ordered by descending similarity score. Only pictures with a pre-computed image embedding are considered.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.search_by_image_likeness(
    files=["example_files"],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**source_picture_id:** `typing.Optional[int]` — Use the stored embedding of this picture ID as the query (single ID, kept for backward compatibility).
    
</dd>
</dl>

<dl>
<dd>

**source_picture_ids:** `typing.Optional[typing.Union[int, typing.Sequence[int]]]` — Use the stored embeddings of these picture IDs as the query. When multiple IDs are supplied results are ranked by the minimum similarity across all sources.
    
</dd>
</dl>

<dl>
<dd>

**top_n:** `typing.Optional[int]` — Maximum number of results to return.
    
</dd>
</dl>

<dl>
<dd>

**pool_m:** `typing.Optional[int]` — Pool size for random mode. When >0 and `random=true`, the top `pool_m` matches are collected first and then `top_n` are drawn at random. Ignored when `random=false`.
    
</dd>
</dl>

<dl>
<dd>

**random:** `typing.Optional[bool]` — When true, return a random sample from the top-M pool.
    
</dd>
</dl>

<dl>
<dd>

**threshold:** `typing.Optional[float]` — Minimum cosine similarity required to include a result.
    
</dd>
</dl>

<dl>
<dd>

**combine:** `typing.Optional[str]` — How to combine scores when multiple query images are uploaded. One of: mean, max, min, harmonic_mean, geometric_mean.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` — Filter to pictures in a specific project (numeric ID or 'UNASSIGNED').
    
</dd>
</dl>

<dl>
<dd>

**set_id:** `typing.Optional[str]` — Filter to pictures in a specific set.
    
</dd>
</dl>

<dl>
<dd>

**set_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter to pictures in multiple sets.
    
</dd>
</dl>

<dl>
<dd>

**set_mode:** `typing.Optional[str]` — How to combine set filters: union, intersection, difference, xor.
    
</dd>
</dl>

<dl>
<dd>

**character_id:** `typing.Optional[str]` — Filter to pictures containing a specific character (numeric ID).
    
</dd>
</dl>

<dl>
<dd>

**files:** `typing.Optional[typing.List[core.File]]` — One or more query images to search against.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L627-L739">search_by_face_likeness</a>(...) -> typing.List[FaceLikenessMatchResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upload one or more images and retrieve vault pictures ranked by face similarity (cosine similarity on InsightFace ArcFace embeddings).

The most prominent face (largest bounding box) in each uploaded image is used as the query.  For each candidate picture the score is the **best-matching face** it contains, so pictures where the queried person appears alongside others are still found accurately.

When multiple query images are provided, per-picture scores from each image are combined using the ``combine`` strategy before ranking.  Images with no detectable face are skipped; returns 422 when no face is detected in any image.

**Combine modes**
- `mean` (default): arithmetic mean across query images.
- `max`: best match to any query image.
- `min`: must match all query images.
- `harmonic_mean`: emphasises the worst-matching query.
- `geometric_mean`: product-like balance.

**Random modes**
- `random=false` (default): returns the top `top_n` most similar pictures.
- `random=true`: selects `top_n` pictures at random from the `pool_m` most similar candidates.

Results are ordered by descending similarity score. Only pictures that contain at least one pre-computed face embedding are considered.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.search_by_face_likeness(
    files=["example_files"],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**source_picture_id:** `typing.Optional[int]` — Use the stored ArcFace embedding(s) of this picture ID as the query instead of uploading a file.
    
</dd>
</dl>

<dl>
<dd>

**source_face_id:** `typing.Optional[int]` — Use the stored ArcFace embedding of this specific face ID as the query.
    
</dd>
</dl>

<dl>
<dd>

**top_n:** `typing.Optional[int]` — Maximum number of results to return.
    
</dd>
</dl>

<dl>
<dd>

**pool_m:** `typing.Optional[int]` — Pool size for random mode. When >0 and `random=true`, the top `pool_m` matches are collected first and then `top_n` are drawn at random. Ignored when `random=false`.
    
</dd>
</dl>

<dl>
<dd>

**random:** `typing.Optional[bool]` — When true, return a random sample from the top-M pool.
    
</dd>
</dl>

<dl>
<dd>

**threshold:** `typing.Optional[float]` — Minimum similarity score required to include a result.
    
</dd>
</dl>

<dl>
<dd>

**combine:** `typing.Optional[str]` — How to combine scores when multiple query images are uploaded. One of: mean, max, min, harmonic_mean, geometric_mean.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` — Filter to pictures in a specific project (numeric ID or 'UNASSIGNED').
    
</dd>
</dl>

<dl>
<dd>

**set_id:** `typing.Optional[str]` — Filter to pictures in a specific set.
    
</dd>
</dl>

<dl>
<dd>

**set_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter to pictures in multiple sets.
    
</dd>
</dl>

<dl>
<dd>

**set_mode:** `typing.Optional[str]` — How to combine set filters: union, intersection, difference, xor.
    
</dd>
</dl>

<dl>
<dd>

**character_id:** `typing.Optional[str]` — Filter to pictures containing a specific character (numeric ID).
    
</dd>
</dl>

<dl>
<dd>

**files:** `typing.Optional[typing.List[core.File]]` — One or more query images containing a face to search against.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L741-L776">import_pictures</a>(...) -> ImportStartResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Starts an asynchronous import of uploaded image/video files (or zip contents) and returns a task id.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.import_pictures(
    file=["example_file"],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**file:** `typing.Optional[typing.List[core.File]]` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L778-L808">import_status</a>(...) -> ImportStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns progress and result information for a previously started import task.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.import_status(
    task_id="task_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**task_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L810-L840">set_project_for_pictures</a>(...) -> SetProjectForPicturesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Assigns, removes, or clears project association for a batch of pictures.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.set_project_for_pictures(
    request={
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

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L842-L872">apply_scores_for_pictures</a>(...) -> ApplyScoresResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Applies 0-5 manual scores to multiple pictures in one request while optionally enforcing only-unscored updates.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.apply_scores_for_pictures(
    request={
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

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L874-L907">get_picture</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Streams the original media file for a picture id when the requested extension matches the stored format.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.get_picture(
    id="id",
    ext="ext",
)

```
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

**ext:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L909-L945">get_picture_metadata</a>(...) -> PictureFullMetadataResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns metadata, tags, and optional smart score for a single picture, including embedded file metadata when available.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.get_picture_metadata(
    id="1",
)

```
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

**smart_score:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L947-L977">delete_picture</a>(...) -> PictureDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Soft-deletes a picture by marking it deleted, making it appear in scrapheap views.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.delete_picture(
    id="1",
)

```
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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L979-L1009">patch_picture</a>(...) -> PicturePatchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates mutable picture fields from query/body parameters, including tag replacement when provided.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.patch_picture(
    id="1",
)

```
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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L1011-L1044">restore_scrapheap</a>(...) -> ScrapheapRestoreResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Restores deleted pictures from scrapheap, either all deleted pictures or a provided picture id subset.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.restore_scrapheap(
    request={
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

**request:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L1046-L1079">delete_scrapheap_selection</a>(...) -> ScrapheapDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Permanently removes deleted pictures from database and disk for provided ids or for all scrapheap items when omitted.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.delete_scrapheap_selection(
    request={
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

**request:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L1081-L1290">stream_pictures</a>(...) -> StreamPicturesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetches a single batch of pictures and reports completion via an explicit `done` flag derived from the underlying SQL row count (not the post-filter row count). Callers paginate by passing the returned `next_offset` until `done` is true.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.stream_pictures(
    sort="DATE",
    batch_limit=1000,
    fields="grid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Sort mechanism (see /pictures). Omit for natural order.
    
</dd>
</dl>

<dl>
<dd>

**descending:** `typing.Optional[bool]` — Sort direction; true = newest/highest first.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Row offset for this batch (use next_offset).
    
</dd>
</dl>

<dl>
<dd>

**batch_limit:** `typing.Optional[int]` — Rows per batch (1-5000).
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Field projection: 'grid', a comma list, or omit.
    
</dd>
</dl>

<dl>
<dd>

**grid_lite:** `typing.Optional[bool]` — When `fields=grid`, omit high-cardinality string fields such as `file_path` to reduce payload size for streaming.
    
</dd>
</dl>

<dl>
<dd>

**stack_leaders_only:** `typing.Optional[bool]` — Collapse stacks to their leader only.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` — Filter by project id or 'UNASSIGNED'
    
</dd>
</dl>

<dl>
<dd>

**only_deleted:** `typing.Optional[bool]` — Return only deleted (scrapheap) pictures. Replaces the deprecated character_id=SCRAPHEAP.
    
</dd>
</dl>

<dl>
<dd>

**character_id:** `typing.Optional[str]` — Character filter: a character id, or 'UNASSIGNED'.
    
</dd>
</dl>

<dl>
<dd>

**character_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Multi-character filter (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**character_mode:** `typing.Optional[str]` — union | intersection | difference | xor
    
</dd>
</dl>

<dl>
<dd>

**set_id:** `typing.Optional[str]` — Single picture-set filter.
    
</dd>
</dl>

<dl>
<dd>

**set_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Multi-set filter (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**set_mode:** `typing.Optional[str]` — union | intersection | difference
    
</dd>
</dl>

<dl>
<dd>

**base_set_id:** `typing.Optional[str]` — Base set for set_mode=difference.
    
</dd>
</dl>

<dl>
<dd>

**reference_character_id:** `typing.Optional[str]` — Required reference for sort=CHARACTER_LIKENESS.
    
</dd>
</dl>

<dl>
<dd>

**min_score:** `typing.Optional[int]` — Minimum star score.
    
</dd>
</dl>

<dl>
<dd>

**max_score:** `typing.Optional[int]` — Maximum star score.
    
</dd>
</dl>

<dl>
<dd>

**smart_score_bucket:** `typing.Optional[str]` — unscored | 1-2 | 2-3 | 3-4 | 4-5
    
</dd>
</dl>

<dl>
<dd>

**resolution_bucket:** `typing.Optional[str]` — unknown | lt1mp | 1-4mp | 4-8mp | 8-16mp | 16plus
    
</dd>
</dl>

<dl>
<dd>

**file_path_prefix:** `typing.Optional[str]` — Restrict to file paths starting with this prefix.
    
</dd>
</dl>

<dl>
<dd>

**face_filter:** `typing.Optional[str]` — with_face | without_face
    
</dd>
</dl>

<dl>
<dd>

**shared_only:** `typing.Optional[bool]` — Only pictures shared with the current user.
    
</dd>
</dl>

<dl>
<dd>

**apply_tag_filter:** `typing.Optional[bool]` — Apply the user's hidden-tag filter.
    
</dd>
</dl>

<dl>
<dd>

**format:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by file format (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Require these tags (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**rejected_tag:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Exclude these tags (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**tag_confidence_above:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — 'tag:threshold' prediction filter (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**tag_confidence_below:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — 'tag:threshold' prediction filter (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**comfyui_model:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by ComfyUI model (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**comfyui_lora:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by ComfyUI LoRA (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**reference_folder_id:** `typing.Optional[str]` — Filter by reference-folder id.
    
</dd>
</dl>

<dl>
<dd>

**import_source_folder:** `typing.Optional[str]` — Filter by import source folder.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Restrict to specific picture ids (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.pictures.<a href="src/fern/pictures/client.py#L1292-L1484">count_pictures</a>(...) -> PictureCountResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the total number of pictures matching the same filter set used by `/pictures` and `/pictures/stream`.
</dd>
</dl>
</dd>
</dl>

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

client.pictures.count_pictures(
    sort="DATE",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Sort mechanism; only affects whether a count is computable (CHARACTER_LIKENESS returns null).
    
</dd>
</dl>

<dl>
<dd>

**descending:** `typing.Optional[bool]` — Unused for counting; accepted for parity with /pictures.
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` — Unused for counting; accepted for parity.
    
</dd>
</dl>

<dl>
<dd>

**stack_leaders_only:** `typing.Optional[bool]` — Count stacks as one (their leader).
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` — Filter by project id or 'UNASSIGNED'
    
</dd>
</dl>

<dl>
<dd>

**only_deleted:** `typing.Optional[bool]` — Return only deleted (scrapheap) pictures. Replaces the deprecated character_id=SCRAPHEAP.
    
</dd>
</dl>

<dl>
<dd>

**character_id:** `typing.Optional[str]` — Character filter: a character id, or 'UNASSIGNED'.
    
</dd>
</dl>

<dl>
<dd>

**character_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Multi-character filter (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**character_mode:** `typing.Optional[str]` — union | intersection | difference | xor
    
</dd>
</dl>

<dl>
<dd>

**set_id:** `typing.Optional[str]` — Single picture-set filter.
    
</dd>
</dl>

<dl>
<dd>

**set_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Multi-set filter (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**set_mode:** `typing.Optional[str]` — union | intersection | difference
    
</dd>
</dl>

<dl>
<dd>

**base_set_id:** `typing.Optional[str]` — Base set for set_mode=difference.
    
</dd>
</dl>

<dl>
<dd>

**reference_character_id:** `typing.Optional[str]` — Required reference for sort=CHARACTER_LIKENESS.
    
</dd>
</dl>

<dl>
<dd>

**min_score:** `typing.Optional[int]` — Minimum star score.
    
</dd>
</dl>

<dl>
<dd>

**max_score:** `typing.Optional[int]` — Maximum star score.
    
</dd>
</dl>

<dl>
<dd>

**smart_score_bucket:** `typing.Optional[str]` — unscored | 1-2 | 2-3 | 3-4 | 4-5
    
</dd>
</dl>

<dl>
<dd>

**resolution_bucket:** `typing.Optional[str]` — unknown | lt1mp | 1-4mp | 4-8mp | 8-16mp | 16plus
    
</dd>
</dl>

<dl>
<dd>

**file_path_prefix:** `typing.Optional[str]` — Restrict to file paths starting with this prefix.
    
</dd>
</dl>

<dl>
<dd>

**face_filter:** `typing.Optional[str]` — with_face | without_face
    
</dd>
</dl>

<dl>
<dd>

**shared_only:** `typing.Optional[bool]` — Only pictures shared with the current user.
    
</dd>
</dl>

<dl>
<dd>

**apply_tag_filter:** `typing.Optional[bool]` — Apply the user's hidden-tag filter.
    
</dd>
</dl>

<dl>
<dd>

**format:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by file format (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Require these tags (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**rejected_tag:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Exclude these tags (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**tag_confidence_above:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — 'tag:threshold' prediction filter (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**tag_confidence_below:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — 'tag:threshold' prediction filter (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**comfyui_model:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by ComfyUI model (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**comfyui_lora:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by ComfyUI LoRA (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**reference_folder_id:** `typing.Optional[str]` — Filter by reference-folder id.
    
</dd>
</dl>

<dl>
<dd>

**import_source_folder:** `typing.Optional[str]` — Filter by import source folder.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Restrict to specific picture ids (repeatable).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## server
<details><summary><code>client.server.<a href="src/fern/server/client.py#L26-L48">read_version</a>() -> VersionResponse</code></summary>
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

client.server.read_version()

```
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

## characters
<details><summary><code>client.characters.<a href="src/fern/characters/client.py#L38-L74">get_characters_summary</a>(...) -> CharacterSummaryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns summary counts and thumbnail reference for ALL, UNASSIGNED, SCRAPHEAP, or a specific character id.
</dd>
</dl>
</dd>
</dl>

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

client.characters.get_characters_summary(
    id="1",
)

```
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

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.characters.<a href="src/fern/characters/client.py#L76-L106">get_character_reference_pictures</a>(...) -> CharacterReferencePicturesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns picture ids selected as reference faces for the given character.
</dd>
</dl>
</dd>
</dl>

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

client.characters.get_character_reference_pictures(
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

<details><summary><code>client.characters.<a href="src/fern/characters/client.py#L108-L138">get_character_by_id</a>(...) -> typing.Optional[CharacterResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a single character record by id.
</dd>
</dl>
</dd>
</dl>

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

client.characters.get_character_by_id(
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

<details><summary><code>client.characters.<a href="src/fern/characters/client.py#L140-L170">delete_character</a>(...) -> CharacterDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a character, clears character assignment from faces, and removes its reference set when present.
</dd>
</dl>
</dd>
</dl>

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

client.characters.delete_character(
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

<details><summary><code>client.characters.<a href="src/fern/characters/client.py#L172-L202">patch_character</a>(...) -> CharacterMutationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates character fields and clears dependent picture text embeddings when identity data changes.
</dd>
</dl>
</dd>
</dl>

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

client.characters.patch_character(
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

<details><summary><code>client.characters.<a href="src/fern/characters/client.py#L204-L237">get_batch_character_membership</a>(...) -> CharacterMembershipResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Given a list of picture IDs, returns character_assignments (character_id → [picture_ids]) and pictures_with_faces ([picture_ids]). Used by the AddToCharacter menu to load membership in a single request.
</dd>
</dl>
</dd>
</dl>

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

client.characters.get_batch_character_membership()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**picture_ids:** `typing.Optional[typing.List[int]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.characters.<a href="src/fern/characters/client.py#L239-L274">get_character_by_project_and_name</a>(...) -> CharacterResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a character record by name within a named project.
</dd>
</dl>
</dd>
</dl>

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

client.characters.get_character_by_project_and_name(
    project_name="example",
    character_name="example",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**character_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.characters.<a href="src/fern/characters/client.py#L276-L309">get_character_field_by_id</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one character field value, including generated thumbnail handling for field=thumbnail.
</dd>
</dl>
</dd>
</dl>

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

client.characters.get_character_field_by_id(
    id=1,
    field="example",
)

```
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

**field:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.characters.<a href="src/fern/characters/client.py#L311-L345">get_characters</a>(...) -> typing.List[CharacterListItemResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists characters, optionally filtered by exact name or project. Pass ``project_id`` as a numeric ID to restrict to one project, or ``UNASSIGNED`` for characters with no project.
</dd>
</dl>
</dd>
</dl>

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

client.characters.get_characters()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.characters.<a href="src/fern/characters/client.py#L347-L377">create_character</a>(...) -> CharacterMutationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a character and its linked reference picture set.
</dd>
</dl>
</dd>
</dl>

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

client.characters.create_character(
    request={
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

<details><summary><code>client.characters.<a href="src/fern/characters/client.py#L379-L418">assign_face_to_character</a>(...) -> CharacterFaceAssignmentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Assigns provided face ids or largest faces from picture ids to a character.
</dd>
</dl>
</dd>
</dl>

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

client.characters.assign_face_to_character(
    character_id=1,
    request={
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

**character_id:** `int` 
    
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

<details><summary><code>client.characters.<a href="src/fern/characters/client.py#L420-L459">remove_character_from_faces</a>(...) -> CharacterFaceAssignmentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes character assignment from provided face ids or from faces in provided picture ids.
</dd>
</dl>
</dd>
</dl>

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

client.characters.remove_character_from_faces(
    character_id=1,
    request={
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

**character_id:** `int` 
    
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

<details><summary><code>client.characters.<a href="src/fern/characters/client.py#L461-L536">search_by_character_likeness</a>(...) -> typing.List[CharacterLikenessResultResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upload one or more images and retrieve vault characters ranked by face similarity (softmax-weighted cosine similarity on InsightFace ArcFace embeddings).

When multiple query images are provided, per-character scores from each image are combined using the ``combine`` strategy before ranking.

**Combine modes**
- `mean` (default): arithmetic mean across query images.
- `max`: best match to any query image.
- `min`: must match all query images.
- `harmonic_mean`: emphasises the worst-matching query.
- `geometric_mean`: product-like balance.

**Random modes**
- `random=false` (default): returns the top `top_n` most similar characters.
- `random=true`: selects `top_n` characters at random from the `pool_m` most similar candidates.

Results are ordered by descending similarity score. Only characters with at least one pre-computed face embedding are considered. The most prominent face (largest bounding box) in each uploaded image is used as the query. Images with no detectable face are skipped; returns 422 when no face is detected in any image.
</dd>
</dl>
</dd>
</dl>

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

client.characters.search_by_character_likeness(
    files=["example_files"],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**files:** `typing.List[core.File]` — One or more query images containing a face to search against.
    
</dd>
</dl>

<dl>
<dd>

**top_n:** `typing.Optional[int]` — Maximum number of results to return.
    
</dd>
</dl>

<dl>
<dd>

**pool_m:** `typing.Optional[int]` — Pool size for random mode. When >0 and `random=true`, the top `pool_m` matches are collected first and then `top_n` are drawn at random. Ignored when `random=false`.
    
</dd>
</dl>

<dl>
<dd>

**random:** `typing.Optional[bool]` — When true, return a random sample from the top-M pool.
    
</dd>
</dl>

<dl>
<dd>

**threshold:** `typing.Optional[float]` — Minimum similarity score required to include a result.
    
</dd>
</dl>

<dl>
<dd>

**combine:** `typing.Optional[str]` — How to combine scores when multiple query images are uploaded. One of: mean, max, min, harmonic_mean, geometric_mean.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## picture_sets
<details><summary><code>client.picture_sets.<a href="src/fern/picture_sets/client.py#L38-L66">get_picture_sets</a>(...) -> typing.List[PictureSetResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns picture sets with visible member counts, top pictures, and thumbnail URLs.
</dd>
</dl>
</dd>
</dl>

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

client.picture_sets.get_picture_sets()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.picture_sets.<a href="src/fern/picture_sets/client.py#L68-L98">create_picture_set</a>(...) -> PictureSetCreateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new picture set with name and optional description.
</dd>
</dl>
</dd>
</dl>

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

client.picture_sets.create_picture_set(
    request={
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

<details><summary><code>client.picture_sets.<a href="src/fern/picture_sets/client.py#L100-L135">get_picture_set_by_name</a>(...) -> PictureSetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns picture set metadata for a named set within a named project.
</dd>
</dl>
</dd>
</dl>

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

client.picture_sets.get_picture_set_by_name(
    project_name="example",
    picture_set_name="example",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**picture_set_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.picture_sets.<a href="src/fern/picture_sets/client.py#L137-L173">get_batch_membership</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Given a list of picture IDs, returns a map of set_id → [picture_ids] for every set that contains at least one of the requested pictures. Also expands stack siblings so all stack members are considered. Used by the AddToSet menu to load membership in a single request.
</dd>
</dl>
</dd>
</dl>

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

client.picture_sets.get_batch_membership()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**picture_ids:** `typing.Optional[typing.List[int]]` 
    
</dd>
</dl>

<dl>
<dd>

**include_deleted:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.picture_sets.<a href="src/fern/picture_sets/client.py#L175-L205">get_picture_set_thumbnail</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns or generates a cached composite thumbnail representing top-scoring pictures in a set.
</dd>
</dl>
</dd>
</dl>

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

client.picture_sets.get_picture_set_thumbnail(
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

<details><summary><code>client.picture_sets.<a href="src/fern/picture_sets/client.py#L207-L295">get_picture_set</a>(...) -> PictureSetPicturesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns set metadata or member pictures with optional sort, format, and character-likeness/smart-score modes. By default only the stack leader picture is returned for each stack. Pass expand_stacks=true to receive every picture in every stack.
</dd>
</dl>
</dd>
</dl>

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

client.picture_sets.get_picture_set(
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

**info:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**descending:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**format:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 
    
</dd>
</dl>

<dl>
<dd>

**character_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**reference_character_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**min_score:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_score:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**smart_score_bucket:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**resolution_bucket:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**expand_stacks:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.picture_sets.<a href="src/fern/picture_sets/client.py#L297-L327">delete_picture_set</a>(...) -> PictureSetDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a picture set and all its membership links.
</dd>
</dl>
</dd>
</dl>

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

client.picture_sets.delete_picture_set(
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

<details><summary><code>client.picture_sets.<a href="src/fern/picture_sets/client.py#L329-L362">update_picture_set</a>(...) -> PictureSetUpdateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates picture set name and/or description.
</dd>
</dl>
</dd>
</dl>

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

client.picture_sets.update_picture_set(
    id=1,
    request={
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

**id:** `int` 
    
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

<details><summary><code>client.picture_sets.<a href="src/fern/picture_sets/client.py#L364-L405">get_picture_set_pictures</a>(...) -> PictureSetMembersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns unique picture ids that belong to a set, with optional deleted inclusion. By default only explicitly stored members are returned. Pass expand_stacks=true to also include all stack siblings of any member, which is useful for checking whether a stack is part of the set.
</dd>
</dl>
</dd>
</dl>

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

client.picture_sets.get_picture_set_pictures(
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

**include_deleted:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**expand_stacks:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.picture_sets.<a href="src/fern/picture_sets/client.py#L407-L440">bulk_add_pictures_to_set</a>(...) -> PictureSetBulkAddResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a batch of pictures to a set (non-destructive). Skips pictures already in the set.
</dd>
</dl>
</dd>
</dl>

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

client.picture_sets.bulk_add_pictures_to_set(
    id=1,
    request={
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

**id:** `int` 
    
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

<details><summary><code>client.picture_sets.<a href="src/fern/picture_sets/client.py#L442-L475">bulk_replace_pictures_in_set</a>(...) -> PictureSetBulkReplaceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Atomically replaces the entire member list of a set. All existing members are removed and the provided picture ids become the new members.
</dd>
</dl>
</dd>
</dl>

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

client.picture_sets.bulk_replace_pictures_in_set(
    id=1,
    request={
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

**id:** `int` 
    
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

<details><summary><code>client.picture_sets.<a href="src/fern/picture_sets/client.py#L477-L510">add_picture_to_set</a>(...) -> PictureSetAddPictureResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds one picture to a set when the set and picture are valid and membership does not already exist.
</dd>
</dl>
</dd>
</dl>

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

client.picture_sets.add_picture_to_set(
    id=1,
    picture_id="1",
)

```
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

**picture_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.picture_sets.<a href="src/fern/picture_sets/client.py#L512-L545">remove_picture_from_set</a>(...) -> PictureSetRemovePictureResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes one picture membership from a picture set.
</dd>
</dl>
</dd>
</dl>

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

client.picture_sets.remove_picture_from_set(
    id=1,
    picture_id="1",
)

```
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

**picture_id:** `str` 
    
</dd>
</dl>

<dl>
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
<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L35-L57">list_projects</a>() -> typing.List[ProjectResponse]</code></summary>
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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L59-L105">create_project</a>(...) -> ProjectResponse</code></summary>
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

client.projects.create_project(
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

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**cover_image_path:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**extra_metadata:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L107-L140">get_batch_project_membership</a>(...) -> ProjectMembershipResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Given a list of picture IDs, returns project_assignments (project_id → [picture_ids]) and unassigned_picture_ids ([picture_ids with no project membership]). Used by the AddToProject menu to load membership in a single request.
</dd>
</dl>
</dd>
</dl>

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

client.projects.get_batch_project_membership()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**picture_ids:** `typing.Optional[typing.List[int]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L142-L172">list_project_picture_sets</a>(...) -> typing.List[ProjectPictureSetResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all picture sets that belong to the given project. ``id_or_name`` may be a numeric ID or a project name (case-insensitive).
</dd>
</dl>
</dd>
</dl>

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

client.projects.list_project_picture_sets(
    id_or_name="1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id_or_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L174-L204">get_project</a>(...) -> ProjectResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the project matching the given numeric ID or name (case-insensitive).
</dd>
</dl>
</dd>
</dl>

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

client.projects.get_project(
    id_or_name="1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id_or_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L206-L256">update_project</a>(...) -> ProjectResponse</code></summary>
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

client.projects.update_project(
    project_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**cover_image_path:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**extra_metadata:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L258-L292">delete_project</a>(...) -> ProjectDeleteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a project.

Characters and picture sets belonging to the project have their
project_id nulled (they become unassigned).  Attachments and their
files are permanently removed.
</dd>
</dl>
</dd>
</dl>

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
    project_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L294-L324">get_project_summary</a>(...) -> ProjectSummaryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the number of pictures assigned to a project. Use 'UNASSIGNED' as project_id to count pictures with no project.
</dd>
</dl>
</dd>
</dl>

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

client.projects.get_project_summary(
    project_id="1",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L326-L369">export_project</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Download a ZIP archive of the project: metadata, attachment files, and optionally all pictures belonging to its characters and picture sets.
</dd>
</dl>
</dd>
</dl>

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

client.projects.export_project(
    project_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**include_pictures:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**include_attachments:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L371-L399">list_attachments</a>(...) -> typing.List[ProjectAttachmentResponse]</code></summary>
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

client.projects.list_attachments(
    project_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L401-L432">upload_attachment</a>(...) -> ProjectAttachmentResponse</code></summary>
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

client.projects.upload_attachment(
    project_id=1,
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

**project_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**file:** `core.File` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L434-L474">add_url_attachment</a>(...) -> ProjectAttachmentResponse</code></summary>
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

client.projects.add_url_attachment(
    project_id=1,
    url="url",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**url:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**title:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L476-L507">download_attachment</a>(...) -> typing.Iterator[bytes]</code></summary>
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

client.projects.download_attachment(
    project_id=1,
    attachment_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**attachment_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.projects.<a href="src/fern/projects/client.py#L509-L540">delete_attachment</a>(...) -> ProjectDeleteResponse</code></summary>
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

client.projects.delete_attachment(
    project_id=1,
    attachment_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**attachment_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## tags
<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L32-L62">list_picture_tags</a>(...) -> ListPictureTagsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all tags currently attached to a picture.
</dd>
</dl>
</dd>
</dl>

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

client.tags.list_picture_tags(
    id="1",
)

```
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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L64-L97">add_tag_to_picture</a>(...) -> PictureTagsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a tag to a picture and removes empty-tag sentinel when appropriate.
</dd>
</dl>
</dd>
</dl>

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

client.tags.add_tag_to_picture(
    id="1",
    request={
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

**id:** `str` 
    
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

<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L99-L129">clear_all_tags_on_picture</a>(...) -> PictureTagsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes all tags from a picture in a single operation and restores the empty-tag sentinel.
</dd>
</dl>
</dd>
</dl>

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

client.tags.clear_all_tags_on_picture(
    id="1",
)

```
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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L131-L164">remove_tag_from_picture</a>(...) -> PictureTagsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes one tag from a picture by numeric tag id and restores empty-tag sentinel when needed.
</dd>
</dl>
</dd>
</dl>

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

client.tags.remove_tag_from_picture(
    id="1",
    tag_id="1",
)

```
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

**tag_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L166-L201">remove_tag_from_picture_everywhere</a>(...) -> PictureTagsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes a tag value from the picture and its face/hand associations for that picture.
</dd>
</dl>
</dd>
</dl>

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

client.tags.remove_tag_from_picture_everywhere(
    id="1",
    request={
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

**id:** `str` 
    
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

<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L203-L229">list_all_tags</a>() -> typing.List[TagCountResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all unique tag values with their usage count, sorted by count descending then alphabetically.
</dd>
</dl>
</dd>
</dl>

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

client.tags.list_all_tags()

```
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

<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L231-L262">bulk_fetch_tags</a>(...) -> typing.List[BulkPictureTagsResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns tags for each requested picture id. At most 200 ids accepted per call.
</dd>
</dl>
</dd>
</dl>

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

client.tags.bulk_fetch_tags()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**picture_ids:** `typing.Optional[typing.List[int]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## stacks
<details><summary><code>client.stacks.<a href="src/fern/stacks/client.py#L30-L58">get_stack</a>(...) -> StackResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns stack metadata and ordered picture ids for a stack.
</dd>
</dl>
</dd>
</dl>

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

client.stacks.get_stack(
    stack_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**stack_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.stacks.<a href="src/fern/stacks/client.py#L60-L112">get_stack_pictures</a>(...) -> typing.List[typing.Dict[str, typing.Any]]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns ordered picture payloads for a stack using grid or metadata field sets.
</dd>
</dl>
</dd>
</dl>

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

client.stacks.get_stack_pictures(
    stack_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**stack_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**include_deleted:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**descending:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.stacks.<a href="src/fern/stacks/client.py#L114-L144">get_stack_for_picture</a>(...) -> StackResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the stack containing a picture, or null stack information when unstacked.
</dd>
</dl>
</dd>
</dl>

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

client.stacks.get_stack_for_picture(
    picture_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**picture_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.stacks.<a href="src/fern/stacks/client.py#L146-L176">create_stack</a>(...) -> StackResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new stack or reuses an existing compatible one and assigns provided pictures to it.
</dd>
</dl>
</dd>
</dl>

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

client.stacks.create_stack(
    request={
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

<details><summary><code>client.stacks.<a href="src/fern/stacks/client.py#L178-L215">reorder_stack</a>(...) -> StackOrderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets explicit order for all members in a stack using a complete ordered id list.
</dd>
</dl>
</dd>
</dl>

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

client.stacks.reorder_stack(
    stack_id=1,
    request={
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

**stack_id:** `int` 
    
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

<details><summary><code>client.stacks.<a href="src/fern/stacks/client.py#L217-L254">add_stack_members</a>(...) -> StackResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds pictures to an existing stack while preventing cross-stack membership conflicts.
</dd>
</dl>
</dd>
</dl>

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

client.stacks.add_stack_members(
    stack_id=1,
    request={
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

**stack_id:** `int` 
    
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

<details><summary><code>client.stacks.<a href="src/fern/stacks/client.py#L256-L293">remove_stack_members</a>(...) -> StackResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes pictures from a stack and deletes the stack when one or fewer members remain.
</dd>
</dl>
</dd>
</dl>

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

client.stacks.remove_stack_members(
    stack_id=1,
    request={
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

**stack_id:** `int` 
    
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

<details><summary><code>client.stacks.<a href="src/fern/stacks/client.py#L295-L338">set_member_position</a>(...) -> StackOrderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Moves a single stack member to the given 0-based position, shifting all other members as needed.
</dd>
</dl>
</dd>
</dl>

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

client.stacks.set_member_position(
    stack_id=1,
    picture_id=1,
    request={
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

**stack_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**picture_id:** `int` 
    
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

## snapshots
<details><summary><code>client.snapshots.<a href="src/fern/snapshots/client.py#L33-L66">list_snapshots</a>() -> typing.List[SnapshotResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return all snapshots ordered by creation date (newest first).

Each row is enriched with manifest resource counts and an
``is_compatible`` flag (``false`` when the snapshot schema version is
newer than the live DB — restore would require a downgrade, which is
unsupported).

Requires owner-level (full, unscoped) access.
</dd>
</dl>
</dd>
</dl>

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

client.snapshots.list_snapshots()

```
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

<details><summary><code>client.snapshots.<a href="src/fern/snapshots/client.py#L68-L98">create_snapshot</a>(...) -> SnapshotResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a manual snapshot snapshot.

Authentication is required.  Returns the new snapshot record.
</dd>
</dl>
</dd>
</dl>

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

client.snapshots.create_snapshot()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**label:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.snapshots.<a href="src/fern/snapshots/client.py#L100-L128">snapshots_status</a>() -> SnapshotsStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the currently-running restore or snapshot job, if any.

``active_job`` is ``null`` when no job is in progress.

Requires owner-level (full, unscoped) access.
</dd>
</dl>
</dd>
</dl>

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

client.snapshots.snapshots_status()

```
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

<details><summary><code>client.snapshots.<a href="src/fern/snapshots/client.py#L130-L163">delete_snapshot</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a snapshot and its snapshot files.

Any snapshot may be deleted, including the most recent DAILY / WEEKLY /
MONTHLY one — the GFS scheduler will simply create a fresh snapshot for
the current period on its next pass.

Authentication is required.
</dd>
</dl>
</dd>
</dl>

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

client.snapshots.delete_snapshot(
    snapshot_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**snapshot_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.snapshots.<a href="src/fern/snapshots/client.py#L165-L203">rename_snapshot</a>(...) -> SnapshotResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the label of a snapshot.

Authentication is required.  Works for all snapshot kinds.
</dd>
</dl>
</dd>
</dl>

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

client.snapshots.rename_snapshot(
    snapshot_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**snapshot_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**label:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.snapshots.<a href="src/fern/snapshots/client.py#L205-L240">preview_full_restore</a>(...) -> RestorePreviewResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return a dry-run preview of a full restore.

No data is written.  The response includes a summary of what would
change and per-resource diff entries (capped at 200).

Requires owner-level (full, unscoped) access.
</dd>
</dl>
</dd>
</dl>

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

client.snapshots.preview_full_restore(
    snapshot_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**snapshot_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.snapshots.<a href="src/fern/snapshots/client.py#L242-L287">preview_resource_restore</a>(...) -> RestorePreviewResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return a dry-run preview of a single-resource restore.

Requires owner-level (full, unscoped) access.
</dd>
</dl>
</dd>
</dl>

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

client.snapshots.preview_resource_restore(
    snapshot_id=1,
    resource_type="picture",
    resource_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**snapshot_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**resource_type:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**resource_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.snapshots.<a href="src/fern/snapshots/client.py#L289-L332">preview_batch_restore</a>(...) -> RestorePreviewResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return a dry-run preview for a batch of resources.

Body: ``{"resources": [{"type": "picture", "id": 42}, …]}``

Requires owner-level (full, unscoped) access.
</dd>
</dl>
</dd>
</dl>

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

client.snapshots.preview_batch_restore(
    snapshot_id=1,
    resources=[
        {
            "key": "value"
        }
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

**snapshot_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**resources:** `typing.List[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.snapshots.<a href="src/fern/snapshots/client.py#L334-L386">restore_snapshot</a>(...) -> RestoreReportResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replace the live database with the given snapshot snapshot.

Authentication is required.  Returns a summary of the restore.

Body params:
    - ``dry_run``: skip the actual swap; return what the restore
      would do.
    - ``allow_without_safety``: proceed even if the pre-restore
      safety snapshot fails. The safety snapshot is the only
      rollback path; the default (False) refuses the restore with
      412 rather than silently leave the user with no recovery
      point.
</dd>
</dl>
</dd>
</dl>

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

client.snapshots.restore_snapshot(
    snapshot_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**snapshot_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**dry_run:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**allow_without_safety:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.snapshots.<a href="src/fern/snapshots/client.py#L388-L445">restore_batch</a>(...) -> RestoreReportResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Restore a batch of resources from a snapshot in one operation.

Body: ``{"resources": [{"type": "picture", "id": 42}, …],
          "confirm_restore_dependencies": false}``

If any item references parents (Character / PictureSet / Project)
that have since been deleted from live, the response is HTTP 409
with body ``{"code": "missing_dependencies", "missing": {...}}``
and nothing is written. Retry with
``confirm_restore_dependencies: true`` to also restore the missing
parents from the snapshot first.

Authentication is required.  Returns a combined RestoreReport.
</dd>
</dl>
</dd>
</dl>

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

client.snapshots.restore_batch(
    snapshot_id=1,
    resources=[
        {
            "key": "value"
        }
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

**snapshot_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**resources:** `typing.List[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**confirm_restore_dependencies:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.snapshots.<a href="src/fern/snapshots/client.py#L447-L495">hash_compare</a>(...) -> HashCompareResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Compare live metadata_hash values against a snapshot snapshot.

For each requested picture ID, compares the ``metadata_hash`` stored
in the live DB against the value in the snapshot.  A NULL hash on
either side means "potentially changed" (conservative).

Body: ``{"picture_ids": [42, 43, …]}``

Returns:
    ``{"identical_ids": [...], "changed_ids": [...]}``

Requires owner-level (full, unscoped) access.
</dd>
</dl>
</dd>
</dl>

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

client.snapshots.hash_compare(
    snapshot_id=1,
    picture_ids=[
        1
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

**snapshot_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**picture_ids:** `typing.List[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.snapshots.<a href="src/fern/snapshots/client.py#L497-L559">restore_resource</a>(...) -> RestoreReportResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Restore a single resource from a snapshot snapshot.

``resource_type`` must be one of ``picture``, ``picture_set``,
``project``, or ``character``.

If the snapshot rows reference parents (Character / PictureSet /
Project) that have since been deleted from live, the response
is HTTP 409 with body ``{"code": "missing_dependencies",
"missing": {...}}`` and nothing is written. Retry with
``confirm_restore_dependencies: true`` to also restore the missing
parents from the snapshot first.

Authentication is required.
</dd>
</dl>
</dd>
</dl>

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

client.snapshots.restore_resource(
    snapshot_id=1,
    resource_type="picture",
    resource_id=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**snapshot_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**resource_type:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**resource_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**confirm_restore_dependencies:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## auth
<details><summary><code>client.auth.<a href="src/fern/auth/client.py#L31-L53">check_session</a>() -> SessionStatusResponse</code></summary>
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

client.auth.check_session()

```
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

<details><summary><code>client.auth.<a href="src/fern/auth/client.py#L55-L79">check_registration</a>() -> RegistrationStatusResponse</code></summary>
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

client.auth.check_registration()

```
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

<details><summary><code>client.auth.<a href="src/fern/auth/client.py#L81-L121">login</a>(...) -> MessageResponse</code></summary>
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

client.auth.login()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**username:** `typing.Optional[str]` — Username is required
    
</dd>
</dl>

<dl>
<dd>

**password:** `typing.Optional[str]` — Password must be at least 8 characters long
    
</dd>
</dl>

<dl>
<dd>

**token:** `typing.Optional[str]` — API token for authentication
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/fern/auth/client.py#L123-L145">logout</a>() -> MessageResponse</code></summary>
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

client.auth.logout()

```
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

