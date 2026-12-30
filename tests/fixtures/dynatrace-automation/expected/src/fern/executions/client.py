

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.event_logs import EventLogs
from ..types.execution import Execution
from ..types.paginated_execution_list import PaginatedExecutionList
from ..types.preview_task_input_response import PreviewTaskInputResponse
from ..types.task_execution import TaskExecution
from ..types.task_executions import TaskExecutions
from ..types.task_transitions import TaskTransitions
from ..types.workflow_request import WorkflowRequest
from .raw_client import AsyncRawExecutionsClient, RawExecutionsClient


OMIT = typing.cast(typing.Any, ...)


class ExecutionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawExecutionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawExecutionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawExecutionsClient
        """
        return self._raw_client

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
    ) -> PaginatedExecutionList:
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
        PaginatedExecutionList


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.executions.get_executions()
        """
        _response = self._raw_client.get_executions(
            admin_access=admin_access,
            limit=limit,
            offset=offset,
            ordering=ordering,
            schedule=schedule,
            search=search,
            started_at_gte=started_at_gte,
            started_at_lte=started_at_lte,
            state=state,
            task=task,
            trigger=trigger,
            trigger_type=trigger_type,
            user=user,
            workflow=workflow,
            request_options=request_options,
        )
        return _response.data

    def get_task_executions(
        self,
        execution_id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskExecutions:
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
        TaskExecutions


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.executions.get_task_executions(
            execution_id="executionId",
        )
        """
        _response = self._raw_client.get_task_executions(
            execution_id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    def get_task_execution(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskExecution:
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
        TaskExecution


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.executions.get_task_execution(
            execution_id="executionId",
            id="id",
        )
        """
        _response = self._raw_client.get_task_execution(
            execution_id, id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    def cancel_task_execution(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.executions.cancel_task_execution(
            execution_id="executionId",
            id="id",
        )
        """
        _response = self._raw_client.cancel_task_execution(
            execution_id, id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    def get_task_execution_input(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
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
        typing.Dict[str, typing.Any]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.executions.get_task_execution_input(
            execution_id="executionId",
            id="id",
        )
        """
        _response = self._raw_client.get_task_execution_input(
            execution_id, id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    def get_task_execution_log(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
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
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.executions.get_task_execution_log(
            execution_id="executionId",
            id="id",
        )
        """
        _response = self._raw_client.get_task_execution_log(
            execution_id, id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    def get_task_execution_result(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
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
        typing.Any


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.executions.get_task_execution_result(
            execution_id="executionId",
            id="id",
        )
        """
        _response = self._raw_client.get_task_execution_result(
            execution_id, id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    def get_transitions(
        self,
        execution_id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskTransitions:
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
        TaskTransitions


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.executions.get_transitions(
            execution_id="executionId",
        )
        """
        _response = self._raw_client.get_transitions(
            execution_id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    def get_execution(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Execution:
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
        Execution


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.executions.get_execution(
            id="id",
        )
        """
        _response = self._raw_client.get_execution(id, admin_access=admin_access, request_options=request_options)
        return _response.data

    def get_execution_actions(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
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
        typing.List[str]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.executions.get_execution_actions(
            id="id",
        )
        """
        _response = self._raw_client.get_execution_actions(
            id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    def get_all_event_logs(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventLogs:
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
        EventLogs


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.executions.get_all_event_logs(
            id="id",
        )
        """
        _response = self._raw_client.get_all_event_logs(id, admin_access=admin_access, request_options=request_options)
        return _response.data

    def cancel_execution(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.executions.cancel_execution(
            id="id",
        )
        """
        _response = self._raw_client.cancel_execution(id, admin_access=admin_access, request_options=request_options)
        return _response.data

    def get_execution_log(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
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
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.executions.get_execution_log(
            id="id",
        )
        """
        _response = self._raw_client.get_execution_log(id, admin_access=admin_access, request_options=request_options)
        return _response.data

    def pause_execution(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.executions.pause_execution(
            id="id",
        )
        """
        _response = self._raw_client.pause_execution(id, admin_access=admin_access, request_options=request_options)
        return _response.data

    def resume_execution(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.executions.resume_execution(
            id="id",
        )
        """
        _response = self._raw_client.resume_execution(id, admin_access=admin_access, request_options=request_options)
        return _response.data

    def preview_task_input(
        self,
        *,
        expression: typing.Dict[str, typing.Any],
        task: str,
        workflow: WorkflowRequest,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PreviewTaskInputResponse:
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
        PreviewTaskInputResponse


        Examples
        --------
        from fern import FernApi, WorkflowRequest

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.executions.preview_task_input(
            expression={"key": "value"},
            task="task",
            workflow=WorkflowRequest(
                title="title",
            ),
        )
        """
        _response = self._raw_client.preview_task_input(
            expression=expression, task=task, workflow=workflow, request_options=request_options
        )
        return _response.data


class AsyncExecutionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawExecutionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawExecutionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawExecutionsClient
        """
        return self._raw_client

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
    ) -> PaginatedExecutionList:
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
        PaginatedExecutionList


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.executions.get_executions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_executions(
            admin_access=admin_access,
            limit=limit,
            offset=offset,
            ordering=ordering,
            schedule=schedule,
            search=search,
            started_at_gte=started_at_gte,
            started_at_lte=started_at_lte,
            state=state,
            task=task,
            trigger=trigger,
            trigger_type=trigger_type,
            user=user,
            workflow=workflow,
            request_options=request_options,
        )
        return _response.data

    async def get_task_executions(
        self,
        execution_id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskExecutions:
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
        TaskExecutions


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.executions.get_task_executions(
                execution_id="executionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_executions(
            execution_id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    async def get_task_execution(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskExecution:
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
        TaskExecution


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.executions.get_task_execution(
                execution_id="executionId",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_execution(
            execution_id, id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    async def cancel_task_execution(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
            await client.executions.cancel_task_execution(
                execution_id="executionId",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_task_execution(
            execution_id, id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    async def get_task_execution_input(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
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
        typing.Dict[str, typing.Any]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.executions.get_task_execution_input(
                execution_id="executionId",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_execution_input(
            execution_id, id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    async def get_task_execution_log(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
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
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.executions.get_task_execution_log(
                execution_id="executionId",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_execution_log(
            execution_id, id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    async def get_task_execution_result(
        self,
        execution_id: str,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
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
        typing.Any


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.executions.get_task_execution_result(
                execution_id="executionId",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_execution_result(
            execution_id, id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    async def get_transitions(
        self,
        execution_id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskTransitions:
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
        TaskTransitions


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.executions.get_transitions(
                execution_id="executionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_transitions(
            execution_id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    async def get_execution(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Execution:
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
            await client.executions.get_execution(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_execution(id, admin_access=admin_access, request_options=request_options)
        return _response.data

    async def get_execution_actions(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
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
            await client.executions.get_execution_actions(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_execution_actions(
            id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    async def get_all_event_logs(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventLogs:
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
        EventLogs


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.executions.get_all_event_logs(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_event_logs(
            id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    async def cancel_execution(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
            await client.executions.cancel_execution(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_execution(
            id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    async def get_execution_log(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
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
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.executions.get_execution_log(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_execution_log(
            id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    async def pause_execution(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
            await client.executions.pause_execution(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pause_execution(
            id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    async def resume_execution(
        self,
        id: str,
        *,
        admin_access: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
            await client.executions.resume_execution(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resume_execution(
            id, admin_access=admin_access, request_options=request_options
        )
        return _response.data

    async def preview_task_input(
        self,
        *,
        expression: typing.Dict[str, typing.Any],
        task: str,
        workflow: WorkflowRequest,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PreviewTaskInputResponse:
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
        PreviewTaskInputResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, WorkflowRequest

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.executions.preview_task_input(
                expression={"key": "value"},
                task="task",
                workflow=WorkflowRequest(
                    title="title",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preview_task_input(
            expression=expression, task=task, workflow=workflow, request_options=request_options
        )
        return _response.data
