# Reference
## Links
<details><summary><code>client.links.<a href="src/fern/links/client.py#L42-L130">get_links</a>(...) -> typing.List[LinkSchema]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a paginated list of links for the authenticated workspace.
</dd>
</dl>
</dd>
</dl>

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

client.links.get_links(
    page=1,
    page_size=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**domain:** `typing.Optional[str]` — The domain to filter the links by. E.g. `ac.me`. If not provided, all links for the workspace will be returned.
    
</dd>
</dl>

<dl>
<dd>

**tag_id:** `typing.Optional[str]` — Deprecated. Use `tagIds` instead. The tag ID to filter the links by.
    
</dd>
</dl>

<dl>
<dd>

**tag_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — The tag IDs to filter the links by.
    
</dd>
</dl>

<dl>
<dd>

**tag_names:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — The unique name of the tags assigned to the short link (case insensitive).
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — The search term to filter the links by. The search term will be matched against the short link slug and the destination url.
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `typing.Optional[str]` — The user ID to filter the links by.
    
</dd>
</dl>

<dl>
<dd>

**show_archived:** `typing.Optional[bool]` — Whether to include archived links in the response. Defaults to `false` if not provided.
    
</dd>
</dl>

<dl>
<dd>

**with_tags:** `typing.Optional[bool]` — DEPRECATED. Filter for links that have at least one tag assigned to them.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetLinksRequestSort]` — The field to sort the links by. The default is `createdAt`, and sort order is always descending.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` — The page number for pagination.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[float]` — The number of items per page.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.links.<a href="src/fern/links/client.py#L132-L328">create_link</a>(...) -> LinkSchema</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new link for the authenticated workspace.
</dd>
</dl>
</dd>
</dl>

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

client.links.create_link(
    url="https://google.com",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**url:** `str` — The destination URL of the short link.
    
</dd>
</dl>

<dl>
<dd>

**domain:** `typing.Optional[str]` — The domain of the short link. If not provided, the primary domain for the workspace will be used (or `dub.sh` if the workspace has no domains).
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — The short link slug. If not provided, a random 7-character slug will be generated.
    
</dd>
</dl>

<dl>
<dd>

**external_id:** `typing.Optional[str]` — This is the ID of the link in your database. If set, it can be used to identify the link in the future. Must be prefixed with `ext_` when passed as a query parameter.
    
</dd>
</dl>

<dl>
<dd>

**prefix:** `typing.Optional[str]` — The prefix of the short link slug for randomly-generated keys (e.g. if prefix is `/c/`, generated keys will be in the `/c/:key` format). Will be ignored if `key` is provided.
    
</dd>
</dl>

<dl>
<dd>

**track_conversion:** `typing.Optional[bool]` — Whether to track conversions for the short link.
    
</dd>
</dl>

<dl>
<dd>

**archived:** `typing.Optional[bool]` — Whether the short link is archived.
    
</dd>
</dl>

<dl>
<dd>

**public_stats:** `typing.Optional[bool]` — Deprecated: Use `dashboard` instead. Whether the short link's stats are publicly accessible.
    
</dd>
</dl>

<dl>
<dd>

**tag_id:** `typing.Optional[str]` — The unique ID of the tag assigned to the short link. This field is deprecated – use `tagIds` instead.
    
</dd>
</dl>

<dl>
<dd>

**tag_ids:** `typing.Optional[CreateLinkRequestTagIds]` — The unique IDs of the tags assigned to the short link.
    
</dd>
</dl>

<dl>
<dd>

**tag_names:** `typing.Optional[CreateLinkRequestTagNames]` — The unique name of the tags assigned to the short link (case insensitive).
    
</dd>
</dl>

<dl>
<dd>

**comments:** `typing.Optional[str]` — The comments for the short link.
    
</dd>
</dl>

<dl>
<dd>

**expires_at:** `typing.Optional[str]` — The date and time when the short link will expire at.
    
</dd>
</dl>

<dl>
<dd>

**expired_url:** `typing.Optional[str]` — The URL to redirect to when the short link has expired.
    
</dd>
</dl>

<dl>
<dd>

**password:** `typing.Optional[str]` — The password required to access the destination URL of the short link.
    
</dd>
</dl>

<dl>
<dd>

**proxy:** `typing.Optional[bool]` — Whether the short link uses Custom Social Media Cards feature.
    
</dd>
</dl>

<dl>
<dd>

**title:** `typing.Optional[str]` — The custom link preview title (og:title). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — The custom link preview description (og:description). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og
    
</dd>
</dl>

<dl>
<dd>

**image:** `typing.Optional[str]` — The custom link preview image (og:image). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og
    
</dd>
</dl>

<dl>
<dd>

**video:** `typing.Optional[str]` — The custom link preview video (og:video). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og
    
</dd>
</dl>

<dl>
<dd>

**rewrite:** `typing.Optional[bool]` — Whether the short link uses link cloaking.
    
</dd>
</dl>

<dl>
<dd>

**ios:** `typing.Optional[str]` — The iOS destination URL for the short link for iOS device targeting.
    
</dd>
</dl>

<dl>
<dd>

**android:** `typing.Optional[str]` — The Android destination URL for the short link for Android device targeting.
    
</dd>
</dl>

<dl>
<dd>

**geo:** `typing.Optional[LinkGeoTargeting]` 
    
</dd>
</dl>

<dl>
<dd>

**do_index:** `typing.Optional[bool]` — Allow search engines to index your short link. Defaults to `false` if not provided. Learn more: https://d.to/noindex
    
</dd>
</dl>

<dl>
<dd>

**utm_source:** `typing.Optional[str]` — The UTM source of the short link. If set, this will populate or override the UTM source in the destination URL.
    
</dd>
</dl>

<dl>
<dd>

**utm_medium:** `typing.Optional[str]` — The UTM medium of the short link. If set, this will populate or override the UTM medium in the destination URL.
    
</dd>
</dl>

<dl>
<dd>

**utm_campaign:** `typing.Optional[str]` — The UTM campaign of the short link. If set, this will populate or override the UTM campaign in the destination URL.
    
</dd>
</dl>

<dl>
<dd>

**utm_term:** `typing.Optional[str]` — The UTM term of the short link. If set, this will populate or override the UTM term in the destination URL.
    
</dd>
</dl>

<dl>
<dd>

**utm_content:** `typing.Optional[str]` — The UTM content of the short link. If set, this will populate or override the UTM content in the destination URL.
    
</dd>
</dl>

<dl>
<dd>

**ref:** `typing.Optional[str]` — The referral tag of the short link. If set, this will populate or override the `ref` query parameter in the destination URL.
    
</dd>
</dl>

<dl>
<dd>

**program_id:** `typing.Optional[str]` — The ID of the program the short link is associated with.
    
</dd>
</dl>

<dl>
<dd>

**webhook_ids:** `typing.Optional[typing.List[str]]` — An array of webhook IDs to trigger when the link is clicked. These webhooks will receive click event data.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.links.<a href="src/fern/links/client.py#L330-L405">get_links_count</a>(...) -> float</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the number of links for the authenticated workspace.
</dd>
</dl>
</dd>
</dl>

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

client.links.get_links_count()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**domain:** `typing.Optional[str]` — The domain to filter the links by. E.g. `ac.me`. If not provided, all links for the workspace will be returned.
    
</dd>
</dl>

<dl>
<dd>

**tag_id:** `typing.Optional[str]` — Deprecated. Use `tagIds` instead. The tag ID to filter the links by.
    
</dd>
</dl>

<dl>
<dd>

**tag_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — The tag IDs to filter the links by.
    
</dd>
</dl>

<dl>
<dd>

**tag_names:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — The unique name of the tags assigned to the short link (case insensitive).
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — The search term to filter the links by. The search term will be matched against the short link slug and the destination url.
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `typing.Optional[str]` — The user ID to filter the links by.
    
</dd>
</dl>

<dl>
<dd>

**show_archived:** `typing.Optional[bool]` — Whether to include archived links in the response. Defaults to `false` if not provided.
    
</dd>
</dl>

<dl>
<dd>

**with_tags:** `typing.Optional[bool]` — DEPRECATED. Filter for links that have at least one tag assigned to them.
    
</dd>
</dl>

<dl>
<dd>

**group_by:** `typing.Optional[GetLinksCountRequestGroupBy]` — The field to group the links by.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.links.<a href="src/fern/links/client.py#L407-L456">get_link_info</a>(...) -> LinkSchema</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the info for a link.
</dd>
</dl>
</dd>
</dl>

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

client.links.get_link_info(
    link_id="clux0rgak00011...",
    external_id="123456",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**domain:** `typing.Optional[str]` — The domain of the link to retrieve. E.g. for `d.to/github`, the domain is `d.to`.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — The key of the link to retrieve. E.g. for `d.to/github`, the key is `github`.
    
</dd>
</dl>

<dl>
<dd>

**link_id:** `typing.Optional[str]` — The unique ID of the short link.
    
</dd>
</dl>

<dl>
<dd>

**external_id:** `typing.Optional[str]` — This is the ID of the link in the your database.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.links.<a href="src/fern/links/client.py#L458-L489">delete_link</a>(...) -> DeleteLinkResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a link for the authenticated workspace.
</dd>
</dl>
</dd>
</dl>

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

client.links.delete_link(
    link_id="linkId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**link_id:** `str` — The id of the link to delete. You may use either `linkId` (obtained via `/links/info` endpoint) or `externalId` prefixed with `ext_`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.links.<a href="src/fern/links/client.py#L491-L692">update_link</a>(...) -> LinkSchema</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a link for the authenticated workspace. If there's no change, returns it as it is.
</dd>
</dl>
</dd>
</dl>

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

client.links.update_link(
    link_id="linkId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**link_id:** `str` — The id of the link to update. You may use either `linkId` (obtained via `/links/info` endpoint) or `externalId` prefixed with `ext_`.
    
</dd>
</dl>

<dl>
<dd>

**url:** `typing.Optional[str]` — The destination URL of the short link.
    
</dd>
</dl>

<dl>
<dd>

**domain:** `typing.Optional[str]` — The domain of the short link. If not provided, the primary domain for the workspace will be used (or `dub.sh` if the workspace has no domains).
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — The short link slug. If not provided, a random 7-character slug will be generated.
    
</dd>
</dl>

<dl>
<dd>

**external_id:** `typing.Optional[str]` — This is the ID of the link in your database. If set, it can be used to identify the link in the future. Must be prefixed with `ext_` when passed as a query parameter.
    
</dd>
</dl>

<dl>
<dd>

**prefix:** `typing.Optional[str]` — The prefix of the short link slug for randomly-generated keys (e.g. if prefix is `/c/`, generated keys will be in the `/c/:key` format). Will be ignored if `key` is provided.
    
</dd>
</dl>

<dl>
<dd>

**track_conversion:** `typing.Optional[bool]` — Whether to track conversions for the short link.
    
</dd>
</dl>

<dl>
<dd>

**archived:** `typing.Optional[bool]` — Whether the short link is archived.
    
</dd>
</dl>

<dl>
<dd>

**public_stats:** `typing.Optional[bool]` — Deprecated: Use `dashboard` instead. Whether the short link's stats are publicly accessible.
    
</dd>
</dl>

<dl>
<dd>

**tag_id:** `typing.Optional[str]` — The unique ID of the tag assigned to the short link. This field is deprecated – use `tagIds` instead.
    
</dd>
</dl>

<dl>
<dd>

**tag_ids:** `typing.Optional[UpdateLinkRequestTagIds]` — The unique IDs of the tags assigned to the short link.
    
</dd>
</dl>

<dl>
<dd>

**tag_names:** `typing.Optional[UpdateLinkRequestTagNames]` — The unique name of the tags assigned to the short link (case insensitive).
    
</dd>
</dl>

<dl>
<dd>

**comments:** `typing.Optional[str]` — The comments for the short link.
    
</dd>
</dl>

<dl>
<dd>

**expires_at:** `typing.Optional[str]` — The date and time when the short link will expire at.
    
</dd>
</dl>

<dl>
<dd>

**expired_url:** `typing.Optional[str]` — The URL to redirect to when the short link has expired.
    
</dd>
</dl>

<dl>
<dd>

**password:** `typing.Optional[str]` — The password required to access the destination URL of the short link.
    
</dd>
</dl>

<dl>
<dd>

**proxy:** `typing.Optional[bool]` — Whether the short link uses Custom Social Media Cards feature.
    
</dd>
</dl>

<dl>
<dd>

**title:** `typing.Optional[str]` — The custom link preview title (og:title). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — The custom link preview description (og:description). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og
    
</dd>
</dl>

<dl>
<dd>

**image:** `typing.Optional[str]` — The custom link preview image (og:image). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og
    
</dd>
</dl>

<dl>
<dd>

**video:** `typing.Optional[str]` — The custom link preview video (og:video). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og
    
</dd>
</dl>

<dl>
<dd>

**rewrite:** `typing.Optional[bool]` — Whether the short link uses link cloaking.
    
</dd>
</dl>

<dl>
<dd>

**ios:** `typing.Optional[str]` — The iOS destination URL for the short link for iOS device targeting.
    
</dd>
</dl>

<dl>
<dd>

**android:** `typing.Optional[str]` — The Android destination URL for the short link for Android device targeting.
    
</dd>
</dl>

<dl>
<dd>

**geo:** `typing.Optional[LinkGeoTargeting]` 
    
</dd>
</dl>

<dl>
<dd>

**do_index:** `typing.Optional[bool]` — Allow search engines to index your short link. Defaults to `false` if not provided. Learn more: https://d.to/noindex
    
</dd>
</dl>

<dl>
<dd>

**utm_source:** `typing.Optional[str]` — The UTM source of the short link. If set, this will populate or override the UTM source in the destination URL.
    
</dd>
</dl>

<dl>
<dd>

**utm_medium:** `typing.Optional[str]` — The UTM medium of the short link. If set, this will populate or override the UTM medium in the destination URL.
    
</dd>
</dl>

<dl>
<dd>

**utm_campaign:** `typing.Optional[str]` — The UTM campaign of the short link. If set, this will populate or override the UTM campaign in the destination URL.
    
</dd>
</dl>

<dl>
<dd>

**utm_term:** `typing.Optional[str]` — The UTM term of the short link. If set, this will populate or override the UTM term in the destination URL.
    
</dd>
</dl>

<dl>
<dd>

**utm_content:** `typing.Optional[str]` — The UTM content of the short link. If set, this will populate or override the UTM content in the destination URL.
    
</dd>
</dl>

<dl>
<dd>

**ref:** `typing.Optional[str]` — The referral tag of the short link. If set, this will populate or override the `ref` query parameter in the destination URL.
    
</dd>
</dl>

<dl>
<dd>

**program_id:** `typing.Optional[str]` — The ID of the program the short link is associated with.
    
</dd>
</dl>

<dl>
<dd>

**webhook_ids:** `typing.Optional[typing.List[str]]` — An array of webhook IDs to trigger when the link is clicked. These webhooks will receive click event data.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.links.<a href="src/fern/links/client.py#L694-L733">bulk_create_links</a>(...) -> typing.List[LinkSchema]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Bulk create up to 100 links for the authenticated workspace.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.links import BulkCreateLinksRequestItem

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.links.bulk_create_links(
    request=[
        BulkCreateLinksRequestItem(
            url="https://google.com",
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

**request:** `typing.List[BulkCreateLinksRequestItem]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.links.<a href="src/fern/links/client.py#L735-L769">bulk_delete_links</a>(...) -> BulkDeleteLinksResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Bulk delete up to 100 links for the authenticated workspace.
</dd>
</dl>
</dd>
</dl>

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

client.links.bulk_delete_links(
    link_ids=[
        "clux0rgak00011...",
        "clux0rgak00022..."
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

**link_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Comma-separated list of link IDs to delete. Maximum of 100 IDs. Non-existing IDs will be ignored.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.links.<a href="src/fern/links/client.py#L771-L816">bulk_update_links</a>(...) -> typing.List[LinkSchema]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Bulk update up to 100 links with the same data for the authenticated workspace.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.links import BulkUpdateLinksRequestData

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.links.bulk_update_links(
    data=BulkUpdateLinksRequestData(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**data:** `BulkUpdateLinksRequestData` 
    
</dd>
</dl>

<dl>
<dd>

**link_ids:** `typing.Optional[typing.List[str]]` — The IDs of the links to update. Takes precedence over `externalIds`.
    
</dd>
</dl>

<dl>
<dd>

**external_ids:** `typing.Optional[typing.List[str]]` — The external IDs of the links to update as stored in your database.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.links.<a href="src/fern/links/client.py#L818-L1014">upsert_link</a>(...) -> LinkSchema</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upsert a link for the authenticated workspace by its URL. If a link with the same URL already exists, return it (or update it if there are any changes). Otherwise, a new link will be created.
</dd>
</dl>
</dd>
</dl>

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

client.links.upsert_link(
    url="https://google.com",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**url:** `str` — The destination URL of the short link.
    
</dd>
</dl>

<dl>
<dd>

**domain:** `typing.Optional[str]` — The domain of the short link. If not provided, the primary domain for the workspace will be used (or `dub.sh` if the workspace has no domains).
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — The short link slug. If not provided, a random 7-character slug will be generated.
    
</dd>
</dl>

<dl>
<dd>

**external_id:** `typing.Optional[str]` — This is the ID of the link in your database. If set, it can be used to identify the link in the future. Must be prefixed with `ext_` when passed as a query parameter.
    
</dd>
</dl>

<dl>
<dd>

**prefix:** `typing.Optional[str]` — The prefix of the short link slug for randomly-generated keys (e.g. if prefix is `/c/`, generated keys will be in the `/c/:key` format). Will be ignored if `key` is provided.
    
</dd>
</dl>

<dl>
<dd>

**track_conversion:** `typing.Optional[bool]` — Whether to track conversions for the short link.
    
</dd>
</dl>

<dl>
<dd>

**archived:** `typing.Optional[bool]` — Whether the short link is archived.
    
</dd>
</dl>

<dl>
<dd>

**public_stats:** `typing.Optional[bool]` — Deprecated: Use `dashboard` instead. Whether the short link's stats are publicly accessible.
    
</dd>
</dl>

<dl>
<dd>

**tag_id:** `typing.Optional[str]` — The unique ID of the tag assigned to the short link. This field is deprecated – use `tagIds` instead.
    
</dd>
</dl>

<dl>
<dd>

**tag_ids:** `typing.Optional[UpsertLinkRequestTagIds]` — The unique IDs of the tags assigned to the short link.
    
</dd>
</dl>

<dl>
<dd>

**tag_names:** `typing.Optional[UpsertLinkRequestTagNames]` — The unique name of the tags assigned to the short link (case insensitive).
    
</dd>
</dl>

<dl>
<dd>

**comments:** `typing.Optional[str]` — The comments for the short link.
    
</dd>
</dl>

<dl>
<dd>

**expires_at:** `typing.Optional[str]` — The date and time when the short link will expire at.
    
</dd>
</dl>

<dl>
<dd>

**expired_url:** `typing.Optional[str]` — The URL to redirect to when the short link has expired.
    
</dd>
</dl>

<dl>
<dd>

**password:** `typing.Optional[str]` — The password required to access the destination URL of the short link.
    
</dd>
</dl>

<dl>
<dd>

**proxy:** `typing.Optional[bool]` — Whether the short link uses Custom Social Media Cards feature.
    
</dd>
</dl>

<dl>
<dd>

**title:** `typing.Optional[str]` — The custom link preview title (og:title). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — The custom link preview description (og:description). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og
    
</dd>
</dl>

<dl>
<dd>

**image:** `typing.Optional[str]` — The custom link preview image (og:image). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og
    
</dd>
</dl>

<dl>
<dd>

**video:** `typing.Optional[str]` — The custom link preview video (og:video). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og
    
</dd>
</dl>

<dl>
<dd>

**rewrite:** `typing.Optional[bool]` — Whether the short link uses link cloaking.
    
</dd>
</dl>

<dl>
<dd>

**ios:** `typing.Optional[str]` — The iOS destination URL for the short link for iOS device targeting.
    
</dd>
</dl>

<dl>
<dd>

**android:** `typing.Optional[str]` — The Android destination URL for the short link for Android device targeting.
    
</dd>
</dl>

<dl>
<dd>

**geo:** `typing.Optional[LinkGeoTargeting]` 
    
</dd>
</dl>

<dl>
<dd>

**do_index:** `typing.Optional[bool]` — Allow search engines to index your short link. Defaults to `false` if not provided. Learn more: https://d.to/noindex
    
</dd>
</dl>

<dl>
<dd>

**utm_source:** `typing.Optional[str]` — The UTM source of the short link. If set, this will populate or override the UTM source in the destination URL.
    
</dd>
</dl>

<dl>
<dd>

**utm_medium:** `typing.Optional[str]` — The UTM medium of the short link. If set, this will populate or override the UTM medium in the destination URL.
    
</dd>
</dl>

<dl>
<dd>

**utm_campaign:** `typing.Optional[str]` — The UTM campaign of the short link. If set, this will populate or override the UTM campaign in the destination URL.
    
</dd>
</dl>

<dl>
<dd>

**utm_term:** `typing.Optional[str]` — The UTM term of the short link. If set, this will populate or override the UTM term in the destination URL.
    
</dd>
</dl>

<dl>
<dd>

**utm_content:** `typing.Optional[str]` — The UTM content of the short link. If set, this will populate or override the UTM content in the destination URL.
    
</dd>
</dl>

<dl>
<dd>

**ref:** `typing.Optional[str]` — The referral tag of the short link. If set, this will populate or override the `ref` query parameter in the destination URL.
    
</dd>
</dl>

<dl>
<dd>

**program_id:** `typing.Optional[str]` — The ID of the program the short link is associated with.
    
</dd>
</dl>

<dl>
<dd>

**webhook_ids:** `typing.Optional[typing.List[str]]` — An array of webhook IDs to trigger when the link is clicked. These webhooks will receive click event data.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Analytics
<details><summary><code>client.analytics.<a href="src/fern/analytics/client.py#L33-L196">retrieve_analytics</a>(...) -> RetrieveAnalyticsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve analytics for a link, a domain, or the authenticated workspace. The response type depends on the `event` and `type` query parameters.
</dd>
</dl>
</dd>
</dl>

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

client.analytics.retrieve_analytics(
    timezone="America/New_York",
    city="New York",
    device="Desktop",
    browser="Chrome",
    os="Windows",
    referer="google.com",
    referer_url="https://dub.co/blog",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**event:** `typing.Optional[RetrieveAnalyticsRequestEvent]` — The type of event to retrieve analytics for. Defaults to `clicks`.
    
</dd>
</dl>

<dl>
<dd>

**group_by:** `typing.Optional[RetrieveAnalyticsRequestGroupBy]` — The parameter to group the analytics data points by. Defaults to `count` if undefined. Note that `trigger` is deprecated (use `triggers` instead), but kept for backwards compatibility.
    
</dd>
</dl>

<dl>
<dd>

**domain:** `typing.Optional[str]` — The domain to filter analytics for.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — The short link slug.
    
</dd>
</dl>

<dl>
<dd>

**link_id:** `typing.Optional[str]` — The unique ID of the short link on Dub.
    
</dd>
</dl>

<dl>
<dd>

**external_id:** `typing.Optional[str]` — This is the ID of the link in the your database. Must be prefixed with 'ext_' when passed as a query parameter.
    
</dd>
</dl>

<dl>
<dd>

**interval:** `typing.Optional[RetrieveAnalyticsRequestInterval]` — The interval to retrieve analytics for. If undefined, defaults to 24h.
    
</dd>
</dl>

<dl>
<dd>

**start:** `typing.Optional[str]` — The start date and time when to retrieve analytics from. Takes precedence over `interval`.
    
</dd>
</dl>

<dl>
<dd>

**end:** `typing.Optional[str]` — The end date and time when to retrieve analytics from. If not provided, defaults to the current date. Takes precedence over `interval`.
    
</dd>
</dl>

<dl>
<dd>

**timezone:** `typing.Optional[str]` — The IANA time zone code for aligning timeseries granularity (e.g. America/New_York). Defaults to UTC.
    
</dd>
</dl>

<dl>
<dd>

**country:** `typing.Optional[CountryCode]` — The country to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**city:** `typing.Optional[str]` — The city to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**region:** `typing.Optional[RegionCode]` — The ISO 3166-2 region code to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**continent:** `typing.Optional[ContinentCode]` — The continent to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**device:** `typing.Optional[str]` — The device to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**browser:** `typing.Optional[str]` — The browser to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**os:** `typing.Optional[str]` — The OS to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**trigger:** `typing.Optional[RetrieveAnalyticsRequestTrigger]` — The trigger to retrieve analytics for. If undefined, return both QR and link clicks.
    
</dd>
</dl>

<dl>
<dd>

**referer:** `typing.Optional[str]` — The referer to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**referer_url:** `typing.Optional[str]` — The full referer URL to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**url:** `typing.Optional[str]` — The URL to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**tag_id:** `typing.Optional[str]` — Deprecated. Use `tagIds` instead. The tag ID to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**tag_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — The tag IDs to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**qr:** `typing.Optional[bool]` — Deprecated. Use the `trigger` field instead. Filter for QR code scans. If true, filter for QR codes only. If false, filter for links only. If undefined, return both.
    
</dd>
</dl>

<dl>
<dd>

**root:** `typing.Optional[bool]` — Filter for root domains. If true, filter for domains only. If false, filter for links only. If undefined, return both.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Events
<details><summary><code>client.events.<a href="src/fern/events/client.py#L34-L208">list_events</a>(...) -> ListEventsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a paginated list of events for the authenticated workspace.
</dd>
</dl>
</dd>
</dl>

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

client.events.list_events(
    timezone="America/New_York",
    city="New York",
    device="Desktop",
    browser="Chrome",
    os="Windows",
    referer="google.com",
    referer_url="https://dub.co/blog",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**event:** `typing.Optional[ListEventsRequestEvent]` — The type of event to retrieve analytics for. Defaults to 'clicks'.
    
</dd>
</dl>

<dl>
<dd>

**domain:** `typing.Optional[str]` — The domain to filter analytics for.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — The short link slug.
    
</dd>
</dl>

<dl>
<dd>

**link_id:** `typing.Optional[str]` — The unique ID of the short link on Dub.
    
</dd>
</dl>

<dl>
<dd>

**external_id:** `typing.Optional[str]` — This is the ID of the link in the your database. Must be prefixed with 'ext_' when passed as a query parameter.
    
</dd>
</dl>

<dl>
<dd>

**interval:** `typing.Optional[ListEventsRequestInterval]` — The interval to retrieve events for. Takes precedence over start and end. If undefined, defaults to 24h.
    
</dd>
</dl>

<dl>
<dd>

**start:** `typing.Optional[str]` — The start date and time when to retrieve analytics from. Takes precedence over `interval`.
    
</dd>
</dl>

<dl>
<dd>

**end:** `typing.Optional[str]` — The end date and time when to retrieve analytics from. If not provided, defaults to the current date. Takes precedence over `interval`.
    
</dd>
</dl>

<dl>
<dd>

**timezone:** `typing.Optional[str]` — The IANA time zone code for aligning timeseries granularity (e.g. America/New_York). Defaults to UTC.
    
</dd>
</dl>

<dl>
<dd>

**country:** `typing.Optional[CountryCode]` — The country to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**city:** `typing.Optional[str]` — The city to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**region:** `typing.Optional[RegionCode]` — The ISO 3166-2 region code to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**continent:** `typing.Optional[ContinentCode]` — The continent to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**device:** `typing.Optional[str]` — The device to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**browser:** `typing.Optional[str]` — The browser to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**os:** `typing.Optional[str]` — The OS to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**trigger:** `typing.Optional[ListEventsRequestTrigger]` — The trigger to retrieve analytics for. If undefined, return both QR and link clicks.
    
</dd>
</dl>

<dl>
<dd>

**referer:** `typing.Optional[str]` — The referer to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**referer_url:** `typing.Optional[str]` — The full referer URL to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**url:** `typing.Optional[str]` — The URL to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**tag_id:** `typing.Optional[str]` — Deprecated. Use `tagIds` instead. The tag ID to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**tag_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — The tag IDs to retrieve analytics for.
    
</dd>
</dl>

<dl>
<dd>

**qr:** `typing.Optional[bool]` — Deprecated. Use the `trigger` field instead. Filter for QR code scans. If true, filter for QR codes only. If false, filter for links only. If undefined, return both.
    
</dd>
</dl>

<dl>
<dd>

**root:** `typing.Optional[bool]` — Filter for root domains. If true, filter for domains only. If false, filter for links only. If undefined, return both.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[float]` 
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[ListEventsRequestOrder]` 
    
</dd>
</dl>

<dl>
<dd>

**sort_by:** `typing.Optional[ListEventsRequestSortBy]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Tags
<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L32-L56">get_tags</a>() -> typing.List[TagSchema]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of tags for the authenticated workspace.
</dd>
</dl>
</dd>
</dl>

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

client.tags.get_tags()

```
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

<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L58-L98">create_tag</a>(...) -> TagSchema</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new tag for the authenticated workspace.
</dd>
</dl>
</dd>
</dl>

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

client.tags.create_tag()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[str]` — The name of the tag to create.
    
</dd>
</dl>

<dl>
<dd>

**color:** `typing.Optional[CreateTagRequestColor]` — The color of the tag. If not provided, a random color will be used from the list: red, yellow, green, blue, purple, pink, brown.
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[str]` — The name of the tag to create.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L100-L129">delete_tag</a>(...) -> DeleteTagResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a tag from the workspace. All existing links will still work, but they will no longer be associated with this tag.
</dd>
</dl>
</dd>
</dl>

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

client.tags.delete_tag(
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

**id:** `str` — The ID of the tag to delete.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tags.<a href="src/fern/tags/client.py#L131-L177">update_tag</a>(...) -> TagSchema</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a tag in the workspace.
</dd>
</dl>
</dd>
</dl>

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

client.tags.update_tag(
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

**id:** `str` — The ID of the tag to update.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The name of the tag to create.
    
</dd>
</dl>

<dl>
<dd>

**color:** `typing.Optional[UpdateTagRequestColor]` — The color of the tag. If not provided, a random color will be used from the list: red, yellow, green, blue, purple, pink, brown.
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[str]` — The name of the tag to create.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Domains
<details><summary><code>client.domains.<a href="src/fern/domains/client.py#L30-L79">list_domains</a>(...) -> typing.List[DomainSchema]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of domains associated with the authenticated workspace.
</dd>
</dl>
</dd>
</dl>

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

client.domains.list_domains(
    page=1,
    page_size=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**archived:** `typing.Optional[bool]` — Whether to include archived domains in the response. Defaults to `false` if not provided.
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — The search term to filter the domains by.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[float]` — The page number for pagination.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[float]` — The number of items per page.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.domains.<a href="src/fern/domains/client.py#L81-L143">create_domain</a>(...) -> DomainSchema</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a domain for the authenticated workspace.
</dd>
</dl>
</dd>
</dl>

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

client.domains.create_domain(
    slug="acme.com",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — Name of the domain.
    
</dd>
</dl>

<dl>
<dd>

**expired_url:** `typing.Optional[str]` — Redirect users to a specific URL when any link under this domain has expired.
    
</dd>
</dl>

<dl>
<dd>

**not_found_url:** `typing.Optional[str]` — Redirect users to a specific URL when a link under this domain doesn't exist.
    
</dd>
</dl>

<dl>
<dd>

**archived:** `typing.Optional[bool]` — Whether to archive this domain. `false` will unarchive a previously archived domain.
    
</dd>
</dl>

<dl>
<dd>

**placeholder:** `typing.Optional[str]` — Provide context to your teammates in the link creation modal by showing them an example of a link to be shortened.
    
</dd>
</dl>

<dl>
<dd>

**logo:** `typing.Optional[str]` — The logo of the domain.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.domains.<a href="src/fern/domains/client.py#L145-L176">delete_domain</a>(...) -> DeleteDomainResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a domain from a workspace. It cannot be undone. This will also delete all the links associated with the domain.
</dd>
</dl>
</dd>
</dl>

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

client.domains.delete_domain(
    slug="acme.com",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — The domain name.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.domains.<a href="src/fern/domains/client.py#L178-L245">update_domain</a>(...) -> DomainSchema</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a domain for the authenticated workspace.
</dd>
</dl>
</dd>
</dl>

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

client.domains.update_domain(
    slug_path_param="acme.com",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug_path_param:** `str` — The domain name.
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` — Name of the domain.
    
</dd>
</dl>

<dl>
<dd>

**expired_url:** `typing.Optional[str]` — Redirect users to a specific URL when any link under this domain has expired.
    
</dd>
</dl>

<dl>
<dd>

**not_found_url:** `typing.Optional[str]` — Redirect users to a specific URL when a link under this domain doesn't exist.
    
</dd>
</dl>

<dl>
<dd>

**archived:** `typing.Optional[bool]` — Whether to archive this domain. `false` will unarchive a previously archived domain.
    
</dd>
</dl>

<dl>
<dd>

**placeholder:** `typing.Optional[str]` — Provide context to your teammates in the link creation modal by showing them an example of a link to be shortened.
    
</dd>
</dl>

<dl>
<dd>

**logo:** `typing.Optional[str]` — The logo of the domain.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Track
<details><summary><code>client.track.<a href="src/fern/track/client.py#L31-L104">lead</a>(...) -> TrackLeadResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Track a lead for a short link.
</dd>
</dl>
</dd>
</dl>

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

client.track.lead(
    click_id="clickId",
    event_name="Sign up",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**click_id:** `str` — The ID of the click in th Dub. You can read this value from `dub_id` cookie.
    
</dd>
</dl>

<dl>
<dd>

**event_name:** `str` — The name of the event to track.
    
</dd>
</dl>

<dl>
<dd>

**external_id:** `typing.Optional[str]` — This is the unique identifier for the customer in the client's app. This is used to track the customer's journey.
    
</dd>
</dl>

<dl>
<dd>

**customer_id:** `typing.Optional[str]` — This is the unique identifier for the customer in the client's app. This is used to track the customer's journey.
    
</dd>
</dl>

<dl>
<dd>

**customer_name:** `typing.Optional[str]` — Name of the customer in the client's app.
    
</dd>
</dl>

<dl>
<dd>

**customer_email:** `typing.Optional[str]` — Email of the customer in the client's app.
    
</dd>
</dl>

<dl>
<dd>

**customer_avatar:** `typing.Optional[str]` — Avatar of the customer in the client's app.
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` — Additional metadata to be stored with the lead event
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.track.<a href="src/fern/track/client.py#L106-L181">sale</a>(...) -> TrackSaleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Track a sale for a short link.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment
from fern.track import TrackSaleRequestPaymentProcessor

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.track.sale(
    amount=1,
    payment_processor=TrackSaleRequestPaymentProcessor.STRIPE,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**amount:** `int` — The amount of the sale. Should be passed in cents.
    
</dd>
</dl>

<dl>
<dd>

**payment_processor:** `TrackSaleRequestPaymentProcessor` — The payment processor via which the sale was made.
    
</dd>
</dl>

<dl>
<dd>

**external_id:** `typing.Optional[str]` — This is the unique identifier for the customer in the client's app. This is used to track the customer's journey.
    
</dd>
</dl>

<dl>
<dd>

**customer_id:** `typing.Optional[str]` — This is the unique identifier for the customer in the client's app. This is used to track the customer's journey.
    
</dd>
</dl>

<dl>
<dd>

**event_name:** `typing.Optional[str]` — The name of the sale event. It can be used to track different types of event for example 'Purchase', 'Upgrade', 'Payment', etc.
    
</dd>
</dl>

<dl>
<dd>

**invoice_id:** `typing.Optional[str]` — The invoice ID of the sale.
    
</dd>
</dl>

<dl>
<dd>

**currency:** `typing.Optional[str]` — The currency of the sale. Accepts ISO 4217 currency codes.
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, typing.Any]]` — Additional metadata to be stored with the sale event.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Customers
<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L33-L78">get_customers</a>(...) -> typing.List[GetCustomersResponseItem]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of customers for the authenticated workspace.
</dd>
</dl>
</dd>
</dl>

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

client.customers.get_customers()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**email:** `typing.Optional[str]` — A case-sensitive filter on the list based on the customer's `email` field. The value must be a string.
    
</dd>
</dl>

<dl>
<dd>

**external_id:** `typing.Optional[str]` — A case-sensitive filter on the list based on the customer's `externalId` field. The value must be a string.
    
</dd>
</dl>

<dl>
<dd>

**include_expanded_fields:** `typing.Optional[bool]` — Whether to include expanded fields on the customer (`link`, `partner`, `discount`).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L80-L128">create_customer</a>(...) -> CreateCustomerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a customer for the authenticated workspace.
</dd>
</dl>
</dd>
</dl>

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

client.customers.create_customer(
    external_id="externalId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**external_id:** `str` — Unique identifier for the customer in the client's app.
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[str]` — Email of the customer in the client's app.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — Name of the customer in the client's app. If not provided, a random name will be generated.
    
</dd>
</dl>

<dl>
<dd>

**avatar:** `typing.Optional[str]` — Avatar URL of the customer in the client's app.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L130-L170">get_customer</a>(...) -> GetCustomerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a customer by ID for the authenticated workspace.
</dd>
</dl>
</dd>
</dl>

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

client.customers.get_customer(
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

**id:** `str` — The unique identifier of the customer in Dub.
    
</dd>
</dl>

<dl>
<dd>

**include_expanded_fields:** `typing.Optional[bool]` — Whether to include expanded fields on the customer (`link`, `partner`, `discount`).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L172-L203">delete_customer</a>(...) -> DeleteCustomerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a customer from a workspace.
</dd>
</dl>
</dd>
</dl>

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

client.customers.delete_customer(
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

**id:** `str` — The unique identifier of the customer in Dub.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.customers.<a href="src/fern/customers/client.py#L205-L267">update_customer</a>(...) -> UpdateCustomerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a customer for the authenticated workspace.
</dd>
</dl>
</dd>
</dl>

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

client.customers.update_customer(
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

**id:** `str` — The unique identifier of the customer in Dub.
    
</dd>
</dl>

<dl>
<dd>

**include_expanded_fields:** `typing.Optional[bool]` — Whether to include expanded fields on the customer (`link`, `partner`, `discount`).
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[str]` — Email of the customer in the client's app.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — Name of the customer in the client's app. If not provided, a random name will be generated.
    
</dd>
</dl>

<dl>
<dd>

**avatar:** `typing.Optional[str]` — Avatar URL of the customer in the client's app.
    
</dd>
</dl>

<dl>
<dd>

**external_id:** `typing.Optional[str]` — Unique identifier for the customer in the client's app.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Workspaces
<details><summary><code>client.workspaces.<a href="src/fern/workspaces/client.py#L29-L60">get_workspace</a>(...) -> WorkspaceSchema</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a workspace for the authenticated user.
</dd>
</dl>
</dd>
</dl>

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

client.workspaces.get_workspace(
    id_or_slug="idOrSlug",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id_or_slug:** `str` — The ID or slug of the workspace.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/fern/workspaces/client.py#L62-L107">update_workspace</a>(...) -> WorkspaceSchema</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update a workspace by ID or slug.
</dd>
</dl>
</dd>
</dl>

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

client.workspaces.update_workspace(
    id_or_slug="idOrSlug",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id_or_slug:** `str` — The ID or slug of the workspace to update.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**logo:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## EmbedTokens
<details><summary><code>client.embed_tokens.<a href="src/fern/embed_tokens/client.py#L29-L59">create_embed_token</a>(...) -> CreateEmbedTokenResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new embed token for the referral link.
</dd>
</dl>
</dd>
</dl>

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

client.embed_tokens.create_embed_token(
    link_id="linkId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**link_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## QrCodes
<details><summary><code>client.qr_codes.<a href="src/fern/qr_codes/client.py#L26-L101">get_qr_code</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a QR code for a link.
</dd>
</dl>
</dd>
</dl>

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

client.qr_codes.get_qr_code()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**url:** `str` — The URL to generate a QR code for.
    
</dd>
</dl>

<dl>
<dd>

**logo:** `typing.Optional[str]` — The logo to include in the QR code. Can only be used with a paid plan on Dub.co.
    
</dd>
</dl>

<dl>
<dd>

**size:** `typing.Optional[float]` — The size of the QR code in pixels. Defaults to `600` if not provided.
    
</dd>
</dl>

<dl>
<dd>

**level:** `typing.Optional[GetQrCodeRequestLevel]` — The level of error correction to use for the QR code. Defaults to `L` if not provided.
    
</dd>
</dl>

<dl>
<dd>

**fg_color:** `typing.Optional[str]` — The foreground color of the QR code in hex format. Defaults to `#000000` if not provided.
    
</dd>
</dl>

<dl>
<dd>

**bg_color:** `typing.Optional[str]` — The background color of the QR code in hex format. Defaults to `#ffffff` if not provided.
    
</dd>
</dl>

<dl>
<dd>

**hide_logo:** `typing.Optional[bool]` — Whether to hide the logo in the QR code. Can only be used with a paid plan on Dub.co.
    
</dd>
</dl>

<dl>
<dd>

**margin:** `typing.Optional[float]` — The size of the margin around the QR code. Defaults to 2 if not provided.
    
</dd>
</dl>

<dl>
<dd>

**include_margin:** `typing.Optional[bool]` — DEPRECATED: Margin is included by default. Use the `margin` prop to customize the margin size.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Metatags
<details><summary><code>client.metatags.<a href="src/fern/metatags/client.py#L26-L55">get_metatags</a>(...) -> GetMetatagsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the metatags for a URL.
</dd>
</dl>
</dd>
</dl>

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

client.metatags.get_metatags(
    url="https://dub.co",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**url:** `str` — The URL to retrieve metatags for.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

