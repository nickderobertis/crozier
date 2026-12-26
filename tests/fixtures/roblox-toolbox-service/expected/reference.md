# Reference
## ToolboxService
<details><summary><code>client.toolbox_service.<a href="src/fern/toolbox_service/client.py#L35-L195">search_creator_store_assets</a>(...) -> typing.Optional[SearchCreatorStoreAssetsResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Search Creator Store for assets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SearchCategoryType
from fern.environment import FernApiEnvironment

client = FernApi(
    api_key="<value>",
    environment=FernApiEnvironment.DEFAULT,
)

client.toolbox_service.search_creator_store_assets(
    search_category_type=SearchCategoryType.AUDIO,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**search_category_type:** `SearchCategoryType` — The asset type to search within.
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` — The search terms used to filter the results.
    
</dd>
</dl>

<dl>
<dd>

**model_sub_types:** `typing.Optional[typing.List[ModelSubType]]` — When searching for models, the subtypes associated with the search results.
    
</dd>
</dl>

<dl>
<dd>

**excluded_model_sub_types:** `typing.Optional[typing.List[ModelSubType]]` — When searching for models, the subtypes not associated with the search results.
    
</dd>
</dl>

<dl>
<dd>

**creator:** `typing.Optional[str]` — Deprecated: Please refer to the 'userId' and 'groupId' properties instead. The creator type and ID. E.g. "user/123" or "group/456"
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `typing.Optional[int]` — The User ID of the creator. Only one of 'userId' and 'groupId' can be present in a query.
    
</dd>
</dl>

<dl>
<dd>

**group_id:** `typing.Optional[int]` — The Group ID of the creator. Only one of 'userId' and 'groupId' can be present in a query.
    
</dd>
</dl>

<dl>
<dd>

**page_token:** `typing.Optional[str]` — The identifier for the desired search results page. Only one of 'pageNumber' and 'pageToken' can be present in a query.
    
</dd>
</dl>

<dl>
<dd>

**page_number:** `typing.Optional[int]` — The page number to retrieve, starting from 0. Only one of 'pageNumber' and 'pageToken' can be present in a query.
    
</dd>
</dl>

<dl>
<dd>

**max_page_size:** `typing.Optional[int]` — The number of assets to be returned. Cannot be larger than 100.
    
</dd>
</dl>

<dl>
<dd>

**sort_direction:** `typing.Optional[SortDirection]` — The sort direction of the search results.
    
</dd>
</dl>

<dl>
<dd>

**sort_category:** `typing.Optional[SortCategory]` — The category to sort the search results by.
    
</dd>
</dl>

<dl>
<dd>

**audio_min_duration_seconds:** `typing.Optional[int]` — When searching for audio, the minimum duration of the audio assets. If included, must be greater than or equal to 0.
    
</dd>
</dl>

<dl>
<dd>

**audio_max_duration_seconds:** `typing.Optional[int]` — When searching for audio, the maximum duration of the audio assets. If included, must be greater than or equal to 0.
    
</dd>
</dl>

<dl>
<dd>

**audio_artist:** `typing.Optional[str]` — When searching for audio, the artist name of the audio assets.
    
</dd>
</dl>

<dl>
<dd>

**audio_album:** `typing.Optional[str]` — When searching for audio, the album name of the audio assets.
    
</dd>
</dl>

<dl>
<dd>

**include_top_charts:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**audio_types:** `typing.Optional[typing.List[SearchAudioTypeModel]]` — When searching for audio, the type of the audio assets.
    
</dd>
</dl>

<dl>
<dd>

**included_instance_types:** `typing.Optional[typing.List[ModelInstanceType]]` — When searching for models, this filters that the following [Instance](https://create.roblox.com/docs/reference/engine/classes/Instance) types are included in the model.
    
</dd>
</dl>

<dl>
<dd>

**include_only_verified_creators:** `typing.Optional[bool]` — Whether the results should only include assets created by verified creators.
    
</dd>
</dl>

<dl>
<dd>

**min_price_cents:** `typing.Optional[int]` — The minimum price of the asset in cents. If included, must be greater than or equal to 0.
    
</dd>
</dl>

<dl>
<dd>

**max_price_cents:** `typing.Optional[int]` — The maximum price of the asset in cents. If included, must be greater than or equal to 0.
    
</dd>
</dl>

<dl>
<dd>

**facets:** `typing.Optional[typing.List[str]]` — Additional keywords to query by.
    
</dd>
</dl>

<dl>
<dd>

**category_path:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**search_view:** `typing.Optional[SearchView]` — Indicates which fields will be populated in the response.
    
</dd>
</dl>

<dl>
<dd>

**music_chart_type:** `typing.Optional[MusicChartType]` — Indicates which music charts to filter from.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.toolbox_service.<a href="src/fern/toolbox_service/client.py#L197-L228">get_creator_store_asset_details</a>(...) -> typing.Optional[CreatorStoreAsset]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get details for a single Creator Store asset.
</dd>
</dl>
</dd>
</dl>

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

client.toolbox_service.get_creator_store_asset_details(
    id=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `int` — The asset ID to retrieve details for.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

