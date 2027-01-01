

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.content_too_large_error import ContentTooLargeError
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.service_unavailable_error import ServiceUnavailableError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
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
from ..types.problem_details import ProblemDetails
from ..types.scope import Scope
from ..types.seed_uid import SeedUid
from ..types.single_asset import SingleAsset
from ..types.single_or_multi_asset import SingleOrMultiAsset
from ..types.uid import Uid
from ..types.user_uid import UserUid
from ..types.whois import Whois
from ..types.whois_response import WhoisResponse
from .types.get_assets_request_lifecycle_state_item import GetAssetsRequestLifecycleStateItem
from .types.get_assets_request_omit_fields_item import GetAssetsRequestOmitFieldsItem
from .types.get_assets_request_origin import GetAssetsRequestOrigin
from .types.get_assets_request_sort import GetAssetsRequestSort
from .types.get_assets_request_sort_dir import GetAssetsRequestSortDir
from .types.get_discovered_asset_summaries_request_sort import GetDiscoveredAssetSummariesRequestSort
from .types.get_discovered_asset_summaries_request_sort_dir import GetDiscoveredAssetSummariesRequestSortDir
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAssetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def post_asset_bulk(
        self, *, request: SingleOrMultiAsset, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SingleOrMultiAsset]:
        """
        Creates Assets in my Synack org. Note: In the Body, choose the Object pull down that corresponds to the asset type you want to add; Object 1 for Cloud, Object 2 for Hosts, Object 3 for Mobile, Object 4 for Networks, Object 5 for Web. For example; to add more than 1 Host IP address, choose Option 2, then specify multiple IP ranges with /32 CIDRs (adding a new Item for each).

        Parameters
        ----------
        request : SingleOrMultiAsset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SingleOrMultiAsset]
            A single asset or an array of assets.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/bulk/assets",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=SingleOrMultiAsset, direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SingleOrMultiAsset,
                    parse_obj_as(
                        type_=SingleOrMultiAsset,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def bulk_update_asset_lifecycle_state(
        self,
        *,
        organization_uid: OrganizationUid,
        lifecycle_state: AssetLifecycleState,
        asset_uids: typing.Optional[typing.Sequence[AssetUid]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LifecycleUpdateCount]:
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
        HttpResponse[LifecycleUpdateCount]
            Count of lifecycle states updated.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/bulk/assets/lifecycle-state:update",
            method="POST",
            json={
                "organizationUid": organization_uid,
                "assetUids": asset_uids,
                "lifecycleState": lifecycle_state,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LifecycleUpdateCount,
                    parse_obj_as(
                        type_=LifecycleUpdateCount,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def bulk_update_asset_criticality(
        self,
        *,
        organization_uid: OrganizationUid,
        criticality: AssetCriticality,
        asset_uids: typing.Optional[typing.Sequence[AssetUid]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CriticalityUpdateCount]:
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
        HttpResponse[CriticalityUpdateCount]
            Count of assets updated.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/bulk/assets/criticality:update",
            method="POST",
            json={
                "organizationUid": organization_uid,
                "assetUids": asset_uids,
                "criticality": criticality,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CriticalityUpdateCount,
                    parse_obj_as(
                        type_=CriticalityUpdateCount,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[ArrayOfAssets]:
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
        HttpResponse[ArrayOfAssets]
            Paginated assets.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/assets",
            method="GET",
            params={
                "organizationUid[]": organization_uid,
                "listingUid[]": listing_uid,
                "assetType[]": asset_type,
                "hostType[]": host_type,
                "search": search,
                "active": active,
                "inProduction": in_production,
                "maxHostDiscoveryAgeMins": max_host_discovery_age_mins,
                "scope[]": scope,
                "cloudPlatform[]": cloud_platform,
                "location": location,
                "errorCode[]": error_code,
                "portNumber[]": port_number,
                "maxOpenPorts": max_open_ports,
                "hasNetwork": has_network,
                "networkUid[]": network_uid,
                "gatewayId[]": gateway_id,
                "earliestCreatedAt": serialize_datetime(earliest_created_at)
                if earliest_created_at is not None
                else None,
                "latestCreatedAt": serialize_datetime(latest_created_at) if latest_created_at is not None else None,
                "userUid": user_uid,
                "relationshipTargetAssetUid": relationship_target_asset_uid,
                "relationshipType": relationship_type,
                "perPage": per_page,
                "page": page,
                "sort": sort,
                "sortDir": sort_dir,
                "origin": origin,
                "lifecycleState[]": lifecycle_state,
                "omitFields": omit_fields,
                "ipRanges[]": ip_ranges,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ArrayOfAssets,
                    parse_obj_as(
                        type_=ArrayOfAssets,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def post_asset(
        self, *, request: SingleOrMultiAsset, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SingleOrMultiAsset]:
        """
        Creates an asset in my Synack org. In the Body, choose the Object pull down that corresponds to the asset type you want to add; Object 1 for Cloud, Object 2 for Host, Object 3 for Mobile, Object 4 for Network, Object 5 for Web

        Parameters
        ----------
        request : SingleOrMultiAsset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SingleOrMultiAsset]
            A single asset or an array of assets.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/assets",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=SingleOrMultiAsset, direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SingleOrMultiAsset,
                    parse_obj_as(
                        type_=SingleOrMultiAsset,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_whois(
        self, asset_uid: AssetUid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[WhoisResponse]:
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
        HttpResponse[WhoisResponse]
            The whois data of the requested asset.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/whois",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WhoisResponse,
                    parse_obj_as(
                        type_=WhoisResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def put_whois(
        self,
        asset_uid: AssetUid,
        *,
        whois: typing.Optional[Whois] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[WhoisResponse]:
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
        HttpResponse[WhoisResponse]
            The whois data of the requested asset.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/whois",
            method="PUT",
            json={
                "whois": whois,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WhoisResponse,
                    parse_obj_as(
                        type_=WhoisResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_asset(
        self,
        asset_uid: AssetUid,
        *,
        user_uid: typing.Optional[UserUid] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SingleAsset]:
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
        HttpResponse[SingleAsset]
            The current state of the requested asset.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}",
            method="GET",
            params={
                "userUid": user_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SingleAsset,
                    parse_obj_as(
                        type_=SingleAsset,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_asset(
        self, asset_uid: AssetUid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def patch_asset(
        self, asset_uid: AssetUid, *, request: SingleAsset, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SingleAsset]:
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
        HttpResponse[SingleAsset]
            The current state of the requested asset.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}",
            method="PATCH",
            json=convert_and_respect_annotation_metadata(object_=request, annotation=SingleAsset, direction="write"),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SingleAsset,
                    parse_obj_as(
                        type_=SingleAsset,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_related_assets(
        self,
        asset_uid: AssetUid,
        *,
        asset_type: typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SingleOrMultiAsset]:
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
        HttpResponse[SingleOrMultiAsset]
            A single asset or an array of assets.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/related-assets",
            method="GET",
            params={
                "assetType[]": asset_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SingleOrMultiAsset,
                    parse_obj_as(
                        type_=SingleOrMultiAsset,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_burp_target_scope_for_asset(
        self, asset_uid: AssetUid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            JSON Target Scope file for Burp.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/tools/burp/target-scope.json",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_host_port(
        self,
        asset_uid: AssetUid,
        port_number: PortNumber,
        port_protocol: PortProtocol,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Port]:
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
        HttpResponse[Port]
            The current state of a host port.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/ports/{encode_path_param(port_number)}/{encode_path_param(port_protocol)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Port,
                    parse_obj_as(
                        type_=Port,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_asset_stats(
        self,
        *,
        organization_uid: OrganizationUid,
        listing_uid: typing.Optional[typing.Union[ListingUid, typing.Sequence[ListingUid]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AssetStat]:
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
        HttpResponse[AssetStat]
            Response containing a single asset stat.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/asset-stats",
            method="GET",
            params={
                "organizationUid": organization_uid,
                "listingUid[]": listing_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssetStat,
                    parse_obj_as(
                        type_=AssetStat,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[DiscoveredAssetsPage]:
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
        HttpResponse[DiscoveredAssetsPage]
            Paginated discovered asset summaries.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/organizations/{encode_path_param(organization_uid)}/discovered-assets",
            method="GET",
            params={
                "listingUid[]": listing_uid,
                "assetType[]": asset_type,
                "hostType[]": host_type,
                "seedUid[]": seed_uid,
                "search": search,
                "perPage": per_page,
                "page": page,
                "sort": sort,
                "sortDir": sort_dir,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DiscoveredAssetsPage,
                    parse_obj_as(
                        type_=DiscoveredAssetsPage,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawAssetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def post_asset_bulk(
        self, *, request: SingleOrMultiAsset, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SingleOrMultiAsset]:
        """
        Creates Assets in my Synack org. Note: In the Body, choose the Object pull down that corresponds to the asset type you want to add; Object 1 for Cloud, Object 2 for Hosts, Object 3 for Mobile, Object 4 for Networks, Object 5 for Web. For example; to add more than 1 Host IP address, choose Option 2, then specify multiple IP ranges with /32 CIDRs (adding a new Item for each).

        Parameters
        ----------
        request : SingleOrMultiAsset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SingleOrMultiAsset]
            A single asset or an array of assets.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/bulk/assets",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=SingleOrMultiAsset, direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SingleOrMultiAsset,
                    parse_obj_as(
                        type_=SingleOrMultiAsset,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def bulk_update_asset_lifecycle_state(
        self,
        *,
        organization_uid: OrganizationUid,
        lifecycle_state: AssetLifecycleState,
        asset_uids: typing.Optional[typing.Sequence[AssetUid]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LifecycleUpdateCount]:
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
        AsyncHttpResponse[LifecycleUpdateCount]
            Count of lifecycle states updated.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/bulk/assets/lifecycle-state:update",
            method="POST",
            json={
                "organizationUid": organization_uid,
                "assetUids": asset_uids,
                "lifecycleState": lifecycle_state,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LifecycleUpdateCount,
                    parse_obj_as(
                        type_=LifecycleUpdateCount,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def bulk_update_asset_criticality(
        self,
        *,
        organization_uid: OrganizationUid,
        criticality: AssetCriticality,
        asset_uids: typing.Optional[typing.Sequence[AssetUid]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CriticalityUpdateCount]:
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
        AsyncHttpResponse[CriticalityUpdateCount]
            Count of assets updated.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/bulk/assets/criticality:update",
            method="POST",
            json={
                "organizationUid": organization_uid,
                "assetUids": asset_uids,
                "criticality": criticality,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CriticalityUpdateCount,
                    parse_obj_as(
                        type_=CriticalityUpdateCount,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[ArrayOfAssets]:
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
        AsyncHttpResponse[ArrayOfAssets]
            Paginated assets.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/assets",
            method="GET",
            params={
                "organizationUid[]": organization_uid,
                "listingUid[]": listing_uid,
                "assetType[]": asset_type,
                "hostType[]": host_type,
                "search": search,
                "active": active,
                "inProduction": in_production,
                "maxHostDiscoveryAgeMins": max_host_discovery_age_mins,
                "scope[]": scope,
                "cloudPlatform[]": cloud_platform,
                "location": location,
                "errorCode[]": error_code,
                "portNumber[]": port_number,
                "maxOpenPorts": max_open_ports,
                "hasNetwork": has_network,
                "networkUid[]": network_uid,
                "gatewayId[]": gateway_id,
                "earliestCreatedAt": serialize_datetime(earliest_created_at)
                if earliest_created_at is not None
                else None,
                "latestCreatedAt": serialize_datetime(latest_created_at) if latest_created_at is not None else None,
                "userUid": user_uid,
                "relationshipTargetAssetUid": relationship_target_asset_uid,
                "relationshipType": relationship_type,
                "perPage": per_page,
                "page": page,
                "sort": sort,
                "sortDir": sort_dir,
                "origin": origin,
                "lifecycleState[]": lifecycle_state,
                "omitFields": omit_fields,
                "ipRanges[]": ip_ranges,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ArrayOfAssets,
                    parse_obj_as(
                        type_=ArrayOfAssets,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def post_asset(
        self, *, request: SingleOrMultiAsset, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SingleOrMultiAsset]:
        """
        Creates an asset in my Synack org. In the Body, choose the Object pull down that corresponds to the asset type you want to add; Object 1 for Cloud, Object 2 for Host, Object 3 for Mobile, Object 4 for Network, Object 5 for Web

        Parameters
        ----------
        request : SingleOrMultiAsset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SingleOrMultiAsset]
            A single asset or an array of assets.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/assets",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=SingleOrMultiAsset, direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SingleOrMultiAsset,
                    parse_obj_as(
                        type_=SingleOrMultiAsset,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_whois(
        self, asset_uid: AssetUid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[WhoisResponse]:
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
        AsyncHttpResponse[WhoisResponse]
            The whois data of the requested asset.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/whois",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WhoisResponse,
                    parse_obj_as(
                        type_=WhoisResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def put_whois(
        self,
        asset_uid: AssetUid,
        *,
        whois: typing.Optional[Whois] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[WhoisResponse]:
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
        AsyncHttpResponse[WhoisResponse]
            The whois data of the requested asset.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/whois",
            method="PUT",
            json={
                "whois": whois,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WhoisResponse,
                    parse_obj_as(
                        type_=WhoisResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_asset(
        self,
        asset_uid: AssetUid,
        *,
        user_uid: typing.Optional[UserUid] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SingleAsset]:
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
        AsyncHttpResponse[SingleAsset]
            The current state of the requested asset.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}",
            method="GET",
            params={
                "userUid": user_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SingleAsset,
                    parse_obj_as(
                        type_=SingleAsset,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_asset(
        self, asset_uid: AssetUid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def patch_asset(
        self, asset_uid: AssetUid, *, request: SingleAsset, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SingleAsset]:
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
        AsyncHttpResponse[SingleAsset]
            The current state of the requested asset.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}",
            method="PATCH",
            json=convert_and_respect_annotation_metadata(object_=request, annotation=SingleAsset, direction="write"),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SingleAsset,
                    parse_obj_as(
                        type_=SingleAsset,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_related_assets(
        self,
        asset_uid: AssetUid,
        *,
        asset_type: typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SingleOrMultiAsset]:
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
        AsyncHttpResponse[SingleOrMultiAsset]
            A single asset or an array of assets.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/related-assets",
            method="GET",
            params={
                "assetType[]": asset_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SingleOrMultiAsset,
                    parse_obj_as(
                        type_=SingleOrMultiAsset,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_burp_target_scope_for_asset(
        self, asset_uid: AssetUid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            JSON Target Scope file for Burp.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/tools/burp/target-scope.json",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_host_port(
        self,
        asset_uid: AssetUid,
        port_number: PortNumber,
        port_protocol: PortProtocol,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Port]:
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
        AsyncHttpResponse[Port]
            The current state of a host port.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/ports/{encode_path_param(port_number)}/{encode_path_param(port_protocol)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Port,
                    parse_obj_as(
                        type_=Port,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_asset_stats(
        self,
        *,
        organization_uid: OrganizationUid,
        listing_uid: typing.Optional[typing.Union[ListingUid, typing.Sequence[ListingUid]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AssetStat]:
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
        AsyncHttpResponse[AssetStat]
            Response containing a single asset stat.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/asset-stats",
            method="GET",
            params={
                "organizationUid": organization_uid,
                "listingUid[]": listing_uid,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssetStat,
                    parse_obj_as(
                        type_=AssetStat,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[DiscoveredAssetsPage]:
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
        AsyncHttpResponse[DiscoveredAssetsPage]
            Paginated discovered asset summaries.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/organizations/{encode_path_param(organization_uid)}/discovered-assets",
            method="GET",
            params={
                "listingUid[]": listing_uid,
                "assetType[]": asset_type,
                "hostType[]": host_type,
                "seedUid[]": seed_uid,
                "search": search,
                "perPage": per_page,
                "page": page,
                "sort": sort,
                "sortDir": sort_dir,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DiscoveredAssetsPage,
                    parse_obj_as(
                        type_=DiscoveredAssetsPage,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetails,
                        parse_obj_as(
                            type_=ProblemDetails,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
