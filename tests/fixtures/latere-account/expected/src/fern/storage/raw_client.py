

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error import Error
from ..types.reserved_folders import ReservedFolders
from pydantic import ValidationError


class RawStorageClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def read_reserved_folders(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ReservedFolders]:
        """
        The folders the platform keeps at the top of every space of Storage, in the order a client shows them. Each is the folder `files/<name>` of a space, with `name` compared without regard to the case of its letters. Anyone who reads the space opens, downloads and shares what is inside one, and nobody renames, writes or deletes there: Storage refuses such a change with `403` and the reason `reserved_folder` in the detail of its answer. `children` says what a folder directly inside is named after: `session` for a conversation's id, `project` for a project's, and `scope` for memory, whose folders are `you` and `projects`. `readers` says who reads inside one of those: `space` for everyone who reads the rest of the space, and `session` for the people who read that conversation, its starter and the owners and admins of the organization it runs in. A member of an organization who is neither is never listed a `session` folder by Storage, so a client shows them the conversations they read and opens each folder by its own path. `versions` and `trash` say whether a file inside keeps earlier versions and whether a delete inside can be undone. The answer names no space and no person and is the same for every caller. Any token for the audience reads it, a key narrowed to Storage included.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReservedFolders]
            The reserved folders.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/account/storage/reserved",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReservedFolders,
                    parse_obj_as(
                        type_=ReservedFolders,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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


class AsyncRawStorageClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def read_reserved_folders(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ReservedFolders]:
        """
        The folders the platform keeps at the top of every space of Storage, in the order a client shows them. Each is the folder `files/<name>` of a space, with `name` compared without regard to the case of its letters. Anyone who reads the space opens, downloads and shares what is inside one, and nobody renames, writes or deletes there: Storage refuses such a change with `403` and the reason `reserved_folder` in the detail of its answer. `children` says what a folder directly inside is named after: `session` for a conversation's id, `project` for a project's, and `scope` for memory, whose folders are `you` and `projects`. `readers` says who reads inside one of those: `space` for everyone who reads the rest of the space, and `session` for the people who read that conversation, its starter and the owners and admins of the organization it runs in. A member of an organization who is neither is never listed a `session` folder by Storage, so a client shows them the conversations they read and opens each folder by its own path. `versions` and `trash` say whether a file inside keeps earlier versions and whether a delete inside can be undone. The answer names no space and no person and is the same for every caller. Any token for the audience reads it, a key narrowed to Storage included.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReservedFolders]
            The reserved folders.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/account/storage/reserved",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReservedFolders,
                    parse_obj_as(
                        type_=ReservedFolders,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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
