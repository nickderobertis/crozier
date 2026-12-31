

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
from ..types.flows import Flows
from ..types.flows_operation import FlowsOperation
from ..types.flows_operations_item import FlowsOperationsItem
from ..types.flows_status import FlowsStatus
from ..types.flows_user_created import FlowsUserCreated
from ..types.not_found_error_body import NotFoundErrorBody
from ..types.unauthorized_error_body import UnauthorizedErrorBody
from .types.create_flow_response import CreateFlowResponse
from .types.get_flow_response import GetFlowResponse
from .types.get_flows_response import GetFlowsResponse
from .types.update_flow_response import UpdateFlowResponse
from .types.update_flows_response import UpdateFlowsResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFlowsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_flows(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[GetFlowsResponse]:
        """
        Get all flows.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetFlowsResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            "flows",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFlowsResponse,
                    parse_obj_as(
                        type_=GetFlowsResponse,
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

    def create_flow(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        color: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        status: typing.Optional[FlowsStatus] = OMIT,
        trigger: typing.Optional[str] = OMIT,
        accountability: typing.Optional[str] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        operation: typing.Optional[FlowsOperation] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[FlowsUserCreated] = OMIT,
        operations: typing.Optional[typing.Sequence[FlowsOperationsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateFlowResponse]:
        """
        Create a new flow.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the flow.

        name : typing.Optional[str]
            The name of the flow.

        icon : typing.Optional[str]
            Icon displayed in the Admin App for the flow.

        color : typing.Optional[str]
            Color of the icon displayed in the Admin App for the flow.

        description : typing.Optional[str]

        status : typing.Optional[FlowsStatus]
            Current status of the flow.

        trigger : typing.Optional[str]
            Type of trigger for the flow. One of `hook`, `webhook`, `operation`, `schedule`, `manual`.

        accountability : typing.Optional[str]
            The permission used during the flow. One of `$public`, `$trigger`, `$full`, or UUID of a role.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            Options of the selected trigger for the flow.

        operation : typing.Optional[FlowsOperation]
            UUID of the operation connected to the trigger in the flow.

        date_created : typing.Optional[dt.datetime]
            Timestamp in ISO8601 when the flow was created.

        user_created : typing.Optional[FlowsUserCreated]
            The user who created the flow.

        operations : typing.Optional[typing.Sequence[FlowsOperationsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateFlowResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            "flows",
            method="POST",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "meta": meta,
            },
            json={
                "id": id,
                "name": name,
                "icon": icon,
                "color": color,
                "description": description,
                "status": status,
                "trigger": trigger,
                "accountability": accountability,
                "options": options,
                "operation": convert_and_respect_annotation_metadata(
                    object_=operation, annotation=FlowsOperation, direction="write"
                ),
                "date_created": date_created,
                "user_created": convert_and_respect_annotation_metadata(
                    object_=user_created, annotation=FlowsUserCreated, direction="write"
                ),
                "operations": convert_and_respect_annotation_metadata(
                    object_=operations,
                    annotation=typing.Optional[typing.Sequence[FlowsOperationsItem]],
                    direction="write",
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
                    CreateFlowResponse,
                    parse_obj_as(
                        type_=CreateFlowResponse,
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

    def delete_flows(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Delete multiple existing flows.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "flows",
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

    def update_flows(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        data: typing.Optional[Flows] = OMIT,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateFlowsResponse]:
        """
        Update multiple flows at the same time.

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

        data : typing.Optional[Flows]

        keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateFlowsResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            "flows",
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
                "data": convert_and_respect_annotation_metadata(object_=data, annotation=Flows, direction="write"),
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
                    UpdateFlowsResponse,
                    parse_obj_as(
                        type_=UpdateFlowsResponse,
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

    def get_flow(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetFlowResponse]:
        """
        Retrieve a single flow by unique identifier.

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetFlowResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            f"flows/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFlowResponse,
                    parse_obj_as(
                        type_=GetFlowResponse,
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

    def delete_flow(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Delete an existing flow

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
            f"flows/{encode_path_param(id)}",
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

    def update_flow(
        self,
        id_: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        color: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        status: typing.Optional[FlowsStatus] = OMIT,
        trigger: typing.Optional[str] = OMIT,
        accountability: typing.Optional[str] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        operation: typing.Optional[FlowsOperation] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[FlowsUserCreated] = OMIT,
        operations: typing.Optional[typing.Sequence[FlowsOperationsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UpdateFlowResponse]:
        """
        Update an existing flow

        Parameters
        ----------
        id_ : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the flow.

        name : typing.Optional[str]
            The name of the flow.

        icon : typing.Optional[str]
            Icon displayed in the Admin App for the flow.

        color : typing.Optional[str]
            Color of the icon displayed in the Admin App for the flow.

        description : typing.Optional[str]

        status : typing.Optional[FlowsStatus]
            Current status of the flow.

        trigger : typing.Optional[str]
            Type of trigger for the flow. One of `hook`, `webhook`, `operation`, `schedule`, `manual`.

        accountability : typing.Optional[str]
            The permission used during the flow. One of `$public`, `$trigger`, `$full`, or UUID of a role.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            Options of the selected trigger for the flow.

        operation : typing.Optional[FlowsOperation]
            UUID of the operation connected to the trigger in the flow.

        date_created : typing.Optional[dt.datetime]
            Timestamp in ISO8601 when the flow was created.

        user_created : typing.Optional[FlowsUserCreated]
            The user who created the flow.

        operations : typing.Optional[typing.Sequence[FlowsOperationsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UpdateFlowResponse]
            Successful request
        """
        _response = self._client_wrapper.httpx_client.request(
            f"flows/{encode_path_param(id_)}",
            method="PATCH",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "meta": meta,
            },
            json={
                "id": id,
                "name": name,
                "icon": icon,
                "color": color,
                "description": description,
                "status": status,
                "trigger": trigger,
                "accountability": accountability,
                "options": options,
                "operation": convert_and_respect_annotation_metadata(
                    object_=operation, annotation=FlowsOperation, direction="write"
                ),
                "date_created": date_created,
                "user_created": convert_and_respect_annotation_metadata(
                    object_=user_created, annotation=FlowsUserCreated, direction="write"
                ),
                "operations": convert_and_respect_annotation_metadata(
                    object_=operations,
                    annotation=typing.Optional[typing.Sequence[FlowsOperationsItem]],
                    direction="write",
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
                    UpdateFlowResponse,
                    parse_obj_as(
                        type_=UpdateFlowResponse,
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


class AsyncRawFlowsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_flows(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetFlowsResponse]:
        """
        Get all flows.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetFlowsResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            "flows",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFlowsResponse,
                    parse_obj_as(
                        type_=GetFlowsResponse,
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

    async def create_flow(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        color: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        status: typing.Optional[FlowsStatus] = OMIT,
        trigger: typing.Optional[str] = OMIT,
        accountability: typing.Optional[str] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        operation: typing.Optional[FlowsOperation] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[FlowsUserCreated] = OMIT,
        operations: typing.Optional[typing.Sequence[FlowsOperationsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateFlowResponse]:
        """
        Create a new flow.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the flow.

        name : typing.Optional[str]
            The name of the flow.

        icon : typing.Optional[str]
            Icon displayed in the Admin App for the flow.

        color : typing.Optional[str]
            Color of the icon displayed in the Admin App for the flow.

        description : typing.Optional[str]

        status : typing.Optional[FlowsStatus]
            Current status of the flow.

        trigger : typing.Optional[str]
            Type of trigger for the flow. One of `hook`, `webhook`, `operation`, `schedule`, `manual`.

        accountability : typing.Optional[str]
            The permission used during the flow. One of `$public`, `$trigger`, `$full`, or UUID of a role.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            Options of the selected trigger for the flow.

        operation : typing.Optional[FlowsOperation]
            UUID of the operation connected to the trigger in the flow.

        date_created : typing.Optional[dt.datetime]
            Timestamp in ISO8601 when the flow was created.

        user_created : typing.Optional[FlowsUserCreated]
            The user who created the flow.

        operations : typing.Optional[typing.Sequence[FlowsOperationsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateFlowResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            "flows",
            method="POST",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "meta": meta,
            },
            json={
                "id": id,
                "name": name,
                "icon": icon,
                "color": color,
                "description": description,
                "status": status,
                "trigger": trigger,
                "accountability": accountability,
                "options": options,
                "operation": convert_and_respect_annotation_metadata(
                    object_=operation, annotation=FlowsOperation, direction="write"
                ),
                "date_created": date_created,
                "user_created": convert_and_respect_annotation_metadata(
                    object_=user_created, annotation=FlowsUserCreated, direction="write"
                ),
                "operations": convert_and_respect_annotation_metadata(
                    object_=operations,
                    annotation=typing.Optional[typing.Sequence[FlowsOperationsItem]],
                    direction="write",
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
                    CreateFlowResponse,
                    parse_obj_as(
                        type_=CreateFlowResponse,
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

    async def delete_flows(self, *, request_options: typing.Optional[RequestOptions] = None) -> AsyncHttpResponse[None]:
        """
        Delete multiple existing flows.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "flows",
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

    async def update_flows(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        data: typing.Optional[Flows] = OMIT,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdateFlowsResponse]:
        """
        Update multiple flows at the same time.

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

        data : typing.Optional[Flows]

        keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateFlowsResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            "flows",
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
                "data": convert_and_respect_annotation_metadata(object_=data, annotation=Flows, direction="write"),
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
                    UpdateFlowsResponse,
                    parse_obj_as(
                        type_=UpdateFlowsResponse,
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

    async def get_flow(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetFlowResponse]:
        """
        Retrieve a single flow by unique identifier.

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetFlowResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"flows/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetFlowResponse,
                    parse_obj_as(
                        type_=GetFlowResponse,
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

    async def delete_flow(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete an existing flow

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
            f"flows/{encode_path_param(id)}",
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

    async def update_flow(
        self,
        id_: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        icon: typing.Optional[str] = OMIT,
        color: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        status: typing.Optional[FlowsStatus] = OMIT,
        trigger: typing.Optional[str] = OMIT,
        accountability: typing.Optional[str] = OMIT,
        options: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        operation: typing.Optional[FlowsOperation] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        user_created: typing.Optional[FlowsUserCreated] = OMIT,
        operations: typing.Optional[typing.Sequence[FlowsOperationsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UpdateFlowResponse]:
        """
        Update an existing flow

        Parameters
        ----------
        id_ : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[str]
            Unique identifier for the flow.

        name : typing.Optional[str]
            The name of the flow.

        icon : typing.Optional[str]
            Icon displayed in the Admin App for the flow.

        color : typing.Optional[str]
            Color of the icon displayed in the Admin App for the flow.

        description : typing.Optional[str]

        status : typing.Optional[FlowsStatus]
            Current status of the flow.

        trigger : typing.Optional[str]
            Type of trigger for the flow. One of `hook`, `webhook`, `operation`, `schedule`, `manual`.

        accountability : typing.Optional[str]
            The permission used during the flow. One of `$public`, `$trigger`, `$full`, or UUID of a role.

        options : typing.Optional[typing.Dict[str, typing.Any]]
            Options of the selected trigger for the flow.

        operation : typing.Optional[FlowsOperation]
            UUID of the operation connected to the trigger in the flow.

        date_created : typing.Optional[dt.datetime]
            Timestamp in ISO8601 when the flow was created.

        user_created : typing.Optional[FlowsUserCreated]
            The user who created the flow.

        operations : typing.Optional[typing.Sequence[FlowsOperationsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UpdateFlowResponse]
            Successful request
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"flows/{encode_path_param(id_)}",
            method="PATCH",
            params={
                "fields": ",".join(map(str, fields)) if isinstance(fields, (list, tuple, set)) else fields,
                "meta": meta,
            },
            json={
                "id": id,
                "name": name,
                "icon": icon,
                "color": color,
                "description": description,
                "status": status,
                "trigger": trigger,
                "accountability": accountability,
                "options": options,
                "operation": convert_and_respect_annotation_metadata(
                    object_=operation, annotation=FlowsOperation, direction="write"
                ),
                "date_created": date_created,
                "user_created": convert_and_respect_annotation_metadata(
                    object_=user_created, annotation=FlowsUserCreated, direction="write"
                ),
                "operations": convert_and_respect_annotation_metadata(
                    object_=operations,
                    annotation=typing.Optional[typing.Sequence[FlowsOperationsItem]],
                    direction="write",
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
                    UpdateFlowResponse,
                    parse_obj_as(
                        type_=UpdateFlowResponse,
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
