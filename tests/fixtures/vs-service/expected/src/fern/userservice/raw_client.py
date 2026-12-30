

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.google_protobuf_empty import GoogleProtobufEmpty
from ..types.user_v1batch_get_users_response import UserV1BatchGetUsersResponse
from ..types.user_v1change_nickname_response import UserV1ChangeNicknameResponse
from ..types.user_v1search_users_response import UserV1SearchUsersResponse
from ..types.user_v1user import UserV1User
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawUserserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def searchusers(
        self, *, query: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UserV1SearchUsersResponse]:
        """
        Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        query : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserV1SearchUsersResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/users/search",
            method="GET",
            params={
                "query": query,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserV1SearchUsersResponse,
                    parse_obj_as(
                        type_=UserV1SearchUsersResponse,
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

    def getuser(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UserV1User]:
        """
        Errors:
           - NOT_FOUND (404): user not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserV1User]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/users/{encode_path_param(user_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserV1User,
                    parse_obj_as(
                        type_=UserV1User,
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

    def updateavatar(
        self,
        user_id_path_param: str,
        *,
        avatar: str,
        user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GoogleProtobufEmpty]:
        """
        Avatar must be at most 3MB and exactly 512x512 pixels; converted to WebP internally.

         Errors:
           - INVALID_ARGUMENT (400): avatar is empty; exceeds 3MB; invalid dimensions (must be 512x512)
           - PERMISSION_DENIED (403): cannot update another user's avatar
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): image processing, storage, or SSO failure

        Parameters
        ----------
        user_id_path_param : str

        avatar : str

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GoogleProtobufEmpty]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/users/{encode_path_param(user_id_path_param)}/avatar",
            method="POST",
            json={
                "avatar": avatar,
                "user_id": user_id,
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
                    GoogleProtobufEmpty,
                    parse_obj_as(
                        type_=GoogleProtobufEmpty,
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

    def changenickname(
        self,
        user_id_path_param: str,
        *,
        user_id: str,
        new_nickname: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UserV1ChangeNicknameResponse]:
        """
        Nickname must be 1-15 alphanumeric/underscore/dash characters.
         Change is subject to a 6-month cooldown per user.

         Errors:
           - INVALID_ARGUMENT (400): invalid nickname format; new nickname same as current
           - PERMISSION_DENIED (403): cannot change another user's nickname
           - FAILED_PRECONDITION (400): nickname change on cooldown; response includes next allowed date
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id_path_param : str

        user_id : str

        new_nickname : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserV1ChangeNicknameResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/users/{encode_path_param(user_id_path_param)}/nickname",
            method="PUT",
            json={
                "user_id": user_id,
                "new_nickname": new_nickname,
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
                    UserV1ChangeNicknameResponse,
                    parse_obj_as(
                        type_=UserV1ChangeNicknameResponse,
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

    def batchgetusers(
        self,
        *,
        user_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UserV1BatchGetUsersResponse]:
        """
        Returns only the users that were found; missing IDs are silently omitted.

         Errors:
           - INVALID_ARGUMENT (400): user_ids is empty or has more than 100 entries
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            At least 1 and at most 100 user IDs.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserV1BatchGetUsersResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/users:batchGet",
            method="GET",
            params={
                "user_ids": user_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserV1BatchGetUsersResponse,
                    parse_obj_as(
                        type_=UserV1BatchGetUsersResponse,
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


class AsyncRawUserserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def searchusers(
        self, *, query: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UserV1SearchUsersResponse]:
        """
        Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        query : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserV1SearchUsersResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/users/search",
            method="GET",
            params={
                "query": query,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserV1SearchUsersResponse,
                    parse_obj_as(
                        type_=UserV1SearchUsersResponse,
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

    async def getuser(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UserV1User]:
        """
        Errors:
           - NOT_FOUND (404): user not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserV1User]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/users/{encode_path_param(user_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserV1User,
                    parse_obj_as(
                        type_=UserV1User,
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

    async def updateavatar(
        self,
        user_id_path_param: str,
        *,
        avatar: str,
        user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GoogleProtobufEmpty]:
        """
        Avatar must be at most 3MB and exactly 512x512 pixels; converted to WebP internally.

         Errors:
           - INVALID_ARGUMENT (400): avatar is empty; exceeds 3MB; invalid dimensions (must be 512x512)
           - PERMISSION_DENIED (403): cannot update another user's avatar
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): image processing, storage, or SSO failure

        Parameters
        ----------
        user_id_path_param : str

        avatar : str

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GoogleProtobufEmpty]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/users/{encode_path_param(user_id_path_param)}/avatar",
            method="POST",
            json={
                "avatar": avatar,
                "user_id": user_id,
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
                    GoogleProtobufEmpty,
                    parse_obj_as(
                        type_=GoogleProtobufEmpty,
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

    async def changenickname(
        self,
        user_id_path_param: str,
        *,
        user_id: str,
        new_nickname: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UserV1ChangeNicknameResponse]:
        """
        Nickname must be 1-15 alphanumeric/underscore/dash characters.
         Change is subject to a 6-month cooldown per user.

         Errors:
           - INVALID_ARGUMENT (400): invalid nickname format; new nickname same as current
           - PERMISSION_DENIED (403): cannot change another user's nickname
           - FAILED_PRECONDITION (400): nickname change on cooldown; response includes next allowed date
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_id_path_param : str

        user_id : str

        new_nickname : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserV1ChangeNicknameResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/users/{encode_path_param(user_id_path_param)}/nickname",
            method="PUT",
            json={
                "user_id": user_id,
                "new_nickname": new_nickname,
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
                    UserV1ChangeNicknameResponse,
                    parse_obj_as(
                        type_=UserV1ChangeNicknameResponse,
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

    async def batchgetusers(
        self,
        *,
        user_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UserV1BatchGetUsersResponse]:
        """
        Returns only the users that were found; missing IDs are silently omitted.

         Errors:
           - INVALID_ARGUMENT (400): user_ids is empty or has more than 100 entries
           - INTERNAL (500): database failure

        Parameters
        ----------
        user_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            At least 1 and at most 100 user IDs.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserV1BatchGetUsersResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/users:batchGet",
            method="GET",
            params={
                "user_ids": user_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserV1BatchGetUsersResponse,
                    parse_obj_as(
                        type_=UserV1BatchGetUsersResponse,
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
