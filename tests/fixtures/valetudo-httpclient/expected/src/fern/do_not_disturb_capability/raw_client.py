

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from .types.get_api_v2robot_capabilities_do_not_disturb_capability_response import (
    GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponse,
)
from .types.put_api_v2robot_capabilities_do_not_disturb_capability_request_end import (
    PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestEnd,
)
from .types.put_api_v2robot_capabilities_do_not_disturb_capability_request_start import (
    PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestStart,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDoNotDisturbCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_do_not_disturb_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponse]
            Ok
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/DoNotDisturbCapability",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponse,
                    parse_obj_as(
                        type_=GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponse,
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

    def set_do_not_disturb_configuration(
        self,
        *,
        enabled: typing.Optional[bool] = OMIT,
        start: typing.Optional[PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestStart] = OMIT,
        end: typing.Optional[PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestEnd] = OMIT,
        meta_data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        enabled : typing.Optional[bool]

        start : typing.Optional[PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestStart]

        end : typing.Optional[PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestEnd]

        meta_data : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/DoNotDisturbCapability",
            method="PUT",
            json={
                "enabled": enabled,
                "start": convert_and_respect_annotation_metadata(
                    object_=start,
                    annotation=PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestStart,
                    direction="write",
                ),
                "end": convert_and_respect_annotation_metadata(
                    object_=end, annotation=PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestEnd, direction="write"
                ),
                "metaData": meta_data,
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
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, typing.Any]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, typing.Any]]
            Ok
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/DoNotDisturbCapability/properties",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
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


class AsyncRawDoNotDisturbCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_do_not_disturb_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponse]
            Ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/DoNotDisturbCapability",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponse,
                    parse_obj_as(
                        type_=GetApiV2RobotCapabilitiesDoNotDisturbCapabilityResponse,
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

    async def set_do_not_disturb_configuration(
        self,
        *,
        enabled: typing.Optional[bool] = OMIT,
        start: typing.Optional[PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestStart] = OMIT,
        end: typing.Optional[PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestEnd] = OMIT,
        meta_data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        enabled : typing.Optional[bool]

        start : typing.Optional[PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestStart]

        end : typing.Optional[PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestEnd]

        meta_data : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/DoNotDisturbCapability",
            method="PUT",
            json={
                "enabled": enabled,
                "start": convert_and_respect_annotation_metadata(
                    object_=start,
                    annotation=PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestStart,
                    direction="write",
                ),
                "end": convert_and_respect_annotation_metadata(
                    object_=end, annotation=PutApiV2RobotCapabilitiesDoNotDisturbCapabilityRequestEnd, direction="write"
                ),
                "metaData": meta_data,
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
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, typing.Any]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, typing.Any]]
            Ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/DoNotDisturbCapability/properties",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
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
