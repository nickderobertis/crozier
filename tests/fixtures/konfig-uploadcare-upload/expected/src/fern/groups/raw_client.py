

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import jsonable_encoder
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..types.expire_type import ExpireType
from ..types.group_info import GroupInfo
from ..types.project_public_key_type import ProjectPublicKeyType
from ..types.signature_type import SignatureType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawGroupsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_files_group(
        self,
        *,
        pub_key: ProjectPublicKeyType,
        files: typing.List[str],
        signature: typing.Optional[SignatureType] = OMIT,
        expire: typing.Optional[ExpireType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GroupInfo]:
        """
        Create a file group from a set of already uploaded files.

        The most common use case for creating a file group is when a user uploads
        multiple files at once and then wants to display them together.

        **Note:** A group itself and files within it MUST belong to the same project.

        **Note:** Groups are immutable and the only way to add/remove a file to a group
        is to create a new one.

        Parameters
        ----------
        pub_key : ProjectPublicKeyType

        files : typing.List[str]
            Set of files you want to add to the group.
            Each element can be a file UUID with or without the applied image
            processing operations.

        signature : typing.Optional[SignatureType]

        expire : typing.Optional[ExpireType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GroupInfo]
            The group was created successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "group/",
            method="POST",
            data={
                "pub_key": pub_key,
                "files[]": jsonable_encoder(files),
                "signature": signature,
                "expire": expire,
            },
            files={},
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GroupInfo,
                    parse_obj_as(
                        type_=GroupInfo,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    def files_group_info(
        self, *, pub_key: ProjectPublicKeyType, group_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GroupInfo]:
        """
        Returns a JSON object with information about a file group (when the group was created,
        number of the files in the group, etc).

        Parameters
        ----------
        pub_key : ProjectPublicKeyType

        group_id : str
            Group's unique ID. Group IDs look like `UUID~N`, where the `~N` part reflects the number of the files in the group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GroupInfo]
            File group information was retrieved successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "group/info/",
            method="GET",
            params={
                "pub_key": pub_key,
                "group_id": group_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GroupInfo,
                    parse_obj_as(
                        type_=GroupInfo,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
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


class AsyncRawGroupsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_files_group(
        self,
        *,
        pub_key: ProjectPublicKeyType,
        files: typing.List[str],
        signature: typing.Optional[SignatureType] = OMIT,
        expire: typing.Optional[ExpireType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GroupInfo]:
        """
        Create a file group from a set of already uploaded files.

        The most common use case for creating a file group is when a user uploads
        multiple files at once and then wants to display them together.

        **Note:** A group itself and files within it MUST belong to the same project.

        **Note:** Groups are immutable and the only way to add/remove a file to a group
        is to create a new one.

        Parameters
        ----------
        pub_key : ProjectPublicKeyType

        files : typing.List[str]
            Set of files you want to add to the group.
            Each element can be a file UUID with or without the applied image
            processing operations.

        signature : typing.Optional[SignatureType]

        expire : typing.Optional[ExpireType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GroupInfo]
            The group was created successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "group/",
            method="POST",
            data={
                "pub_key": pub_key,
                "files[]": jsonable_encoder(files),
                "signature": signature,
                "expire": expire,
            },
            files={},
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GroupInfo,
                    parse_obj_as(
                        type_=GroupInfo,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 403:
                raise ForbiddenError(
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

    async def files_group_info(
        self, *, pub_key: ProjectPublicKeyType, group_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GroupInfo]:
        """
        Returns a JSON object with information about a file group (when the group was created,
        number of the files in the group, etc).

        Parameters
        ----------
        pub_key : ProjectPublicKeyType

        group_id : str
            Group's unique ID. Group IDs look like `UUID~N`, where the `~N` part reflects the number of the files in the group.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GroupInfo]
            File group information was retrieved successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "group/info/",
            method="GET",
            params={
                "pub_key": pub_key,
                "group_id": group_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GroupInfo,
                    parse_obj_as(
                        type_=GroupInfo,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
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
