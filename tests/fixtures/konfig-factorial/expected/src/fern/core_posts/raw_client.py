

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.internal_server_error import InternalServerError
from ..types.post import Post
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCorePostsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_posts(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[typing.List[Post]]:
        """
        This endpoint allows you to fetch a collection of posts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Post]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/posts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Post],
                    parse_obj_as(
                        type_=typing.List[Post],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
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

    def create_a_post(
        self,
        id_path_param: str,
        *,
        id: int,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        stars_at: typing.Optional[str] = OMIT,
        location: typing.Optional[str] = OMIT,
        send_notifications: typing.Optional[bool] = OMIT,
        delete_cover_image: typing.Optional[bool] = OMIT,
        image: typing.Optional[bytes] = OMIT,
        allow_comments_and_reactions: typing.Optional[bool] = OMIT,
        attachments: typing.Optional[bytes] = OMIT,
        deleted_attachments: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Post]]:
        """
        Create a Post

        Parameters
        ----------
        id_path_param : str
            (Required)

        id : int

        title : typing.Optional[str]

        description : typing.Optional[str]

        stars_at : typing.Optional[str]

        location : typing.Optional[str]

        send_notifications : typing.Optional[bool]

        delete_cover_image : typing.Optional[bool]

        image : typing.Optional[bytes]

        allow_comments_and_reactions : typing.Optional[bool]

        attachments : typing.Optional[bytes]

        deleted_attachments : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Post]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/posts/{encode_path_param(id_path_param)}",
            method="PUT",
            json={
                "id": id,
                "title": title,
                "description": description,
                "stars_at": stars_at,
                "location": location,
                "send_notifications": send_notifications,
                "delete_cover_image": delete_cover_image,
                "image": image,
                "allow_comments_and_reactions": allow_comments_and_reactions,
                "attachments": attachments,
                "deleted_attachments": deleted_attachments,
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
                    typing.List[Post],
                    parse_obj_as(
                        type_=typing.List[Post],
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

    def get_post(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[Post]:
        """
        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Post]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/posts/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Post,
                    parse_obj_as(
                        type_=Post,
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

    def delete_post(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[Post]:
        """
        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Post]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/posts/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Post,
                    parse_obj_as(
                        type_=Post,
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


class AsyncRawCorePostsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_posts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Post]]:
        """
        This endpoint allows you to fetch a collection of posts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Post]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/posts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Post],
                    parse_obj_as(
                        type_=typing.List[Post],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def create_a_post(
        self,
        id_path_param: str,
        *,
        id: int,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        stars_at: typing.Optional[str] = OMIT,
        location: typing.Optional[str] = OMIT,
        send_notifications: typing.Optional[bool] = OMIT,
        delete_cover_image: typing.Optional[bool] = OMIT,
        image: typing.Optional[bytes] = OMIT,
        allow_comments_and_reactions: typing.Optional[bool] = OMIT,
        attachments: typing.Optional[bytes] = OMIT,
        deleted_attachments: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Post]]:
        """
        Create a Post

        Parameters
        ----------
        id_path_param : str
            (Required)

        id : int

        title : typing.Optional[str]

        description : typing.Optional[str]

        stars_at : typing.Optional[str]

        location : typing.Optional[str]

        send_notifications : typing.Optional[bool]

        delete_cover_image : typing.Optional[bool]

        image : typing.Optional[bytes]

        allow_comments_and_reactions : typing.Optional[bool]

        attachments : typing.Optional[bytes]

        deleted_attachments : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Post]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/posts/{encode_path_param(id_path_param)}",
            method="PUT",
            json={
                "id": id,
                "title": title,
                "description": description,
                "stars_at": stars_at,
                "location": location,
                "send_notifications": send_notifications,
                "delete_cover_image": delete_cover_image,
                "image": image,
                "allow_comments_and_reactions": allow_comments_and_reactions,
                "attachments": attachments,
                "deleted_attachments": deleted_attachments,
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
                    typing.List[Post],
                    parse_obj_as(
                        type_=typing.List[Post],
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

    async def get_post(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Post]:
        """
        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Post]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/posts/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Post,
                    parse_obj_as(
                        type_=Post,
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

    async def delete_post(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Post]:
        """
        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Post]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/posts/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Post,
                    parse_obj_as(
                        type_=Post,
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
