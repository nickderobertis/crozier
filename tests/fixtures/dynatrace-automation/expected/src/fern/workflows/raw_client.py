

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
from ..errors.client_request_error import ClientRequestError
from ..types.error_envelope import ErrorEnvelope
from ..types.execution import Execution
from ..types.paginated_change_history import PaginatedChangeHistory
from ..types.paginated_workflow_list import PaginatedWorkflowList
from ..types.task import Task
from ..types.tasks import Tasks
from ..types.throttle_request import ThrottleRequest
from ..types.trigger_request import TriggerRequest
from ..types.workflow import Workflow
from ..types.workflow_request_owner_type import WorkflowRequestOwnerType
from .types.get_workflows_request_owner_type import GetWorkflowsRequestOwnerType
from .types.patched_workflow_request_owner_type import PatchedWorkflowRequestOwnerType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawWorkflowsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_workflows(
        self,
        *,
        admin_access: typing.Optional[bool] = None,
        id: typing.Optional[str] = None,
        last_execution_state_in: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        modification_info_last_modified_by: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        offset: typing.Optional[int] = None,
        ordering: typing.Optional[str] = None,
        owner: typing.Optional[str] = None,
        owner_type: typing.Optional[GetWorkflowsRequestOwnerType] = None,
        search: typing.Optional[str] = None,
        throttle_is_limit_hit: typing.Optional[bool] = None,
        trigger_type: typing.Optional[str] = None,
        trigger_schedule_is_faulty: typing.Optional[bool] = None,
        usages: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedWorkflowList]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        id : typing.Optional[str]

        last_execution_state_in : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multiple values may be separated by commas.

        limit : typing.Optional[int]
            Number of results to return per page.

        modification_info_last_modified_by : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multiple values may be separated by commas.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[str]
            Which field to use when ordering the results.

        owner : typing.Optional[str]

        owner_type : typing.Optional[GetWorkflowsRequestOwnerType]
            * `USER` - USER
            * `GROUP` - GROUP

        search : typing.Optional[str]
            A search term.

        throttle_is_limit_hit : typing.Optional[bool]

        trigger_type : typing.Optional[str]

        trigger_schedule_is_faulty : typing.Optional[bool]

        usages : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedWorkflowList]

        """
        _response = self._client_wrapper.httpx_client.request(
            "workflows",
            method="GET",
            params={
                "adminAccess": admin_access,
                "id": id,
                "lastExecution__state__in": ",".join(map(str, last_execution_state_in))
                if isinstance(last_execution_state_in, (list, tuple, set))
                else last_execution_state_in,
                "limit": limit,
                "modificationInfo__lastModifiedBy": ",".join(map(str, modification_info_last_modified_by))
                if isinstance(modification_info_last_modified_by, (list, tuple, set))
                else modification_info_last_modified_by,
                "offset": offset,
                "ordering": ordering,
                "owner": owner,
                "ownerType": owner_type,
                "search": search,
                "throttle__isLimitHit": throttle_is_limit_hit,
                "triggerType": trigger_type,
                "trigger__schedule__isFaulty": trigger_schedule_is_faulty,
                "usages": usages,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedWorkflowList,
                    parse_obj_as(
                        type_=PaginatedWorkflowList,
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

    def create_workflow(
        self,
        *,
        title: str,
        admin_access: typing.Optional[bool] = None,
        id: typing.Optional[str] = OMIT,
        tasks: typing.Optional[Tasks] = OMIT,
        task_defaults: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        description: typing.Optional[str] = OMIT,
        actor: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        owner_type: typing.Optional[WorkflowRequestOwnerType] = OMIT,
        is_private: typing.Optional[bool] = OMIT,
        schema_version: typing.Optional[int] = OMIT,
        throttle: typing.Optional[ThrottleRequest] = OMIT,
        trigger: typing.Optional[TriggerRequest] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Workflow]:
        """
        **Required scope:** automation:workflows:write<br/><br/>Creates a workflow and sets usages

        Parameters
        ----------
        title : str

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        id : typing.Optional[str]

        tasks : typing.Optional[Tasks]

        task_defaults : typing.Optional[typing.Dict[str, typing.Any]]

        description : typing.Optional[str]

        actor : typing.Optional[str]

        owner : typing.Optional[str]

        owner_type : typing.Optional[WorkflowRequestOwnerType]
            * `USER` - USER
            * `GROUP` - GROUP

        is_private : typing.Optional[bool]

        schema_version : typing.Optional[int]

        throttle : typing.Optional[ThrottleRequest]

        trigger : typing.Optional[TriggerRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Workflow]

        """
        _response = self._client_wrapper.httpx_client.request(
            "workflows",
            method="POST",
            params={
                "adminAccess": admin_access,
            },
            json={
                "id": id,
                "title": title,
                "tasks": convert_and_respect_annotation_metadata(object_=tasks, annotation=Tasks, direction="write"),
                "taskDefaults": task_defaults,
                "description": description,
                "actor": actor,
                "owner": owner,
                "ownerType": owner_type,
                "isPrivate": is_private,
                "schemaVersion": schema_version,
                "throttle": convert_and_respect_annotation_metadata(
                    object_=throttle, annotation=ThrottleRequest, direction="write"
                ),
                "trigger": convert_and_respect_annotation_metadata(
                    object_=trigger, annotation=TriggerRequest, direction="write"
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
                    Workflow,
                    parse_obj_as(
                        type_=Workflow,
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

    def get_workflow(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Workflow]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        id : str
            A UUID string identifying this workflow.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Workflow]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Workflow,
                    parse_obj_as(
                        type_=Workflow,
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

    def update_workflow(
        self,
        id_: str,
        *,
        title: str,
        admin_access: typing.Optional[bool] = None,
        id: typing.Optional[str] = OMIT,
        tasks: typing.Optional[Tasks] = OMIT,
        task_defaults: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        description: typing.Optional[str] = OMIT,
        actor: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        owner_type: typing.Optional[WorkflowRequestOwnerType] = OMIT,
        is_private: typing.Optional[bool] = OMIT,
        schema_version: typing.Optional[int] = OMIT,
        throttle: typing.Optional[ThrottleRequest] = OMIT,
        trigger: typing.Optional[TriggerRequest] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Workflow]:
        """
        **Required scope:** automation:workflows:write

        Parameters
        ----------
        id_ : str
            A UUID string identifying this workflow.

        title : str

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        id : typing.Optional[str]

        tasks : typing.Optional[Tasks]

        task_defaults : typing.Optional[typing.Dict[str, typing.Any]]

        description : typing.Optional[str]

        actor : typing.Optional[str]

        owner : typing.Optional[str]

        owner_type : typing.Optional[WorkflowRequestOwnerType]
            * `USER` - USER
            * `GROUP` - GROUP

        is_private : typing.Optional[bool]

        schema_version : typing.Optional[int]

        throttle : typing.Optional[ThrottleRequest]

        trigger : typing.Optional[TriggerRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Workflow]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id_)}",
            method="PUT",
            params={
                "adminAccess": admin_access,
            },
            json={
                "id": id,
                "title": title,
                "tasks": convert_and_respect_annotation_metadata(object_=tasks, annotation=Tasks, direction="write"),
                "taskDefaults": task_defaults,
                "description": description,
                "actor": actor,
                "owner": owner,
                "ownerType": owner_type,
                "isPrivate": is_private,
                "schemaVersion": schema_version,
                "throttle": convert_and_respect_annotation_metadata(
                    object_=throttle, annotation=ThrottleRequest, direction="write"
                ),
                "trigger": convert_and_respect_annotation_metadata(
                    object_=trigger, annotation=TriggerRequest, direction="write"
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
                    Workflow,
                    parse_obj_as(
                        type_=Workflow,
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

    def delete_workflow(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        **Required scope:** automation:workflows:write

        Parameters
        ----------
        id : str
            A UUID string identifying this workflow.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}",
            method="DELETE",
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

    def patch_workflow(
        self,
        id_path_param: str,
        *,
        admin_access: typing.Optional[bool] = None,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        tasks: typing.Optional[Tasks] = OMIT,
        task_defaults: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        description: typing.Optional[str] = OMIT,
        actor: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        owner_type: typing.Optional[PatchedWorkflowRequestOwnerType] = OMIT,
        is_private: typing.Optional[bool] = OMIT,
        schema_version: typing.Optional[int] = OMIT,
        throttle: typing.Optional[ThrottleRequest] = OMIT,
        trigger: typing.Optional[TriggerRequest] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Workflow]:
        """
        **Required scope:** automation:workflows:write

        Parameters
        ----------
        id_path_param : str
            A UUID string identifying this workflow.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        id : typing.Optional[str]

        title : typing.Optional[str]

        tasks : typing.Optional[Tasks]

        task_defaults : typing.Optional[typing.Dict[str, typing.Any]]

        description : typing.Optional[str]

        actor : typing.Optional[str]

        owner : typing.Optional[str]

        owner_type : typing.Optional[PatchedWorkflowRequestOwnerType]
            * `USER` - USER
            * `GROUP` - GROUP

        is_private : typing.Optional[bool]

        schema_version : typing.Optional[int]

        throttle : typing.Optional[ThrottleRequest]

        trigger : typing.Optional[TriggerRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Workflow]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id_path_param)}",
            method="PATCH",
            params={
                "adminAccess": admin_access,
            },
            json={
                "id": id,
                "title": title,
                "tasks": convert_and_respect_annotation_metadata(object_=tasks, annotation=Tasks, direction="write"),
                "taskDefaults": task_defaults,
                "description": description,
                "actor": actor,
                "owner": owner,
                "ownerType": owner_type,
                "isPrivate": is_private,
                "schemaVersion": schema_version,
                "throttle": convert_and_respect_annotation_metadata(
                    object_=throttle, annotation=ThrottleRequest, direction="write"
                ),
                "trigger": convert_and_respect_annotation_metadata(
                    object_=trigger, annotation=TriggerRequest, direction="write"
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
                    Workflow,
                    parse_obj_as(
                        type_=Workflow,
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

    def get_workflow_actions(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[str]]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Return list of actions assigned to tasks in a given Workflow.

        Parameters
        ----------
        id : str
            A UUID string identifying this workflow.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[str]]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}/actions",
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

    def duplicate_workflow(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        title: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Workflow]:
        """
        **Required scope:** automation:workflows:write

        Parameters
        ----------
        id : str
            A UUID string identifying this workflow.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Workflow]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}/duplicate",
            method="POST",
            params={
                "adminAccess": admin_access,
            },
            json={
                "title": title,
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
                    Workflow,
                    parse_obj_as(
                        type_=Workflow,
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

    def get_workflow_history_records(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedChangeHistory]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        id : str
            A UUID string identifying this workflow.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedChangeHistory]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}/history",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedChangeHistory,
                    parse_obj_as(
                        type_=PaginatedChangeHistory,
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

    def get_workflow_history_record(
        self,
        id: str,
        version: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Workflow]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        id : str
            A UUID string identifying this workflow.

        version : str

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Workflow]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}/history/{encode_path_param(version)}",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Workflow,
                    parse_obj_as(
                        type_=Workflow,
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

    def restore_workflow_history_record(
        self,
        id: str,
        version: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        **Required scope:** automation:workflows:write

        Parameters
        ----------
        id : str
            A UUID string identifying this workflow.

        version : str

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}/history/{encode_path_param(version)}/restore",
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

    def run_workflow(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        input: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        unique_qualifier: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Execution]:
        """
        **Required scope:** automation:workflows:run<br/><br/>Creates an Execution for the Workflow.

        Parameters
        ----------
        id : str
            A UUID string identifying this workflow.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        input : typing.Optional[typing.Dict[str, typing.Any]]

        params : typing.Optional[typing.Dict[str, typing.Any]]

        unique_qualifier : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Execution]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}/run",
            method="POST",
            params={
                "adminAccess": admin_access,
            },
            json={
                "input": input,
                "params": params,
                "uniqueQualifier": unique_qualifier,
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

    def get_workflow_tasks(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Tasks]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        id : str
            A UUID string identifying this workflow.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Tasks]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}/tasks",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Tasks,
                    parse_obj_as(
                        type_=Tasks,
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

    def get_workflow_task(
        self,
        workflow_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Task]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        workflow_id : str

        id : str

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Task]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(workflow_id)}/tasks/{encode_path_param(id)}",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Task,
                    parse_obj_as(
                        type_=Task,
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


class AsyncRawWorkflowsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_workflows(
        self,
        *,
        admin_access: typing.Optional[bool] = None,
        id: typing.Optional[str] = None,
        last_execution_state_in: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        modification_info_last_modified_by: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        offset: typing.Optional[int] = None,
        ordering: typing.Optional[str] = None,
        owner: typing.Optional[str] = None,
        owner_type: typing.Optional[GetWorkflowsRequestOwnerType] = None,
        search: typing.Optional[str] = None,
        throttle_is_limit_hit: typing.Optional[bool] = None,
        trigger_type: typing.Optional[str] = None,
        trigger_schedule_is_faulty: typing.Optional[bool] = None,
        usages: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedWorkflowList]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        id : typing.Optional[str]

        last_execution_state_in : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multiple values may be separated by commas.

        limit : typing.Optional[int]
            Number of results to return per page.

        modification_info_last_modified_by : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Multiple values may be separated by commas.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[str]
            Which field to use when ordering the results.

        owner : typing.Optional[str]

        owner_type : typing.Optional[GetWorkflowsRequestOwnerType]
            * `USER` - USER
            * `GROUP` - GROUP

        search : typing.Optional[str]
            A search term.

        throttle_is_limit_hit : typing.Optional[bool]

        trigger_type : typing.Optional[str]

        trigger_schedule_is_faulty : typing.Optional[bool]

        usages : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedWorkflowList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "workflows",
            method="GET",
            params={
                "adminAccess": admin_access,
                "id": id,
                "lastExecution__state__in": ",".join(map(str, last_execution_state_in))
                if isinstance(last_execution_state_in, (list, tuple, set))
                else last_execution_state_in,
                "limit": limit,
                "modificationInfo__lastModifiedBy": ",".join(map(str, modification_info_last_modified_by))
                if isinstance(modification_info_last_modified_by, (list, tuple, set))
                else modification_info_last_modified_by,
                "offset": offset,
                "ordering": ordering,
                "owner": owner,
                "ownerType": owner_type,
                "search": search,
                "throttle__isLimitHit": throttle_is_limit_hit,
                "triggerType": trigger_type,
                "trigger__schedule__isFaulty": trigger_schedule_is_faulty,
                "usages": usages,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedWorkflowList,
                    parse_obj_as(
                        type_=PaginatedWorkflowList,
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

    async def create_workflow(
        self,
        *,
        title: str,
        admin_access: typing.Optional[bool] = None,
        id: typing.Optional[str] = OMIT,
        tasks: typing.Optional[Tasks] = OMIT,
        task_defaults: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        description: typing.Optional[str] = OMIT,
        actor: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        owner_type: typing.Optional[WorkflowRequestOwnerType] = OMIT,
        is_private: typing.Optional[bool] = OMIT,
        schema_version: typing.Optional[int] = OMIT,
        throttle: typing.Optional[ThrottleRequest] = OMIT,
        trigger: typing.Optional[TriggerRequest] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Workflow]:
        """
        **Required scope:** automation:workflows:write<br/><br/>Creates a workflow and sets usages

        Parameters
        ----------
        title : str

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        id : typing.Optional[str]

        tasks : typing.Optional[Tasks]

        task_defaults : typing.Optional[typing.Dict[str, typing.Any]]

        description : typing.Optional[str]

        actor : typing.Optional[str]

        owner : typing.Optional[str]

        owner_type : typing.Optional[WorkflowRequestOwnerType]
            * `USER` - USER
            * `GROUP` - GROUP

        is_private : typing.Optional[bool]

        schema_version : typing.Optional[int]

        throttle : typing.Optional[ThrottleRequest]

        trigger : typing.Optional[TriggerRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Workflow]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "workflows",
            method="POST",
            params={
                "adminAccess": admin_access,
            },
            json={
                "id": id,
                "title": title,
                "tasks": convert_and_respect_annotation_metadata(object_=tasks, annotation=Tasks, direction="write"),
                "taskDefaults": task_defaults,
                "description": description,
                "actor": actor,
                "owner": owner,
                "ownerType": owner_type,
                "isPrivate": is_private,
                "schemaVersion": schema_version,
                "throttle": convert_and_respect_annotation_metadata(
                    object_=throttle, annotation=ThrottleRequest, direction="write"
                ),
                "trigger": convert_and_respect_annotation_metadata(
                    object_=trigger, annotation=TriggerRequest, direction="write"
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
                    Workflow,
                    parse_obj_as(
                        type_=Workflow,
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

    async def get_workflow(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Workflow]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        id : str
            A UUID string identifying this workflow.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Workflow]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Workflow,
                    parse_obj_as(
                        type_=Workflow,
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

    async def update_workflow(
        self,
        id_: str,
        *,
        title: str,
        admin_access: typing.Optional[bool] = None,
        id: typing.Optional[str] = OMIT,
        tasks: typing.Optional[Tasks] = OMIT,
        task_defaults: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        description: typing.Optional[str] = OMIT,
        actor: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        owner_type: typing.Optional[WorkflowRequestOwnerType] = OMIT,
        is_private: typing.Optional[bool] = OMIT,
        schema_version: typing.Optional[int] = OMIT,
        throttle: typing.Optional[ThrottleRequest] = OMIT,
        trigger: typing.Optional[TriggerRequest] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Workflow]:
        """
        **Required scope:** automation:workflows:write

        Parameters
        ----------
        id_ : str
            A UUID string identifying this workflow.

        title : str

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        id : typing.Optional[str]

        tasks : typing.Optional[Tasks]

        task_defaults : typing.Optional[typing.Dict[str, typing.Any]]

        description : typing.Optional[str]

        actor : typing.Optional[str]

        owner : typing.Optional[str]

        owner_type : typing.Optional[WorkflowRequestOwnerType]
            * `USER` - USER
            * `GROUP` - GROUP

        is_private : typing.Optional[bool]

        schema_version : typing.Optional[int]

        throttle : typing.Optional[ThrottleRequest]

        trigger : typing.Optional[TriggerRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Workflow]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id_)}",
            method="PUT",
            params={
                "adminAccess": admin_access,
            },
            json={
                "id": id,
                "title": title,
                "tasks": convert_and_respect_annotation_metadata(object_=tasks, annotation=Tasks, direction="write"),
                "taskDefaults": task_defaults,
                "description": description,
                "actor": actor,
                "owner": owner,
                "ownerType": owner_type,
                "isPrivate": is_private,
                "schemaVersion": schema_version,
                "throttle": convert_and_respect_annotation_metadata(
                    object_=throttle, annotation=ThrottleRequest, direction="write"
                ),
                "trigger": convert_and_respect_annotation_metadata(
                    object_=trigger, annotation=TriggerRequest, direction="write"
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
                    Workflow,
                    parse_obj_as(
                        type_=Workflow,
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

    async def delete_workflow(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        **Required scope:** automation:workflows:write

        Parameters
        ----------
        id : str
            A UUID string identifying this workflow.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}",
            method="DELETE",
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

    async def patch_workflow(
        self,
        id_path_param: str,
        *,
        admin_access: typing.Optional[bool] = None,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        tasks: typing.Optional[Tasks] = OMIT,
        task_defaults: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        description: typing.Optional[str] = OMIT,
        actor: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        owner_type: typing.Optional[PatchedWorkflowRequestOwnerType] = OMIT,
        is_private: typing.Optional[bool] = OMIT,
        schema_version: typing.Optional[int] = OMIT,
        throttle: typing.Optional[ThrottleRequest] = OMIT,
        trigger: typing.Optional[TriggerRequest] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Workflow]:
        """
        **Required scope:** automation:workflows:write

        Parameters
        ----------
        id_path_param : str
            A UUID string identifying this workflow.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        id : typing.Optional[str]

        title : typing.Optional[str]

        tasks : typing.Optional[Tasks]

        task_defaults : typing.Optional[typing.Dict[str, typing.Any]]

        description : typing.Optional[str]

        actor : typing.Optional[str]

        owner : typing.Optional[str]

        owner_type : typing.Optional[PatchedWorkflowRequestOwnerType]
            * `USER` - USER
            * `GROUP` - GROUP

        is_private : typing.Optional[bool]

        schema_version : typing.Optional[int]

        throttle : typing.Optional[ThrottleRequest]

        trigger : typing.Optional[TriggerRequest]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Workflow]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id_path_param)}",
            method="PATCH",
            params={
                "adminAccess": admin_access,
            },
            json={
                "id": id,
                "title": title,
                "tasks": convert_and_respect_annotation_metadata(object_=tasks, annotation=Tasks, direction="write"),
                "taskDefaults": task_defaults,
                "description": description,
                "actor": actor,
                "owner": owner,
                "ownerType": owner_type,
                "isPrivate": is_private,
                "schemaVersion": schema_version,
                "throttle": convert_and_respect_annotation_metadata(
                    object_=throttle, annotation=ThrottleRequest, direction="write"
                ),
                "trigger": convert_and_respect_annotation_metadata(
                    object_=trigger, annotation=TriggerRequest, direction="write"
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
                    Workflow,
                    parse_obj_as(
                        type_=Workflow,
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

    async def get_workflow_actions(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[str]]:
        """
        **Required scope:** automation:workflows:read<br/><br/>Return list of actions assigned to tasks in a given Workflow.

        Parameters
        ----------
        id : str
            A UUID string identifying this workflow.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[str]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}/actions",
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

    async def duplicate_workflow(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        title: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Workflow]:
        """
        **Required scope:** automation:workflows:write

        Parameters
        ----------
        id : str
            A UUID string identifying this workflow.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Workflow]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}/duplicate",
            method="POST",
            params={
                "adminAccess": admin_access,
            },
            json={
                "title": title,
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
                    Workflow,
                    parse_obj_as(
                        type_=Workflow,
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

    async def get_workflow_history_records(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedChangeHistory]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        id : str
            A UUID string identifying this workflow.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedChangeHistory]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}/history",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedChangeHistory,
                    parse_obj_as(
                        type_=PaginatedChangeHistory,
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

    async def get_workflow_history_record(
        self,
        id: str,
        version: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Workflow]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        id : str
            A UUID string identifying this workflow.

        version : str

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Workflow]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}/history/{encode_path_param(version)}",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Workflow,
                    parse_obj_as(
                        type_=Workflow,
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

    async def restore_workflow_history_record(
        self,
        id: str,
        version: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        **Required scope:** automation:workflows:write

        Parameters
        ----------
        id : str
            A UUID string identifying this workflow.

        version : str

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}/history/{encode_path_param(version)}/restore",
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

    async def run_workflow(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        input: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        unique_qualifier: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Execution]:
        """
        **Required scope:** automation:workflows:run<br/><br/>Creates an Execution for the Workflow.

        Parameters
        ----------
        id : str
            A UUID string identifying this workflow.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        input : typing.Optional[typing.Dict[str, typing.Any]]

        params : typing.Optional[typing.Dict[str, typing.Any]]

        unique_qualifier : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Execution]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}/run",
            method="POST",
            params={
                "adminAccess": admin_access,
            },
            json={
                "input": input,
                "params": params,
                "uniqueQualifier": unique_qualifier,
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

    async def get_workflow_tasks(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Tasks]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        id : str
            A UUID string identifying this workflow.

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Tasks]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(id)}/tasks",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Tasks,
                    parse_obj_as(
                        type_=Tasks,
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

    async def get_workflow_task(
        self,
        workflow_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Task]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        workflow_id : str

        id : str

        admin_access : typing.Optional[bool]
            Allow access to all workflows/executions - additionally requires **automation:workflows:admin**

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Task]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(workflow_id)}/tasks/{encode_path_param(id)}",
            method="GET",
            params={
                "adminAccess": admin_access,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Task,
                    parse_obj_as(
                        type_=Task,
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
