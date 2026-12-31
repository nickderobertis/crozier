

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
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.not_found_error_body import NotFoundErrorBody
from ..types.operations import Operations
from ..types.operations_flow import OperationsFlow
from ..types.operations_reject import OperationsReject
from ..types.operations_resolve import OperationsResolve
from ..types.operations_user_created import OperationsUserCreated
from ..types.unauthorized_error_body import UnauthorizedErrorBody
from .types.create_operation_response import CreateOperationResponse
from .types.get_operation_response import GetOperationResponse
from .types.get_operations_response import GetOperationsResponse
from .types.update_operation_response import UpdateOperationResponse
from .types.update_operations_response import UpdateOperationsResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawOperationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_operations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetOperationsResponse]:
        """
        Get all operations.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetOperationsResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            "operations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetOperationsResponse,
                    parse_obj_as(
                        type_=GetOperationsResponse,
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

    def create_operation(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        position_x: typing.Optional[int] = OMIT,
        position_y: typing.Optional[int] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        resolve: typing.Optional[OperationsResolve] = OMIT,
        reject: typing.Optional[OperationsReject] = OMIT,
        flow: typing.Optional[OperationsFlow] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[OperationsUserCreated] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateOperationResponse]:
        """
        Create a new operation.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the operation.

        name : typing.Optional[str]
            The name of the operation.

        key : typing.Optional[str]
            Key for the operation. Must be unique within a given flow.

        type : typing.Optional[str]
            Type of operation. One of `log`, `mail`, `notification`, `create`, `read`, `request`, `sleep`, `transform`, `trigger`, `condition`, or any type of custom operation extensions.

        position_x : typing.Optional[int]
            Position of the operation on the X axis within the flow workspace.

        position_y : typing.Optional[int]
            Position of the operation on the Y axis within the flow workspace.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            Options depending on the type of the operation.

        resolve : typing.Optional[OperationsResolve]
            The operation triggered when the current operation succeeds (or `then` logic of a condition operation).

        reject : typing.Optional[OperationsReject]
            The operation triggered when the current operation fails (or `otherwise` logic of a condition operation).

        flow : typing.Optional[OperationsFlow]

        date_created : typing.Optional[dt.datetime]
            Timestamp in ISO8601 when the operation was created.

        user_created : typing.Optional[OperationsUserCreated]
            The user who created the operation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateOperationResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            "operations",
            method="POST",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "meta": meta,
            },
            json={
                "id": id,
                "name": name,
                "key": key,
                "type": type,
                "position_x": position_x,
                "position_y": position_y,
                "options": options,
                "resolve": convert_and_respect_annotation_metadata(
                    object_=resolve, annotation=OperationsResolve, direction="write"
                ),
                "reject": convert_and_respect_annotation_metadata(
                    object_=reject, annotation=OperationsReject, direction="write"
                ),
                "flow": convert_and_respect_annotation_metadata(
                    object_=flow, annotation=OperationsFlow, direction="write"
                ),
                "date_created": date_created,
                "user_created": convert_and_respect_annotation_metadata(
                    object_=user_created, annotation=OperationsUserCreated, direction="write"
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
                    CreateOperationResponse,
                    parse_obj_as(
                        type_=CreateOperationResponse,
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

    def delete_operations(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Delete multiple existing operations.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "operations",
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

    def update_operations(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        data: typing.Optional[Operations] = OMIT,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateOperationsResponse]:
        """
        Update multiple operations at the same time.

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

        data : typing.Optional[Operations]

        keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateOperationsResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            "operations",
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
                "data": convert_and_respect_annotation_metadata(object_=data, annotation=Operations, direction="write"),
                "keys": keys,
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
                    UpdateOperationsResponse,
                    parse_obj_as(
                        type_=UpdateOperationsResponse,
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

    def get_operation(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetOperationResponse]:
        """
        Retrieve a single operation by unique identifier.

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetOperationResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            f"operations/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetOperationResponse,
                    parse_obj_as(
                        type_=GetOperationResponse,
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

    def delete_operation(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete an existing operation

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"operations/{encode_path_param(id)}",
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

    def update_operation(
        self,
        id_: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        position_x: typing.Optional[int] = OMIT,
        position_y: typing.Optional[int] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        resolve: typing.Optional[OperationsResolve] = OMIT,
        reject: typing.Optional[OperationsReject] = OMIT,
        flow: typing.Optional[OperationsFlow] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[OperationsUserCreated] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateOperationResponse]:
        """
        Update an existing operation

        Parameters
        ----------
        id_ : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the operation.

        name : typing.Optional[str]
            The name of the operation.

        key : typing.Optional[str]
            Key for the operation. Must be unique within a given flow.

        type : typing.Optional[str]
            Type of operation. One of `log`, `mail`, `notification`, `create`, `read`, `request`, `sleep`, `transform`, `trigger`, `condition`, or any type of custom operation extensions.

        position_x : typing.Optional[int]
            Position of the operation on the X axis within the flow workspace.

        position_y : typing.Optional[int]
            Position of the operation on the Y axis within the flow workspace.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            Options depending on the type of the operation.

        resolve : typing.Optional[OperationsResolve]
            The operation triggered when the current operation succeeds (or `then` logic of a condition operation).

        reject : typing.Optional[OperationsReject]
            The operation triggered when the current operation fails (or `otherwise` logic of a condition operation).

        flow : typing.Optional[OperationsFlow]

        date_created : typing.Optional[dt.datetime]
            Timestamp in ISO8601 when the operation was created.

        user_created : typing.Optional[OperationsUserCreated]
            The user who created the operation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateOperationResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            f"operations/{encode_path_param(id_)}",
            method="PATCH",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "meta": meta,
            },
            json={
                "id": id,
                "name": name,
                "key": key,
                "type": type,
                "position_x": position_x,
                "position_y": position_y,
                "options": options,
                "resolve": convert_and_respect_annotation_metadata(
                    object_=resolve, annotation=OperationsResolve, direction="write"
                ),
                "reject": convert_and_respect_annotation_metadata(
                    object_=reject, annotation=OperationsReject, direction="write"
                ),
                "flow": convert_and_respect_annotation_metadata(
                    object_=flow, annotation=OperationsFlow, direction="write"
                ),
                "date_created": date_created,
                "user_created": convert_and_respect_annotation_metadata(
                    object_=user_created, annotation=OperationsUserCreated, direction="write"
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
                    UpdateOperationResponse,
                    parse_obj_as(
                        type_=UpdateOperationResponse,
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


class AsyncRawOperationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_operations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetOperationsResponse]:
        """
        Get all operations.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetOperationsResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            "operations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetOperationsResponse,
                    parse_obj_as(
                        type_=GetOperationsResponse,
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

    async def create_operation(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        position_x: typing.Optional[int] = OMIT,
        position_y: typing.Optional[int] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        resolve: typing.Optional[OperationsResolve] = OMIT,
        reject: typing.Optional[OperationsReject] = OMIT,
        flow: typing.Optional[OperationsFlow] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[OperationsUserCreated] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateOperationResponse]:
        """
        Create a new operation.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the operation.

        name : typing.Optional[str]
            The name of the operation.

        key : typing.Optional[str]
            Key for the operation. Must be unique within a given flow.

        type : typing.Optional[str]
            Type of operation. One of `log`, `mail`, `notification`, `create`, `read`, `request`, `sleep`, `transform`, `trigger`, `condition`, or any type of custom operation extensions.

        position_x : typing.Optional[int]
            Position of the operation on the X axis within the flow workspace.

        position_y : typing.Optional[int]
            Position of the operation on the Y axis within the flow workspace.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            Options depending on the type of the operation.

        resolve : typing.Optional[OperationsResolve]
            The operation triggered when the current operation succeeds (or `then` logic of a condition operation).

        reject : typing.Optional[OperationsReject]
            The operation triggered when the current operation fails (or `otherwise` logic of a condition operation).

        flow : typing.Optional[OperationsFlow]

        date_created : typing.Optional[dt.datetime]
            Timestamp in ISO8601 when the operation was created.

        user_created : typing.Optional[OperationsUserCreated]
            The user who created the operation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateOperationResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            "operations",
            method="POST",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "meta": meta,
            },
            json={
                "id": id,
                "name": name,
                "key": key,
                "type": type,
                "position_x": position_x,
                "position_y": position_y,
                "options": options,
                "resolve": convert_and_respect_annotation_metadata(
                    object_=resolve, annotation=OperationsResolve, direction="write"
                ),
                "reject": convert_and_respect_annotation_metadata(
                    object_=reject, annotation=OperationsReject, direction="write"
                ),
                "flow": convert_and_respect_annotation_metadata(
                    object_=flow, annotation=OperationsFlow, direction="write"
                ),
                "date_created": date_created,
                "user_created": convert_and_respect_annotation_metadata(
                    object_=user_created, annotation=OperationsUserCreated, direction="write"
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
                    CreateOperationResponse,
                    parse_obj_as(
                        type_=CreateOperationResponse,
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

    async def delete_operations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete multiple existing operations.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "operations",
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

    async def update_operations(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        data: typing.Optional[Operations] = OMIT,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdateOperationsResponse]:
        """
        Update multiple operations at the same time.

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

        data : typing.Optional[Operations]

        keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateOperationsResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            "operations",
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
                "data": convert_and_respect_annotation_metadata(object_=data, annotation=Operations, direction="write"),
                "keys": keys,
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
                    UpdateOperationsResponse,
                    parse_obj_as(
                        type_=UpdateOperationsResponse,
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

    async def get_operation(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetOperationResponse]:
        """
        Retrieve a single operation by unique identifier.

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetOperationResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"operations/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetOperationResponse,
                    parse_obj_as(
                        type_=GetOperationResponse,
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

    async def delete_operation(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete an existing operation

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"operations/{encode_path_param(id)}",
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

    async def update_operation(
        self,
        id_: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        position_x: typing.Optional[int] = OMIT,
        position_y: typing.Optional[int] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        resolve: typing.Optional[OperationsResolve] = OMIT,
        reject: typing.Optional[OperationsReject] = OMIT,
        flow: typing.Optional[OperationsFlow] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[OperationsUserCreated] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdateOperationResponse]:
        """
        Update an existing operation

        Parameters
        ----------
        id_ : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the operation.

        name : typing.Optional[str]
            The name of the operation.

        key : typing.Optional[str]
            Key for the operation. Must be unique within a given flow.

        type : typing.Optional[str]
            Type of operation. One of `log`, `mail`, `notification`, `create`, `read`, `request`, `sleep`, `transform`, `trigger`, `condition`, or any type of custom operation extensions.

        position_x : typing.Optional[int]
            Position of the operation on the X axis within the flow workspace.

        position_y : typing.Optional[int]
            Position of the operation on the Y axis within the flow workspace.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            Options depending on the type of the operation.

        resolve : typing.Optional[OperationsResolve]
            The operation triggered when the current operation succeeds (or `then` logic of a condition operation).

        reject : typing.Optional[OperationsReject]
            The operation triggered when the current operation fails (or `otherwise` logic of a condition operation).

        flow : typing.Optional[OperationsFlow]

        date_created : typing.Optional[dt.datetime]
            Timestamp in ISO8601 when the operation was created.

        user_created : typing.Optional[OperationsUserCreated]
            The user who created the operation.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateOperationResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"operations/{encode_path_param(id_)}",
            method="PATCH",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "meta": meta,
            },
            json={
                "id": id,
                "name": name,
                "key": key,
                "type": type,
                "position_x": position_x,
                "position_y": position_y,
                "options": options,
                "resolve": convert_and_respect_annotation_metadata(
                    object_=resolve, annotation=OperationsResolve, direction="write"
                ),
                "reject": convert_and_respect_annotation_metadata(
                    object_=reject, annotation=OperationsReject, direction="write"
                ),
                "flow": convert_and_respect_annotation_metadata(
                    object_=flow, annotation=OperationsFlow, direction="write"
                ),
                "date_created": date_created,
                "user_created": convert_and_respect_annotation_metadata(
                    object_=user_created, annotation=OperationsUserCreated, direction="write"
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
                    UpdateOperationResponse,
                    parse_obj_as(
                        type_=UpdateOperationResponse,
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
