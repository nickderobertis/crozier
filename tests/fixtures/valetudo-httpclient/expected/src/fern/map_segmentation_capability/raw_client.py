

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from .types.get_api_v2robot_capabilities_map_segmentation_capability_properties_response import (
    GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponse,
)
from .types.get_api_v2robot_capabilities_map_segmentation_capability_response_item import (
    GetApiV2RobotCapabilitiesMapSegmentationCapabilityResponseItem,
)
from .types.put_api_v2robot_capabilities_map_segmentation_capability_request_action import (
    PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawMapSegmentationCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_available_map_segments(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[GetApiV2RobotCapabilitiesMapSegmentationCapabilityResponseItem]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[GetApiV2RobotCapabilitiesMapSegmentationCapabilityResponseItem]]
            Ok
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/MapSegmentationCapability",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetApiV2RobotCapabilitiesMapSegmentationCapabilityResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetApiV2RobotCapabilitiesMapSegmentationCapabilityResponseItem],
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

    def clean_map_segments(
        self,
        *,
        segment_ids: typing.Sequence[str],
        action: typing.Optional[PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction] = OMIT,
        iterations: typing.Optional[float] = OMIT,
        custom_order: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        segment_ids : typing.Sequence[str]

        action : typing.Optional[PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction]

        iterations : typing.Optional[float]
            The iteration value applies to all specified Segment IDs. Defaults to 1.

        custom_order : typing.Optional[bool]
            Whether or not Segments should be cleaned in order of ID appearance in the Array. Defaults to false. (Needs firmware support)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/MapSegmentationCapability",
            method="PUT",
            json={
                "action": action,
                "segment_ids": segment_ids,
                "iterations": iterations,
                "customOrder": custom_order,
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
    ) -> HttpResponse[GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponse]
            Ok
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/MapSegmentationCapability/properties",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponse,
                    parse_obj_as(
                        type_=GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponse,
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


class AsyncRawMapSegmentationCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_available_map_segments(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[GetApiV2RobotCapabilitiesMapSegmentationCapabilityResponseItem]]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[GetApiV2RobotCapabilitiesMapSegmentationCapabilityResponseItem]]
            Ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/MapSegmentationCapability",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[GetApiV2RobotCapabilitiesMapSegmentationCapabilityResponseItem],
                    parse_obj_as(
                        type_=typing.List[GetApiV2RobotCapabilitiesMapSegmentationCapabilityResponseItem],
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

    async def clean_map_segments(
        self,
        *,
        segment_ids: typing.Sequence[str],
        action: typing.Optional[PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction] = OMIT,
        iterations: typing.Optional[float] = OMIT,
        custom_order: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        segment_ids : typing.Sequence[str]

        action : typing.Optional[PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction]

        iterations : typing.Optional[float]
            The iteration value applies to all specified Segment IDs. Defaults to 1.

        custom_order : typing.Optional[bool]
            Whether or not Segments should be cleaned in order of ID appearance in the Array. Defaults to false. (Needs firmware support)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/MapSegmentationCapability",
            method="PUT",
            json={
                "action": action,
                "segment_ids": segment_ids,
                "iterations": iterations,
                "customOrder": custom_order,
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
    ) -> AsyncHttpResponse[GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponse]
            Ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/MapSegmentationCapability/properties",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponse,
                    parse_obj_as(
                        type_=GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponse,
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
