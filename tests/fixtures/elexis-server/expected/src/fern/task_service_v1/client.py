

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.identified_runnable import IdentifiedRunnable
from ..types.owner_task_notification import OwnerTaskNotification
from ..types.task import Task
from ..types.task_result import TaskResult
from ..types.task_trigger_type import TaskTriggerType
from .raw_client import AsyncRawTaskServiceV1Client, RawTaskServiceV1Client


OMIT = typing.cast(typing.Any, ...)


class TaskServiceV1Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTaskServiceV1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTaskServiceV1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTaskServiceV1Client
        """
        return self._raw_client

    def list_runnables(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[IdentifiedRunnable]:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[IdentifiedRunnable]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.task_service_v1.list_runnables()
        """
        _response = self._raw_client.list_runnables(request_options=request_options)
        return _response.data

    def trigger_runnable(
        self,
        runnable_id: str,
        *,
        request: typing.Dict[str, str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Task:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        runnable_id : str

        request : typing.Dict[str, str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Task
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.task_service_v1.trigger_runnable(
            runnable_id="runnableId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.trigger_runnable(runnable_id, request=request, request_options=request_options)
        return _response.data

    def trigger_runnable_sync(
        self,
        runnable_id: str,
        *,
        request: typing.Dict[str, str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskResult:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        runnable_id : str

        request : typing.Dict[str, str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskResult
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.task_service_v1.trigger_runnable_sync(
            runnable_id="runnableId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.trigger_runnable_sync(
            runnable_id, request=request, request_options=request_options
        )
        return _response.data

    def find_runnable_executions(
        self, runnable_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TaskResult]:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        runnable_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TaskResult]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.task_service_v1.find_runnable_executions(
            runnable_id="runnableId",
        )
        """
        _response = self._raw_client.find_runnable_executions(runnable_id, request_options=request_options)
        return _response.data

    def find_tasks(
        self, *, system: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Task]:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        system : typing.Optional[bool]
            Include system tasks

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Task]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.task_service_v1.find_tasks()
        """
        _response = self._raw_client.find_tasks(system=system, request_options=request_options)
        return _response.data

    def create_task(
        self,
        *,
        runnable_id: str,
        trigger_type: TaskTriggerType,
        trigger_parameters: typing.Dict[str, str],
        owner_id: str,
        runner: str,
        run_context: typing.Dict[str, str],
        notification_type: OwnerTaskNotification,
        id: typing.Optional[str] = OMIT,
        reference_id: typing.Optional[str] = OMIT,
        singleton: typing.Optional[bool] = OMIT,
        system: typing.Optional[bool] = OMIT,
        active: typing.Optional[bool] = OMIT,
        incurred: typing.Optional[bool] = OMIT,
        execution_info: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Task:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        runnable_id : str
            The runnable to execute.

        trigger_type : TaskTriggerType

        trigger_parameters : typing.Dict[str, str]

        owner_id : str
            The owner of the task, determines the tasks rights. Only an <code>ict-administrator</code> can set a task with a non-self owner.

        runner : str
            The runner responsible for executing this task. Defaults to <code>myelexis-server</code> leaving it empty will execute it on any instance.

        run_context : typing.Dict[str, str]

        notification_type : OwnerTaskNotification

        id : typing.Optional[str]

        reference_id : typing.Optional[str]

        singleton : typing.Optional[bool]

        system : typing.Optional[bool]

        active : typing.Optional[bool]

        incurred : typing.Optional[bool]

        execution_info : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Task
            OK

        Examples
        --------
        from fern import FernApi, OwnerTaskNotification, TaskTriggerType

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.task_service_v1.create_task(
            runnable_id="runnableId",
            trigger_type=TaskTriggerType.MANUAL,
            trigger_parameters={"key": "value"},
            owner_id="ownerId",
            runner="runner",
            run_context={"key": "value"},
            notification_type=OwnerTaskNotification.NEVER,
        )
        """
        _response = self._raw_client.create_task(
            runnable_id=runnable_id,
            trigger_type=trigger_type,
            trigger_parameters=trigger_parameters,
            owner_id=owner_id,
            runner=runner,
            run_context=run_context,
            notification_type=notification_type,
            id=id,
            reference_id=reference_id,
            singleton=singleton,
            system=system,
            active=active,
            incurred=incurred,
            execution_info=execution_info,
            request_options=request_options,
        )
        return _response.data

    def find_latest_task_executions(
        self, *, system: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TaskResult]:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        system : typing.Optional[bool]
            Include system tasks

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TaskResult]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.task_service_v1.find_latest_task_executions()
        """
        _response = self._raw_client.find_latest_task_executions(system=system, request_options=request_options)
        return _response.data

    def find_task(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Task:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Task
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.task_service_v1.find_task(
            id="id",
        )
        """
        _response = self._raw_client.find_task(id, request_options=request_options)
        return _response.data

    def update_task(
        self,
        id_: str,
        *,
        runnable_id: str,
        trigger_type: TaskTriggerType,
        trigger_parameters: typing.Dict[str, str],
        owner_id: str,
        runner: str,
        run_context: typing.Dict[str, str],
        notification_type: OwnerTaskNotification,
        id: typing.Optional[str] = OMIT,
        reference_id: typing.Optional[str] = OMIT,
        singleton: typing.Optional[bool] = OMIT,
        system: typing.Optional[bool] = OMIT,
        active: typing.Optional[bool] = OMIT,
        incurred: typing.Optional[bool] = OMIT,
        execution_info: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Task:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        id_ : str

        runnable_id : str
            The runnable to execute.

        trigger_type : TaskTriggerType

        trigger_parameters : typing.Dict[str, str]

        owner_id : str
            The owner of the task, determines the tasks rights. Only an <code>ict-administrator</code> can set a task with a non-self owner.

        runner : str
            The runner responsible for executing this task. Defaults to <code>myelexis-server</code> leaving it empty will execute it on any instance.

        run_context : typing.Dict[str, str]

        notification_type : OwnerTaskNotification

        id : typing.Optional[str]

        reference_id : typing.Optional[str]

        singleton : typing.Optional[bool]

        system : typing.Optional[bool]

        active : typing.Optional[bool]

        incurred : typing.Optional[bool]

        execution_info : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Task
            OK

        Examples
        --------
        from fern import FernApi, OwnerTaskNotification, TaskTriggerType

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.task_service_v1.update_task(
            id_="id",
            runnable_id="runnableId",
            trigger_type=TaskTriggerType.MANUAL,
            trigger_parameters={"key": "value"},
            owner_id="ownerId",
            runner="runner",
            run_context={"key": "value"},
            notification_type=OwnerTaskNotification.NEVER,
        )
        """
        _response = self._raw_client.update_task(
            id_,
            runnable_id=runnable_id,
            trigger_type=trigger_type,
            trigger_parameters=trigger_parameters,
            owner_id=owner_id,
            runner=runner,
            run_context=run_context,
            notification_type=notification_type,
            id=id,
            reference_id=reference_id,
            singleton=singleton,
            system=system,
            active=active,
            incurred=incurred,
            execution_info=execution_info,
            request_options=request_options,
        )
        return _response.data

    def delete_task(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.task_service_v1.delete_task(
            id="id",
        )
        """
        _response = self._raw_client.delete_task(id, request_options=request_options)
        return _response.data

    def activate_task(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.task_service_v1.activate_task(
            id="id",
        )
        """
        _response = self._raw_client.activate_task(id, request_options=request_options)
        return _response.data

    def deactivate_task(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.task_service_v1.deactivate_task(
            id="id",
        )
        """
        _response = self._raw_client.deactivate_task(id, request_options=request_options)
        return _response.data

    def refresh_task(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.task_service_v1.refresh_task(
            id="id",
        )
        """
        _response = self._raw_client.refresh_task(id, request_options=request_options)
        return _response.data

    def trigger_task(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> TaskResult:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskResult
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.task_service_v1.trigger_task(
            id="id",
        )
        """
        _response = self._raw_client.trigger_task(id, request_options=request_options)
        return _response.data

    def find_task_executions(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TaskResult]:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TaskResult]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.task_service_v1.find_task_executions(
            id="id",
        )
        """
        _response = self._raw_client.find_task_executions(id, request_options=request_options)
        return _response.data

    def remove_task_executions(
        self,
        id: str,
        *,
        task_state: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        id : str

        task_state : typing.Optional[str]
            TaskState of entries to remove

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
        client.task_service_v1.remove_task_executions(
            id="id",
        )
        """
        _response = self._raw_client.remove_task_executions(id, task_state=task_state, request_options=request_options)
        return _response.data


class AsyncTaskServiceV1Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTaskServiceV1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTaskServiceV1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTaskServiceV1Client
        """
        return self._raw_client

    async def list_runnables(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[IdentifiedRunnable]:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[IdentifiedRunnable]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.task_service_v1.list_runnables()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_runnables(request_options=request_options)
        return _response.data

    async def trigger_runnable(
        self,
        runnable_id: str,
        *,
        request: typing.Dict[str, str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Task:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        runnable_id : str

        request : typing.Dict[str, str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Task
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.task_service_v1.trigger_runnable(
                runnable_id="runnableId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.trigger_runnable(
            runnable_id, request=request, request_options=request_options
        )
        return _response.data

    async def trigger_runnable_sync(
        self,
        runnable_id: str,
        *,
        request: typing.Dict[str, str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskResult:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        runnable_id : str

        request : typing.Dict[str, str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskResult
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.task_service_v1.trigger_runnable_sync(
                runnable_id="runnableId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.trigger_runnable_sync(
            runnable_id, request=request, request_options=request_options
        )
        return _response.data

    async def find_runnable_executions(
        self, runnable_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TaskResult]:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        runnable_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TaskResult]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.task_service_v1.find_runnable_executions(
                runnable_id="runnableId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_runnable_executions(runnable_id, request_options=request_options)
        return _response.data

    async def find_tasks(
        self, *, system: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Task]:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        system : typing.Optional[bool]
            Include system tasks

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Task]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.task_service_v1.find_tasks()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_tasks(system=system, request_options=request_options)
        return _response.data

    async def create_task(
        self,
        *,
        runnable_id: str,
        trigger_type: TaskTriggerType,
        trigger_parameters: typing.Dict[str, str],
        owner_id: str,
        runner: str,
        run_context: typing.Dict[str, str],
        notification_type: OwnerTaskNotification,
        id: typing.Optional[str] = OMIT,
        reference_id: typing.Optional[str] = OMIT,
        singleton: typing.Optional[bool] = OMIT,
        system: typing.Optional[bool] = OMIT,
        active: typing.Optional[bool] = OMIT,
        incurred: typing.Optional[bool] = OMIT,
        execution_info: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Task:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        runnable_id : str
            The runnable to execute.

        trigger_type : TaskTriggerType

        trigger_parameters : typing.Dict[str, str]

        owner_id : str
            The owner of the task, determines the tasks rights. Only an <code>ict-administrator</code> can set a task with a non-self owner.

        runner : str
            The runner responsible for executing this task. Defaults to <code>myelexis-server</code> leaving it empty will execute it on any instance.

        run_context : typing.Dict[str, str]

        notification_type : OwnerTaskNotification

        id : typing.Optional[str]

        reference_id : typing.Optional[str]

        singleton : typing.Optional[bool]

        system : typing.Optional[bool]

        active : typing.Optional[bool]

        incurred : typing.Optional[bool]

        execution_info : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Task
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, OwnerTaskNotification, TaskTriggerType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.task_service_v1.create_task(
                runnable_id="runnableId",
                trigger_type=TaskTriggerType.MANUAL,
                trigger_parameters={"key": "value"},
                owner_id="ownerId",
                runner="runner",
                run_context={"key": "value"},
                notification_type=OwnerTaskNotification.NEVER,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_task(
            runnable_id=runnable_id,
            trigger_type=trigger_type,
            trigger_parameters=trigger_parameters,
            owner_id=owner_id,
            runner=runner,
            run_context=run_context,
            notification_type=notification_type,
            id=id,
            reference_id=reference_id,
            singleton=singleton,
            system=system,
            active=active,
            incurred=incurred,
            execution_info=execution_info,
            request_options=request_options,
        )
        return _response.data

    async def find_latest_task_executions(
        self, *, system: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TaskResult]:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        system : typing.Optional[bool]
            Include system tasks

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TaskResult]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.task_service_v1.find_latest_task_executions()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_latest_task_executions(system=system, request_options=request_options)
        return _response.data

    async def find_task(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Task:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Task
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.task_service_v1.find_task(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_task(id, request_options=request_options)
        return _response.data

    async def update_task(
        self,
        id_: str,
        *,
        runnable_id: str,
        trigger_type: TaskTriggerType,
        trigger_parameters: typing.Dict[str, str],
        owner_id: str,
        runner: str,
        run_context: typing.Dict[str, str],
        notification_type: OwnerTaskNotification,
        id: typing.Optional[str] = OMIT,
        reference_id: typing.Optional[str] = OMIT,
        singleton: typing.Optional[bool] = OMIT,
        system: typing.Optional[bool] = OMIT,
        active: typing.Optional[bool] = OMIT,
        incurred: typing.Optional[bool] = OMIT,
        execution_info: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Task:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        id_ : str

        runnable_id : str
            The runnable to execute.

        trigger_type : TaskTriggerType

        trigger_parameters : typing.Dict[str, str]

        owner_id : str
            The owner of the task, determines the tasks rights. Only an <code>ict-administrator</code> can set a task with a non-self owner.

        runner : str
            The runner responsible for executing this task. Defaults to <code>myelexis-server</code> leaving it empty will execute it on any instance.

        run_context : typing.Dict[str, str]

        notification_type : OwnerTaskNotification

        id : typing.Optional[str]

        reference_id : typing.Optional[str]

        singleton : typing.Optional[bool]

        system : typing.Optional[bool]

        active : typing.Optional[bool]

        incurred : typing.Optional[bool]

        execution_info : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Task
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, OwnerTaskNotification, TaskTriggerType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.task_service_v1.update_task(
                id_="id",
                runnable_id="runnableId",
                trigger_type=TaskTriggerType.MANUAL,
                trigger_parameters={"key": "value"},
                owner_id="ownerId",
                runner="runner",
                run_context={"key": "value"},
                notification_type=OwnerTaskNotification.NEVER,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_task(
            id_,
            runnable_id=runnable_id,
            trigger_type=trigger_type,
            trigger_parameters=trigger_parameters,
            owner_id=owner_id,
            runner=runner,
            run_context=run_context,
            notification_type=notification_type,
            id=id,
            reference_id=reference_id,
            singleton=singleton,
            system=system,
            active=active,
            incurred=incurred,
            execution_info=execution_info,
            request_options=request_options,
        )
        return _response.data

    async def delete_task(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.task_service_v1.delete_task(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_task(id, request_options=request_options)
        return _response.data

    async def activate_task(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.task_service_v1.activate_task(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.activate_task(id, request_options=request_options)
        return _response.data

    async def deactivate_task(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.task_service_v1.deactivate_task(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deactivate_task(id, request_options=request_options)
        return _response.data

    async def refresh_task(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.task_service_v1.refresh_task(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.refresh_task(id, request_options=request_options)
        return _response.data

    async def trigger_task(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> TaskResult:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskResult
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.task_service_v1.trigger_task(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.trigger_task(id, request_options=request_options)
        return _response.data

    async def find_task_executions(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TaskResult]:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TaskResult]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.task_service_v1.find_task_executions(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_task_executions(id, request_options=request_options)
        return _response.data

    async def remove_task_executions(
        self,
        id: str,
        *,
        task_state: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        id : str

        task_state : typing.Optional[str]
            TaskState of entries to remove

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
            await client.task_service_v1.remove_task_executions(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_task_executions(
            id, task_state=task_state, request_options=request_options
        )
        return _response.data
