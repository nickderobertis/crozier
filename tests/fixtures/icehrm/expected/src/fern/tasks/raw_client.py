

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
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..types.task_assignment_input import TaskAssignmentInput
from ..types.task_list import TaskList
from ..types.task_list_task_input import TaskListTaskInput
from .types.delete_task_lists_id_response import DeleteTaskListsIdResponse
from .types.get_task_lists_response import GetTaskListsResponse
from .types.post_task_list_id_status_request_status import PostTaskListIdStatusRequestStatus
from .types.task_list_create_status import TaskListCreateStatus
from .types.task_list_update_status import TaskListUpdateStatus
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTasksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_task_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "tasks",
            method="GET",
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

    def update_task_list_status(
        self,
        id: int,
        *,
        status: typing.Optional[PostTaskListIdStatusRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        status : typing.Optional[PostTaskListIdStatusRequestStatus]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"task-list/{encode_path_param(id)}/status",
            method="POST",
            json={
                "status": status,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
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

    def list_task_lists(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetTaskListsResponse]:
        """
        Returns task lists visible to the caller. Admins see all; other users see task lists they own or are assigned to. Task details are omitted from the list; fetch a single list to get its tasks.

        Parameters
        ----------
        page : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetTaskListsResponse]
            Paginated task lists
        """
        _response = self._client_wrapper.httpx_client.request(
            "task-lists",
            method="GET",
            params={
                "page": page,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetTaskListsResponse,
                    parse_obj_as(
                        type_=GetTaskListsResponse,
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

    def create_a_task_list(
        self,
        *,
        name: str,
        tasks: typing.Sequence[TaskListTaskInput],
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        owner: typing.Optional[int] = OMIT,
        status: typing.Optional[TaskListCreateStatus] = OMIT,
        assignments: typing.Optional[typing.Sequence[TaskAssignmentInput]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TaskList]:
        """
        Create a task list from a list of tasks. `type` defaults to "General" when empty. Tasks may be assigned to employees inline (task object with an `employee` id) and/or via the separate `assignments` array; tasks with no employee stay unassigned. `owner` defaults to the employee that owns the access token when omitted. Each assigned employee is notified.

        Parameters
        ----------
        name : str

        tasks : typing.Sequence[TaskListTaskInput]

        description : typing.Optional[str]
            Optional description shown under the title.

        type : typing.Optional[str]
            Task list type. Defaults to "General" when empty.

        owner : typing.Optional[int]
            Owner employee id. Defaults to the employee that owns the access token when omitted.

        status : typing.Optional[TaskListCreateStatus]

        assignments : typing.Optional[typing.Sequence[TaskAssignmentInput]]
            Optional per-task assignments applied by index.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskList]
            Task list created
        """
        _response = self._client_wrapper.httpx_client.request(
            "task-lists",
            method="POST",
            json={
                "name": name,
                "description": description,
                "type": type,
                "owner": owner,
                "status": status,
                "tasks": convert_and_respect_annotation_metadata(
                    object_=tasks, annotation=typing.Sequence[TaskListTaskInput], direction="write"
                ),
                "assignments": convert_and_respect_annotation_metadata(
                    object_=assignments, annotation=typing.Sequence[TaskAssignmentInput], direction="write"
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
                    TaskList,
                    parse_obj_as(
                        type_=TaskList,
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

    def get_a_task_list(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TaskList]:
        """
        Returns a task list with its tasks and assignees.

        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskList]
            Task list
        """
        _response = self._client_wrapper.httpx_client.request(
            f"task-lists/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskList,
                    parse_obj_as(
                        type_=TaskList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def modify_a_task_list(
        self,
        id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        owner: typing.Optional[int] = OMIT,
        status: typing.Optional[TaskListUpdateStatus] = OMIT,
        can_owner_edit: typing.Optional[bool] = OMIT,
        can_assignees_edit: typing.Optional[bool] = OMIT,
        tasks: typing.Optional[typing.Sequence[TaskListTaskInput]] = OMIT,
        assignments: typing.Optional[typing.Sequence[TaskAssignmentInput]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TaskList]:
        """
        Update a task list. All fields are optional. Providing `tasks` replaces the whole checklist and re-syncs assignments.

        Parameters
        ----------
        id : int
            Resource ID

        name : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[str]

        owner : typing.Optional[int]

        status : typing.Optional[TaskListUpdateStatus]

        can_owner_edit : typing.Optional[bool]

        can_assignees_edit : typing.Optional[bool]

        tasks : typing.Optional[typing.Sequence[TaskListTaskInput]]

        assignments : typing.Optional[typing.Sequence[TaskAssignmentInput]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskList]
            Updated task list
        """
        _response = self._client_wrapper.httpx_client.request(
            f"task-lists/{encode_path_param(id)}",
            method="PUT",
            json={
                "name": name,
                "description": description,
                "type": type,
                "owner": owner,
                "status": status,
                "can_owner_edit": can_owner_edit,
                "can_assignees_edit": can_assignees_edit,
                "tasks": convert_and_respect_annotation_metadata(
                    object_=tasks, annotation=typing.Sequence[TaskListTaskInput], direction="write"
                ),
                "assignments": convert_and_respect_annotation_metadata(
                    object_=assignments, annotation=typing.Sequence[TaskAssignmentInput], direction="write"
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
                    TaskList,
                    parse_obj_as(
                        type_=TaskList,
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

    def delete_a_task_list(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteTaskListsIdResponse]:
        """
        Deletes the task list, its editor document and all assignment rows.

        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteTaskListsIdResponse]
            Deleted
        """
        _response = self._client_wrapper.httpx_client.request(
            f"task-lists/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteTaskListsIdResponse,
                    parse_obj_as(
                        type_=DeleteTaskListsIdResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def assign_a_task_to_an_employee(
        self,
        id: int,
        task_index: int,
        *,
        employee: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TaskList]:
        """
        Assign (or unassign) a single task, identified by its 0-based index, to an employee. Pass an `employee` id to assign, or null/omit it to clear the assignment. Assignment rows are re-synced and the employee notified.

        Parameters
        ----------
        id : int
            Resource ID

        task_index : int
            0-based index of the task within the list.

        employee : typing.Optional[int]
            Employee id to assign; null/omitted clears the assignment.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskList]
            Updated task list
        """
        _response = self._client_wrapper.httpx_client.request(
            f"task-lists/{encode_path_param(id)}/tasks/{encode_path_param(task_index)}/assign",
            method="POST",
            json={
                "employee": employee,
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
                    TaskList,
                    parse_obj_as(
                        type_=TaskList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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


class AsyncRawTasksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_task_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "tasks",
            method="GET",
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

    async def update_task_list_status(
        self,
        id: int,
        *,
        status: typing.Optional[PostTaskListIdStatusRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        status : typing.Optional[PostTaskListIdStatusRequestStatus]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"task-list/{encode_path_param(id)}/status",
            method="POST",
            json={
                "status": status,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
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

    async def list_task_lists(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetTaskListsResponse]:
        """
        Returns task lists visible to the caller. Admins see all; other users see task lists they own or are assigned to. Task details are omitted from the list; fetch a single list to get its tasks.

        Parameters
        ----------
        page : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetTaskListsResponse]
            Paginated task lists
        """
        _response = await self._client_wrapper.httpx_client.request(
            "task-lists",
            method="GET",
            params={
                "page": page,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetTaskListsResponse,
                    parse_obj_as(
                        type_=GetTaskListsResponse,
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

    async def create_a_task_list(
        self,
        *,
        name: str,
        tasks: typing.Sequence[TaskListTaskInput],
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        owner: typing.Optional[int] = OMIT,
        status: typing.Optional[TaskListCreateStatus] = OMIT,
        assignments: typing.Optional[typing.Sequence[TaskAssignmentInput]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TaskList]:
        """
        Create a task list from a list of tasks. `type` defaults to "General" when empty. Tasks may be assigned to employees inline (task object with an `employee` id) and/or via the separate `assignments` array; tasks with no employee stay unassigned. `owner` defaults to the employee that owns the access token when omitted. Each assigned employee is notified.

        Parameters
        ----------
        name : str

        tasks : typing.Sequence[TaskListTaskInput]

        description : typing.Optional[str]
            Optional description shown under the title.

        type : typing.Optional[str]
            Task list type. Defaults to "General" when empty.

        owner : typing.Optional[int]
            Owner employee id. Defaults to the employee that owns the access token when omitted.

        status : typing.Optional[TaskListCreateStatus]

        assignments : typing.Optional[typing.Sequence[TaskAssignmentInput]]
            Optional per-task assignments applied by index.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskList]
            Task list created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "task-lists",
            method="POST",
            json={
                "name": name,
                "description": description,
                "type": type,
                "owner": owner,
                "status": status,
                "tasks": convert_and_respect_annotation_metadata(
                    object_=tasks, annotation=typing.Sequence[TaskListTaskInput], direction="write"
                ),
                "assignments": convert_and_respect_annotation_metadata(
                    object_=assignments, annotation=typing.Sequence[TaskAssignmentInput], direction="write"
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
                    TaskList,
                    parse_obj_as(
                        type_=TaskList,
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

    async def get_a_task_list(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TaskList]:
        """
        Returns a task list with its tasks and assignees.

        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskList]
            Task list
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"task-lists/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskList,
                    parse_obj_as(
                        type_=TaskList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def modify_a_task_list(
        self,
        id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        owner: typing.Optional[int] = OMIT,
        status: typing.Optional[TaskListUpdateStatus] = OMIT,
        can_owner_edit: typing.Optional[bool] = OMIT,
        can_assignees_edit: typing.Optional[bool] = OMIT,
        tasks: typing.Optional[typing.Sequence[TaskListTaskInput]] = OMIT,
        assignments: typing.Optional[typing.Sequence[TaskAssignmentInput]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TaskList]:
        """
        Update a task list. All fields are optional. Providing `tasks` replaces the whole checklist and re-syncs assignments.

        Parameters
        ----------
        id : int
            Resource ID

        name : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[str]

        owner : typing.Optional[int]

        status : typing.Optional[TaskListUpdateStatus]

        can_owner_edit : typing.Optional[bool]

        can_assignees_edit : typing.Optional[bool]

        tasks : typing.Optional[typing.Sequence[TaskListTaskInput]]

        assignments : typing.Optional[typing.Sequence[TaskAssignmentInput]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskList]
            Updated task list
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"task-lists/{encode_path_param(id)}",
            method="PUT",
            json={
                "name": name,
                "description": description,
                "type": type,
                "owner": owner,
                "status": status,
                "can_owner_edit": can_owner_edit,
                "can_assignees_edit": can_assignees_edit,
                "tasks": convert_and_respect_annotation_metadata(
                    object_=tasks, annotation=typing.Sequence[TaskListTaskInput], direction="write"
                ),
                "assignments": convert_and_respect_annotation_metadata(
                    object_=assignments, annotation=typing.Sequence[TaskAssignmentInput], direction="write"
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
                    TaskList,
                    parse_obj_as(
                        type_=TaskList,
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

    async def delete_a_task_list(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteTaskListsIdResponse]:
        """
        Deletes the task list, its editor document and all assignment rows.

        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteTaskListsIdResponse]
            Deleted
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"task-lists/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteTaskListsIdResponse,
                    parse_obj_as(
                        type_=DeleteTaskListsIdResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def assign_a_task_to_an_employee(
        self,
        id: int,
        task_index: int,
        *,
        employee: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TaskList]:
        """
        Assign (or unassign) a single task, identified by its 0-based index, to an employee. Pass an `employee` id to assign, or null/omit it to clear the assignment. Assignment rows are re-synced and the employee notified.

        Parameters
        ----------
        id : int
            Resource ID

        task_index : int
            0-based index of the task within the list.

        employee : typing.Optional[int]
            Employee id to assign; null/omitted clears the assignment.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskList]
            Updated task list
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"task-lists/{encode_path_param(id)}/tasks/{encode_path_param(task_index)}/assign",
            method="POST",
            json={
                "employee": employee,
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
                    TaskList,
                    parse_obj_as(
                        type_=TaskList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
