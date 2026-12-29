

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.api_response_boolean import ApiResponseBoolean
from ..types.api_response_federation_config_info import ApiResponseFederationConfigInfo
from ..types.api_response_string import ApiResponseString
from ..types.federation_port import FederationPort
from ..types.mission import Mission
from ..types.v1tls import V1Tls
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFederationConfigApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_federation_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseFederationConfigInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseFederationConfigInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/federationconfig",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseFederationConfigInfo,
                    parse_obj_as(
                        type_=ApiResponseFederationConfigInfo,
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

    def modify_federation_config(
        self,
        *,
        server_port_enabled: typing.Optional[bool] = OMIT,
        server_portv1: typing.Optional[int] = OMIT,
        server_portv2: typing.Optional[int] = OMIT,
        server_port_enabledv2: typing.Optional[bool] = OMIT,
        truststore_path: typing.Optional[str] = OMIT,
        truststore_pass: typing.Optional[str] = OMIT,
        tls_version: typing.Optional[str] = OMIT,
        web_base_url: typing.Optional[str] = OMIT,
        allow_mission_federation: typing.Optional[bool] = OMIT,
        allow_data_feed_federation: typing.Optional[bool] = OMIT,
        allow_federated_delete: typing.Optional[bool] = OMIT,
        enable_mission_federation_disruption_tolerance: typing.Optional[bool] = OMIT,
        mission_federation_disruption_tolerance_recency_seconds: typing.Optional[int] = OMIT,
        mission_interval: typing.Optional[typing.Sequence[Mission]] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        v1ports: typing.Optional[typing.Sequence[FederationPort]] = OMIT,
        v1tls: typing.Optional[typing.Sequence[V1Tls]] = OMIT,
        enable_data_package_and_mission_file_filter: typing.Optional[bool] = OMIT,
        file_extension: typing.Optional[typing.Sequence[str]] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        enable_mission_federation_file_filter: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        server_port_enabled : typing.Optional[bool]

        server_portv1 : typing.Optional[int]

        server_portv2 : typing.Optional[int]

        server_port_enabledv2 : typing.Optional[bool]

        truststore_path : typing.Optional[str]

        truststore_pass : typing.Optional[str]

        tls_version : typing.Optional[str]

        web_base_url : typing.Optional[str]

        allow_mission_federation : typing.Optional[bool]

        allow_data_feed_federation : typing.Optional[bool]

        allow_federated_delete : typing.Optional[bool]

        enable_mission_federation_disruption_tolerance : typing.Optional[bool]

        mission_federation_disruption_tolerance_recency_seconds : typing.Optional[int]

        mission_interval : typing.Optional[typing.Sequence[Mission]]

        core_version : typing.Optional[int]

        v1ports : typing.Optional[typing.Sequence[FederationPort]]

        v1tls : typing.Optional[typing.Sequence[V1Tls]]

        enable_data_package_and_mission_file_filter : typing.Optional[bool]

        file_extension : typing.Optional[typing.Sequence[str]]

        enabled : typing.Optional[bool]

        enable_mission_federation_file_filter : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseString]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/federationconfig",
            method="PUT",
            json={
                "serverPortEnabled": server_port_enabled,
                "serverPortv1": server_portv1,
                "serverPortv2": server_portv2,
                "serverPortEnabledv2": server_port_enabledv2,
                "truststorePath": truststore_path,
                "truststorePass": truststore_pass,
                "tlsVersion": tls_version,
                "webBaseURL": web_base_url,
                "allowMissionFederation": allow_mission_federation,
                "allowDataFeedFederation": allow_data_feed_federation,
                "allowFederatedDelete": allow_federated_delete,
                "enableMissionFederationDisruptionTolerance": enable_mission_federation_disruption_tolerance,
                "missionFederationDisruptionToleranceRecencySeconds": mission_federation_disruption_tolerance_recency_seconds,
                "missionInterval": convert_and_respect_annotation_metadata(
                    object_=mission_interval, annotation=typing.Sequence[Mission], direction="write"
                ),
                "coreVersion": core_version,
                "v1Ports": convert_and_respect_annotation_metadata(
                    object_=v1ports, annotation=typing.Sequence[FederationPort], direction="write"
                ),
                "v1Tls": convert_and_respect_annotation_metadata(
                    object_=v1tls, annotation=typing.Sequence[V1Tls], direction="write"
                ),
                "enableDataPackageAndMissionFileFilter": enable_data_package_and_mission_file_filter,
                "fileExtension": file_extension,
                "enabled": enabled,
                "enableMissionFederationFileFilter": enable_mission_federation_file_filter,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseString,
                    parse_obj_as(
                        type_=ApiResponseString,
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

    def verify_federation_truststore(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseBoolean]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseBoolean]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/federationconfig/verify",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseBoolean,
                    parse_obj_as(
                        type_=ApiResponseBoolean,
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


class AsyncRawFederationConfigApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_federation_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseFederationConfigInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseFederationConfigInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/federationconfig",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseFederationConfigInfo,
                    parse_obj_as(
                        type_=ApiResponseFederationConfigInfo,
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

    async def modify_federation_config(
        self,
        *,
        server_port_enabled: typing.Optional[bool] = OMIT,
        server_portv1: typing.Optional[int] = OMIT,
        server_portv2: typing.Optional[int] = OMIT,
        server_port_enabledv2: typing.Optional[bool] = OMIT,
        truststore_path: typing.Optional[str] = OMIT,
        truststore_pass: typing.Optional[str] = OMIT,
        tls_version: typing.Optional[str] = OMIT,
        web_base_url: typing.Optional[str] = OMIT,
        allow_mission_federation: typing.Optional[bool] = OMIT,
        allow_data_feed_federation: typing.Optional[bool] = OMIT,
        allow_federated_delete: typing.Optional[bool] = OMIT,
        enable_mission_federation_disruption_tolerance: typing.Optional[bool] = OMIT,
        mission_federation_disruption_tolerance_recency_seconds: typing.Optional[int] = OMIT,
        mission_interval: typing.Optional[typing.Sequence[Mission]] = OMIT,
        core_version: typing.Optional[int] = OMIT,
        v1ports: typing.Optional[typing.Sequence[FederationPort]] = OMIT,
        v1tls: typing.Optional[typing.Sequence[V1Tls]] = OMIT,
        enable_data_package_and_mission_file_filter: typing.Optional[bool] = OMIT,
        file_extension: typing.Optional[typing.Sequence[str]] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        enable_mission_federation_file_filter: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseString]:
        """
        Parameters
        ----------
        server_port_enabled : typing.Optional[bool]

        server_portv1 : typing.Optional[int]

        server_portv2 : typing.Optional[int]

        server_port_enabledv2 : typing.Optional[bool]

        truststore_path : typing.Optional[str]

        truststore_pass : typing.Optional[str]

        tls_version : typing.Optional[str]

        web_base_url : typing.Optional[str]

        allow_mission_federation : typing.Optional[bool]

        allow_data_feed_federation : typing.Optional[bool]

        allow_federated_delete : typing.Optional[bool]

        enable_mission_federation_disruption_tolerance : typing.Optional[bool]

        mission_federation_disruption_tolerance_recency_seconds : typing.Optional[int]

        mission_interval : typing.Optional[typing.Sequence[Mission]]

        core_version : typing.Optional[int]

        v1ports : typing.Optional[typing.Sequence[FederationPort]]

        v1tls : typing.Optional[typing.Sequence[V1Tls]]

        enable_data_package_and_mission_file_filter : typing.Optional[bool]

        file_extension : typing.Optional[typing.Sequence[str]]

        enabled : typing.Optional[bool]

        enable_mission_federation_file_filter : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseString]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/federationconfig",
            method="PUT",
            json={
                "serverPortEnabled": server_port_enabled,
                "serverPortv1": server_portv1,
                "serverPortv2": server_portv2,
                "serverPortEnabledv2": server_port_enabledv2,
                "truststorePath": truststore_path,
                "truststorePass": truststore_pass,
                "tlsVersion": tls_version,
                "webBaseURL": web_base_url,
                "allowMissionFederation": allow_mission_federation,
                "allowDataFeedFederation": allow_data_feed_federation,
                "allowFederatedDelete": allow_federated_delete,
                "enableMissionFederationDisruptionTolerance": enable_mission_federation_disruption_tolerance,
                "missionFederationDisruptionToleranceRecencySeconds": mission_federation_disruption_tolerance_recency_seconds,
                "missionInterval": convert_and_respect_annotation_metadata(
                    object_=mission_interval, annotation=typing.Sequence[Mission], direction="write"
                ),
                "coreVersion": core_version,
                "v1Ports": convert_and_respect_annotation_metadata(
                    object_=v1ports, annotation=typing.Sequence[FederationPort], direction="write"
                ),
                "v1Tls": convert_and_respect_annotation_metadata(
                    object_=v1tls, annotation=typing.Sequence[V1Tls], direction="write"
                ),
                "enableDataPackageAndMissionFileFilter": enable_data_package_and_mission_file_filter,
                "fileExtension": file_extension,
                "enabled": enabled,
                "enableMissionFederationFileFilter": enable_mission_federation_file_filter,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseString,
                    parse_obj_as(
                        type_=ApiResponseString,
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

    async def verify_federation_truststore(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseBoolean]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseBoolean]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/federationconfig/verify",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseBoolean,
                    parse_obj_as(
                        type_=ApiResponseBoolean,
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
