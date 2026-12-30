

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from .types.get_api_v2robot_capabilities_current_statistics_capability_properties_response import (
    GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponse,
)
from .types.get_api_v2robot_capabilities_current_statistics_capability_response_item import (
    GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItem,
)
from pydantic import ValidationError


class RawCurrentStatisticsCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_statistics_about_the_current_or_last_task(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItem]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItem]]
            Ok
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/CurrentStatisticsCapability",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItem],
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

    def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponse]
            Ok
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/CurrentStatisticsCapability/properties",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponse,
                    parse_obj_as(
                        type_=GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponse,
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


class AsyncRawCurrentStatisticsCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_statistics_about_the_current_or_last_task(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItem]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItem]]
            Ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/CurrentStatisticsCapability",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItem],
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

    async def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponse]
            Ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/CurrentStatisticsCapability/properties",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponse,
                    parse_obj_as(
                        type_=GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponse,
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
