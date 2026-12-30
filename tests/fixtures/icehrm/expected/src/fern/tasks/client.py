

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.task_assignment_input import TaskAssignmentInput
from ..types.task_list import TaskList
from ..types.task_list_task_input import TaskListTaskInput
from .raw_client import AsyncRawTasksClient, RawTasksClient
from .types.delete_task_lists_id_response import DeleteTaskListsIdResponse
from .types.get_task_lists_response import GetTaskListsResponse
from .types.post_task_list_id_status_request_status import PostTaskListIdStatusRequestStatus
from .types.task_list_create_status import TaskListCreateStatus
from .types.task_list_update_status import TaskListUpdateStatus


OMIT = typing.cast(typing.Any, ...)


class TasksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTasksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTasksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTasksClient
        """
        return self._raw_client

    def get_task_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        )
        client.tasks.get_task_list()
        """
        _response = self._raw_client.get_task_list(request_options=request_options)
        return _response.data

    def update_task_list_status(
        self,
        id: int,
        *,
        status: typing.Optional[PostTaskListIdStatusRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tasks.update_task_list_status(
            id=1,
        )
        """
        _response = self._raw_client.update_task_list_status(id, status=status, request_options=request_options)
        return _response.data

    def list_task_lists(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetTaskListsResponse:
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
        GetTaskListsResponse
            Paginated task lists

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tasks.list_task_lists()
        """
        _response = self._raw_client.list_task_lists(page=page, limit=limit, request_options=request_options)
        return _response.data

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
    ) -> TaskList:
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
        TaskList
            Task list created

        Examples
        --------
        from fern.tasks import TaskListCreateStatus

        from fern import FernApi, TaskAssignmentInput, TaskListTaskInputChecked

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tasks.create_a_task_list(
            name="New Hire Onboarding - Jane Doe",
            description="First-week onboarding checklist",
            type="Onboarding",
            owner=143,
            status=TaskListCreateStatus.OPEN,
            tasks=[
                "Prepare laptop and accounts",
                TaskListTaskInputChecked(
                    text="Grant repository access",
                    employee=147,
                ),
                "Schedule intro meetings",
            ],
            assignments=[
                TaskAssignmentInput(
                    task=0,
                    employee=143,
                )
            ],
        )
        """
        _response = self._raw_client.create_a_task_list(
            name=name,
            tasks=tasks,
            description=description,
            type=type,
            owner=owner,
            status=status,
            assignments=assignments,
            request_options=request_options,
        )
        return _response.data

    def get_a_task_list(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> TaskList:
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
        TaskList
            Task list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tasks.get_a_task_list(
            id=1,
        )
        """
        _response = self._raw_client.get_a_task_list(id, request_options=request_options)
        return _response.data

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
    ) -> TaskList:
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
        TaskList
            Updated task list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tasks.modify_a_task_list(
            id=1,
        )
        """
        _response = self._raw_client.modify_a_task_list(
            id,
            name=name,
            description=description,
            type=type,
            owner=owner,
            status=status,
            can_owner_edit=can_owner_edit,
            can_assignees_edit=can_assignees_edit,
            tasks=tasks,
            assignments=assignments,
            request_options=request_options,
        )
        return _response.data

    def delete_a_task_list(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteTaskListsIdResponse:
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
        DeleteTaskListsIdResponse
            Deleted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tasks.delete_a_task_list(
            id=1,
        )
        """
        _response = self._raw_client.delete_a_task_list(id, request_options=request_options)
        return _response.data

    def assign_a_task_to_an_employee(
        self,
        id: int,
        task_index: int,
        *,
        employee: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskList:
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
        TaskList
            Updated task list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tasks.assign_a_task_to_an_employee(
            id=1,
            task_index=1,
        )
        """
        _response = self._raw_client.assign_a_task_to_an_employee(
            id, task_index, employee=employee, request_options=request_options
        )
        return _response.data


class AsyncTasksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTasksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTasksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTasksClient
        """
        return self._raw_client

    async def get_task_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        )


        async def main() -> None:
            await client.tasks.get_task_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_list(request_options=request_options)
        return _response.data

    async def update_task_list_status(
        self,
        id: int,
        *,
        status: typing.Optional[PostTaskListIdStatusRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tasks.update_task_list_status(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_task_list_status(id, status=status, request_options=request_options)
        return _response.data

    async def list_task_lists(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetTaskListsResponse:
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
        GetTaskListsResponse
            Paginated task lists

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tasks.list_task_lists()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_task_lists(page=page, limit=limit, request_options=request_options)
        return _response.data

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
    ) -> TaskList:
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
        TaskList
            Task list created

        Examples
        --------
        import asyncio

        from fern.tasks import TaskListCreateStatus

        from fern import AsyncFernApi, TaskAssignmentInput, TaskListTaskInputChecked

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tasks.create_a_task_list(
                name="New Hire Onboarding - Jane Doe",
                description="First-week onboarding checklist",
                type="Onboarding",
                owner=143,
                status=TaskListCreateStatus.OPEN,
                tasks=[
                    "Prepare laptop and accounts",
                    TaskListTaskInputChecked(
                        text="Grant repository access",
                        employee=147,
                    ),
                    "Schedule intro meetings",
                ],
                assignments=[
                    TaskAssignmentInput(
                        task=0,
                        employee=143,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_task_list(
            name=name,
            tasks=tasks,
            description=description,
            type=type,
            owner=owner,
            status=status,
            assignments=assignments,
            request_options=request_options,
        )
        return _response.data

    async def get_a_task_list(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> TaskList:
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
        TaskList
            Task list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tasks.get_a_task_list(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_task_list(id, request_options=request_options)
        return _response.data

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
    ) -> TaskList:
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
        TaskList
            Updated task list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tasks.modify_a_task_list(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.modify_a_task_list(
            id,
            name=name,
            description=description,
            type=type,
            owner=owner,
            status=status,
            can_owner_edit=can_owner_edit,
            can_assignees_edit=can_assignees_edit,
            tasks=tasks,
            assignments=assignments,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_task_list(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteTaskListsIdResponse:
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
        DeleteTaskListsIdResponse
            Deleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tasks.delete_a_task_list(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_task_list(id, request_options=request_options)
        return _response.data

    async def assign_a_task_to_an_employee(
        self,
        id: int,
        task_index: int,
        *,
        employee: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TaskList:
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
        TaskList
            Updated task list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tasks.assign_a_task_to_an_employee(
                id=1,
                task_index=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.assign_a_task_to_an_employee(
            id, task_index, employee=employee, request_options=request_options
        )
        return _response.data
