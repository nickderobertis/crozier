

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.activity_response_dto import ActivityResponseDto
from ..types.activity_statistics_response_dto import ActivityStatisticsResponseDto
from ..types.reaction_level import ReactionLevel
from ..types.reaction_type import ReactionType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawActivitiesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_activities(
        self,
        *,
        album_id: str,
        asset_id: typing.Optional[str] = None,
        level: typing.Optional[ReactionLevel] = None,
        type: typing.Optional[ReactionType] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ActivityResponseDto]]:
        """
        Returns a list of activities for the selected asset or album. The activities are returned in sorted order, with the oldest activities appearing first.

        Parameters
        ----------
        album_id : str
            Album ID

        asset_id : typing.Optional[str]
            Asset ID (if activity is for an asset)

        level : typing.Optional[ReactionLevel]

        type : typing.Optional[ReactionType]

        user_id : typing.Optional[str]
            Filter by user ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ActivityResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "activities",
            method="GET",
            params={
                "albumId": album_id,
                "assetId": asset_id,
                "level": level,
                "type": type,
                "userId": user_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ActivityResponseDto],
                    parse_obj_as(
                        type_=typing.List[ActivityResponseDto],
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

    def create_activity(
        self,
        *,
        album_id: str,
        type: ReactionType,
        asset_id: typing.Optional[str] = OMIT,
        comment: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ActivityResponseDto]:
        """
        Create a like or a comment for an album, or an asset in an album.

        Parameters
        ----------
        album_id : str
            Album ID

        type : ReactionType

        asset_id : typing.Optional[str]
            Asset ID (if activity is for an asset)

        comment : typing.Optional[str]
            Comment text (required if type is comment)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActivityResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "activities",
            method="POST",
            json={
                "albumId": album_id,
                "assetId": asset_id,
                "comment": comment,
                "type": type,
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
                    ActivityResponseDto,
                    parse_obj_as(
                        type_=ActivityResponseDto,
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

    def get_activity_statistics(
        self,
        *,
        album_id: str,
        asset_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ActivityStatisticsResponseDto]:
        """
        Returns the number of likes and comments for a given album or asset in an album.

        Parameters
        ----------
        album_id : str
            Album ID

        asset_id : typing.Optional[str]
            Asset ID (if activity is for an asset)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ActivityStatisticsResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "activities/statistics",
            method="GET",
            params={
                "albumId": album_id,
                "assetId": asset_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActivityStatisticsResponseDto,
                    parse_obj_as(
                        type_=ActivityStatisticsResponseDto,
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

    def delete_activity(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Removes a like or comment from a given album or asset in an album.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"activities/{encode_path_param(id)}",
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


class AsyncRawActivitiesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_activities(
        self,
        *,
        album_id: str,
        asset_id: typing.Optional[str] = None,
        level: typing.Optional[ReactionLevel] = None,
        type: typing.Optional[ReactionType] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ActivityResponseDto]]:
        """
        Returns a list of activities for the selected asset or album. The activities are returned in sorted order, with the oldest activities appearing first.

        Parameters
        ----------
        album_id : str
            Album ID

        asset_id : typing.Optional[str]
            Asset ID (if activity is for an asset)

        level : typing.Optional[ReactionLevel]

        type : typing.Optional[ReactionType]

        user_id : typing.Optional[str]
            Filter by user ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ActivityResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "activities",
            method="GET",
            params={
                "albumId": album_id,
                "assetId": asset_id,
                "level": level,
                "type": type,
                "userId": user_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ActivityResponseDto],
                    parse_obj_as(
                        type_=typing.List[ActivityResponseDto],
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

    async def create_activity(
        self,
        *,
        album_id: str,
        type: ReactionType,
        asset_id: typing.Optional[str] = OMIT,
        comment: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ActivityResponseDto]:
        """
        Create a like or a comment for an album, or an asset in an album.

        Parameters
        ----------
        album_id : str
            Album ID

        type : ReactionType

        asset_id : typing.Optional[str]
            Asset ID (if activity is for an asset)

        comment : typing.Optional[str]
            Comment text (required if type is comment)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActivityResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "activities",
            method="POST",
            json={
                "albumId": album_id,
                "assetId": asset_id,
                "comment": comment,
                "type": type,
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
                    ActivityResponseDto,
                    parse_obj_as(
                        type_=ActivityResponseDto,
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

    async def get_activity_statistics(
        self,
        *,
        album_id: str,
        asset_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ActivityStatisticsResponseDto]:
        """
        Returns the number of likes and comments for a given album or asset in an album.

        Parameters
        ----------
        album_id : str
            Album ID

        asset_id : typing.Optional[str]
            Asset ID (if activity is for an asset)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ActivityStatisticsResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "activities/statistics",
            method="GET",
            params={
                "albumId": album_id,
                "assetId": asset_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActivityStatisticsResponseDto,
                    parse_obj_as(
                        type_=ActivityStatisticsResponseDto,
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

    async def delete_activity(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Removes a like or comment from a given album or asset in an album.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"activities/{encode_path_param(id)}",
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
