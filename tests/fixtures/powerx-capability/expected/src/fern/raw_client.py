

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from .core.api_error import ApiError
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.http_response import AsyncHttpResponse, HttpResponse
from .core.jsonable_encoder import encode_path_param
from .core.parse_error import ParsingError
from .core.pydantic_utilities import parse_obj_as
from .core.request_options import RequestOptions
from .core.serialization import convert_and_respect_annotation_metadata
from .errors.bad_request_error import BadRequestError
from .errors.conflict_error import ConflictError
from .errors.not_found_error import NotFoundError
from .errors.unauthorized_error import UnauthorizedError
from .types.capability_contract_view import CapabilityContractView
from .types.capability_version_policy import CapabilityVersionPolicy
from .types.capability_version_policy_allowed_versions_item import CapabilityVersionPolicyAllowedVersionsItem
from .types.capability_version_policy_default_strategy import CapabilityVersionPolicyDefaultStrategy
from .types.capability_version_policy_deprecation_policy import CapabilityVersionPolicyDeprecationPolicy
from .types.error_response import ErrorResponse
from .types.error_taxonomy_entry import ErrorTaxonomyEntry
from .types.io_schema_descriptor import IoSchemaDescriptor
from .types.lifecycle_state import LifecycleState
from .types.list_capabilities_response import ListCapabilitiesResponse
from .types.list_transport_profiles_response import ListTransportProfilesResponse
from .types.transport_kind import TransportKind
from .types.transport_profile import TransportProfile
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFernApi:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_capabilities(
        self,
        *,
        capability_key: typing.Optional[str] = None,
        tenant_id: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        lifecycle_state: typing.Optional[LifecycleState] = None,
        transport: typing.Optional[TransportKind] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListCapabilitiesResponse]:
        """
        按能力、版本、状态、协议等条件过滤契约。

        Parameters
        ----------
        capability_key : typing.Optional[str]
            能力命名（点分）

        tenant_id : typing.Optional[str]

        version : typing.Optional[str]

        lifecycle_state : typing.Optional[LifecycleState]

        transport : typing.Optional[TransportKind]
            过滤包含指定传输协议的契约。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListCapabilitiesResponse]
            契约列表
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/admin/capabilities",
            method="GET",
            params={
                "capability_key": capability_key,
                "tenant_id": tenant_id,
                "version": version,
                "lifecycle_state": lifecycle_state,
                "transport": transport,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListCapabilitiesResponse,
                    parse_obj_as(
                        type_=ListCapabilitiesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def create_capability_contract(
        self,
        *,
        capability_key: str,
        version: str,
        provider_id: str,
        display_name: str,
        security_scope: str,
        io_schemas: typing.Sequence[IoSchemaDescriptor],
        transport_profiles: typing.Sequence[TransportProfile],
        tenant_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        tool_grant_required: typing.Optional[bool] = OMIT,
        error_taxonomy: typing.Optional[typing.Sequence[ErrorTaxonomyEntry]] = OMIT,
        observability_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CapabilityContractView]:
        """
        创建新的契约版本，默认状态为 draft。

        Parameters
        ----------
        capability_key : str

        version : str

        provider_id : str

        display_name : str

        security_scope : str

        io_schemas : typing.Sequence[IoSchemaDescriptor]

        transport_profiles : typing.Sequence[TransportProfile]

        tenant_id : typing.Optional[str]

        description : typing.Optional[str]

        tool_grant_required : typing.Optional[bool]

        error_taxonomy : typing.Optional[typing.Sequence[ErrorTaxonomyEntry]]

        observability_config : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CapabilityContractView]
            创建成功
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/admin/capabilities",
            method="POST",
            json={
                "capability_key": capability_key,
                "version": version,
                "tenant_id": tenant_id,
                "provider_id": provider_id,
                "display_name": display_name,
                "description": description,
                "security_scope": security_scope,
                "tool_grant_required": tool_grant_required,
                "io_schemas": convert_and_respect_annotation_metadata(
                    object_=io_schemas, annotation=typing.Sequence[IoSchemaDescriptor], direction="write"
                ),
                "transport_profiles": convert_and_respect_annotation_metadata(
                    object_=transport_profiles, annotation=typing.Sequence[TransportProfile], direction="write"
                ),
                "error_taxonomy": convert_and_respect_annotation_metadata(
                    object_=error_taxonomy, annotation=typing.Sequence[ErrorTaxonomyEntry], direction="write"
                ),
                "observability_config": observability_config,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CapabilityContractView,
                    parse_obj_as(
                        type_=CapabilityContractView,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def get_capability_contract(
        self,
        capability_key: str,
        version: str,
        *,
        tenant_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CapabilityContractView]:
        """
        Parameters
        ----------
        capability_key : str

        version : str

        tenant_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CapabilityContractView]
            契约信息
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/admin/capabilities/{encode_path_param(capability_key)}/versions/{encode_path_param(version)}",
            method="GET",
            params={
                "tenant_id": tenant_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CapabilityContractView,
                    parse_obj_as(
                        type_=CapabilityContractView,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def update_capability_contract(
        self,
        capability_key_: str,
        version_: str,
        *,
        capability_key: str,
        version: str,
        provider_id: str,
        display_name: str,
        security_scope: str,
        io_schemas: typing.Sequence[IoSchemaDescriptor],
        transport_profiles: typing.Sequence[TransportProfile],
        tenant_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        tool_grant_required: typing.Optional[bool] = OMIT,
        error_taxonomy: typing.Optional[typing.Sequence[ErrorTaxonomyEntry]] = OMIT,
        observability_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CapabilityContractView]:
        """
        仅允许在 draft 状态更新；若需回滚，需使用回滚接口。

        Parameters
        ----------
        capability_key_ : str

        version_ : str

        capability_key : str

        version : str

        provider_id : str

        display_name : str

        security_scope : str

        io_schemas : typing.Sequence[IoSchemaDescriptor]

        transport_profiles : typing.Sequence[TransportProfile]

        tenant_id : typing.Optional[str]

        description : typing.Optional[str]

        tool_grant_required : typing.Optional[bool]

        error_taxonomy : typing.Optional[typing.Sequence[ErrorTaxonomyEntry]]

        observability_config : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CapabilityContractView]
            更新成功
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/admin/capabilities/{encode_path_param(capability_key_)}/versions/{encode_path_param(version_)}",
            method="PUT",
            json={
                "capability_key": capability_key,
                "version": version,
                "tenant_id": tenant_id,
                "provider_id": provider_id,
                "display_name": display_name,
                "description": description,
                "security_scope": security_scope,
                "tool_grant_required": tool_grant_required,
                "io_schemas": convert_and_respect_annotation_metadata(
                    object_=io_schemas, annotation=typing.Sequence[IoSchemaDescriptor], direction="write"
                ),
                "transport_profiles": convert_and_respect_annotation_metadata(
                    object_=transport_profiles, annotation=typing.Sequence[TransportProfile], direction="write"
                ),
                "error_taxonomy": convert_and_respect_annotation_metadata(
                    object_=error_taxonomy, annotation=typing.Sequence[ErrorTaxonomyEntry], direction="write"
                ),
                "observability_config": observability_config,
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
                    CapabilityContractView,
                    parse_obj_as(
                        type_=CapabilityContractView,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def publish_capability_contract(
        self,
        capability_key: str,
        version: str,
        *,
        effective_at: dt.datetime,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        触发 Schema 校验、Scope/Tool Grant 校验、兼容性检查。成功后状态转为 published。

        Parameters
        ----------
        capability_key : str

        version : str

        effective_at : dt.datetime

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/admin/capabilities/{encode_path_param(capability_key)}/versions/{encode_path_param(version)}/publish",
            method="POST",
            json={
                "effective_at": effective_at,
                "notes": notes,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def deprecate_capability_contract(
        self,
        capability_key: str,
        version: str,
        *,
        deprecated_at: dt.datetime,
        replacement_capability: typing.Optional[str] = OMIT,
        advisory_message: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        设置契约为 deprecated 并触发 EventBus 告警。

        Parameters
        ----------
        capability_key : str

        version : str

        deprecated_at : dt.datetime

        replacement_capability : typing.Optional[str]

        advisory_message : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/admin/capabilities/{encode_path_param(capability_key)}/versions/{encode_path_param(version)}/deprecate",
            method="POST",
            json={
                "replacement_capability": replacement_capability,
                "deprecated_at": deprecated_at,
                "advisory_message": advisory_message,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def list_transport_profiles(
        self, capability_key: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ListTransportProfilesResponse]:
        """
        Parameters
        ----------
        capability_key : str

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListTransportProfilesResponse]
            传输配置列表
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/admin/capabilities/{encode_path_param(capability_key)}/versions/{encode_path_param(version)}/transports",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListTransportProfilesResponse,
                    parse_obj_as(
                        type_=ListTransportProfilesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def get_version_policy(
        self, capability_key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CapabilityVersionPolicy]:
        """
        Parameters
        ----------
        capability_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CapabilityVersionPolicy]
            版本策略
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/admin/capabilities/{encode_path_param(capability_key)}/version-policy",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CapabilityVersionPolicy,
                    parse_obj_as(
                        type_=CapabilityVersionPolicy,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    def upsert_version_policy(
        self,
        capability_key_: str,
        *,
        capability_key: str,
        default_strategy: CapabilityVersionPolicyDefaultStrategy,
        allowed_versions: typing.Optional[typing.Sequence[CapabilityVersionPolicyAllowedVersionsItem]] = OMIT,
        compatibility_matrix: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        deprecation_policy: typing.Optional[CapabilityVersionPolicyDeprecationPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        capability_key_ : str

        capability_key : str

        default_strategy : CapabilityVersionPolicyDefaultStrategy

        allowed_versions : typing.Optional[typing.Sequence[CapabilityVersionPolicyAllowedVersionsItem]]

        compatibility_matrix : typing.Optional[typing.Dict[str, typing.Any]]

        deprecation_policy : typing.Optional[CapabilityVersionPolicyDeprecationPolicy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/admin/capabilities/{encode_path_param(capability_key_)}/version-policy",
            method="PUT",
            json={
                "capability_key": capability_key,
                "default_strategy": default_strategy,
                "allowed_versions": convert_and_respect_annotation_metadata(
                    object_=allowed_versions,
                    annotation=typing.Sequence[CapabilityVersionPolicyAllowedVersionsItem],
                    direction="write",
                ),
                "compatibility_matrix": compatibility_matrix,
                "deprecation_policy": convert_and_respect_annotation_metadata(
                    object_=deprecation_policy, annotation=CapabilityVersionPolicyDeprecationPolicy, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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


class AsyncRawFernApi:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_capabilities(
        self,
        *,
        capability_key: typing.Optional[str] = None,
        tenant_id: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        lifecycle_state: typing.Optional[LifecycleState] = None,
        transport: typing.Optional[TransportKind] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListCapabilitiesResponse]:
        """
        按能力、版本、状态、协议等条件过滤契约。

        Parameters
        ----------
        capability_key : typing.Optional[str]
            能力命名（点分）

        tenant_id : typing.Optional[str]

        version : typing.Optional[str]

        lifecycle_state : typing.Optional[LifecycleState]

        transport : typing.Optional[TransportKind]
            过滤包含指定传输协议的契约。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListCapabilitiesResponse]
            契约列表
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/admin/capabilities",
            method="GET",
            params={
                "capability_key": capability_key,
                "tenant_id": tenant_id,
                "version": version,
                "lifecycle_state": lifecycle_state,
                "transport": transport,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListCapabilitiesResponse,
                    parse_obj_as(
                        type_=ListCapabilitiesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def create_capability_contract(
        self,
        *,
        capability_key: str,
        version: str,
        provider_id: str,
        display_name: str,
        security_scope: str,
        io_schemas: typing.Sequence[IoSchemaDescriptor],
        transport_profiles: typing.Sequence[TransportProfile],
        tenant_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        tool_grant_required: typing.Optional[bool] = OMIT,
        error_taxonomy: typing.Optional[typing.Sequence[ErrorTaxonomyEntry]] = OMIT,
        observability_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CapabilityContractView]:
        """
        创建新的契约版本，默认状态为 draft。

        Parameters
        ----------
        capability_key : str

        version : str

        provider_id : str

        display_name : str

        security_scope : str

        io_schemas : typing.Sequence[IoSchemaDescriptor]

        transport_profiles : typing.Sequence[TransportProfile]

        tenant_id : typing.Optional[str]

        description : typing.Optional[str]

        tool_grant_required : typing.Optional[bool]

        error_taxonomy : typing.Optional[typing.Sequence[ErrorTaxonomyEntry]]

        observability_config : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CapabilityContractView]
            创建成功
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/admin/capabilities",
            method="POST",
            json={
                "capability_key": capability_key,
                "version": version,
                "tenant_id": tenant_id,
                "provider_id": provider_id,
                "display_name": display_name,
                "description": description,
                "security_scope": security_scope,
                "tool_grant_required": tool_grant_required,
                "io_schemas": convert_and_respect_annotation_metadata(
                    object_=io_schemas, annotation=typing.Sequence[IoSchemaDescriptor], direction="write"
                ),
                "transport_profiles": convert_and_respect_annotation_metadata(
                    object_=transport_profiles, annotation=typing.Sequence[TransportProfile], direction="write"
                ),
                "error_taxonomy": convert_and_respect_annotation_metadata(
                    object_=error_taxonomy, annotation=typing.Sequence[ErrorTaxonomyEntry], direction="write"
                ),
                "observability_config": observability_config,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CapabilityContractView,
                    parse_obj_as(
                        type_=CapabilityContractView,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def get_capability_contract(
        self,
        capability_key: str,
        version: str,
        *,
        tenant_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CapabilityContractView]:
        """
        Parameters
        ----------
        capability_key : str

        version : str

        tenant_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CapabilityContractView]
            契约信息
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/admin/capabilities/{encode_path_param(capability_key)}/versions/{encode_path_param(version)}",
            method="GET",
            params={
                "tenant_id": tenant_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CapabilityContractView,
                    parse_obj_as(
                        type_=CapabilityContractView,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def update_capability_contract(
        self,
        capability_key_: str,
        version_: str,
        *,
        capability_key: str,
        version: str,
        provider_id: str,
        display_name: str,
        security_scope: str,
        io_schemas: typing.Sequence[IoSchemaDescriptor],
        transport_profiles: typing.Sequence[TransportProfile],
        tenant_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        tool_grant_required: typing.Optional[bool] = OMIT,
        error_taxonomy: typing.Optional[typing.Sequence[ErrorTaxonomyEntry]] = OMIT,
        observability_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CapabilityContractView]:
        """
        仅允许在 draft 状态更新；若需回滚，需使用回滚接口。

        Parameters
        ----------
        capability_key_ : str

        version_ : str

        capability_key : str

        version : str

        provider_id : str

        display_name : str

        security_scope : str

        io_schemas : typing.Sequence[IoSchemaDescriptor]

        transport_profiles : typing.Sequence[TransportProfile]

        tenant_id : typing.Optional[str]

        description : typing.Optional[str]

        tool_grant_required : typing.Optional[bool]

        error_taxonomy : typing.Optional[typing.Sequence[ErrorTaxonomyEntry]]

        observability_config : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CapabilityContractView]
            更新成功
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/admin/capabilities/{encode_path_param(capability_key_)}/versions/{encode_path_param(version_)}",
            method="PUT",
            json={
                "capability_key": capability_key,
                "version": version,
                "tenant_id": tenant_id,
                "provider_id": provider_id,
                "display_name": display_name,
                "description": description,
                "security_scope": security_scope,
                "tool_grant_required": tool_grant_required,
                "io_schemas": convert_and_respect_annotation_metadata(
                    object_=io_schemas, annotation=typing.Sequence[IoSchemaDescriptor], direction="write"
                ),
                "transport_profiles": convert_and_respect_annotation_metadata(
                    object_=transport_profiles, annotation=typing.Sequence[TransportProfile], direction="write"
                ),
                "error_taxonomy": convert_and_respect_annotation_metadata(
                    object_=error_taxonomy, annotation=typing.Sequence[ErrorTaxonomyEntry], direction="write"
                ),
                "observability_config": observability_config,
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
                    CapabilityContractView,
                    parse_obj_as(
                        type_=CapabilityContractView,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def publish_capability_contract(
        self,
        capability_key: str,
        version: str,
        *,
        effective_at: dt.datetime,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        触发 Schema 校验、Scope/Tool Grant 校验、兼容性检查。成功后状态转为 published。

        Parameters
        ----------
        capability_key : str

        version : str

        effective_at : dt.datetime

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/admin/capabilities/{encode_path_param(capability_key)}/versions/{encode_path_param(version)}/publish",
            method="POST",
            json={
                "effective_at": effective_at,
                "notes": notes,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def deprecate_capability_contract(
        self,
        capability_key: str,
        version: str,
        *,
        deprecated_at: dt.datetime,
        replacement_capability: typing.Optional[str] = OMIT,
        advisory_message: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        设置契约为 deprecated 并触发 EventBus 告警。

        Parameters
        ----------
        capability_key : str

        version : str

        deprecated_at : dt.datetime

        replacement_capability : typing.Optional[str]

        advisory_message : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/admin/capabilities/{encode_path_param(capability_key)}/versions/{encode_path_param(version)}/deprecate",
            method="POST",
            json={
                "replacement_capability": replacement_capability,
                "deprecated_at": deprecated_at,
                "advisory_message": advisory_message,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def list_transport_profiles(
        self, capability_key: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ListTransportProfilesResponse]:
        """
        Parameters
        ----------
        capability_key : str

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListTransportProfilesResponse]
            传输配置列表
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/admin/capabilities/{encode_path_param(capability_key)}/versions/{encode_path_param(version)}/transports",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListTransportProfilesResponse,
                    parse_obj_as(
                        type_=ListTransportProfilesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def get_version_policy(
        self, capability_key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CapabilityVersionPolicy]:
        """
        Parameters
        ----------
        capability_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CapabilityVersionPolicy]
            版本策略
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/admin/capabilities/{encode_path_param(capability_key)}/version-policy",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CapabilityVersionPolicy,
                    parse_obj_as(
                        type_=CapabilityVersionPolicy,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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

    async def upsert_version_policy(
        self,
        capability_key_: str,
        *,
        capability_key: str,
        default_strategy: CapabilityVersionPolicyDefaultStrategy,
        allowed_versions: typing.Optional[typing.Sequence[CapabilityVersionPolicyAllowedVersionsItem]] = OMIT,
        compatibility_matrix: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        deprecation_policy: typing.Optional[CapabilityVersionPolicyDeprecationPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        capability_key_ : str

        capability_key : str

        default_strategy : CapabilityVersionPolicyDefaultStrategy

        allowed_versions : typing.Optional[typing.Sequence[CapabilityVersionPolicyAllowedVersionsItem]]

        compatibility_matrix : typing.Optional[typing.Dict[str, typing.Any]]

        deprecation_policy : typing.Optional[CapabilityVersionPolicyDeprecationPolicy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/admin/capabilities/{encode_path_param(capability_key_)}/version-policy",
            method="PUT",
            json={
                "capability_key": capability_key,
                "default_strategy": default_strategy,
                "allowed_versions": convert_and_respect_annotation_metadata(
                    object_=allowed_versions,
                    annotation=typing.Sequence[CapabilityVersionPolicyAllowedVersionsItem],
                    direction="write",
                ),
                "compatibility_matrix": compatibility_matrix,
                "deprecation_policy": convert_and_respect_annotation_metadata(
                    object_=deprecation_policy, annotation=CapabilityVersionPolicyDeprecationPolicy, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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
