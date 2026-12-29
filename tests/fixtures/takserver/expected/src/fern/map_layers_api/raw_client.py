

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
from ..types.api_response_collection_map_layer import ApiResponseCollectionMapLayer
from ..types.api_response_map_layer import ApiResponseMapLayer
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawMapLayersApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_map_layer1(
        self,
        *,
        min_zoom: typing.Optional[int] = OMIT,
        max_zoom: typing.Optional[int] = OMIT,
        north: typing.Optional[float] = OMIT,
        south: typing.Optional[float] = OMIT,
        east: typing.Optional[float] = OMIT,
        west: typing.Optional[float] = OMIT,
        uid: typing.Optional[str] = OMIT,
        creator_uid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        tile_type: typing.Optional[str] = OMIT,
        server_parts: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        tile_update: typing.Optional[str] = OMIT,
        additional_parameters: typing.Optional[str] = OMIT,
        coordinate_system: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        layers: typing.Optional[str] = OMIT,
        path: typing.Optional[str] = OMIT,
        after: typing.Optional[str] = OMIT,
        opacity: typing.Optional[int] = OMIT,
        create_time: typing.Optional[dt.datetime] = OMIT,
        modified_time: typing.Optional[dt.datetime] = OMIT,
        default_layer: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        ignore_errors: typing.Optional[bool] = OMIT,
        invert_y_coordinate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseMapLayer]:
        """
        Parameters
        ----------
        min_zoom : typing.Optional[int]

        max_zoom : typing.Optional[int]

        north : typing.Optional[float]

        south : typing.Optional[float]

        east : typing.Optional[float]

        west : typing.Optional[float]

        uid : typing.Optional[str]

        creator_uid : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[str]

        url : typing.Optional[str]

        tile_type : typing.Optional[str]

        server_parts : typing.Optional[str]

        background_color : typing.Optional[str]

        tile_update : typing.Optional[str]

        additional_parameters : typing.Optional[str]

        coordinate_system : typing.Optional[str]

        version : typing.Optional[str]

        layers : typing.Optional[str]

        path : typing.Optional[str]

        after : typing.Optional[str]

        opacity : typing.Optional[int]

        create_time : typing.Optional[dt.datetime]

        modified_time : typing.Optional[dt.datetime]

        default_layer : typing.Optional[bool]

        enabled : typing.Optional[bool]

        ignore_errors : typing.Optional[bool]

        invert_y_coordinate : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMapLayer]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/maplayers",
            method="POST",
            json={
                "minZoom": min_zoom,
                "maxZoom": max_zoom,
                "north": north,
                "south": south,
                "east": east,
                "west": west,
                "uid": uid,
                "creatorUid": creator_uid,
                "name": name,
                "description": description,
                "type": type,
                "url": url,
                "tileType": tile_type,
                "serverParts": server_parts,
                "backgroundColor": background_color,
                "tileUpdate": tile_update,
                "additionalParameters": additional_parameters,
                "coordinateSystem": coordinate_system,
                "version": version,
                "layers": layers,
                "path": path,
                "after": after,
                "opacity": opacity,
                "createTime": create_time,
                "modifiedTime": modified_time,
                "defaultLayer": default_layer,
                "enabled": enabled,
                "ignoreErrors": ignore_errors,
                "invertYCoordinate": invert_y_coordinate,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMapLayer,
                    parse_obj_as(
                        type_=ApiResponseMapLayer,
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

    def update_map_layer1(
        self,
        *,
        min_zoom: typing.Optional[int] = OMIT,
        max_zoom: typing.Optional[int] = OMIT,
        north: typing.Optional[float] = OMIT,
        south: typing.Optional[float] = OMIT,
        east: typing.Optional[float] = OMIT,
        west: typing.Optional[float] = OMIT,
        uid: typing.Optional[str] = OMIT,
        creator_uid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        tile_type: typing.Optional[str] = OMIT,
        server_parts: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        tile_update: typing.Optional[str] = OMIT,
        additional_parameters: typing.Optional[str] = OMIT,
        coordinate_system: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        layers: typing.Optional[str] = OMIT,
        path: typing.Optional[str] = OMIT,
        after: typing.Optional[str] = OMIT,
        opacity: typing.Optional[int] = OMIT,
        create_time: typing.Optional[dt.datetime] = OMIT,
        modified_time: typing.Optional[dt.datetime] = OMIT,
        default_layer: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        ignore_errors: typing.Optional[bool] = OMIT,
        invert_y_coordinate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponseMapLayer]:
        """
        Parameters
        ----------
        min_zoom : typing.Optional[int]

        max_zoom : typing.Optional[int]

        north : typing.Optional[float]

        south : typing.Optional[float]

        east : typing.Optional[float]

        west : typing.Optional[float]

        uid : typing.Optional[str]

        creator_uid : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[str]

        url : typing.Optional[str]

        tile_type : typing.Optional[str]

        server_parts : typing.Optional[str]

        background_color : typing.Optional[str]

        tile_update : typing.Optional[str]

        additional_parameters : typing.Optional[str]

        coordinate_system : typing.Optional[str]

        version : typing.Optional[str]

        layers : typing.Optional[str]

        path : typing.Optional[str]

        after : typing.Optional[str]

        opacity : typing.Optional[int]

        create_time : typing.Optional[dt.datetime]

        modified_time : typing.Optional[dt.datetime]

        default_layer : typing.Optional[bool]

        enabled : typing.Optional[bool]

        ignore_errors : typing.Optional[bool]

        invert_y_coordinate : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMapLayer]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/maplayers",
            method="PUT",
            json={
                "minZoom": min_zoom,
                "maxZoom": max_zoom,
                "north": north,
                "south": south,
                "east": east,
                "west": west,
                "uid": uid,
                "creatorUid": creator_uid,
                "name": name,
                "description": description,
                "type": type,
                "url": url,
                "tileType": tile_type,
                "serverParts": server_parts,
                "backgroundColor": background_color,
                "tileUpdate": tile_update,
                "additionalParameters": additional_parameters,
                "coordinateSystem": coordinate_system,
                "version": version,
                "layers": layers,
                "path": path,
                "after": after,
                "opacity": opacity,
                "createTime": create_time,
                "modifiedTime": modified_time,
                "defaultLayer": default_layer,
                "enabled": enabled,
                "ignoreErrors": ignore_errors,
                "invertYCoordinate": invert_y_coordinate,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMapLayer,
                    parse_obj_as(
                        type_=ApiResponseMapLayer,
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

    def get_map_layer_for_uid(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseMapLayer]:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseMapLayer]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/maplayers/{encode_path_param(uid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMapLayer,
                    parse_obj_as(
                        type_=ApiResponseMapLayer,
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

    def delete_map_layer1(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"Marti/api/maplayers/{encode_path_param(uid)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_all_map_layers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApiResponseCollectionMapLayer]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponseCollectionMapLayer]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "Marti/api/maplayers/all",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseCollectionMapLayer,
                    parse_obj_as(
                        type_=ApiResponseCollectionMapLayer,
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


class AsyncRawMapLayersApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_map_layer1(
        self,
        *,
        min_zoom: typing.Optional[int] = OMIT,
        max_zoom: typing.Optional[int] = OMIT,
        north: typing.Optional[float] = OMIT,
        south: typing.Optional[float] = OMIT,
        east: typing.Optional[float] = OMIT,
        west: typing.Optional[float] = OMIT,
        uid: typing.Optional[str] = OMIT,
        creator_uid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        tile_type: typing.Optional[str] = OMIT,
        server_parts: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        tile_update: typing.Optional[str] = OMIT,
        additional_parameters: typing.Optional[str] = OMIT,
        coordinate_system: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        layers: typing.Optional[str] = OMIT,
        path: typing.Optional[str] = OMIT,
        after: typing.Optional[str] = OMIT,
        opacity: typing.Optional[int] = OMIT,
        create_time: typing.Optional[dt.datetime] = OMIT,
        modified_time: typing.Optional[dt.datetime] = OMIT,
        default_layer: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        ignore_errors: typing.Optional[bool] = OMIT,
        invert_y_coordinate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseMapLayer]:
        """
        Parameters
        ----------
        min_zoom : typing.Optional[int]

        max_zoom : typing.Optional[int]

        north : typing.Optional[float]

        south : typing.Optional[float]

        east : typing.Optional[float]

        west : typing.Optional[float]

        uid : typing.Optional[str]

        creator_uid : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[str]

        url : typing.Optional[str]

        tile_type : typing.Optional[str]

        server_parts : typing.Optional[str]

        background_color : typing.Optional[str]

        tile_update : typing.Optional[str]

        additional_parameters : typing.Optional[str]

        coordinate_system : typing.Optional[str]

        version : typing.Optional[str]

        layers : typing.Optional[str]

        path : typing.Optional[str]

        after : typing.Optional[str]

        opacity : typing.Optional[int]

        create_time : typing.Optional[dt.datetime]

        modified_time : typing.Optional[dt.datetime]

        default_layer : typing.Optional[bool]

        enabled : typing.Optional[bool]

        ignore_errors : typing.Optional[bool]

        invert_y_coordinate : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMapLayer]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/maplayers",
            method="POST",
            json={
                "minZoom": min_zoom,
                "maxZoom": max_zoom,
                "north": north,
                "south": south,
                "east": east,
                "west": west,
                "uid": uid,
                "creatorUid": creator_uid,
                "name": name,
                "description": description,
                "type": type,
                "url": url,
                "tileType": tile_type,
                "serverParts": server_parts,
                "backgroundColor": background_color,
                "tileUpdate": tile_update,
                "additionalParameters": additional_parameters,
                "coordinateSystem": coordinate_system,
                "version": version,
                "layers": layers,
                "path": path,
                "after": after,
                "opacity": opacity,
                "createTime": create_time,
                "modifiedTime": modified_time,
                "defaultLayer": default_layer,
                "enabled": enabled,
                "ignoreErrors": ignore_errors,
                "invertYCoordinate": invert_y_coordinate,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMapLayer,
                    parse_obj_as(
                        type_=ApiResponseMapLayer,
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

    async def update_map_layer1(
        self,
        *,
        min_zoom: typing.Optional[int] = OMIT,
        max_zoom: typing.Optional[int] = OMIT,
        north: typing.Optional[float] = OMIT,
        south: typing.Optional[float] = OMIT,
        east: typing.Optional[float] = OMIT,
        west: typing.Optional[float] = OMIT,
        uid: typing.Optional[str] = OMIT,
        creator_uid: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        tile_type: typing.Optional[str] = OMIT,
        server_parts: typing.Optional[str] = OMIT,
        background_color: typing.Optional[str] = OMIT,
        tile_update: typing.Optional[str] = OMIT,
        additional_parameters: typing.Optional[str] = OMIT,
        coordinate_system: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        layers: typing.Optional[str] = OMIT,
        path: typing.Optional[str] = OMIT,
        after: typing.Optional[str] = OMIT,
        opacity: typing.Optional[int] = OMIT,
        create_time: typing.Optional[dt.datetime] = OMIT,
        modified_time: typing.Optional[dt.datetime] = OMIT,
        default_layer: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        ignore_errors: typing.Optional[bool] = OMIT,
        invert_y_coordinate: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponseMapLayer]:
        """
        Parameters
        ----------
        min_zoom : typing.Optional[int]

        max_zoom : typing.Optional[int]

        north : typing.Optional[float]

        south : typing.Optional[float]

        east : typing.Optional[float]

        west : typing.Optional[float]

        uid : typing.Optional[str]

        creator_uid : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[str]

        url : typing.Optional[str]

        tile_type : typing.Optional[str]

        server_parts : typing.Optional[str]

        background_color : typing.Optional[str]

        tile_update : typing.Optional[str]

        additional_parameters : typing.Optional[str]

        coordinate_system : typing.Optional[str]

        version : typing.Optional[str]

        layers : typing.Optional[str]

        path : typing.Optional[str]

        after : typing.Optional[str]

        opacity : typing.Optional[int]

        create_time : typing.Optional[dt.datetime]

        modified_time : typing.Optional[dt.datetime]

        default_layer : typing.Optional[bool]

        enabled : typing.Optional[bool]

        ignore_errors : typing.Optional[bool]

        invert_y_coordinate : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMapLayer]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/maplayers",
            method="PUT",
            json={
                "minZoom": min_zoom,
                "maxZoom": max_zoom,
                "north": north,
                "south": south,
                "east": east,
                "west": west,
                "uid": uid,
                "creatorUid": creator_uid,
                "name": name,
                "description": description,
                "type": type,
                "url": url,
                "tileType": tile_type,
                "serverParts": server_parts,
                "backgroundColor": background_color,
                "tileUpdate": tile_update,
                "additionalParameters": additional_parameters,
                "coordinateSystem": coordinate_system,
                "version": version,
                "layers": layers,
                "path": path,
                "after": after,
                "opacity": opacity,
                "createTime": create_time,
                "modifiedTime": modified_time,
                "defaultLayer": default_layer,
                "enabled": enabled,
                "ignoreErrors": ignore_errors,
                "invertYCoordinate": invert_y_coordinate,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMapLayer,
                    parse_obj_as(
                        type_=ApiResponseMapLayer,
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

    async def get_map_layer_for_uid(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseMapLayer]:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseMapLayer]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/maplayers/{encode_path_param(uid)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseMapLayer,
                    parse_obj_as(
                        type_=ApiResponseMapLayer,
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

    async def delete_map_layer1(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"Marti/api/maplayers/{encode_path_param(uid)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_all_map_layers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApiResponseCollectionMapLayer]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponseCollectionMapLayer]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "Marti/api/maplayers/all",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiResponseCollectionMapLayer,
                    parse_obj_as(
                        type_=ApiResponseCollectionMapLayer,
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
