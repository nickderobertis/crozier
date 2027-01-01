

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.array_of_assets import ArrayOfAssets
from ..types.asset_criticality import AssetCriticality
from ..types.asset_lifecycle_state import AssetLifecycleState
from ..types.asset_relationship_type import AssetRelationshipType
from ..types.asset_stat import AssetStat
from ..types.asset_type import AssetType
from ..types.asset_uid import AssetUid
from ..types.cloud_platform import CloudPlatform
from ..types.criticality_update_count import CriticalityUpdateCount
from ..types.discovered_assets_page import DiscoveredAssetsPage
from ..types.error_code import ErrorCode
from ..types.gateway_id import GatewayId
from ..types.host_type import HostType
from ..types.ip_range import IpRange
from ..types.lifecycle_update_count import LifecycleUpdateCount
from ..types.listing_uid import ListingUid
from ..types.organization_uid import OrganizationUid
from ..types.port import Port
from ..types.port_number import PortNumber
from ..types.port_protocol import PortProtocol
from ..types.scope import Scope
from ..types.seed_uid import SeedUid
from ..types.single_asset import SingleAsset
from ..types.single_or_multi_asset import SingleOrMultiAsset
from ..types.uid import Uid
from ..types.user_uid import UserUid
from ..types.whois import Whois
from ..types.whois_response import WhoisResponse
from .raw_client import AsyncRawAssetsClient, RawAssetsClient
from .types.get_assets_request_lifecycle_state_item import GetAssetsRequestLifecycleStateItem
from .types.get_assets_request_omit_fields_item import GetAssetsRequestOmitFieldsItem
from .types.get_assets_request_origin import GetAssetsRequestOrigin
from .types.get_assets_request_sort import GetAssetsRequestSort
from .types.get_assets_request_sort_dir import GetAssetsRequestSortDir
from .types.get_discovered_asset_summaries_request_sort import GetDiscoveredAssetSummariesRequestSort
from .types.get_discovered_asset_summaries_request_sort_dir import GetDiscoveredAssetSummariesRequestSortDir


OMIT = typing.cast(typing.Any, ...)


class AssetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAssetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAssetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAssetsClient
        """
        return self._raw_client

    def post_asset_bulk(
        self, *, request: SingleOrMultiAsset, request_options: typing.Optional[RequestOptions] = None
    ) -> SingleOrMultiAsset:
        """
        Creates Assets in my Synack org. Note: In the Body, choose the Object pull down that corresponds to the asset type you want to add; Object 1 for Cloud, Object 2 for Hosts, Object 3 for Mobile, Object 4 for Networks, Object 5 for Web. For example; to add more than 1 Host IP address, choose Option 2, then specify multiple IP ranges with /32 CIDRs (adding a new Item for each).

        Parameters
        ----------
        request : SingleOrMultiAsset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SingleOrMultiAsset
            A single asset or an array of assets.

        Examples
        --------
        from fern import AssetOrigin, FernApi, SingleAsset_Cloudaccount

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assets.post_asset_bulk(
            request=SingleAsset_Cloudaccount(
                organization_uid="organizationUid",
                origin=AssetOrigin.PROVIDED,
            ),
        )
        """
        _response = self._raw_client.post_asset_bulk(request=request, request_options=request_options)
        return _response.data

    def bulk_update_asset_lifecycle_state(
        self,
        *,
        organization_uid: OrganizationUid,
        lifecycle_state: AssetLifecycleState,
        asset_uids: typing.Optional[typing.Sequence[AssetUid]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LifecycleUpdateCount:
        """
        Bulk updates the asset life cycle property. Checks the validity of assets and returns 409 Conflict if rules are violated.

        Parameters
        ----------
        organization_uid : OrganizationUid

        lifecycle_state : AssetLifecycleState

        asset_uids : typing.Optional[typing.Sequence[AssetUid]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LifecycleUpdateCount
            Count of lifecycle states updated.

        Examples
        --------
        from fern import AssetLifecycleState, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assets.bulk_update_asset_lifecycle_state(
            organization_uid="organizationUid",
            lifecycle_state=AssetLifecycleState.CONFIRMED,
        )
        """
        _response = self._raw_client.bulk_update_asset_lifecycle_state(
            organization_uid=organization_uid,
            lifecycle_state=lifecycle_state,
            asset_uids=asset_uids,
            request_options=request_options,
        )
        return _response.data

    def bulk_update_asset_criticality(
        self,
        *,
        organization_uid: OrganizationUid,
        criticality: AssetCriticality,
        asset_uids: typing.Optional[typing.Sequence[AssetUid]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CriticalityUpdateCount:
        """
        Bulk update the criticality of multiple assets.

        Parameters
        ----------
        organization_uid : OrganizationUid

        criticality : AssetCriticality

        asset_uids : typing.Optional[typing.Sequence[AssetUid]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CriticalityUpdateCount
            Count of assets updated.

        Examples
        --------
        from fern import AssetCriticality, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assets.bulk_update_asset_criticality(
            organization_uid="organizationUid",
            criticality=AssetCriticality.HIGH,
        )
        """
        _response = self._raw_client.bulk_update_asset_criticality(
            organization_uid=organization_uid,
            criticality=criticality,
            asset_uids=asset_uids,
            request_options=request_options,
        )
        return _response.data

    def get_assets(
        self,
        *,
        organization_uid: typing.Optional[typing.Union[OrganizationUid, typing.Sequence[OrganizationUid]]] = None,
        listing_uid: typing.Optional[typing.Union[ListingUid, typing.Sequence[ListingUid]]] = None,
        asset_type: typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]] = None,
        host_type: typing.Optional[typing.Union[HostType, typing.Sequence[HostType]]] = None,
        search: typing.Optional[str] = None,
        active: typing.Optional[bool] = None,
        in_production: typing.Optional[bool] = None,
        max_host_discovery_age_mins: typing.Optional[int] = None,
        scope: typing.Optional[typing.Union[Scope, typing.Sequence[Scope]]] = None,
        cloud_platform: typing.Optional[typing.Union[CloudPlatform, typing.Sequence[CloudPlatform]]] = None,
        location: typing.Optional[str] = None,
        error_code: typing.Optional[typing.Union[ErrorCode, typing.Sequence[ErrorCode]]] = None,
        port_number: typing.Optional[typing.Union[PortNumber, typing.Sequence[PortNumber]]] = None,
        max_open_ports: typing.Optional[int] = None,
        has_network: typing.Optional[bool] = None,
        network_uid: typing.Optional[typing.Union[Uid, typing.Sequence[Uid]]] = None,
        gateway_id: typing.Optional[typing.Union[GatewayId, typing.Sequence[GatewayId]]] = None,
        earliest_created_at: typing.Optional[dt.datetime] = None,
        latest_created_at: typing.Optional[dt.datetime] = None,
        user_uid: typing.Optional[UserUid] = None,
        relationship_target_asset_uid: typing.Optional[AssetUid] = None,
        relationship_type: typing.Optional[AssetRelationshipType] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        sort: typing.Optional[GetAssetsRequestSort] = None,
        sort_dir: typing.Optional[GetAssetsRequestSortDir] = None,
        origin: typing.Optional[GetAssetsRequestOrigin] = None,
        lifecycle_state: typing.Optional[
            typing.Union[GetAssetsRequestLifecycleStateItem, typing.Sequence[GetAssetsRequestLifecycleStateItem]]
        ] = None,
        omit_fields: typing.Optional[
            typing.Union[GetAssetsRequestOmitFieldsItem, typing.Sequence[GetAssetsRequestOmitFieldsItem]]
        ] = None,
        ip_ranges: typing.Optional[typing.Union[IpRange, typing.Sequence[IpRange]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArrayOfAssets:
        """
        Retrieve the list of assets for one or more organizations, considering filtering and pagination query parameters. When an organization-level OAuth2 scope is provided, the results will be restricted to those organizations the user is authorized for. Similarly, if a listing- level OAuth2 scope is provided, the results will be restricted to those listings the user is authorized for.
        Additional query parameters generally restrict the resulting set of assets according to AND semantics.
        Use of organizationUid and listingUid query parameters will further restrict the results.
        If neither are specified, the returned assets are the set of assets the user is allowed to access with organization OR listing specific privileges.
        If listing UIDs are supplied without organization UIDs, then only the assets assigned to those listings (which the user is authorized for) will be returned. Conversely, if organization UIDs are supplied without listing UIDs, then only the assets owned by those organizations (which the the user is authorized for) will be returned.
        Should both organization UIDs and listing UIDs be supplied, then the set of assets returned is restricted to assets assigned to any of the supplied listings, AND owned by any of the supplied organizations, further restricted to only those the user is authorized to access.
        Researcher users are restricted to only viewing credentials of in scope assets for listings to which they have been assigned.

        Parameters
        ----------
        organization_uid : typing.Optional[typing.Union[OrganizationUid, typing.Sequence[OrganizationUid]]]
            Unique identifier for an organization. If not supplied the request will apply to all organizations the user is authorized to access.

        listing_uid : typing.Optional[typing.Union[ListingUid, typing.Sequence[ListingUid]]]
            Unique identifier for an listing. If not supplied the request will apply to all listings the user is authorized to access.

        asset_type : typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]]
            Restrict the returned asset summaries to only assets of the specified type.

        host_type : typing.Optional[typing.Union[HostType, typing.Sequence[HostType]]]
            Restrict the returned asset summaries to only the types of host assets requested when assetType also includes host.

        search : typing.Optional[str]
            Optional query parameter for a search string that will be used to match within the label or location properties of assets. If this query parameter is provided, any location query parameter will be ignored.

        active : typing.Optional[bool]
            Optional parameter that determines whether the response includes assets regardless of active state (the default, if this query parameter is not provided); active assets only if true; or inactive assets only if false.

        in_production : typing.Optional[bool]
            Optional query parameter that determines whether production or non-production assets will be included in the response.

        max_host_discovery_age_mins : typing.Optional[int]
            Optional query parameter to get host assets which are discovered by cloudEnumeration scanner shifted by maxHostDiscoveryAgeMins. Assets which are added via boss or discovered by other type of scanners will be included in response. E.g. CloudEnumeration hosts are valid for 1 hour from each time they are discovered, maxHostDiscoveryAgeMins=0 means that if the end time of the relationship has passed, the asset will not be returned - maxHostDiscoveryAgeMins=60 however, would return assets that were still valid 60 minutes ago

        scope : typing.Optional[typing.Union[Scope, typing.Sequence[Scope]]]
            Restrict the returned assets to only assets associated to listings by the specified scopes.

        cloud_platform : typing.Optional[typing.Union[CloudPlatform, typing.Sequence[CloudPlatform]]]
            Restrict the returned assets to only assets enumerated from a particular cloud platform.

        location : typing.Optional[str]
            Prefix search of the derived location property.

        error_code : typing.Optional[typing.Union[ErrorCode, typing.Sequence[ErrorCode]]]
            Filter assets to only include assets with matching error codes.

        port_number : typing.Optional[typing.Union[PortNumber, typing.Sequence[PortNumber]]]
            Filter assets to only include hosts with open ports matching the port number.

        max_open_ports : typing.Optional[int]
            Max open ports from a single IP address.

        has_network : typing.Optional[bool]
            Filter assets to include/exclude those with networks.
            Deprecating.

        network_uid : typing.Optional[typing.Union[Uid, typing.Sequence[Uid]]]
            Unique identifier for a network.
            If not supplied the request will apply to all networks the user is authorized to access.
            Deprecating.

        gateway_id : typing.Optional[typing.Union[GatewayId, typing.Sequence[GatewayId]]]
            Unique gateway id.
            If not supplied the request will apply to all gateways.

        earliest_created_at : typing.Optional[dt.datetime]
            Filter assets with a createdAt date greater or equal to this value

        latest_created_at : typing.Optional[dt.datetime]
            Filter assets with a createdAt date less than or equal to this value

        user_uid : typing.Optional[UserUid]
            Restricts the credentials to only those available to the user. This query parameter is ignored if the user is a researcher.

        relationship_target_asset_uid : typing.Optional[AssetUid]
            Filter assets which have a relationship with targetAssetUid equal to this value.

        relationship_type : typing.Optional[AssetRelationshipType]
            Filter assets which have a relationship of this type.

        per_page : typing.Optional[int]
            Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.

        page : typing.Optional[int]
            Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.

        sort : typing.Optional[GetAssetsRequestSort]
            Optional property to sort results by.

        sort_dir : typing.Optional[GetAssetsRequestSortDir]
            Direction of sort-order for items in the response.

        origin : typing.Optional[GetAssetsRequestOrigin]
            Optional property to filter results by human created or system discovered assets.

        lifecycle_state : typing.Optional[typing.Union[GetAssetsRequestLifecycleStateItem, typing.Sequence[GetAssetsRequestLifecycleStateItem]]]
            Optional property to filter results by asset lifecycle state. When not supplied, all assets except `archived` will be returned.

        omit_fields : typing.Optional[typing.Union[GetAssetsRequestOmitFieldsItem, typing.Sequence[GetAssetsRequestOmitFieldsItem]]]
            Fields to omit from response.

        ip_ranges : typing.Optional[typing.Union[IpRange, typing.Sequence[IpRange]]]
            Restrict the returned asset summaries to only assets of the specified ip ranges.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArrayOfAssets
            Paginated assets.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assets.get_assets()
        """
        _response = self._raw_client.get_assets(
            organization_uid=organization_uid,
            listing_uid=listing_uid,
            asset_type=asset_type,
            host_type=host_type,
            search=search,
            active=active,
            in_production=in_production,
            max_host_discovery_age_mins=max_host_discovery_age_mins,
            scope=scope,
            cloud_platform=cloud_platform,
            location=location,
            error_code=error_code,
            port_number=port_number,
            max_open_ports=max_open_ports,
            has_network=has_network,
            network_uid=network_uid,
            gateway_id=gateway_id,
            earliest_created_at=earliest_created_at,
            latest_created_at=latest_created_at,
            user_uid=user_uid,
            relationship_target_asset_uid=relationship_target_asset_uid,
            relationship_type=relationship_type,
            per_page=per_page,
            page=page,
            sort=sort,
            sort_dir=sort_dir,
            origin=origin,
            lifecycle_state=lifecycle_state,
            omit_fields=omit_fields,
            ip_ranges=ip_ranges,
            request_options=request_options,
        )
        return _response.data

    def post_asset(
        self, *, request: SingleOrMultiAsset, request_options: typing.Optional[RequestOptions] = None
    ) -> SingleOrMultiAsset:
        """
        Creates an asset in my Synack org. In the Body, choose the Object pull down that corresponds to the asset type you want to add; Object 1 for Cloud, Object 2 for Host, Object 3 for Mobile, Object 4 for Network, Object 5 for Web

        Parameters
        ----------
        request : SingleOrMultiAsset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SingleOrMultiAsset
            A single asset or an array of assets.

        Examples
        --------
        from fern import AssetOrigin, FernApi, SingleAsset_Cloudaccount

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assets.post_asset(
            request=SingleAsset_Cloudaccount(
                organization_uid="organizationUid",
                origin=AssetOrigin.PROVIDED,
            ),
        )
        """
        _response = self._raw_client.post_asset(request=request, request_options=request_options)
        return _response.data

    def get_whois(
        self, asset_uid: AssetUid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WhoisResponse:
        """
        Retrieves the WHOIS data for a single asset.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WhoisResponse
            The whois data of the requested asset.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assets.get_whois(
            asset_uid="assetUid",
        )
        """
        _response = self._raw_client.get_whois(asset_uid, request_options=request_options)
        return _response.data

    def put_whois(
        self,
        asset_uid: AssetUid,
        *,
        whois: typing.Optional[Whois] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WhoisResponse:
        """
        Adds the WHOIS data to a single asset.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        whois : typing.Optional[Whois]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WhoisResponse
            The whois data of the requested asset.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assets.put_whois(
            asset_uid="assetUid",
        )
        """
        _response = self._raw_client.put_whois(asset_uid, whois=whois, request_options=request_options)
        return _response.data

    def get_asset(
        self,
        asset_uid: AssetUid,
        *,
        user_uid: typing.Optional[UserUid] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SingleAsset:
        """
        Retrieves a single asset. If the user is a researcher, only the credentials they are authorized to access will be returned. If the asset is of cloud account type, only a user with asset_scan_gr scope can access its credential data.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        user_uid : typing.Optional[UserUid]
            Restricts the credentials to only those available to the user. This query parameter is ignored if the user is a researcher.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SingleAsset
            The current state of the requested asset.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assets.get_asset(
            asset_uid="assetUid",
        )
        """
        _response = self._raw_client.get_asset(asset_uid, user_uid=user_uid, request_options=request_options)
        return _response.data

    def delete_asset(self, asset_uid: AssetUid, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes an asset. This is intended to be a privileged operation. Regular use should be to mark the asset as inactive. Any relationships that involve the deleted asset will be also be deleted, as will any association to listings.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assets.delete_asset(
            asset_uid="assetUid",
        )
        """
        _response = self._raw_client.delete_asset(asset_uid, request_options=request_options)
        return _response.data

    def patch_asset(
        self, asset_uid: AssetUid, *, request: SingleAsset, request_options: typing.Optional[RequestOptions] = None
    ) -> SingleAsset:
        """
        Patches the properties of a single asset.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        request : SingleAsset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SingleAsset
            The current state of the requested asset.

        Examples
        --------
        from fern import AssetOrigin, FernApi, SingleAsset_Cloudaccount

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assets.patch_asset(
            asset_uid="assetUid",
            request=SingleAsset_Cloudaccount(
                organization_uid="organizationUid",
                origin=AssetOrigin.PROVIDED,
            ),
        )
        """
        _response = self._raw_client.patch_asset(asset_uid, request=request, request_options=request_options)
        return _response.data

    def get_related_assets(
        self,
        asset_uid: AssetUid,
        *,
        asset_type: typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SingleOrMultiAsset:
        """
        Returns all assets that share a relationship with the matched Asset UID.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        asset_type : typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]]
            Restrict the returned asset summaries to only assets of the specified type.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SingleOrMultiAsset
            A single asset or an array of assets.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assets.get_related_assets(
            asset_uid="assetUid",
        )
        """
        _response = self._raw_client.get_related_assets(
            asset_uid, asset_type=asset_type, request_options=request_options
        )
        return _response.data

    def get_burp_target_scope_for_asset(
        self, asset_uid: AssetUid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Retrieve a Burp target scope file, if the asset is a webapp.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            JSON Target Scope file for Burp.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assets.get_burp_target_scope_for_asset(
            asset_uid="assetUid",
        )
        """
        _response = self._raw_client.get_burp_target_scope_for_asset(asset_uid, request_options=request_options)
        return _response.data

    def get_host_port(
        self,
        asset_uid: AssetUid,
        port_number: PortNumber,
        port_protocol: PortProtocol,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Port:
        """
        Retrieve a port for a host asset.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        port_number : PortNumber
            Port number.

        port_protocol : PortProtocol
            Port protocol.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Port
            The current state of a host port.

        Examples
        --------
        from fern import FernApi, PortProtocol

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assets.get_host_port(
            asset_uid="assetUid",
            port_number=1,
            port_protocol=PortProtocol.TCP,
        )
        """
        _response = self._raw_client.get_host_port(
            asset_uid, port_number, port_protocol, request_options=request_options
        )
        return _response.data

    def get_asset_stats(
        self,
        *,
        organization_uid: OrganizationUid,
        listing_uid: typing.Optional[typing.Union[ListingUid, typing.Sequence[ListingUid]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssetStat:
        """
        Returns active assets under test (in scope for a listing) and total active assets for the supplied organization and listings.

        Parameters
        ----------
        organization_uid : OrganizationUid
            Unique identifier for an organization. If not supplied the request will apply to all organizations the user is authorized to access.

        listing_uid : typing.Optional[typing.Union[ListingUid, typing.Sequence[ListingUid]]]
            Unique identifier for an listing. If not supplied the request will apply to all listings the user is authorized to access.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetStat
            Response containing a single asset stat.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assets.get_asset_stats(
            organization_uid="organizationUid",
        )
        """
        _response = self._raw_client.get_asset_stats(
            organization_uid=organization_uid, listing_uid=listing_uid, request_options=request_options
        )
        return _response.data

    def get_discovered_asset_summaries(
        self,
        organization_uid: OrganizationUid,
        *,
        listing_uid: typing.Optional[typing.Union[ListingUid, typing.Sequence[ListingUid]]] = None,
        asset_type: typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]] = None,
        host_type: typing.Optional[typing.Union[HostType, typing.Sequence[HostType]]] = None,
        seed_uid: typing.Optional[SeedUid] = None,
        search: typing.Optional[str] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        sort: typing.Optional[GetDiscoveredAssetSummariesRequestSort] = None,
        sort_dir: typing.Optional[GetDiscoveredAssetSummariesRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DiscoveredAssetsPage:
        """
        Retrieve the list summarized properties for discovered assets belonging to  an organization, considering filtering and pagination query parameters.
        Additional query parameters generally restrict the resulting set of assets according to AND semantics.

        Parameters
        ----------
        organization_uid : OrganizationUid
            Unique identifier for an organization.

        listing_uid : typing.Optional[typing.Union[ListingUid, typing.Sequence[ListingUid]]]
            Unique identifier for an listing. If not supplied the request will apply to all listings the user is authorized to access.

        asset_type : typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]]
            Restrict the returned asset summaries to only assets of the specified type.

        host_type : typing.Optional[typing.Union[HostType, typing.Sequence[HostType]]]
            Restrict the returned asset summaries to only the types of host assets requested when assetType also includes host.

        seed_uid : typing.Optional[SeedUid]
            Restrict the returned asset summaries to only those discovered from provided seed identifier.

        search : typing.Optional[str]
            Optional query parameter for a search string that will be used to match within the label or location properties of assets. If this query parameter is provided, any location query parameter will be ignored.

        per_page : typing.Optional[int]
            Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.

        page : typing.Optional[int]
            Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.

        sort : typing.Optional[GetDiscoveredAssetSummariesRequestSort]
            Optional property to sort results by.

        sort_dir : typing.Optional[GetDiscoveredAssetSummariesRequestSortDir]
            Direction of sort-order for items in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DiscoveredAssetsPage
            Paginated discovered asset summaries.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assets.get_discovered_asset_summaries(
            organization_uid="organizationUid",
        )
        """
        _response = self._raw_client.get_discovered_asset_summaries(
            organization_uid,
            listing_uid=listing_uid,
            asset_type=asset_type,
            host_type=host_type,
            seed_uid=seed_uid,
            search=search,
            per_page=per_page,
            page=page,
            sort=sort,
            sort_dir=sort_dir,
            request_options=request_options,
        )
        return _response.data


class AsyncAssetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAssetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAssetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAssetsClient
        """
        return self._raw_client

    async def post_asset_bulk(
        self, *, request: SingleOrMultiAsset, request_options: typing.Optional[RequestOptions] = None
    ) -> SingleOrMultiAsset:
        """
        Creates Assets in my Synack org. Note: In the Body, choose the Object pull down that corresponds to the asset type you want to add; Object 1 for Cloud, Object 2 for Hosts, Object 3 for Mobile, Object 4 for Networks, Object 5 for Web. For example; to add more than 1 Host IP address, choose Option 2, then specify multiple IP ranges with /32 CIDRs (adding a new Item for each).

        Parameters
        ----------
        request : SingleOrMultiAsset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SingleOrMultiAsset
            A single asset or an array of assets.

        Examples
        --------
        import asyncio

        from fern import AssetOrigin, AsyncFernApi, SingleAsset_Cloudaccount

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.post_asset_bulk(
                request=SingleAsset_Cloudaccount(
                    organization_uid="organizationUid",
                    origin=AssetOrigin.PROVIDED,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_asset_bulk(request=request, request_options=request_options)
        return _response.data

    async def bulk_update_asset_lifecycle_state(
        self,
        *,
        organization_uid: OrganizationUid,
        lifecycle_state: AssetLifecycleState,
        asset_uids: typing.Optional[typing.Sequence[AssetUid]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LifecycleUpdateCount:
        """
        Bulk updates the asset life cycle property. Checks the validity of assets and returns 409 Conflict if rules are violated.

        Parameters
        ----------
        organization_uid : OrganizationUid

        lifecycle_state : AssetLifecycleState

        asset_uids : typing.Optional[typing.Sequence[AssetUid]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LifecycleUpdateCount
            Count of lifecycle states updated.

        Examples
        --------
        import asyncio

        from fern import AssetLifecycleState, AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.bulk_update_asset_lifecycle_state(
                organization_uid="organizationUid",
                lifecycle_state=AssetLifecycleState.CONFIRMED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bulk_update_asset_lifecycle_state(
            organization_uid=organization_uid,
            lifecycle_state=lifecycle_state,
            asset_uids=asset_uids,
            request_options=request_options,
        )
        return _response.data

    async def bulk_update_asset_criticality(
        self,
        *,
        organization_uid: OrganizationUid,
        criticality: AssetCriticality,
        asset_uids: typing.Optional[typing.Sequence[AssetUid]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CriticalityUpdateCount:
        """
        Bulk update the criticality of multiple assets.

        Parameters
        ----------
        organization_uid : OrganizationUid

        criticality : AssetCriticality

        asset_uids : typing.Optional[typing.Sequence[AssetUid]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CriticalityUpdateCount
            Count of assets updated.

        Examples
        --------
        import asyncio

        from fern import AssetCriticality, AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.bulk_update_asset_criticality(
                organization_uid="organizationUid",
                criticality=AssetCriticality.HIGH,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bulk_update_asset_criticality(
            organization_uid=organization_uid,
            criticality=criticality,
            asset_uids=asset_uids,
            request_options=request_options,
        )
        return _response.data

    async def get_assets(
        self,
        *,
        organization_uid: typing.Optional[typing.Union[OrganizationUid, typing.Sequence[OrganizationUid]]] = None,
        listing_uid: typing.Optional[typing.Union[ListingUid, typing.Sequence[ListingUid]]] = None,
        asset_type: typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]] = None,
        host_type: typing.Optional[typing.Union[HostType, typing.Sequence[HostType]]] = None,
        search: typing.Optional[str] = None,
        active: typing.Optional[bool] = None,
        in_production: typing.Optional[bool] = None,
        max_host_discovery_age_mins: typing.Optional[int] = None,
        scope: typing.Optional[typing.Union[Scope, typing.Sequence[Scope]]] = None,
        cloud_platform: typing.Optional[typing.Union[CloudPlatform, typing.Sequence[CloudPlatform]]] = None,
        location: typing.Optional[str] = None,
        error_code: typing.Optional[typing.Union[ErrorCode, typing.Sequence[ErrorCode]]] = None,
        port_number: typing.Optional[typing.Union[PortNumber, typing.Sequence[PortNumber]]] = None,
        max_open_ports: typing.Optional[int] = None,
        has_network: typing.Optional[bool] = None,
        network_uid: typing.Optional[typing.Union[Uid, typing.Sequence[Uid]]] = None,
        gateway_id: typing.Optional[typing.Union[GatewayId, typing.Sequence[GatewayId]]] = None,
        earliest_created_at: typing.Optional[dt.datetime] = None,
        latest_created_at: typing.Optional[dt.datetime] = None,
        user_uid: typing.Optional[UserUid] = None,
        relationship_target_asset_uid: typing.Optional[AssetUid] = None,
        relationship_type: typing.Optional[AssetRelationshipType] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        sort: typing.Optional[GetAssetsRequestSort] = None,
        sort_dir: typing.Optional[GetAssetsRequestSortDir] = None,
        origin: typing.Optional[GetAssetsRequestOrigin] = None,
        lifecycle_state: typing.Optional[
            typing.Union[GetAssetsRequestLifecycleStateItem, typing.Sequence[GetAssetsRequestLifecycleStateItem]]
        ] = None,
        omit_fields: typing.Optional[
            typing.Union[GetAssetsRequestOmitFieldsItem, typing.Sequence[GetAssetsRequestOmitFieldsItem]]
        ] = None,
        ip_ranges: typing.Optional[typing.Union[IpRange, typing.Sequence[IpRange]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArrayOfAssets:
        """
        Retrieve the list of assets for one or more organizations, considering filtering and pagination query parameters. When an organization-level OAuth2 scope is provided, the results will be restricted to those organizations the user is authorized for. Similarly, if a listing- level OAuth2 scope is provided, the results will be restricted to those listings the user is authorized for.
        Additional query parameters generally restrict the resulting set of assets according to AND semantics.
        Use of organizationUid and listingUid query parameters will further restrict the results.
        If neither are specified, the returned assets are the set of assets the user is allowed to access with organization OR listing specific privileges.
        If listing UIDs are supplied without organization UIDs, then only the assets assigned to those listings (which the user is authorized for) will be returned. Conversely, if organization UIDs are supplied without listing UIDs, then only the assets owned by those organizations (which the the user is authorized for) will be returned.
        Should both organization UIDs and listing UIDs be supplied, then the set of assets returned is restricted to assets assigned to any of the supplied listings, AND owned by any of the supplied organizations, further restricted to only those the user is authorized to access.
        Researcher users are restricted to only viewing credentials of in scope assets for listings to which they have been assigned.

        Parameters
        ----------
        organization_uid : typing.Optional[typing.Union[OrganizationUid, typing.Sequence[OrganizationUid]]]
            Unique identifier for an organization. If not supplied the request will apply to all organizations the user is authorized to access.

        listing_uid : typing.Optional[typing.Union[ListingUid, typing.Sequence[ListingUid]]]
            Unique identifier for an listing. If not supplied the request will apply to all listings the user is authorized to access.

        asset_type : typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]]
            Restrict the returned asset summaries to only assets of the specified type.

        host_type : typing.Optional[typing.Union[HostType, typing.Sequence[HostType]]]
            Restrict the returned asset summaries to only the types of host assets requested when assetType also includes host.

        search : typing.Optional[str]
            Optional query parameter for a search string that will be used to match within the label or location properties of assets. If this query parameter is provided, any location query parameter will be ignored.

        active : typing.Optional[bool]
            Optional parameter that determines whether the response includes assets regardless of active state (the default, if this query parameter is not provided); active assets only if true; or inactive assets only if false.

        in_production : typing.Optional[bool]
            Optional query parameter that determines whether production or non-production assets will be included in the response.

        max_host_discovery_age_mins : typing.Optional[int]
            Optional query parameter to get host assets which are discovered by cloudEnumeration scanner shifted by maxHostDiscoveryAgeMins. Assets which are added via boss or discovered by other type of scanners will be included in response. E.g. CloudEnumeration hosts are valid for 1 hour from each time they are discovered, maxHostDiscoveryAgeMins=0 means that if the end time of the relationship has passed, the asset will not be returned - maxHostDiscoveryAgeMins=60 however, would return assets that were still valid 60 minutes ago

        scope : typing.Optional[typing.Union[Scope, typing.Sequence[Scope]]]
            Restrict the returned assets to only assets associated to listings by the specified scopes.

        cloud_platform : typing.Optional[typing.Union[CloudPlatform, typing.Sequence[CloudPlatform]]]
            Restrict the returned assets to only assets enumerated from a particular cloud platform.

        location : typing.Optional[str]
            Prefix search of the derived location property.

        error_code : typing.Optional[typing.Union[ErrorCode, typing.Sequence[ErrorCode]]]
            Filter assets to only include assets with matching error codes.

        port_number : typing.Optional[typing.Union[PortNumber, typing.Sequence[PortNumber]]]
            Filter assets to only include hosts with open ports matching the port number.

        max_open_ports : typing.Optional[int]
            Max open ports from a single IP address.

        has_network : typing.Optional[bool]
            Filter assets to include/exclude those with networks.
            Deprecating.

        network_uid : typing.Optional[typing.Union[Uid, typing.Sequence[Uid]]]
            Unique identifier for a network.
            If not supplied the request will apply to all networks the user is authorized to access.
            Deprecating.

        gateway_id : typing.Optional[typing.Union[GatewayId, typing.Sequence[GatewayId]]]
            Unique gateway id.
            If not supplied the request will apply to all gateways.

        earliest_created_at : typing.Optional[dt.datetime]
            Filter assets with a createdAt date greater or equal to this value

        latest_created_at : typing.Optional[dt.datetime]
            Filter assets with a createdAt date less than or equal to this value

        user_uid : typing.Optional[UserUid]
            Restricts the credentials to only those available to the user. This query parameter is ignored if the user is a researcher.

        relationship_target_asset_uid : typing.Optional[AssetUid]
            Filter assets which have a relationship with targetAssetUid equal to this value.

        relationship_type : typing.Optional[AssetRelationshipType]
            Filter assets which have a relationship of this type.

        per_page : typing.Optional[int]
            Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.

        page : typing.Optional[int]
            Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.

        sort : typing.Optional[GetAssetsRequestSort]
            Optional property to sort results by.

        sort_dir : typing.Optional[GetAssetsRequestSortDir]
            Direction of sort-order for items in the response.

        origin : typing.Optional[GetAssetsRequestOrigin]
            Optional property to filter results by human created or system discovered assets.

        lifecycle_state : typing.Optional[typing.Union[GetAssetsRequestLifecycleStateItem, typing.Sequence[GetAssetsRequestLifecycleStateItem]]]
            Optional property to filter results by asset lifecycle state. When not supplied, all assets except `archived` will be returned.

        omit_fields : typing.Optional[typing.Union[GetAssetsRequestOmitFieldsItem, typing.Sequence[GetAssetsRequestOmitFieldsItem]]]
            Fields to omit from response.

        ip_ranges : typing.Optional[typing.Union[IpRange, typing.Sequence[IpRange]]]
            Restrict the returned asset summaries to only assets of the specified ip ranges.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArrayOfAssets
            Paginated assets.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.get_assets()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_assets(
            organization_uid=organization_uid,
            listing_uid=listing_uid,
            asset_type=asset_type,
            host_type=host_type,
            search=search,
            active=active,
            in_production=in_production,
            max_host_discovery_age_mins=max_host_discovery_age_mins,
            scope=scope,
            cloud_platform=cloud_platform,
            location=location,
            error_code=error_code,
            port_number=port_number,
            max_open_ports=max_open_ports,
            has_network=has_network,
            network_uid=network_uid,
            gateway_id=gateway_id,
            earliest_created_at=earliest_created_at,
            latest_created_at=latest_created_at,
            user_uid=user_uid,
            relationship_target_asset_uid=relationship_target_asset_uid,
            relationship_type=relationship_type,
            per_page=per_page,
            page=page,
            sort=sort,
            sort_dir=sort_dir,
            origin=origin,
            lifecycle_state=lifecycle_state,
            omit_fields=omit_fields,
            ip_ranges=ip_ranges,
            request_options=request_options,
        )
        return _response.data

    async def post_asset(
        self, *, request: SingleOrMultiAsset, request_options: typing.Optional[RequestOptions] = None
    ) -> SingleOrMultiAsset:
        """
        Creates an asset in my Synack org. In the Body, choose the Object pull down that corresponds to the asset type you want to add; Object 1 for Cloud, Object 2 for Host, Object 3 for Mobile, Object 4 for Network, Object 5 for Web

        Parameters
        ----------
        request : SingleOrMultiAsset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SingleOrMultiAsset
            A single asset or an array of assets.

        Examples
        --------
        import asyncio

        from fern import AssetOrigin, AsyncFernApi, SingleAsset_Cloudaccount

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.post_asset(
                request=SingleAsset_Cloudaccount(
                    organization_uid="organizationUid",
                    origin=AssetOrigin.PROVIDED,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_asset(request=request, request_options=request_options)
        return _response.data

    async def get_whois(
        self, asset_uid: AssetUid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WhoisResponse:
        """
        Retrieves the WHOIS data for a single asset.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WhoisResponse
            The whois data of the requested asset.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.get_whois(
                asset_uid="assetUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_whois(asset_uid, request_options=request_options)
        return _response.data

    async def put_whois(
        self,
        asset_uid: AssetUid,
        *,
        whois: typing.Optional[Whois] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WhoisResponse:
        """
        Adds the WHOIS data to a single asset.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        whois : typing.Optional[Whois]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WhoisResponse
            The whois data of the requested asset.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.put_whois(
                asset_uid="assetUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_whois(asset_uid, whois=whois, request_options=request_options)
        return _response.data

    async def get_asset(
        self,
        asset_uid: AssetUid,
        *,
        user_uid: typing.Optional[UserUid] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SingleAsset:
        """
        Retrieves a single asset. If the user is a researcher, only the credentials they are authorized to access will be returned. If the asset is of cloud account type, only a user with asset_scan_gr scope can access its credential data.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        user_uid : typing.Optional[UserUid]
            Restricts the credentials to only those available to the user. This query parameter is ignored if the user is a researcher.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SingleAsset
            The current state of the requested asset.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.get_asset(
                asset_uid="assetUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset(asset_uid, user_uid=user_uid, request_options=request_options)
        return _response.data

    async def delete_asset(
        self, asset_uid: AssetUid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes an asset. This is intended to be a privileged operation. Regular use should be to mark the asset as inactive. Any relationships that involve the deleted asset will be also be deleted, as will any association to listings.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.delete_asset(
                asset_uid="assetUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_asset(asset_uid, request_options=request_options)
        return _response.data

    async def patch_asset(
        self, asset_uid: AssetUid, *, request: SingleAsset, request_options: typing.Optional[RequestOptions] = None
    ) -> SingleAsset:
        """
        Patches the properties of a single asset.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        request : SingleAsset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SingleAsset
            The current state of the requested asset.

        Examples
        --------
        import asyncio

        from fern import AssetOrigin, AsyncFernApi, SingleAsset_Cloudaccount

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.patch_asset(
                asset_uid="assetUid",
                request=SingleAsset_Cloudaccount(
                    organization_uid="organizationUid",
                    origin=AssetOrigin.PROVIDED,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_asset(asset_uid, request=request, request_options=request_options)
        return _response.data

    async def get_related_assets(
        self,
        asset_uid: AssetUid,
        *,
        asset_type: typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SingleOrMultiAsset:
        """
        Returns all assets that share a relationship with the matched Asset UID.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        asset_type : typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]]
            Restrict the returned asset summaries to only assets of the specified type.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SingleOrMultiAsset
            A single asset or an array of assets.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.get_related_assets(
                asset_uid="assetUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_related_assets(
            asset_uid, asset_type=asset_type, request_options=request_options
        )
        return _response.data

    async def get_burp_target_scope_for_asset(
        self, asset_uid: AssetUid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Retrieve a Burp target scope file, if the asset is a webapp.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            JSON Target Scope file for Burp.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.get_burp_target_scope_for_asset(
                asset_uid="assetUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_burp_target_scope_for_asset(asset_uid, request_options=request_options)
        return _response.data

    async def get_host_port(
        self,
        asset_uid: AssetUid,
        port_number: PortNumber,
        port_protocol: PortProtocol,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Port:
        """
        Retrieve a port for a host asset.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        port_number : PortNumber
            Port number.

        port_protocol : PortProtocol
            Port protocol.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Port
            The current state of a host port.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, PortProtocol

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.get_host_port(
                asset_uid="assetUid",
                port_number=1,
                port_protocol=PortProtocol.TCP,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_host_port(
            asset_uid, port_number, port_protocol, request_options=request_options
        )
        return _response.data

    async def get_asset_stats(
        self,
        *,
        organization_uid: OrganizationUid,
        listing_uid: typing.Optional[typing.Union[ListingUid, typing.Sequence[ListingUid]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssetStat:
        """
        Returns active assets under test (in scope for a listing) and total active assets for the supplied organization and listings.

        Parameters
        ----------
        organization_uid : OrganizationUid
            Unique identifier for an organization. If not supplied the request will apply to all organizations the user is authorized to access.

        listing_uid : typing.Optional[typing.Union[ListingUid, typing.Sequence[ListingUid]]]
            Unique identifier for an listing. If not supplied the request will apply to all listings the user is authorized to access.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetStat
            Response containing a single asset stat.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.get_asset_stats(
                organization_uid="organizationUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset_stats(
            organization_uid=organization_uid, listing_uid=listing_uid, request_options=request_options
        )
        return _response.data

    async def get_discovered_asset_summaries(
        self,
        organization_uid: OrganizationUid,
        *,
        listing_uid: typing.Optional[typing.Union[ListingUid, typing.Sequence[ListingUid]]] = None,
        asset_type: typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]] = None,
        host_type: typing.Optional[typing.Union[HostType, typing.Sequence[HostType]]] = None,
        seed_uid: typing.Optional[SeedUid] = None,
        search: typing.Optional[str] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        sort: typing.Optional[GetDiscoveredAssetSummariesRequestSort] = None,
        sort_dir: typing.Optional[GetDiscoveredAssetSummariesRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DiscoveredAssetsPage:
        """
        Retrieve the list summarized properties for discovered assets belonging to  an organization, considering filtering and pagination query parameters.
        Additional query parameters generally restrict the resulting set of assets according to AND semantics.

        Parameters
        ----------
        organization_uid : OrganizationUid
            Unique identifier for an organization.

        listing_uid : typing.Optional[typing.Union[ListingUid, typing.Sequence[ListingUid]]]
            Unique identifier for an listing. If not supplied the request will apply to all listings the user is authorized to access.

        asset_type : typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]]
            Restrict the returned asset summaries to only assets of the specified type.

        host_type : typing.Optional[typing.Union[HostType, typing.Sequence[HostType]]]
            Restrict the returned asset summaries to only the types of host assets requested when assetType also includes host.

        seed_uid : typing.Optional[SeedUid]
            Restrict the returned asset summaries to only those discovered from provided seed identifier.

        search : typing.Optional[str]
            Optional query parameter for a search string that will be used to match within the label or location properties of assets. If this query parameter is provided, any location query parameter will be ignored.

        per_page : typing.Optional[int]
            Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.

        page : typing.Optional[int]
            Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.

        sort : typing.Optional[GetDiscoveredAssetSummariesRequestSort]
            Optional property to sort results by.

        sort_dir : typing.Optional[GetDiscoveredAssetSummariesRequestSortDir]
            Direction of sort-order for items in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DiscoveredAssetsPage
            Paginated discovered asset summaries.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.get_discovered_asset_summaries(
                organization_uid="organizationUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_discovered_asset_summaries(
            organization_uid,
            listing_uid=listing_uid,
            asset_type=asset_type,
            host_type=host_type,
            seed_uid=seed_uid,
            search=search,
            per_page=per_page,
            page=page,
            sort=sort,
            sort_dir=sort_dir,
            request_options=request_options,
        )
        return _response.data
