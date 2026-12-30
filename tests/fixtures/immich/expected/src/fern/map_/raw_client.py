

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.map_marker_response_dto import MapMarkerResponseDto
from ..types.map_reverse_geocode_response_dto import MapReverseGeocodeResponseDto
from pydantic import ValidationError


class RawMapClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_map_markers(
        self,
        *,
        file_created_after: typing.Optional[dt.datetime] = None,
        file_created_before: typing.Optional[dt.datetime] = None,
        is_archived: typing.Optional[bool] = None,
        is_favorite: typing.Optional[bool] = None,
        with_partners: typing.Optional[bool] = None,
        with_shared_albums: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[MapMarkerResponseDto]]:
        """
        Retrieve a list of latitude and longitude coordinates for every asset with location data.

        Parameters
        ----------
        file_created_after : typing.Optional[dt.datetime]
            Filter assets created after this date

        file_created_before : typing.Optional[dt.datetime]
            Filter assets created before this date

        is_archived : typing.Optional[bool]
            Filter by archived status

        is_favorite : typing.Optional[bool]
            Filter by favorite status

        with_partners : typing.Optional[bool]
            Include partner assets

        with_shared_albums : typing.Optional[bool]
            Include shared album assets

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[MapMarkerResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "map/markers",
            method="GET",
            params={
                "fileCreatedAfter": serialize_datetime(file_created_after) if file_created_after is not None else None,
                "fileCreatedBefore": serialize_datetime(file_created_before)
                if file_created_before is not None
                else None,
                "isArchived": is_archived,
                "isFavorite": is_favorite,
                "withPartners": with_partners,
                "withSharedAlbums": with_shared_albums,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MapMarkerResponseDto],
                    parse_obj_as(
                        type_=typing.List[MapMarkerResponseDto],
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

    def reverse_geocode(
        self, *, lat: float, lon: float, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[MapReverseGeocodeResponseDto]]:
        """
        Retrieve location information (e.g., city, country) for given latitude and longitude coordinates.

        Parameters
        ----------
        lat : float
            Latitude (-90 to 90)

        lon : float
            Longitude (-180 to 180)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[MapReverseGeocodeResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "map/reverse-geocode",
            method="GET",
            params={
                "lat": lat,
                "lon": lon,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MapReverseGeocodeResponseDto],
                    parse_obj_as(
                        type_=typing.List[MapReverseGeocodeResponseDto],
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


class AsyncRawMapClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_map_markers(
        self,
        *,
        file_created_after: typing.Optional[dt.datetime] = None,
        file_created_before: typing.Optional[dt.datetime] = None,
        is_archived: typing.Optional[bool] = None,
        is_favorite: typing.Optional[bool] = None,
        with_partners: typing.Optional[bool] = None,
        with_shared_albums: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[MapMarkerResponseDto]]:
        """
        Retrieve a list of latitude and longitude coordinates for every asset with location data.

        Parameters
        ----------
        file_created_after : typing.Optional[dt.datetime]
            Filter assets created after this date

        file_created_before : typing.Optional[dt.datetime]
            Filter assets created before this date

        is_archived : typing.Optional[bool]
            Filter by archived status

        is_favorite : typing.Optional[bool]
            Filter by favorite status

        with_partners : typing.Optional[bool]
            Include partner assets

        with_shared_albums : typing.Optional[bool]
            Include shared album assets

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[MapMarkerResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "map/markers",
            method="GET",
            params={
                "fileCreatedAfter": serialize_datetime(file_created_after) if file_created_after is not None else None,
                "fileCreatedBefore": serialize_datetime(file_created_before)
                if file_created_before is not None
                else None,
                "isArchived": is_archived,
                "isFavorite": is_favorite,
                "withPartners": with_partners,
                "withSharedAlbums": with_shared_albums,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MapMarkerResponseDto],
                    parse_obj_as(
                        type_=typing.List[MapMarkerResponseDto],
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

    async def reverse_geocode(
        self, *, lat: float, lon: float, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[MapReverseGeocodeResponseDto]]:
        """
        Retrieve location information (e.g., city, country) for given latitude and longitude coordinates.

        Parameters
        ----------
        lat : float
            Latitude (-90 to 90)

        lon : float
            Longitude (-180 to 180)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[MapReverseGeocodeResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "map/reverse-geocode",
            method="GET",
            params={
                "lat": lat,
                "lon": lon,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[MapReverseGeocodeResponseDto],
                    parse_obj_as(
                        type_=typing.List[MapReverseGeocodeResponseDto],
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
