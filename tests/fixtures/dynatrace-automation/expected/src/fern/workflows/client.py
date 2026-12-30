

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.execution import Execution
from ..types.paginated_change_history import PaginatedChangeHistory
from ..types.paginated_workflow_list import PaginatedWorkflowList
from ..types.task import Task
from ..types.tasks import Tasks
from ..types.throttle_request import ThrottleRequest
from ..types.trigger_request import TriggerRequest
from ..types.workflow import Workflow
from ..types.workflow_request_owner_type import WorkflowRequestOwnerType
from .raw_client import AsyncRawWorkflowsClient, RawWorkflowsClient
from .types.get_workflows_request_owner_type import GetWorkflowsRequestOwnerType
from .types.patched_workflow_request_owner_type import PatchedWorkflowRequestOwnerType


OMIT = typing.cast(typing.Any, ...)


class WorkflowsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWorkflowsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWorkflowsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWorkflowsClient
        """
        return self._raw_client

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
    ) -> PaginatedWorkflowList:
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
        PaginatedWorkflowList


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workflows.get_workflows()
        """
        _response = self._raw_client.get_workflows(
            admin_access=admin_access,
            id=id,
            last_execution_state_in=last_execution_state_in,
            limit=limit,
            modification_info_last_modified_by=modification_info_last_modified_by,
            offset=offset,
            ordering=ordering,
            owner=owner,
            owner_type=owner_type,
            search=search,
            throttle_is_limit_hit=throttle_is_limit_hit,
            trigger_type=trigger_type,
            trigger_schedule_is_faulty=trigger_schedule_is_faulty,
            usages=usages,
            request_options=request_options,
        )
        return _response.data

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
    ) -> Workflow:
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
        Workflow


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workflows.create_workflow(
            title="title",
        )
        """
        _response = self._raw_client.create_workflow(
            title=title,
            admin_access=admin_access,
            id=id,
            tasks=tasks,
            task_defaults=task_defaults,
            description=description,
            actor=actor,
            owner=owner,
            owner_type=owner_type,
            is_private=is_private,
            schema_version=schema_version,
            throttle=throttle,
            trigger=trigger,
            request_options=request_options,
        )
        return _response.data

    def get_workflow(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workflow:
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
        Workflow


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workflows.get_workflow(
            id="id",
        )
        """
        _response = self._raw_client.get_workflow(id, admin_access=admin_access, request_options=request_options)
        return _response.data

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
    ) -> Workflow:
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
        Workflow


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workflows.update_workflow(
            id_="id",
            title="title",
        )
        """
        _response = self._raw_client.update_workflow(
            id_,
            title=title,
            admin_access=admin_access,
            id=id,
            tasks=tasks,
            task_defaults=task_defaults,
            description=description,
            actor=actor,
            owner=owner,
            owner_type=owner_type,
            is_private=is_private,
            schema_version=schema_version,
            throttle=throttle,
            trigger=trigger,
            request_options=request_options,
        )
        return _response.data

    def delete_workflow(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workflows.delete_workflow(
            id="id",
        )
        """
        _response = self._raw_client.delete_workflow(id, admin_access=admin_access, request_options=request_options)
        return _response.data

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
    ) -> Workflow:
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
        Workflow


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workflows.patch_workflow(
            id_path_param="id",
        )
        """
        _response = self._raw_client.patch_workflow(
            id_path_param,
            admin_access=admin_access,
            id=id,
            title=title,
            tasks=tasks,
            task_defaults=task_defaults,
            description=description,
            actor=actor,
            owner=owner,
            owner_type=owner_type,
            is_private=is_private,
            schema_version=schema_version,
            throttle=throttle,
            trigger=trigger,
            request_options=request_options,
        )
        return _response.data

    def get_workflow_actions(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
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
        typing.List[str]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workflows.get_workflow_actions(
            id="id",
        )
        """
        _response = self._raw_client.get_workflow_actions(
            id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    def duplicate_workflow(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        title: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workflow:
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
        Workflow


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workflows.duplicate_workflow(
            id="id",
        )
        """
        _response = self._raw_client.duplicate_workflow(
            id, admin_access=admin_access, title=title, request_options=request_options
        )
        return _response.data

    def get_workflow_history_records(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedChangeHistory:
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
        PaginatedChangeHistory


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workflows.get_workflow_history_records(
            id="id",
        )
        """
        _response = self._raw_client.get_workflow_history_records(
            id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    def get_workflow_history_record(
        self,
        id: str,
        version: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workflow:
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
        Workflow


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workflows.get_workflow_history_record(
            id="id",
            version="version",
        )
        """
        _response = self._raw_client.get_workflow_history_record(
            id, version, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    def restore_workflow_history_record(
        self,
        id: str,
        version: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workflows.restore_workflow_history_record(
            id="id",
            version="version",
        )
        """
        _response = self._raw_client.restore_workflow_history_record(
            id, version, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    def run_workflow(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        input: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        unique_qualifier: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Execution:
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
        Execution


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workflows.run_workflow(
            id="id",
        )
        """
        _response = self._raw_client.run_workflow(
            id,
            admin_access=admin_access,
            input=input,
            params=params,
            unique_qualifier=unique_qualifier,
            request_options=request_options,
        )
        return _response.data

    def get_workflow_tasks(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Tasks:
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
        Tasks


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workflows.get_workflow_tasks(
            id="id",
        )
        """
        _response = self._raw_client.get_workflow_tasks(id, admin_access=admin_access, request_options=request_options)
        return _response.data

    def get_workflow_task(
        self,
        workflow_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Task:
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
        Task


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.workflows.get_workflow_task(
            workflow_id="workflowId",
            id="id",
        )
        """
        _response = self._raw_client.get_workflow_task(
            workflow_id, id, admin_access=admin_access, request_options=request_options
        )
        return _response.data


class AsyncWorkflowsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWorkflowsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWorkflowsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWorkflowsClient
        """
        return self._raw_client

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
    ) -> PaginatedWorkflowList:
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
        PaginatedWorkflowList


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workflows.get_workflows()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflows(
            admin_access=admin_access,
            id=id,
            last_execution_state_in=last_execution_state_in,
            limit=limit,
            modification_info_last_modified_by=modification_info_last_modified_by,
            offset=offset,
            ordering=ordering,
            owner=owner,
            owner_type=owner_type,
            search=search,
            throttle_is_limit_hit=throttle_is_limit_hit,
            trigger_type=trigger_type,
            trigger_schedule_is_faulty=trigger_schedule_is_faulty,
            usages=usages,
            request_options=request_options,
        )
        return _response.data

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
    ) -> Workflow:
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
        Workflow


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workflows.create_workflow(
                title="title",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_workflow(
            title=title,
            admin_access=admin_access,
            id=id,
            tasks=tasks,
            task_defaults=task_defaults,
            description=description,
            actor=actor,
            owner=owner,
            owner_type=owner_type,
            is_private=is_private,
            schema_version=schema_version,
            throttle=throttle,
            trigger=trigger,
            request_options=request_options,
        )
        return _response.data

    async def get_workflow(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workflow:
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
        Workflow


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workflows.get_workflow(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflow(id, admin_access=admin_access, request_options=request_options)
        return _response.data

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
    ) -> Workflow:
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
        Workflow


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workflows.update_workflow(
                id_="id",
                title="title",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_workflow(
            id_,
            title=title,
            admin_access=admin_access,
            id=id,
            tasks=tasks,
            task_defaults=task_defaults,
            description=description,
            actor=actor,
            owner=owner,
            owner_type=owner_type,
            is_private=is_private,
            schema_version=schema_version,
            throttle=throttle,
            trigger=trigger,
            request_options=request_options,
        )
        return _response.data

    async def delete_workflow(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workflows.delete_workflow(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_workflow(
            id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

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
    ) -> Workflow:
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
        Workflow


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workflows.patch_workflow(
                id_path_param="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_workflow(
            id_path_param,
            admin_access=admin_access,
            id=id,
            title=title,
            tasks=tasks,
            task_defaults=task_defaults,
            description=description,
            actor=actor,
            owner=owner,
            owner_type=owner_type,
            is_private=is_private,
            schema_version=schema_version,
            throttle=throttle,
            trigger=trigger,
            request_options=request_options,
        )
        return _response.data

    async def get_workflow_actions(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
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
        typing.List[str]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workflows.get_workflow_actions(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflow_actions(
            id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    async def duplicate_workflow(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        title: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workflow:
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
        Workflow


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workflows.duplicate_workflow(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.duplicate_workflow(
            id, admin_access=admin_access, title=title, request_options=request_options
        )
        return _response.data

    async def get_workflow_history_records(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedChangeHistory:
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
        PaginatedChangeHistory


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workflows.get_workflow_history_records(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflow_history_records(
            id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    async def get_workflow_history_record(
        self,
        id: str,
        version: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workflow:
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
        Workflow


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workflows.get_workflow_history_record(
                id="id",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflow_history_record(
            id, version, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    async def restore_workflow_history_record(
        self,
        id: str,
        version: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workflows.restore_workflow_history_record(
                id="id",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_workflow_history_record(
            id, version, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    async def run_workflow(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        input: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        params: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        unique_qualifier: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Execution:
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
        Execution


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workflows.run_workflow(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_workflow(
            id,
            admin_access=admin_access,
            input=input,
            params=params,
            unique_qualifier=unique_qualifier,
            request_options=request_options,
        )
        return _response.data

    async def get_workflow_tasks(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Tasks:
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
        Tasks


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workflows.get_workflow_tasks(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflow_tasks(
            id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    async def get_workflow_task(
        self,
        workflow_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Task:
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
        Task


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.workflows.get_workflow_task(
                workflow_id="workflowId",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflow_task(
            workflow_id, id, admin_access=admin_access, request_options=request_options
        )
        return _response.data
