

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.not_found_error_body import NotFoundErrorBody
from ..types.unauthorized_error_body import UnauthorizedErrorBody
from .types.create_permission_request_comment import CreatePermissionRequestComment
from .types.create_permission_request_create import CreatePermissionRequestCreate
from .types.create_permission_request_delete import CreatePermissionRequestDelete
from .types.create_permission_request_explain import CreatePermissionRequestExplain
from .types.create_permission_request_read import CreatePermissionRequestRead
from .types.create_permission_request_update import CreatePermissionRequestUpdate
from .types.create_permission_response import CreatePermissionResponse
from .types.get_my_permissions_response import GetMyPermissionsResponse
from .types.get_permission_response import GetPermissionResponse
from .types.get_permissions_response import GetPermissionsResponse
from .types.update_permission_request_comment import UpdatePermissionRequestComment
from .types.update_permission_request_create import UpdatePermissionRequestCreate
from .types.update_permission_request_delete import UpdatePermissionRequestDelete
from .types.update_permission_request_explain import UpdatePermissionRequestExplain
from .types.update_permission_request_read import UpdatePermissionRequestRead
from .types.update_permission_request_update import UpdatePermissionRequestUpdate
from .types.update_permission_response import UpdatePermissionResponse
from .types.update_permissions_request_data import UpdatePermissionsRequestData
from .types.update_permissions_response import UpdatePermissionsResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPermissionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_permissions(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetPermissionsResponse]:
        """
        List all permissions.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        meta : typing.Optional[str]
            What metadata to return in the response.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        page : typing.Optional[int]
            Cursor for use in pagination. Often used in combination with limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetPermissionsResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            "permissions",
            method="GET",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "limit": limit,
                "offset": offset,
                "meta": meta,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": filter,
                "search": search,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetPermissionsResponse,
                    parse_obj_as(
                        type_=GetPermissionsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def create_permission(
        self,
        *,
        meta: typing.Optional[str] = None,
        collection: typing.Optional[str] = OMIT,
        comment: typing.Optional[CreatePermissionRequestComment] = OMIT,
        create: typing.Optional[CreatePermissionRequestCreate] = OMIT,
        delete: typing.Optional[CreatePermissionRequestDelete] = OMIT,
        explain: typing.Optional[CreatePermissionRequestExplain] = OMIT,
        read: typing.Optional[CreatePermissionRequestRead] = OMIT,
        role: typing.Optional[int] = OMIT,
        read_field_blacklist: typing.Optional[typing.Sequence[str]] = OMIT,
        status: typing.Optional[str] = OMIT,
        status_blacklist: typing.Optional[typing.Sequence[str]] = OMIT,
        update: typing.Optional[CreatePermissionRequestUpdate] = OMIT,
        write_field_blacklist: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreatePermissionResponse]:
        """
        Create a new permission.

        Parameters
        ----------
        meta : typing.Optional[str]
            What metadata to return in the response.

        collection : typing.Optional[str]
            What collection this permission applies to.

        comment : typing.Optional[CreatePermissionRequestComment]
            If the user can post comments.

        create : typing.Optional[CreatePermissionRequestCreate]
            If the user can create items.

        delete : typing.Optional[CreatePermissionRequestDelete]
            If the user can update items.

        explain : typing.Optional[CreatePermissionRequestExplain]
            If the user is required to leave a comment explaining what was changed.

        read : typing.Optional[CreatePermissionRequestRead]
            If the user can read items.

        role : typing.Optional[int]
            Unique identifier of the role this permission applies to.

        read_field_blacklist : typing.Optional[typing.Sequence[str]]
            Explicitly denies read access for specific fields.

        status : typing.Optional[str]
            What status this permission applies to.

        status_blacklist : typing.Optional[typing.Sequence[str]]
            Explicitly denies specific statuses to be used.

        update : typing.Optional[CreatePermissionRequestUpdate]
            If the user can update items.

        write_field_blacklist : typing.Optional[typing.Sequence[str]]
            Explicitly denies write access for specific fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreatePermissionResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            "permissions",
            method="POST",
            params={
                "meta": meta,
            },
            json={
                "collection": collection,
                "comment": comment,
                "create": create,
                "delete": delete,
                "explain": explain,
                "read": read,
                "role": role,
                "read_field_blacklist": read_field_blacklist,
                "status": status,
                "status_blacklist": status_blacklist,
                "update": update,
                "write_field_blacklist": write_field_blacklist,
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
                    CreatePermissionResponse,
                    parse_obj_as(
                        type_=CreatePermissionResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def delete_permissions(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Delete multiple existing permissions.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "permissions",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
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

    def update_permissions(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        data: typing.Optional[UpdatePermissionsRequestData] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdatePermissionsResponse]:
        """
        Update multiple permissions at the same time.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        keys : typing.Optional[typing.Sequence[str]]

        data : typing.Optional[UpdatePermissionsRequestData]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdatePermissionsResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            "permissions",
            method="PATCH",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "limit": limit,
                "meta": meta,
                "offset": offset,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": filter,
                "search": search,
            },
            json={
                "keys": keys,
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=UpdatePermissionsRequestData, direction="write"
                ),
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
                    UpdatePermissionsResponse,
                    parse_obj_as(
                        type_=UpdatePermissionsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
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

    def get_my_permissions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetMyPermissionsResponse]:
        """
        List the permissions that apply to the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetMyPermissionsResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            "permissions/me",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetMyPermissionsResponse,
                    parse_obj_as(
                        type_=GetMyPermissionsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def get_permission(
        self,
        id: int,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetPermissionResponse]:
        """
        Retrieve a single permissions object by unique identifier.

        Parameters
        ----------
        id : int
            Index

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetPermissionResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            f"permissions/{encode_path_param(id)}",
            method="GET",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "meta": meta,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetPermissionResponse,
                    parse_obj_as(
                        type_=GetPermissionResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def delete_permission(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete an existing permission

        Parameters
        ----------
        id : int
            Index

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"permissions/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    def update_permission(
        self,
        id: int,
        *,
        meta: typing.Optional[str] = None,
        collection: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        comment: typing.Optional[UpdatePermissionRequestComment] = OMIT,
        create: typing.Optional[UpdatePermissionRequestCreate] = OMIT,
        delete: typing.Optional[UpdatePermissionRequestDelete] = OMIT,
        explain: typing.Optional[UpdatePermissionRequestExplain] = OMIT,
        read: typing.Optional[UpdatePermissionRequestRead] = OMIT,
        read_field_blacklist: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        role: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        status: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        status_blacklist: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        update: typing.Optional[UpdatePermissionRequestUpdate] = OMIT,
        write_field_blacklist: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdatePermissionResponse]:
        """
        Update an existing permission

        Parameters
        ----------
        id : int
            Index

        meta : typing.Optional[str]
            What metadata to return in the response.

        collection : typing.Optional[typing.Dict[str, typing.Any]]
            What collection this permission applies to.

        comment : typing.Optional[UpdatePermissionRequestComment]
            If the user can post comments. `full`.

        create : typing.Optional[UpdatePermissionRequestCreate]
            If the user can create items.

        delete : typing.Optional[UpdatePermissionRequestDelete]
            If the user can update items.

        explain : typing.Optional[UpdatePermissionRequestExplain]
            If the user is required to leave a comment explaining what was changed.

        read : typing.Optional[UpdatePermissionRequestRead]
            If the user can read items.

        read_field_blacklist : typing.Optional[typing.Dict[str, typing.Any]]
            Explicitly denies read access for specific fields.

        role : typing.Optional[typing.Dict[str, typing.Any]]
            Unique identifier of the role this permission applies to.

        status : typing.Optional[typing.Dict[str, typing.Any]]
            What status this permission applies to.

        status_blacklist : typing.Optional[typing.Dict[str, typing.Any]]
            Explicitly denies specific statuses to be used.

        update : typing.Optional[UpdatePermissionRequestUpdate]
            If the user can update items.

        write_field_blacklist : typing.Optional[typing.Dict[str, typing.Any]]
            Explicitly denies write access for specific fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdatePermissionResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            f"permissions/{encode_path_param(id)}",
            method="PATCH",
            params={
                "meta": meta,
            },
            json={
                "collection": collection,
                "comment": comment,
                "create": create,
                "delete": delete,
                "explain": explain,
                "read": read,
                "read_field_blacklist": read_field_blacklist,
                "role": role,
                "status": status,
                "status_blacklist": status_blacklist,
                "update": update,
                "write_field_blacklist": write_field_blacklist,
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
                    UpdatePermissionResponse,
                    parse_obj_as(
                        type_=UpdatePermissionResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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


class AsyncRawPermissionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_permissions(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetPermissionsResponse]:
        """
        List all permissions.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        meta : typing.Optional[str]
            What metadata to return in the response.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        page : typing.Optional[int]
            Cursor for use in pagination. Often used in combination with limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetPermissionsResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            "permissions",
            method="GET",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "limit": limit,
                "offset": offset,
                "meta": meta,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": filter,
                "search": search,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetPermissionsResponse,
                    parse_obj_as(
                        type_=GetPermissionsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def create_permission(
        self,
        *,
        meta: typing.Optional[str] = None,
        collection: typing.Optional[str] = OMIT,
        comment: typing.Optional[CreatePermissionRequestComment] = OMIT,
        create: typing.Optional[CreatePermissionRequestCreate] = OMIT,
        delete: typing.Optional[CreatePermissionRequestDelete] = OMIT,
        explain: typing.Optional[CreatePermissionRequestExplain] = OMIT,
        read: typing.Optional[CreatePermissionRequestRead] = OMIT,
        role: typing.Optional[int] = OMIT,
        read_field_blacklist: typing.Optional[typing.Sequence[str]] = OMIT,
        status: typing.Optional[str] = OMIT,
        status_blacklist: typing.Optional[typing.Sequence[str]] = OMIT,
        update: typing.Optional[CreatePermissionRequestUpdate] = OMIT,
        write_field_blacklist: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreatePermissionResponse]:
        """
        Create a new permission.

        Parameters
        ----------
        meta : typing.Optional[str]
            What metadata to return in the response.

        collection : typing.Optional[str]
            What collection this permission applies to.

        comment : typing.Optional[CreatePermissionRequestComment]
            If the user can post comments.

        create : typing.Optional[CreatePermissionRequestCreate]
            If the user can create items.

        delete : typing.Optional[CreatePermissionRequestDelete]
            If the user can update items.

        explain : typing.Optional[CreatePermissionRequestExplain]
            If the user is required to leave a comment explaining what was changed.

        read : typing.Optional[CreatePermissionRequestRead]
            If the user can read items.

        role : typing.Optional[int]
            Unique identifier of the role this permission applies to.

        read_field_blacklist : typing.Optional[typing.Sequence[str]]
            Explicitly denies read access for specific fields.

        status : typing.Optional[str]
            What status this permission applies to.

        status_blacklist : typing.Optional[typing.Sequence[str]]
            Explicitly denies specific statuses to be used.

        update : typing.Optional[CreatePermissionRequestUpdate]
            If the user can update items.

        write_field_blacklist : typing.Optional[typing.Sequence[str]]
            Explicitly denies write access for specific fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreatePermissionResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            "permissions",
            method="POST",
            params={
                "meta": meta,
            },
            json={
                "collection": collection,
                "comment": comment,
                "create": create,
                "delete": delete,
                "explain": explain,
                "read": read,
                "role": role,
                "read_field_blacklist": read_field_blacklist,
                "status": status,
                "status_blacklist": status_blacklist,
                "update": update,
                "write_field_blacklist": write_field_blacklist,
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
                    CreatePermissionResponse,
                    parse_obj_as(
                        type_=CreatePermissionResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def delete_permissions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete multiple existing permissions.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "permissions",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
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

    async def update_permissions(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        data: typing.Optional[UpdatePermissionsRequestData] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdatePermissionsResponse]:
        """
        Update multiple permissions at the same time.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        keys : typing.Optional[typing.Sequence[str]]

        data : typing.Optional[UpdatePermissionsRequestData]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdatePermissionsResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            "permissions",
            method="PATCH",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "limit": limit,
                "meta": meta,
                "offset": offset,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": filter,
                "search": search,
            },
            json={
                "keys": keys,
                "data": convert_and_respect_annotation_metadata(
                    object_=data, annotation=UpdatePermissionsRequestData, direction="write"
                ),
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
                    UpdatePermissionsResponse,
                    parse_obj_as(
                        type_=UpdatePermissionsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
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

    async def get_my_permissions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetMyPermissionsResponse]:
        """
        List the permissions that apply to the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetMyPermissionsResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            "permissions/me",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetMyPermissionsResponse,
                    parse_obj_as(
                        type_=GetMyPermissionsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def get_permission(
        self,
        id: int,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetPermissionResponse]:
        """
        Retrieve a single permissions object by unique identifier.

        Parameters
        ----------
        id : int
            Index

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetPermissionResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"permissions/{encode_path_param(id)}",
            method="GET",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "meta": meta,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetPermissionResponse,
                    parse_obj_as(
                        type_=GetPermissionResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def delete_permission(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete an existing permission

        Parameters
        ----------
        id : int
            Index

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"permissions/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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

    async def update_permission(
        self,
        id: int,
        *,
        meta: typing.Optional[str] = None,
        collection: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        comment: typing.Optional[UpdatePermissionRequestComment] = OMIT,
        create: typing.Optional[UpdatePermissionRequestCreate] = OMIT,
        delete: typing.Optional[UpdatePermissionRequestDelete] = OMIT,
        explain: typing.Optional[UpdatePermissionRequestExplain] = OMIT,
        read: typing.Optional[UpdatePermissionRequestRead] = OMIT,
        read_field_blacklist: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        role: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        status: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        status_blacklist: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        update: typing.Optional[UpdatePermissionRequestUpdate] = OMIT,
        write_field_blacklist: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdatePermissionResponse]:
        """
        Update an existing permission

        Parameters
        ----------
        id : int
            Index

        meta : typing.Optional[str]
            What metadata to return in the response.

        collection : typing.Optional[typing.Dict[str, typing.Any]]
            What collection this permission applies to.

        comment : typing.Optional[UpdatePermissionRequestComment]
            If the user can post comments. `full`.

        create : typing.Optional[UpdatePermissionRequestCreate]
            If the user can create items.

        delete : typing.Optional[UpdatePermissionRequestDelete]
            If the user can update items.

        explain : typing.Optional[UpdatePermissionRequestExplain]
            If the user is required to leave a comment explaining what was changed.

        read : typing.Optional[UpdatePermissionRequestRead]
            If the user can read items.

        read_field_blacklist : typing.Optional[typing.Dict[str, typing.Any]]
            Explicitly denies read access for specific fields.

        role : typing.Optional[typing.Dict[str, typing.Any]]
            Unique identifier of the role this permission applies to.

        status : typing.Optional[typing.Dict[str, typing.Any]]
            What status this permission applies to.

        status_blacklist : typing.Optional[typing.Dict[str, typing.Any]]
            Explicitly denies specific statuses to be used.

        update : typing.Optional[UpdatePermissionRequestUpdate]
            If the user can update items.

        write_field_blacklist : typing.Optional[typing.Dict[str, typing.Any]]
            Explicitly denies write access for specific fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdatePermissionResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"permissions/{encode_path_param(id)}",
            method="PATCH",
            params={
                "meta": meta,
            },
            json={
                "collection": collection,
                "comment": comment,
                "create": create,
                "delete": delete,
                "explain": explain,
                "read": read,
                "read_field_blacklist": read_field_blacklist,
                "role": role,
                "status": status,
                "status_blacklist": status_blacklist,
                "update": update,
                "write_field_blacklist": write_field_blacklist,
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
                    UpdatePermissionResponse,
                    parse_obj_as(
                        type_=UpdatePermissionResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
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
