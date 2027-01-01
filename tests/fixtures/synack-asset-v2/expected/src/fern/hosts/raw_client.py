

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.precondition_failed_error import PreconditionFailedError
from ..errors.service_unavailable_error import ServiceUnavailableError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.array_of_scope_rules import ArrayOfScopeRules
from ..types.asset_uid import AssetUid
from ..types.operation_user_uid import OperationUserUid
from ..types.port import Port
from ..types.port_number import PortNumber
from ..types.port_observed_state import PortObservedState
from ..types.port_protocol import PortProtocol
from ..types.problem_details import ProblemDetails
from ..types.scope import Scope
from ..types.scope_rule import ScopeRule
from ..types.scope_rule_applicability import ScopeRuleApplicability
from ..types.scope_rule_inclusion import ScopeRuleInclusion
from ..types.uid import Uid
from ..types.web_rule import WebRule
from .types.get_scope_rules_request_sort import GetScopeRulesRequestSort
from .types.get_scope_rules_request_sort_dir import GetScopeRulesRequestSortDir
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawHostsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def put_host_port(
        self,
        asset_uid: AssetUid,
        port_number: PortNumber,
        port_protocol: PortProtocol,
        *,
        if_match: str,
        scope: Scope,
        observed_state: PortObservedState,
        number: typing.Optional[PortNumber] = OMIT,
        protocol: typing.Optional[PortProtocol] = OMIT,
        service: typing.Optional[str] = OMIT,
        detected_service: typing.Optional[str] = OMIT,
        detected_product_name: typing.Optional[str] = OMIT,
        detected_product_version: typing.Optional[str] = OMIT,
        detected_product_confidence_level: typing.Optional[int] = OMIT,
        detected_product_cpe: typing.Optional[str] = OMIT,
        service_banner: typing.Optional[str] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        updated_by: typing.Optional[OperationUserUid] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        created_by: typing.Optional[OperationUserUid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Optional[Port]]:
        """
        Upsert a port to a host asset. Will return 409 status if the asset is not a single host (i.e. a CIDR).

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        port_number : PortNumber
            Port number.

        port_protocol : PortProtocol
            Port protocol.

        if_match : str
            Used to prevent the lost-update problem. The operation will only
            continue if the ETag of the resource matches the supplied value;
            other was a 412 status will be returned. Provide a returned
            ETag value or * to force the operation.

        scope : Scope

        observed_state : PortObservedState

        number : typing.Optional[PortNumber]

        protocol : typing.Optional[PortProtocol]

        service : typing.Optional[str]
            Name of (expected) service running on port. Will use the [Service Name and Transport Protocol Port Number Registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml) for well-known ports.

        detected_service : typing.Optional[str]
            Name of detected service running on port according to fingerprinting.

        detected_product_name : typing.Optional[str]
            Name of software product running on port according to fingerprinting.

        detected_product_version : typing.Optional[str]
            Version of software product running on port according to fingerprinting.

        detected_product_confidence_level : typing.Optional[int]
            Confidence level of detected product on port according to fingerprinting.

        detected_product_cpe : typing.Optional[str]
            CPE for detected product according to fingerprinting.

        service_banner : typing.Optional[str]
            Port banner according to fingerprinting.

        updated_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource is updated.

        updated_by : typing.Optional[OperationUserUid]

        created_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource was created.

        created_by : typing.Optional[OperationUserUid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Optional[Port]]
            The current state of a host port.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/ports/{encode_path_param(port_number)}/{encode_path_param(port_protocol)}",
            method="PUT",
            json={
                "number": number,
                "protocol": protocol,
                "scope": scope,
                "service": service,
                "observedState": observed_state,
                "detectedService": detected_service,
                "detectedProductName": detected_product_name,
                "detectedProductVersion": detected_product_version,
                "detectedProductConfidenceLevel": detected_product_confidence_level,
                "detectedProductCPE": detected_product_cpe,
                "serviceBanner": service_banner,
                "updatedAt": updated_at,
                "updatedBy": updated_by,
                "createdAt": created_at,
                "createdBy": created_by,
            },
            headers={
                "content-type": "application/json",
                "If-Match": str(if_match) if if_match is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[Port],
                    parse_obj_as(
                        type_=typing.Optional[Port],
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
            if _response.status_code == 412:
                raise PreconditionFailedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def delete_host_port(
        self,
        asset_uid: AssetUid,
        port_number: PortNumber,
        port_protocol: PortProtocol,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Delete a port from a host asset. Will return 409 status if the asset is not a single host (i.e. a CIDR).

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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/ports/{encode_path_param(port_number)}/{encode_path_param(port_protocol)}",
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

    def patch_host_port(
        self,
        asset_uid: AssetUid,
        port_number: PortNumber,
        port_protocol: PortProtocol,
        *,
        if_match: str,
        scope: typing.Optional[Scope] = OMIT,
        service: typing.Optional[str] = OMIT,
        observed_state: typing.Optional[PortObservedState] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Port]:
        """
        Update properties of a port belonging a single-IP host asset.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        port_number : PortNumber
            Port number.

        port_protocol : PortProtocol
            Port protocol.

        if_match : str
            Used to prevent the lost-update problem. The operation will only
            continue if the ETag of the resource matches the supplied value;
            other was a 412 status will be returned. Provide a returned
            ETag value or * to force the operation.

        scope : typing.Optional[Scope]

        service : typing.Optional[str]
            Name of service running on port. Will use the [Service Name and Transport Protocol Port Number Registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml) for well-known ports.

        observed_state : typing.Optional[PortObservedState]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Port]
            The current state of a host port.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/ports/{encode_path_param(port_number)}/{encode_path_param(port_protocol)}",
            method="PATCH",
            json={
                "scope": scope,
                "service": service,
                "observedState": observed_state,
            },
            headers={
                "content-type": "application/json",
                "If-Match": str(if_match) if if_match is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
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
            if _response.status_code == 412:
                raise PreconditionFailedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def get_scope_rules(
        self,
        asset_uid: AssetUid,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        sort: typing.Optional[GetScopeRulesRequestSort] = None,
        sort_dir: typing.Optional[GetScopeRulesRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ArrayOfScopeRules]:
        """
        Gets a list of all scope rules for a host or web application asset.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        per_page : typing.Optional[int]
            Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.

        page : typing.Optional[int]
            Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.

        sort : typing.Optional[GetScopeRulesRequestSort]
            Optional property to sort results by.

        sort_dir : typing.Optional[GetScopeRulesRequestSortDir]
            Direction of sort-order for items in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ArrayOfScopeRules]
            Paginated scope rules of a host with CIDRs or web application asset.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/scope-rules",
            method="GET",
            params={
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
                    ArrayOfScopeRules,
                    parse_obj_as(
                        type_=ArrayOfScopeRules,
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

    def post_scope_rule(
        self,
        asset_uid: AssetUid,
        *,
        rule: WebRule,
        scope: ScopeRuleInclusion,
        applies_to: ScopeRuleApplicability,
        uid: typing.Optional[Uid] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        updated_by: typing.Optional[OperationUserUid] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        created_by: typing.Optional[OperationUserUid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ScopeRule]:
        """
        Adds a scope rule to a web application or host asset. Returns a 409 status code if the asset is not one of these expected types.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        rule : WebRule
            A textual definition of the scope rule. Format will vary by assetType.

        scope : ScopeRuleInclusion

        applies_to : ScopeRuleApplicability

        uid : typing.Optional[Uid]

        updated_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource is updated.

        updated_by : typing.Optional[OperationUserUid]

        created_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource was created.

        created_by : typing.Optional[OperationUserUid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ScopeRule]
            The current state of a scope rule.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/scope-rules",
            method="POST",
            json={
                "uid": uid,
                "rule": rule,
                "scope": scope,
                "appliesTo": applies_to,
                "updatedAt": updated_at,
                "updatedBy": updated_by,
                "createdAt": created_at,
                "createdBy": created_by,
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
                    ScopeRule,
                    parse_obj_as(
                        type_=ScopeRule,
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

    def get_scope_rule(
        self, scope_rule_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ScopeRule]:
        """
        Retrieve a scope rule.

        Parameters
        ----------
        scope_rule_uid : Uid
            Unique identifier for a scope rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ScopeRule]
            The current state of a scope rule.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/scope-rules/{encode_path_param(scope_rule_uid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ScopeRule,
                    parse_obj_as(
                        type_=ScopeRule,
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

    def delete_scope_rule(
        self, scope_rule_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete a scope rule from a host or web application asset. Will return a 409 status code if the type is not one of these expected types.

        Parameters
        ----------
        scope_rule_uid : Uid
            Unique identifier for a scope rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/scope-rules/{encode_path_param(scope_rule_uid)}",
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

    def patch_scope_rule(
        self,
        scope_rule_uid: Uid,
        *,
        rule: typing.Optional[str] = OMIT,
        scope: typing.Optional[ScopeRuleInclusion] = OMIT,
        applies_to: typing.Optional[ScopeRuleApplicability] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ScopeRule]:
        """
        Patch properties of a scope rule for a host asset with CIDRs or web application asset. Will return a 409 status code if the type is not one of these expected types.

        Parameters
        ----------
        scope_rule_uid : Uid
            Unique identifier for a scope rule.

        rule : typing.Optional[str]
            A textual definition of the scope rule. Format will vary by assetType.

        scope : typing.Optional[ScopeRuleInclusion]

        applies_to : typing.Optional[ScopeRuleApplicability]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ScopeRule]
            The current state of a scope rule.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/scope-rules/{encode_path_param(scope_rule_uid)}",
            method="PATCH",
            json={
                "rule": rule,
                "scope": scope,
                "appliesTo": applies_to,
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
                    ScopeRule,
                    parse_obj_as(
                        type_=ScopeRule,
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


class AsyncRawHostsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def put_host_port(
        self,
        asset_uid: AssetUid,
        port_number: PortNumber,
        port_protocol: PortProtocol,
        *,
        if_match: str,
        scope: Scope,
        observed_state: PortObservedState,
        number: typing.Optional[PortNumber] = OMIT,
        protocol: typing.Optional[PortProtocol] = OMIT,
        service: typing.Optional[str] = OMIT,
        detected_service: typing.Optional[str] = OMIT,
        detected_product_name: typing.Optional[str] = OMIT,
        detected_product_version: typing.Optional[str] = OMIT,
        detected_product_confidence_level: typing.Optional[int] = OMIT,
        detected_product_cpe: typing.Optional[str] = OMIT,
        service_banner: typing.Optional[str] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        updated_by: typing.Optional[OperationUserUid] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        created_by: typing.Optional[OperationUserUid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Optional[Port]]:
        """
        Upsert a port to a host asset. Will return 409 status if the asset is not a single host (i.e. a CIDR).

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        port_number : PortNumber
            Port number.

        port_protocol : PortProtocol
            Port protocol.

        if_match : str
            Used to prevent the lost-update problem. The operation will only
            continue if the ETag of the resource matches the supplied value;
            other was a 412 status will be returned. Provide a returned
            ETag value or * to force the operation.

        scope : Scope

        observed_state : PortObservedState

        number : typing.Optional[PortNumber]

        protocol : typing.Optional[PortProtocol]

        service : typing.Optional[str]
            Name of (expected) service running on port. Will use the [Service Name and Transport Protocol Port Number Registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml) for well-known ports.

        detected_service : typing.Optional[str]
            Name of detected service running on port according to fingerprinting.

        detected_product_name : typing.Optional[str]
            Name of software product running on port according to fingerprinting.

        detected_product_version : typing.Optional[str]
            Version of software product running on port according to fingerprinting.

        detected_product_confidence_level : typing.Optional[int]
            Confidence level of detected product on port according to fingerprinting.

        detected_product_cpe : typing.Optional[str]
            CPE for detected product according to fingerprinting.

        service_banner : typing.Optional[str]
            Port banner according to fingerprinting.

        updated_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource is updated.

        updated_by : typing.Optional[OperationUserUid]

        created_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource was created.

        created_by : typing.Optional[OperationUserUid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Optional[Port]]
            The current state of a host port.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/ports/{encode_path_param(port_number)}/{encode_path_param(port_protocol)}",
            method="PUT",
            json={
                "number": number,
                "protocol": protocol,
                "scope": scope,
                "service": service,
                "observedState": observed_state,
                "detectedService": detected_service,
                "detectedProductName": detected_product_name,
                "detectedProductVersion": detected_product_version,
                "detectedProductConfidenceLevel": detected_product_confidence_level,
                "detectedProductCPE": detected_product_cpe,
                "serviceBanner": service_banner,
                "updatedAt": updated_at,
                "updatedBy": updated_by,
                "createdAt": created_at,
                "createdBy": created_by,
            },
            headers={
                "content-type": "application/json",
                "If-Match": str(if_match) if if_match is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[Port],
                    parse_obj_as(
                        type_=typing.Optional[Port],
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
            if _response.status_code == 412:
                raise PreconditionFailedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def delete_host_port(
        self,
        asset_uid: AssetUid,
        port_number: PortNumber,
        port_protocol: PortProtocol,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Delete a port from a host asset. Will return 409 status if the asset is not a single host (i.e. a CIDR).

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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/ports/{encode_path_param(port_number)}/{encode_path_param(port_protocol)}",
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

    async def patch_host_port(
        self,
        asset_uid: AssetUid,
        port_number: PortNumber,
        port_protocol: PortProtocol,
        *,
        if_match: str,
        scope: typing.Optional[Scope] = OMIT,
        service: typing.Optional[str] = OMIT,
        observed_state: typing.Optional[PortObservedState] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Port]:
        """
        Update properties of a port belonging a single-IP host asset.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        port_number : PortNumber
            Port number.

        port_protocol : PortProtocol
            Port protocol.

        if_match : str
            Used to prevent the lost-update problem. The operation will only
            continue if the ETag of the resource matches the supplied value;
            other was a 412 status will be returned. Provide a returned
            ETag value or * to force the operation.

        scope : typing.Optional[Scope]

        service : typing.Optional[str]
            Name of service running on port. Will use the [Service Name and Transport Protocol Port Number Registry](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml) for well-known ports.

        observed_state : typing.Optional[PortObservedState]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Port]
            The current state of a host port.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/ports/{encode_path_param(port_number)}/{encode_path_param(port_protocol)}",
            method="PATCH",
            json={
                "scope": scope,
                "service": service,
                "observedState": observed_state,
            },
            headers={
                "content-type": "application/json",
                "If-Match": str(if_match) if if_match is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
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
            if _response.status_code == 412:
                raise PreconditionFailedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def get_scope_rules(
        self,
        asset_uid: AssetUid,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        sort: typing.Optional[GetScopeRulesRequestSort] = None,
        sort_dir: typing.Optional[GetScopeRulesRequestSortDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ArrayOfScopeRules]:
        """
        Gets a list of all scope rules for a host or web application asset.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        per_page : typing.Optional[int]
            Requested page size for pagination. A server-selected default of 100 will be used when no perPage is requested via query parameter.

        page : typing.Optional[int]
            Page to retrieve in paginated response. A server-selected default of 1 will be used when no page is requested via query parameter.

        sort : typing.Optional[GetScopeRulesRequestSort]
            Optional property to sort results by.

        sort_dir : typing.Optional[GetScopeRulesRequestSortDir]
            Direction of sort-order for items in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ArrayOfScopeRules]
            Paginated scope rules of a host with CIDRs or web application asset.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/scope-rules",
            method="GET",
            params={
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
                    ArrayOfScopeRules,
                    parse_obj_as(
                        type_=ArrayOfScopeRules,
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

    async def post_scope_rule(
        self,
        asset_uid: AssetUid,
        *,
        rule: WebRule,
        scope: ScopeRuleInclusion,
        applies_to: ScopeRuleApplicability,
        uid: typing.Optional[Uid] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        updated_by: typing.Optional[OperationUserUid] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        created_by: typing.Optional[OperationUserUid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ScopeRule]:
        """
        Adds a scope rule to a web application or host asset. Returns a 409 status code if the asset is not one of these expected types.

        Parameters
        ----------
        asset_uid : AssetUid
            Unique identifier for an asset.

        rule : WebRule
            A textual definition of the scope rule. Format will vary by assetType.

        scope : ScopeRuleInclusion

        applies_to : ScopeRuleApplicability

        uid : typing.Optional[Uid]

        updated_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource is updated.

        updated_by : typing.Optional[OperationUserUid]

        created_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource was created.

        created_by : typing.Optional[OperationUserUid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ScopeRule]
            The current state of a scope rule.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/assets/{encode_path_param(asset_uid)}/scope-rules",
            method="POST",
            json={
                "uid": uid,
                "rule": rule,
                "scope": scope,
                "appliesTo": applies_to,
                "updatedAt": updated_at,
                "updatedBy": updated_by,
                "createdAt": created_at,
                "createdBy": created_by,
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
                    ScopeRule,
                    parse_obj_as(
                        type_=ScopeRule,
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

    async def get_scope_rule(
        self, scope_rule_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ScopeRule]:
        """
        Retrieve a scope rule.

        Parameters
        ----------
        scope_rule_uid : Uid
            Unique identifier for a scope rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ScopeRule]
            The current state of a scope rule.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/scope-rules/{encode_path_param(scope_rule_uid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ScopeRule,
                    parse_obj_as(
                        type_=ScopeRule,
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

    async def delete_scope_rule(
        self, scope_rule_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete a scope rule from a host or web application asset. Will return a 409 status code if the type is not one of these expected types.

        Parameters
        ----------
        scope_rule_uid : Uid
            Unique identifier for a scope rule.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/scope-rules/{encode_path_param(scope_rule_uid)}",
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

    async def patch_scope_rule(
        self,
        scope_rule_uid: Uid,
        *,
        rule: typing.Optional[str] = OMIT,
        scope: typing.Optional[ScopeRuleInclusion] = OMIT,
        applies_to: typing.Optional[ScopeRuleApplicability] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ScopeRule]:
        """
        Patch properties of a scope rule for a host asset with CIDRs or web application asset. Will return a 409 status code if the type is not one of these expected types.

        Parameters
        ----------
        scope_rule_uid : Uid
            Unique identifier for a scope rule.

        rule : typing.Optional[str]
            A textual definition of the scope rule. Format will vary by assetType.

        scope : typing.Optional[ScopeRuleInclusion]

        applies_to : typing.Optional[ScopeRuleApplicability]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ScopeRule]
            The current state of a scope rule.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/scope-rules/{encode_path_param(scope_rule_uid)}",
            method="PATCH",
            json={
                "rule": rule,
                "scope": scope,
                "appliesTo": applies_to,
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
                    ScopeRule,
                    parse_obj_as(
                        type_=ScopeRule,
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
