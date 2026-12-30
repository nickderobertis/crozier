

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.client_request_error import ClientRequestError
from ..types.error_envelope import ErrorEnvelope
from ..types.event_logs import EventLogs
from ..types.execution import Execution
from ..types.paginated_execution_list import PaginatedExecutionList
from ..types.preview_task_input_response import PreviewTaskInputResponse
from ..types.task_execution import TaskExecution
from ..types.task_executions import TaskExecutions
from ..types.task_transitions import TaskTransitions
from ..types.workflow_request import WorkflowRequest
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawExecutionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_executions(
        self,
        *,
        admin_access: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        ordering: typing.Optional[str] = None,
        schedule: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        search: typing.Optional[str] = None,
        started_at_gte: typing.Optional[dt.datetime] = None,
        started_at_lte: typing.Optional[dt.datetime] = None,
        state: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        task: typing.Optional[str] = None,
        trigger: typing.Optional[str] = None,
        trigger_type: typing.Optional[str] = None,
        user: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        workflow: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedExecutionList]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[str]
            Which field to use when ordering the results.

        schedule : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multiple values may be separated by commas.

        search : typing.Optional[str]
            A search term.

        started_at_gte : typing.Optional[dt.datetime]

        started_at_lte : typing.Optional[dt.datetime]

        state : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multiple values may be separated by commas.

        task : typing.Optional[str]

        trigger : typing.Optional[str]

        trigger_type : typing.Optional[str]

        user : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multiple values may be separated by commas.

        workflow : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multiple values may be separated by commas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedExecutionList]

        """
        _response = self._client_wrapper.httpx_client.request(
            "executions",
            method="GET",
            params={
                "adminAccess": admin_access,
                "limit": limit,
                "offset": offset,
                "ordering": ordering,
                "schedule": ",".join(map(str, schedule)) if isinstance(schedule, (list, tuple, set)) else schedule,
                "search": search,
                "startedAt__gte": serialize_datetime(started_at_gte) if started_at_gte is not None else None,
                "startedAt__lte": serialize_datetime(started_at_lte) if started_at_lte is not None else None,
                "state": ",".join(map(str, state)) if isinstance(state, (list, tuple, set)) else state,
                "task": task,
                "trigger": trigger,
                "triggerType": trigger_type,
                "user": ",".join(map(str, user)) if isinstance(user, (list, tuple, set)) else user,
                "workflow": ",".join(map(str, workflow)) if isinstance(workflow, (list, tuple, set)) else workflow,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedExecutionList,
                    parse_obj_as(
                        type_=PaginatedExecutionList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_task_executions(
        self,
        execution_id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TaskExecutions]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        execution_id : str

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskExecutions]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(execution_id)}/tasks",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskExecutions,
                    parse_obj_as(
                        type_=TaskExecutions,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_task_execution(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TaskExecution]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        execution_id : str

        id : str
            Task name

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskExecution]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(execution_id)}/tasks/{encode_path_param(id)}",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskExecution,
                    parse_obj_as(
                        type_=TaskExecution,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def cancel_task_execution(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        **Required scope:** automation:workflows:run<br/><br/>Cancels task execution.
        Canceling action executions cause the task to be cancelled, which
        causes the workflow to be canceled.

        Parameters
        ----------
        execution_id : str

        id : str
            Task name

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(execution_id)}/tasks/{encode_path_param(id)}/cancel",
            method="POST",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_task_execution_input(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, typing.Any]]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Returns merged inputs from all ActionExecutions belonging to the TaskExecution.

        Parameters
        ----------
        execution_id : str

        id : str
            Task name

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, typing.Any]]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(execution_id)}/tasks/{encode_path_param(id)}/input",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_task_execution_log(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[str]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Returns the log output of a specific task.
        This can be large as its the STDOUT of the Action
        as defined by the user.

        Parameters
        ----------
        execution_id : str

        id : str
            Task name

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(execution_id)}/tasks/{encode_path_param(id)}/log",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=_response.text)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_task_execution_result(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Any]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Returns merged results from all ActionExecutions belonging to the TaskExecution.

        Parameters
        ----------
        execution_id : str

        id : str
            Task name

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(execution_id)}/tasks/{encode_path_param(id)}/result",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_transitions(
        self,
        execution_id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TaskTransitions]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        execution_id : str

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TaskTransitions]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(execution_id)}/transitions",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskTransitions,
                    parse_obj_as(
                        type_=TaskTransitions,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_execution(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Execution]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        id : str
            A UUID string identifying this execution.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Execution]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(id)}",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Execution,
                    parse_obj_as(
                        type_=Execution,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_execution_actions(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[str]]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Return list of actions assigned to tasks in a given Execution.

        Parameters
        ----------
        id : str
            A UUID string identifying this execution.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[str]]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(id)}/actions",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_all_event_logs(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EventLogs]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Get all event logs

        Parameters
        ----------
        id : str
            A UUID string identifying this execution.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EventLogs]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(id)}/all-event-logs",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventLogs,
                    parse_obj_as(
                        type_=EventLogs,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def cancel_execution(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        **Required scope:** automation:workflows:run<br/><br/>Tries to cancel an Execution.
        Can only be done, if the Execution is in an active state.

        Parameters
        ----------
        id : str
            A UUID string identifying this execution.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(id)}/cancel",
            method="POST",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_execution_log(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[str]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Gets the execution log

        Parameters
        ----------
        id : str
            A UUID string identifying this execution.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(id)}/log",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=_response.text)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def pause_execution(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        **Required scope:** automation:workflows:run<br/><br/>Pauses an Execution.
        Can only be done, if the Execution is in an active state.

        Parameters
        ----------
        id : str
            A UUID string identifying this execution.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(id)}/pause",
            method="POST",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def resume_execution(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        **Required scope:** automation:workflows:run<br/><br/>Resumes an Execution.
        Can only be done, if the Execution is in an inactive state.

        Parameters
        ----------
        id : str
            A UUID string identifying this execution.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(id)}/resume",
            method="POST",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def preview_task_input(
        self,
        *,
        expression: typing.Dict[str, typing.Any],
        task: str,
        workflow: WorkflowRequest,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PreviewTaskInputResponse]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Returns preview expression by given task id from the workflow definition

        Parameters
        ----------
        expression : typing.Dict[str, typing.Any]

        task : str

        workflow : WorkflowRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PreviewTaskInputResponse]

        """
        _response = self._client_wrapper.httpx_client.request(
            "executions/task-input-preview",
            method="POST",
            json={
                "expression": expression,
                "task": task,
                "workflow": convert_and_respect_annotation_metadata(
                    object_=workflow, annotation=WorkflowRequest, direction="write"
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
                    PreviewTaskInputResponse,
                    parse_obj_as(
                        type_=PreviewTaskInputResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawExecutionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_executions(
        self,
        *,
        admin_access: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        ordering: typing.Optional[str] = None,
        schedule: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        search: typing.Optional[str] = None,
        started_at_gte: typing.Optional[dt.datetime] = None,
        started_at_lte: typing.Optional[dt.datetime] = None,
        state: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        task: typing.Optional[str] = None,
        trigger: typing.Optional[str] = None,
        trigger_type: typing.Optional[str] = None,
        user: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        workflow: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedExecutionList]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[str]
            Which field to use when ordering the results.

        schedule : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multiple values may be separated by commas.

        search : typing.Optional[str]
            A search term.

        started_at_gte : typing.Optional[dt.datetime]

        started_at_lte : typing.Optional[dt.datetime]

        state : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multiple values may be separated by commas.

        task : typing.Optional[str]

        trigger : typing.Optional[str]

        trigger_type : typing.Optional[str]

        user : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multiple values may be separated by commas.

        workflow : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multiple values may be separated by commas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedExecutionList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "executions",
            method="GET",
            params={
                "adminAccess": admin_access,
                "limit": limit,
                "offset": offset,
                "ordering": ordering,
                "schedule": ",".join(map(str, schedule)) if isinstance(schedule, (list, tuple, set)) else schedule,
                "search": search,
                "startedAt__gte": serialize_datetime(started_at_gte) if started_at_gte is not None else None,
                "startedAt__lte": serialize_datetime(started_at_lte) if started_at_lte is not None else None,
                "state": ",".join(map(str, state)) if isinstance(state, (list, tuple, set)) else state,
                "task": task,
                "trigger": trigger,
                "triggerType": trigger_type,
                "user": ",".join(map(str, user)) if isinstance(user, (list, tuple, set)) else user,
                "workflow": ",".join(map(str, workflow)) if isinstance(workflow, (list, tuple, set)) else workflow,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedExecutionList,
                    parse_obj_as(
                        type_=PaginatedExecutionList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_task_executions(
        self,
        execution_id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TaskExecutions]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        execution_id : str

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskExecutions]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(execution_id)}/tasks",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskExecutions,
                    parse_obj_as(
                        type_=TaskExecutions,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_task_execution(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TaskExecution]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        execution_id : str

        id : str
            Task name

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskExecution]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(execution_id)}/tasks/{encode_path_param(id)}",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskExecution,
                    parse_obj_as(
                        type_=TaskExecution,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def cancel_task_execution(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        **Required scope:** automation:workflows:run<br/><br/>Cancels task execution.
        Canceling action executions cause the task to be cancelled, which
        causes the workflow to be canceled.

        Parameters
        ----------
        execution_id : str

        id : str
            Task name

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(execution_id)}/tasks/{encode_path_param(id)}/cancel",
            method="POST",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_task_execution_input(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, typing.Any]]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Returns merged inputs from all ActionExecutions belonging to the TaskExecution.

        Parameters
        ----------
        execution_id : str

        id : str
            Task name

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, typing.Any]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(execution_id)}/tasks/{encode_path_param(id)}/input",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_task_execution_log(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[str]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Returns the log output of a specific task.
        This can be large as its the STDOUT of the Action
        as defined by the user.

        Parameters
        ----------
        execution_id : str

        id : str
            Task name

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(execution_id)}/tasks/{encode_path_param(id)}/log",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=_response.text)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_task_execution_result(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Any]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Returns merged results from all ActionExecutions belonging to the TaskExecution.

        Parameters
        ----------
        execution_id : str

        id : str
            Task name

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(execution_id)}/tasks/{encode_path_param(id)}/result",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_transitions(
        self,
        execution_id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TaskTransitions]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        execution_id : str

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TaskTransitions]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(execution_id)}/transitions",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TaskTransitions,
                    parse_obj_as(
                        type_=TaskTransitions,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_execution(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Execution]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        id : str
            A UUID string identifying this execution.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Execution]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(id)}",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Execution,
                    parse_obj_as(
                        type_=Execution,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_execution_actions(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[str]]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Return list of actions assigned to tasks in a given Execution.

        Parameters
        ----------
        id : str
            A UUID string identifying this execution.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[str]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(id)}/actions",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_all_event_logs(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EventLogs]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Get all event logs

        Parameters
        ----------
        id : str
            A UUID string identifying this execution.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EventLogs]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(id)}/all-event-logs",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventLogs,
                    parse_obj_as(
                        type_=EventLogs,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def cancel_execution(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        **Required scope:** automation:workflows:run<br/><br/>Tries to cancel an Execution.
        Can only be done, if the Execution is in an active state.

        Parameters
        ----------
        id : str
            A UUID string identifying this execution.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(id)}/cancel",
            method="POST",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_execution_log(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[str]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Gets the execution log

        Parameters
        ----------
        id : str
            A UUID string identifying this execution.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(id)}/log",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=_response.text)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def pause_execution(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        **Required scope:** automation:workflows:run<br/><br/>Pauses an Execution.
        Can only be done, if the Execution is in an active state.

        Parameters
        ----------
        id : str
            A UUID string identifying this execution.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(id)}/pause",
            method="POST",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def resume_execution(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        **Required scope:** automation:workflows:run<br/><br/>Resumes an Execution.
        Can only be done, if the Execution is in an inactive state.

        Parameters
        ----------
        id : str
            A UUID string identifying this execution.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"executions/{encode_path_param(id)}/resume",
            method="POST",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def preview_task_input(
        self,
        *,
        expression: typing.Dict[str, typing.Any],
        task: str,
        workflow: WorkflowRequest,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PreviewTaskInputResponse]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Returns preview expression by given task id from the workflow definition

        Parameters
        ----------
        expression : typing.Dict[str, typing.Any]

        task : str

        workflow : WorkflowRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PreviewTaskInputResponse]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "executions/task-input-preview",
            method="POST",
            json={
                "expression": expression,
                "task": task,
                "workflow": convert_and_respect_annotation_metadata(
                    object_=workflow, annotation=WorkflowRequest, direction="write"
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
                    PreviewTaskInputResponse,
                    parse_obj_as(
                        type_=PreviewTaskInputResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
