# Reference
## Assets
<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L64-L97">post_asset_bulk</a>(...) -> SingleOrMultiAsset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates Assets in my Synack org. Note: In the Body, choose the Object pull down that corresponds to the asset type you want to add; Object 1 for Cloud, Object 2 for Hosts, Object 3 for Mobile, Object 4 for Networks, Object 5 for Web. For example; to add more than 1 Host IP address, choose Option 2, then specify multiple IP ranges with /32 CIDRs (adding a new Item for each).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SingleAsset_Cloudaccount, AssetOrigin
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.post_asset_bulk(
    request=SingleAsset_Cloudaccount(
        organization_uid="organizationUid",
        origin=AssetOrigin.PROVIDED,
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

**request:** `SingleOrMultiAsset` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L99-L144">bulk_update_asset_lifecycle_state</a>(...) -> LifecycleUpdateCount</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Bulk updates the asset life cycle property. Checks the validity of assets and returns 409 Conflict if rules are violated.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AssetLifecycleState
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.bulk_update_asset_lifecycle_state(
    organization_uid="organizationUid",
    lifecycle_state=AssetLifecycleState.CONFIRMED,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_uid:** `OrganizationUid` 
    
</dd>
</dl>

<dl>
<dd>

**lifecycle_state:** `AssetLifecycleState` 
    
</dd>
</dl>

<dl>
<dd>

**asset_uids:** `typing.Optional[typing.List[AssetUid]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L146-L191">bulk_update_asset_criticality</a>(...) -> CriticalityUpdateCount</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Bulk update the criticality of multiple assets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, AssetCriticality
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.bulk_update_asset_criticality(
    organization_uid="organizationUid",
    criticality=AssetCriticality.HIGH,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_uid:** `OrganizationUid` 
    
</dd>
</dl>

<dl>
<dd>

**criticality:** `AssetCriticality` 
    
</dd>
</dl>

<dl>
<dd>

**asset_uids:** `typing.Optional[typing.List[AssetUid]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L193-L387">get_assets</a>(...) -> ArrayOfAssets</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the list of assets for one or more organizations, considering filtering and pagination query parameters. When an organization-level OAuth2 scope is provided, the results will be restricted to those organizations the user is authorized for. Similarly, if a listing- level OAuth2 scope is provided, the results will be restricted to those listings the user is authorized for.
Additional query parameters generally restrict the resulting set of assets according to AND semantics.
Use of organizationUid and listingUid query parameters will further restrict the results.
If neither are specified, the returned assets are the set of assets the user is allowed to access with organization OR listing specific privileges.
If listing UIDs are supplied without organization UIDs, then only the assets assigned to those listings (which the user is authorized for) will be returned. Conversely, if organization UIDs are supplied without listing UIDs, then only the assets owned by those organizations (which the the user is authorized for) will be returned.
Should both organization UIDs and listing UIDs be supplied, then the set of assets returned is restricted to assets assigned to any of the supplied listings, AND owned by any of the supplied organizations, further restricted to only those the user is authorized to access.
Researcher users are restricted to only viewing credentials of in scope assets for listings to which they have been assigned.
</dd>
</dl>
</dd>
</dl>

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

client.assets.get_assets()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_uid_array:** `typing.Optional[typing.Union[OrganizationUid, typing.Sequence[OrganizationUid]]]` — Unique identifier for an organization. If not supplied the request will apply to all organizations the user is authorized to access.
    
</dd>
</dl>

<dl>
<dd>

**listing_uid_array:** `typing.Optional[typing.Union[ListingUid, typing.Sequence[ListingUid]]]` — Unique identifier for an listing. If not supplied the request will apply to all listings the user is authorized to access.
    
</dd>
</dl>

<dl>
<dd>

**asset_type_array:** `typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]]` — Restrict the returned asset summaries to only assets of the specified type.
    
</dd>
</dl>

<dl>
<dd>

**host_type_array:** `typing.Optional[typing.Union[HostType, typing.Sequence[HostType]]]` — Restrict the returned asset summaries to only the types of host assets requested when assetType also includes host.
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Optional query parameter for a search string that will be used to match within the label or location properties of assets. If this query parameter is provided, any location query parameter will be ignored.
    
</dd>
</dl>

<dl>
<dd>

**active:** `typing.Optional[bool]` — Optional parameter that determines whether the response includes assets regardless of active state (the default, if this query parameter is not provided); active assets only if true; or inactive assets only if false.
    
</dd>
</dl>

<dl>
<dd>

**in_production:** `typing.Optional[bool]` — Optional query parameter that determines whether production or non-production assets will be included in the response.
    
</dd>
</dl>

<dl>
<dd>

**max_host_discovery_age_mins:** `typing.Optional[int]` — Optional query parameter to get host assets which are discovered by cloudEnumeration scanner shifted by maxHostDiscoveryAgeMins. Assets which are added via boss or discovered by other type of scanners will be included in response. E.g. CloudEnumeration hosts are valid for 1 hour from each time they are discovered, maxHostDiscoveryAgeMins=0 means that if the end time of the relationship has passed, the asset will not be returned - maxHostDiscoveryAgeMins=60 however, would return assets that were still valid 60 minutes ago
    
</dd>
</dl>

<dl>
<dd>

**scope_array:** `typing.Optional[typing.Union[Scope, typing.Sequence[Scope]]]` — Restrict the returned assets to only assets associated to listings by the specified scopes.
    
</dd>
</dl>

<dl>
<dd>

**cloud_platform_array:** `typing.Optional[typing.Union[CloudPlatform, typing.Sequence[CloudPlatform]]]` — Restrict the returned assets to only assets enumerated from a particular cloud platform.
    
</dd>
</dl>

<dl>
<dd>

**location:** `typing.Optional[str]` — Prefix search of the derived location property.
    
</dd>
</dl>

<dl>
<dd>

**error_code_array:** `typing.Optional[typing.Union[ErrorCode, typing.Sequence[ErrorCode]]]` — Filter assets to only include assets with matching error codes.
    
</dd>
</dl>

<dl>
<dd>

**port_number_array:** `typing.Optional[typing.Union[PortNumber, typing.Sequence[PortNumber]]]` — Filter assets to only include hosts with open ports matching the port number.
    
</dd>
</dl>

<dl>
<dd>

**max_open_ports:** `typing.Optional[int]` — Max open ports from a single IP address.
    
</dd>
</dl>

<dl>
<dd>

**has_network:** `typing.Optional[bool]` 

Filter assets to include/exclude those with networks.
Deprecating.
    
</dd>
</dl>

<dl>
<dd>

**network_uid_array:** `typing.Optional[typing.Union[Uid, typing.Sequence[Uid]]]` 

Unique identifier for a network.
If not supplied the request will apply to all networks the user is authorized to access.
Deprecating.
    
</dd>
</dl>

<dl>
<dd>

**gateway_id_array:** `typing.Optional[typing.Union[GatewayId, typing.Sequence[GatewayId]]]` 

Unique gateway id.
If not supplied the request will apply to all gateways.
    
</dd>
</dl>

<dl>
<dd>

**earliest_created_at:** `typing.Optional[datetime.datetime]` — Filter assets with a createdAt date greater or equal to this value
    
</dd>
</dl>

<dl>
<dd>

**latest_created_at:** `typing.Optional[datetime.datetime]` — Filter assets with a createdAt date less than or equal to this value
    
</dd>
</dl>

<dl>
<dd>

**user_uid:** `typing.Optional[UserUid]` — Restricts the credentials to only those available to the user. This query parameter is ignored if the user is a researcher.
    
</dd>
</dl>

<dl>
<dd>

**relationship_target_asset_uid:** `typing.Optional[AssetUid]` — Filter assets which have a relationship with targetAssetUid equal to this value.
    
</dd>
</dl>

<dl>
<dd>

**relationship_type:** `typing.Optional[AssetRelationshipType]` — Filter assets which have a relationship of this type.
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetAssetsRequestSort]` — Optional property to sort results by.
    
</dd>
</dl>

<dl>
<dd>

**sort_dir:** `typing.Optional[GetAssetsRequestSortDir]` — Direction of sort-order for items in the response.
    
</dd>
</dl>

<dl>
<dd>

**origin:** `typing.Optional[GetAssetsRequestOrigin]` — Optional property to filter results by human created or system discovered assets.
    
</dd>
</dl>

<dl>
<dd>

**lifecycle_state_array:** `typing.Optional[typing.Union[GetAssetsRequestLifecycleStateItem, typing.Sequence[GetAssetsRequestLifecycleStateItem]]]` — Optional property to filter results by asset lifecycle state. When not supplied, all assets except `archived` will be returned.
    
</dd>
</dl>

<dl>
<dd>

**omit_fields:** `typing.Optional[typing.Union[GetAssetsRequestOmitFieldsItem, typing.Sequence[GetAssetsRequestOmitFieldsItem]]]` — Fields to omit from response.
    
</dd>
</dl>

<dl>
<dd>

**ip_ranges_array:** `typing.Optional[typing.Union[IpRange, typing.Sequence[IpRange]]]` — Restrict the returned asset summaries to only assets of the specified ip ranges.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L389-L422">post_asset</a>(...) -> SingleOrMultiAsset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates an asset in my Synack org. In the Body, choose the Object pull down that corresponds to the asset type you want to add; Object 1 for Cloud, Object 2 for Host, Object 3 for Mobile, Object 4 for Network, Object 5 for Web
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SingleAsset_Cloudaccount, AssetOrigin
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.post_asset(
    request=SingleAsset_Cloudaccount(
        organization_uid="organizationUid",
        origin=AssetOrigin.PROVIDED,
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

**request:** `SingleOrMultiAsset` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L424-L455">get_whois</a>(...) -> WhoisResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves the WHOIS data for a single asset.
</dd>
</dl>
</dd>
</dl>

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

client.assets.get_whois(
    asset_uid="assetUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L457-L494">put_whois</a>(...) -> WhoisResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds the WHOIS data to a single asset.
</dd>
</dl>
</dd>
</dl>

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

client.assets.put_whois(
    asset_uid="assetUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**whois:** `typing.Optional[Whois]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L496-L534">get_asset</a>(...) -> SingleAsset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a single asset. If the user is a researcher, only the credentials they are authorized to access will be returned. If the asset is of cloud account type, only a user with asset_scan_gr scope can access its credential data.
</dd>
</dl>
</dd>
</dl>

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

client.assets.get_asset(
    asset_uid="assetUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**user_uid:** `typing.Optional[UserUid]` — Restricts the credentials to only those available to the user. This query parameter is ignored if the user is a researcher.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L536-L564">delete_asset</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an asset. This is intended to be a privileged operation. Regular use should be to mark the asset as inactive. Any relationships that involve the deleted asset will be also be deleted, as will any association to listings.
</dd>
</dl>
</dd>
</dl>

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

client.assets.delete_asset(
    asset_uid="assetUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L566-L603">patch_asset</a>(...) -> SingleAsset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Patches the properties of a single asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SingleAsset_Cloudaccount, AssetOrigin
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.patch_asset(
    asset_uid="assetUid",
    request=SingleAsset_Cloudaccount(
        organization_uid="organizationUid",
        origin=AssetOrigin.PROVIDED,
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

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**request:** `SingleAsset` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L605-L645">get_related_assets</a>(...) -> SingleOrMultiAsset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all assets that share a relationship with the matched Asset UID.
</dd>
</dl>
</dd>
</dl>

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

client.assets.get_related_assets(
    asset_uid="assetUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**asset_type_array:** `typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]]` — Restrict the returned asset summaries to only assets of the specified type.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L647-L678">get_burp_target_scope_for_asset</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a Burp target scope file, if the asset is a webapp.
</dd>
</dl>
</dd>
</dl>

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

client.assets.get_burp_target_scope_for_asset(
    asset_uid="assetUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L680-L726">get_host_port</a>(...) -> Port</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a port for a host asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, PortProtocol
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.assets.get_host_port(
    asset_uid="assetUid",
    port_number=1,
    port_protocol=PortProtocol.TCP,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**port_number:** `PortNumber` — Port number.
    
</dd>
</dl>

<dl>
<dd>

**port_protocol:** `PortProtocol` — Port protocol.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L728-L768">get_asset_stats</a>(...) -> AssetStat</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns active assets under test (in scope for a listing) and total active assets for the supplied organization and listings.
</dd>
</dl>
</dd>
</dl>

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

client.assets.get_asset_stats(
    organization_uid="organizationUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_uid:** `OrganizationUid` — Unique identifier for an organization. If not supplied the request will apply to all organizations the user is authorized to access.
    
</dd>
</dl>

<dl>
<dd>

**listing_uid_array:** `typing.Optional[typing.Union[ListingUid, typing.Sequence[ListingUid]]]` — Unique identifier for an listing. If not supplied the request will apply to all listings the user is authorized to access.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assets.<a href="src/fern/assets/client.py#L770-L853">get_discovered_asset_summaries</a>(...) -> DiscoveredAssetsPage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the list summarized properties for discovered assets belonging to  an organization, considering filtering and pagination query parameters.
Additional query parameters generally restrict the resulting set of assets according to AND semantics.
</dd>
</dl>
</dd>
</dl>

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

client.assets.get_discovered_asset_summaries(
    organization_uid="organizationUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_uid:** `OrganizationUid` — Unique identifier for an organization.
    
</dd>
</dl>

<dl>
<dd>

**listing_uid_array:** `typing.Optional[typing.Union[ListingUid, typing.Sequence[ListingUid]]]` — Unique identifier for an listing. If not supplied the request will apply to all listings the user is authorized to access.
    
</dd>
</dl>

<dl>
<dd>

**asset_type_array:** `typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]]` — Restrict the returned asset summaries to only assets of the specified type.
    
</dd>
</dl>

<dl>
<dd>

**host_type_array:** `typing.Optional[typing.Union[HostType, typing.Sequence[HostType]]]` — Restrict the returned asset summaries to only the types of host assets requested when assetType also includes host.
    
</dd>
</dl>

<dl>
<dd>

**seed_uid_array:** `typing.Optional[SeedUid]` — Restrict the returned asset summaries to only those discovered from provided seed identifier.
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Optional query parameter for a search string that will be used to match within the label or location properties of assets. If this query parameter is provided, any location query parameter will be ignored.
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetDiscoveredAssetSummariesRequestSort]` — Optional property to sort results by.
    
</dd>
</dl>

<dl>
<dd>

**sort_dir:** `typing.Optional[GetDiscoveredAssetSummariesRequestSortDir]` — Direction of sort-order for items in the response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Assessments
<details><summary><code>client.assessments.<a href="src/fern/assessments/client.py#L37-L107">put_listing_asset</a>(...) -> ListingAsset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upsert assignment of an asset to a listing.
</dd>
</dl>
</dd>
</dl>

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

client.assessments.put_listing_asset(
    listing_uid_="listingUid",
    asset_uid_="assetUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**listing_uid:** `ListingUid` — Unique identifier for an listing.
    
</dd>
</dl>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**request:** `ListingAsset` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assessments.<a href="src/fern/assessments/client.py#L109-L143">delete_listing_asset</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete the assignment of an asset to a listing.
</dd>
</dl>
</dd>
</dl>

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

client.assessments.delete_listing_asset(
    listing_uid="listingUid",
    asset_uid="assetUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**listing_uid:** `ListingUid` — Unique identifier for an listing.
    
</dd>
</dl>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assessments.<a href="src/fern/assessments/client.py#L145-L184">delete_listing_assets</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete all the association of assets from a listing.
</dd>
</dl>
</dd>
</dl>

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

client.assessments.delete_listing_assets(
    listing_uid="listingUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**listing_uid:** `ListingUid` — Unique identifier for an listing.
    
</dd>
</dl>

<dl>
<dd>

**asset_type_array:** `typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]]` — Restrict the returned asset summaries to only assets of the specified type.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assessments.<a href="src/fern/assessments/client.py#L186-L229">patch_listing_assets</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Associate or disassociate zero or more assets from a listing. Allows the caller to provide lists of assets to add to and/or remove from being associated with a listing. Unknown assets are ignored.
</dd>
</dl>
</dd>
</dl>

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

client.assessments.patch_listing_assets(
    listing_uid="listingUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**listing_uid:** `ListingUid` — Unique identifier for an listing.
    
</dd>
</dl>

<dl>
<dd>

**add:** `typing.Optional[typing.List[ListingAsset]]` — Asset UIDs to associate to the listing.
    
</dd>
</dl>

<dl>
<dd>

**remove:** `typing.Optional[typing.List[AssetUid]]` — Asset UIDs to remove from the listing.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assessments.<a href="src/fern/assessments/client.py#L231-L277">patch_listing_gateways</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Associate or disassociate gateway ID from a listing.
Allows the caller to provide gateway ID to add to and/or remove from
being associated with a listing. Gateway ID equals to `"nil"` would disassociate.
</dd>
</dl>
</dd>
</dl>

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

client.assessments.patch_listing_gateways(
    organization_uid="organizationUid",
    listing_uid="listingUid",
    gateway_id="gatewayId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_uid:** `OrganizationUid` — Unique identifier for an organization.
    
</dd>
</dl>

<dl>
<dd>

**listing_uid:** `ListingUid` — Unique identifier for an listing.
    
</dd>
</dl>

<dl>
<dd>

**gateway_id:** `GatewayId` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assessments.<a href="src/fern/assessments/client.py#L279-L309">put_listing_assets_reset_scope_rules</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

For every asset associated with the listing, reset the scope rules to default rules
</dd>
</dl>
</dd>
</dl>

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

client.assessments.put_listing_assets_reset_scope_rules(
    listing_uid="listingUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**listing_uid:** `ListingUid` — Unique identifier for an listing.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## webapps
<details><summary><code>client.webapps.<a href="src/fern/webapps/client.py#L44-L96">get_asset_scripts</a>(...) -> ArrayOfAssetScripts</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets all scripts owned by the mobile or web application asset. Returns 409 status if the asset is not of one of these types.
</dd>
</dl>
</dd>
</dl>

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

client.webapps.get_asset_scripts(
    asset_uid="assetUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetAssetScriptsRequestSort]` — Optional property to sort results by.
    
</dd>
</dl>

<dl>
<dd>

**sort_dir:** `typing.Optional[GetAssetScriptsRequestSortDir]` — Direction of sort-order for items in the response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webapps.<a href="src/fern/webapps/client.py#L98-L170">post_asset_script</a>(...) -> AssetScript</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a script to a mobile or web application asset. Returns 409 status if the asset is of any other type..
</dd>
</dl>
</dd>
</dl>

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

client.webapps.post_asset_script(
    asset_uid="assetUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**request:** `AssetScript` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webapps.<a href="src/fern/webapps/client.py#L172-L224">get_asset_credentials</a>(...) -> ArrayOfAssetCredentials</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets all credentials owned by web application asset. Returns 409 status if the asset is not of this type.
</dd>
</dl>
</dd>
</dl>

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

client.webapps.get_asset_credentials(
    asset_uid="assetUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetAssetCredentialsRequestSort]` — Optional property to sort results by.
    
</dd>
</dl>

<dl>
<dd>

**sort_dir:** `typing.Optional[GetAssetCredentialsRequestSortDir]` — Direction of sort-order for items in the response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webapps.<a href="src/fern/webapps/client.py#L226-L257">get_web_apps</a>(...) -> ArrayOfWebApps</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a list of active webapps with all their HTTPing settings, scope rules, session handling scripts, SRT credentials and credential user UIDs for the given listing. Used to generate input for TarantulaBurp and TarantulaBurpValidator plugins.
</dd>
</dl>
</dd>
</dl>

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

client.webapps.get_web_apps(
    listing_uid="listingUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**listing_uid:** `ListingUid` — Unique identifier for an listing.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webapps.<a href="src/fern/webapps/client.py#L259-L288">get_web_app</a>(...) -> WebApp</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a webapp with all assigned HTTPing settings, scope rules, session handling scripts, SRT credentials and credential user UIDs. Used to generate input for TarantulaBurp and TarantulaBurpValidator plugins.
</dd>
</dl>
</dd>
</dl>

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

client.webapps.get_web_app(
    asset_uid="assetUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## mobileapps
<details><summary><code>client.mobileapps.<a href="src/fern/mobileapps/client.py#L51-L82">get_asset_script</a>(...) -> AssetScript</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets an asset script.
</dd>
</dl>
</dd>
</dl>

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

client.mobileapps.get_asset_script(
    script_uid="scriptUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**script_uid:** `Uid` — Unique identifier for an asset script.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mobileapps.<a href="src/fern/mobileapps/client.py#L84-L112">delete_asset_script</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a script from a asset.
</dd>
</dl>
</dd>
</dl>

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

client.mobileapps.delete_asset_script(
    script_uid="scriptUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**script_uid:** `Uid` — Unique identifier for an asset script.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mobileapps.<a href="src/fern/mobileapps/client.py#L114-L175">patch_asset_script</a>(...) -> UserRoleScript</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Patch the properties of an asset script.
</dd>
</dl>
</dd>
</dl>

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

client.mobileapps.patch_asset_script(
    script_uid="scriptUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**script_uid:** `Uid` — Unique identifier for an asset script.
    
</dd>
</dl>

<dl>
<dd>

**request:** `UserRoleScriptUpdate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mobileapps.<a href="src/fern/mobileapps/client.py#L177-L208">get_asset_script_data</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the script data for an asset script.
</dd>
</dl>
</dd>
</dl>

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

client.mobileapps.get_asset_script_data(
    script_uid="scriptUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**script_uid:** `Uid` — Unique identifier for an asset script.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mobileapps.<a href="src/fern/mobileapps/client.py#L210-L269">put_application_binary</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upsert an application binary file or the Url to the binary in the app store.
</dd>
</dl>
</dd>
</dl>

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

client.mobileapps.put_application_binary(
    asset_uid="assetUid",
    version_="version",
    if_match="If-Match",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**version:** `str` — The version of an application.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` 

Used to prevent the lost-update problem. The operation will only
continue if the ETag of the resource matches the supplied value;
other was a 412 status will be returned. Provide a returned
ETag value or * to force the operation.
    
</dd>
</dl>

<dl>
<dd>

**request:** `ApplicationBinary` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mobileapps.<a href="src/fern/mobileapps/client.py#L271-L305">delete_application_binary</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete an application binary.
</dd>
</dl>
</dd>
</dl>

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

client.mobileapps.delete_application_binary(
    asset_uid="assetUid",
    version="version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**version:** `str` — The version of an application.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mobileapps.<a href="src/fern/mobileapps/client.py#L307-L369">get_user_roles</a>(...) -> ArrayOfUserRoles</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a paginated list of all user roles for a mobile or web application. Returns a 409 status code if the asset is not one of these expected types.
</dd>
</dl>
</dd>
</dl>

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

client.mobileapps.get_user_roles(
    asset_uid="assetUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetUserRolesRequestSort]` — Optional property to sort results by.
    
</dd>
</dl>

<dl>
<dd>

**sort_dir:** `typing.Optional[GetUserRolesRequestSortDir]` — Direction of sort-order for items in the response.
    
</dd>
</dl>

<dl>
<dd>

**scannable:** `typing.Optional[bool]` — Constrains the response to include users roles with a matching value for the scannable property.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mobileapps.<a href="src/fern/mobileapps/client.py#L371-L453">post_user_role</a>(...) -> typing.Optional[UserRole]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a user role to a mobile or web application asset. Returns a 409 status code if the asset is not one of these expected types.
</dd>
</dl>
</dd>
</dl>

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

client.mobileapps.post_user_role(
    asset_uid="assetUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**request:** `UserRole` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mobileapps.<a href="src/fern/mobileapps/client.py#L455-L484">get_user_role</a>(...) -> UserRole</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves the properties of the supplied user role.
</dd>
</dl>
</dd>
</dl>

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

client.mobileapps.get_user_role(
    user_role_uid="userRoleUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_role_uid:** `Uid` — Unique identifier for an asset user role.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mobileapps.<a href="src/fern/mobileapps/client.py#L486-L514">delete_user_role</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a user role from a mobile or web application asset. Will return a 409 status code if the type is not one of these expected types.
</dd>
</dl>
</dd>
</dl>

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

client.mobileapps.delete_user_role(
    user_role_uid="userRoleUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_role_uid:** `Uid` — Unique identifier for an asset user role.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mobileapps.<a href="src/fern/mobileapps/client.py#L516-L598">patch_user_role</a>(...) -> UserRole</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Patch properties of a user role for a mobile or web application asset. Will return a 409 status code if the type is not one of these expected types.
</dd>
</dl>
</dd>
</dl>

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

client.mobileapps.patch_user_role(
    user_role_uid="userRoleUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_role_uid:** `Uid` — Unique identifier for an asset user role.
    
</dd>
</dl>

<dl>
<dd>

**request:** `UserRole` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mobileapps.<a href="src/fern/mobileapps/client.py#L600-L667">patch_user_role_script</a>(...) -> UserRoleScript</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Patch properties of a script that's been assigned to user role for a mobile or web application asset.
</dd>
</dl>
</dd>
</dl>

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

client.mobileapps.patch_user_role_script(
    user_role_uid="userRoleUid",
    script_uid="scriptUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_role_uid:** `Uid` — Unique identifier for an asset user role.
    
</dd>
</dl>

<dl>
<dd>

**script_uid:** `Uid` — Unique identifier for an asset script.
    
</dd>
</dl>

<dl>
<dd>

**request:** `UserRoleScriptUpdate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mobileapps.<a href="src/fern/mobileapps/client.py#L669-L731">get_user_role_credentials</a>(...) -> ArrayOfUserRoleCredentials</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the paginated credentials owned by the user role.
</dd>
</dl>
</dd>
</dl>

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

client.mobileapps.get_user_role_credentials(
    user_role_uid="userRoleUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_role_uid:** `Uid` — Unique identifier for an asset user role.
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetUserRoleCredentialsRequestSort]` — Optional property to sort results by.
    
</dd>
</dl>

<dl>
<dd>

**sort_dir:** `typing.Optional[GetUserRoleCredentialsRequestSortDir]` — Direction of sort-order for items in the response.
    
</dd>
</dl>

<dl>
<dd>

**user_uid:** `typing.Optional[UserUid]` — Restricts the credentials to only those available to the user. This query parameter is ignored if the user is a researcher.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mobileapps.<a href="src/fern/mobileapps/client.py#L733-L777">post_user_role_credential</a>(...) -> SingleOrMultiUserRoleCredential</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Add a credential to a user role. Returns 409 Conflict if the credentials do not match the structure of previously created credentials.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, UserRoleCredential, CheckerStatus, CredentialSharing
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.mobileapps.post_user_role_credential(
    user_role_uid="userRoleUid",
    request=UserRoleCredential(
        credential_data="TXkgdm9pY2UgaXMgbXkgcGFzc3dvcmQu",
        status=CheckerStatus.UNCHECKED,
        sharing=CredentialSharing.ONE,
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

**user_role_uid:** `Uid` — Unique identifier for an asset user role.
    
</dd>
</dl>

<dl>
<dd>

**request:** `SingleOrMultiUserRoleCredential` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mobileapps.<a href="src/fern/mobileapps/client.py#L779-L818">delete_user_role_credentials</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete every credential belonging to the user role.
</dd>
</dl>
</dd>
</dl>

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

client.mobileapps.delete_user_role_credentials(
    user_role_uid="userRoleUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**user_role_uid:** `Uid` — Unique identifier for an asset user role.
    
</dd>
</dl>

<dl>
<dd>

**credential_uid_array:** `typing.Optional[typing.Union[CredentialUid, typing.Sequence[CredentialUid]]]` — Unique identifier for a credential. If not supplied the request will apply to all credentials the user is authorized to access.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mobileapps.<a href="src/fern/mobileapps/client.py#L820-L864">patch_user_role_credentials</a>(...) -> ArrayOfUserRoleCredentials</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the properties of multlipe user role credentials. Returns 409 Conflict when the credential format does not match existing credentials.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, UserRoleCredentialUpdateMultiItem
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.mobileapps.patch_user_role_credentials(
    user_role_uid="userRoleUid",
    request=[
        UserRoleCredentialUpdateMultiItem(
            uid="uid",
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

**user_role_uid:** `Uid` — Unique identifier for an asset user role.
    
</dd>
</dl>

<dl>
<dd>

**request:** `MultiUserRoleCredentialUpdate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mobileapps.<a href="src/fern/mobileapps/client.py#L866-L896">delete_user_role_credential</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a user role credentialt.
</dd>
</dl>
</dd>
</dl>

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

client.mobileapps.delete_user_role_credential(
    credential_uid="credentialUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**credential_uid:** `Uid` — Unique identifier for an asset credential.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.mobileapps.<a href="src/fern/mobileapps/client.py#L898-L946">assign_user_role_credentials_to_user</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Assign user role credentials to a user for mobile application or web application assets in a listing.
</dd>
</dl>
</dd>
</dl>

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

client.mobileapps.assign_user_role_credentials_to_user(
    organization_uid="organizationUid",
    listing_uid="listingUid",
    user_uid="userUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**organization_uid:** `OrganizationUid` — Unique identifier for an organization.
    
</dd>
</dl>

<dl>
<dd>

**listing_uid:** `ListingUid` — Unique identifier for a listing.
    
</dd>
</dl>

<dl>
<dd>

**user_uid:** `UserUid` — Unique identifier for a user.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Hosts
<details><summary><code>client.hosts.<a href="src/fern/hosts/client.py#L44-L173">put_host_port</a>(...) -> typing.Optional[Port]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Upsert a port to a host asset. Will return 409 status if the asset is not a single host (i.e. a CIDR).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, PortProtocol, Scope, PortObservedState
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.hosts.put_host_port(
    asset_uid="assetUid",
    port_number=1,
    port_protocol=PortProtocol.TCP,
    if_match="If-Match",
    scope=Scope.IN,
    observed_state=PortObservedState.OPEN,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**port_number:** `PortNumber` — Port number.
    
</dd>
</dl>

<dl>
<dd>

**port_protocol:** `PortProtocol` — Port protocol.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` 

Used to prevent the lost-update problem. The operation will only
continue if the ETag of the resource matches the supplied value;
other was a 412 status will be returned. Provide a returned
ETag value or * to force the operation.
    
</dd>
</dl>

<dl>
<dd>

**request:** `Port` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hosts.<a href="src/fern/hosts/client.py#L175-L220">delete_host_port</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a port from a host asset. Will return 409 status if the asset is not a single host (i.e. a CIDR).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, PortProtocol
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.hosts.delete_host_port(
    asset_uid="assetUid",
    port_number=1,
    port_protocol=PortProtocol.TCP,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**port_number:** `PortNumber` — Port number.
    
</dd>
</dl>

<dl>
<dd>

**port_protocol:** `PortProtocol` — Port protocol.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hosts.<a href="src/fern/hosts/client.py#L222-L293">patch_host_port</a>(...) -> Port</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update properties of a port belonging a single-IP host asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, PortProtocol
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.hosts.patch_host_port(
    asset_uid="assetUid",
    port_number=1,
    port_protocol=PortProtocol.TCP,
    if_match="If-Match",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**port_number:** `PortNumber` — Port number.
    
</dd>
</dl>

<dl>
<dd>

**port_protocol:** `PortProtocol` — Port protocol.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` 

Used to prevent the lost-update problem. The operation will only
continue if the ETag of the resource matches the supplied value;
other was a 412 status will be returned. Provide a returned
ETag value or * to force the operation.
    
</dd>
</dl>

<dl>
<dd>

**scope:** `typing.Optional[Scope]` 
    
</dd>
</dl>

<dl>
<dd>

**service:** `typing.Optional[str]` — Name of service running on port. Will use the [Service Name and Transport Protocol Port Number Registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml) for well-known ports.
    
</dd>
</dl>

<dl>
<dd>

**observed_state:** `typing.Optional[PortObservedState]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hosts.<a href="src/fern/hosts/client.py#L295-L347">get_scope_rules</a>(...) -> ArrayOfScopeRules</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a list of all scope rules for a host or web application asset.
</dd>
</dl>
</dd>
</dl>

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

client.hosts.get_scope_rules(
    asset_uid="assetUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetScopeRulesRequestSort]` — Optional property to sort results by.
    
</dd>
</dl>

<dl>
<dd>

**sort_dir:** `typing.Optional[GetScopeRulesRequestSortDir]` — Direction of sort-order for items in the response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hosts.<a href="src/fern/hosts/client.py#L349-L424">post_scope_rule</a>(...) -> ScopeRule</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a scope rule to a web application or host asset. Returns a 409 status code if the asset is not one of these expected types.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ScopeRuleInclusion, ScopeRuleApplicability
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.hosts.post_scope_rule(
    asset_uid="assetUid",
    rule="rule",
    scope=ScopeRuleInclusion.IN,
    applies_to=ScopeRuleApplicability.SCANNERS,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_uid:** `AssetUid` — Unique identifier for an asset.
    
</dd>
</dl>

<dl>
<dd>

**request:** `ScopeRule` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hosts.<a href="src/fern/hosts/client.py#L426-L457">get_scope_rule</a>(...) -> ScopeRule</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a scope rule.
</dd>
</dl>
</dd>
</dl>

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

client.hosts.get_scope_rule(
    scope_rule_uid="scopeRuleUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**scope_rule_uid:** `Uid` — Unique identifier for a scope rule.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hosts.<a href="src/fern/hosts/client.py#L459-L489">delete_scope_rule</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a scope rule from a host or web application asset. Will return a 409 status code if the type is not one of these expected types.
</dd>
</dl>
</dd>
</dl>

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

client.hosts.delete_scope_rule(
    scope_rule_uid="scopeRuleUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**scope_rule_uid:** `Uid` — Unique identifier for a scope rule.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.hosts.<a href="src/fern/hosts/client.py#L491-L537">patch_scope_rule</a>(...) -> ScopeRule</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Patch properties of a scope rule for a host asset with CIDRs or web application asset. Will return a 409 status code if the type is not one of these expected types.
</dd>
</dl>
</dd>
</dl>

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

client.hosts.patch_scope_rule(
    scope_rule_uid="scopeRuleUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**scope_rule_uid:** `Uid` — Unique identifier for a scope rule.
    
</dd>
</dl>

<dl>
<dd>

**rule:** `typing.Optional[str]` — A textual definition of the scope rule. Format will vary by assetType.
    
</dd>
</dl>

<dl>
<dd>

**scope:** `typing.Optional[ScopeRuleInclusion]` 
    
</dd>
</dl>

<dl>
<dd>

**applies_to:** `typing.Optional[ScopeRuleApplicability]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## credentials
<details><summary><code>client.credentials.<a href="src/fern/credentials/client.py#L34-L88">patch_user_role_credential</a>(...) -> UserRoleCredential</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Patch the properties of a user-role credential. Returns 409 Conflict if the credentials do not match the structure of previously created credentials.
</dd>
</dl>
</dd>
</dl>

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

client.credentials.patch_user_role_credential(
    credential_uid="credentialUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**credential_uid:** `Uid` — Unique identifier for an asset credential.
    
</dd>
</dl>

<dl>
<dd>

**request:** `UserRoleCredentialUpdate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.credentials.<a href="src/fern/credentials/client.py#L90-L126">put_user_role_credential_user</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Assign a user to a user-role credential. Credentials with sharing of "one" will return a 409 status code when a request is received to add further users. Credentials with sharing of "all" will return a 409 status code on any request to add users. There is not limit to the number of users that may be added for sharing of "many".
</dd>
</dl>
</dd>
</dl>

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

client.credentials.put_user_role_credential_user(
    credential_uid="credentialUid",
    user_uid="userUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**credential_uid:** `Uid` — Unique identifier for an asset credential.
    
</dd>
</dl>

<dl>
<dd>

**user_uid:** `str` — Unique identifier for a user.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.credentials.<a href="src/fern/credentials/client.py#L128-L164">delete_user_role_credential_user</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove a user from a user-role credential.
</dd>
</dl>
</dd>
</dl>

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

client.credentials.delete_user_role_credential_user(
    credential_uid="credentialUid",
    user_uid="userUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**credential_uid:** `Uid` — Unique identifier for an asset credential.
    
</dd>
</dl>

<dl>
<dd>

**user_uid:** `str` — Unique identifier for a user.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## asset-relationships
<details><summary><code>client.asset_relationships.<a href="src/fern/asset_relationships/client.py#L31-L74">post_asset_relationship</a>(...) -> SingleAssetRelationship</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a relationship between two assets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SingleAssetRelationship_DiscoveredBy, DiscoveredByRelationshipAssetScanner
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.asset_relationships.post_asset_relationship(
    request=SingleAssetRelationship_DiscoveredBy(
        source_asset_uid="sourceAssetUid",
        target_asset_uid="targetAssetUid",
        starts_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        asset_scanner=DiscoveredByRelationshipAssetScanner.BURP,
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

**request:** `SingleAssetRelationship` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_relationships.<a href="src/fern/asset_relationships/client.py#L76-L106">delete_asset_relationship</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a relationship between a two assets.
</dd>
</dl>
</dd>
</dl>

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

client.asset_relationships.delete_asset_relationship(
    asset_relationship_uid="assetRelationshipUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_relationship_uid:** `Uid` — Unique identifier for a relationship between assets.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_relationships.<a href="src/fern/asset_relationships/client.py#L108-L164">patch_asset_relationship</a>(...) -> SingleAssetRelationship</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a relationship between a two assets.
</dd>
</dl>
</dd>
</dl>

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

client.asset_relationships.patch_asset_relationship(
    asset_relationship_uid="assetRelationshipUid",
    if_match="If-Match",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_relationship_uid:** `Uid` — Unique identifier for a relationship between assets.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` 

Used to prevent the lost-update problem. The operation will only
continue if the ETag of the resource matches the supplied value;
other was a 412 status will be returned. Provide a returned
ETag value or * to force the operation.
    
</dd>
</dl>

<dl>
<dd>

**request:** `AssetRelationshipUpdate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ExternalRelationships
<details><summary><code>client.external_relationships.<a href="src/fern/external_relationships/client.py#L37-L131">post_external_relationship</a>(...) -> ExternalRelationship</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a relationship between asset in AssetService and an external service.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ExternalRelationshipType, ExternalRelationshipTargetService
from fern.environment import FernApiEnvironment
import datetime

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.external_relationships.post_external_relationship(
    type=ExternalRelationshipType.DISCOVERED_BY,
    source_asset_uid="sourceAssetUid",
    target_uid="targetUid",
    target_service=ExternalRelationshipTargetService.ASSET_DISCOVERY,
    starts_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `ExternalRelationship` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.external_relationships.<a href="src/fern/external_relationships/client.py#L133-L165">delete_external_relationship</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a relationship between a two assets.
</dd>
</dl>
</dd>
</dl>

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

client.external_relationships.delete_external_relationship(
    asset_relationship_uid="assetRelationshipUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_relationship_uid:** `Uid` — Unique identifier for a relationship between assets.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.external_relationships.<a href="src/fern/external_relationships/client.py#L167-L211">patch_external_relationship</a>(...) -> ExternalRelationship</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a relationship between a two assets.
</dd>
</dl>
</dd>
</dl>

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

client.external_relationships.patch_external_relationship(
    asset_relationship_uid="assetRelationshipUid",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_relationship_uid:** `Uid` — Unique identifier for a relationship between assets.
    
</dd>
</dl>

<dl>
<dd>

**request:** `AssetRelationshipUpdate` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

