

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
from .types.get_api_v2robot_capabilities_zone_cleaning_capability_properties_response import (
    GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse,
)
from .types.put_api_v2robot_capabilities_zone_cleaning_capability_request_action import (
    PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction,
)
from .types.put_api_v2robot_capabilities_zone_cleaning_capability_request_zones_item import (
    PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawZoneCleaningCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def clean_one_or_more_zones(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction] = OMIT,
        zones: typing.Optional[typing.Sequence[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem]] = OMIT,
        iterations: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction]

        zones : typing.Optional[typing.Sequence[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem]]
            Zones clean

        iterations : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/ZoneCleaningCapability",
            method="PUT",
            json={
                "action": action,
                "zones": convert_and_respect_annotation_metadata(
                    object_=zones,
                    annotation=typing.Sequence[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem],
                    direction="write",
                ),
                "iterations": iterations,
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
    ) -> HttpResponse[GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse]
            Ok
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/ZoneCleaningCapability/properties",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse,
                    parse_obj_as(
                        type_=GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse,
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


class AsyncRawZoneCleaningCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def clean_one_or_more_zones(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction] = OMIT,
        zones: typing.Optional[typing.Sequence[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem]] = OMIT,
        iterations: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction]

        zones : typing.Optional[typing.Sequence[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem]]
            Zones clean

        iterations : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/ZoneCleaningCapability",
            method="PUT",
            json={
                "action": action,
                "zones": convert_and_respect_annotation_metadata(
                    object_=zones,
                    annotation=typing.Sequence[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem],
                    direction="write",
                ),
                "iterations": iterations,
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
    ) -> AsyncHttpResponse[GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse]
            Ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2/robot/capabilities/ZoneCleaningCapability/properties",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse,
                    parse_obj_as(
                        type_=GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse,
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
