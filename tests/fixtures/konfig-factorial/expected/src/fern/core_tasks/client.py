

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.task import Task
from ..types.task_file import TaskFile
from .raw_client import AsyncRawCoreTasksClient, RawCoreTasksClient


OMIT = typing.cast(typing.Any, ...)


class CoreTasksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoreTasksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoreTasksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoreTasksClient
        """
        return self._raw_client

    def get_tasks(
        self, *, assignee_id: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Task]:
        """
        Get Tasks

        Parameters
        ----------
        assignee_id : typing.Optional[int]
            Retrieves the list of tasks by assignee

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_tasks.get_tasks()
        """
        _response = self._raw_client.get_tasks(assignee_id=assignee_id, request_options=request_options)
        return _response.data

    def create_a_task(
        self,
        *,
        name: str,
        due_on: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        assignee_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Task:
        """
        Create a Task

        Parameters
        ----------
        name : str

        due_on : typing.Optional[str]

        content : typing.Optional[str]

        assignee_ids : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Task
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_tasks.create_a_task(
            name="Upload information task",
        )
        """
        _response = self._raw_client.create_a_task(
            name=name, due_on=due_on, content=content, assignee_ids=assignee_ids, request_options=request_options
        )
        return _response.data

    def get_a_task_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Task:
        """
        Get a Task by ID

        Parameters
        ----------
        id : str
            (Required)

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_tasks.get_a_task_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_a_task_by_id(id, request_options=request_options)
        return _response.data

    def update_a_task_by_id(
        self,
        id: str,
        *,
        due_on: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        assignee_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Task:
        """
        Update a Task by ID

        Parameters
        ----------
        id : str
            (Required)

        due_on : typing.Optional[str]

        name : typing.Optional[str]

        content : typing.Optional[str]

        assignee_ids : typing.Optional[typing.Sequence[int]]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_tasks.update_a_task_by_id(
            id="id",
        )
        """
        _response = self._raw_client.update_a_task_by_id(
            id, due_on=due_on, name=name, content=content, assignee_ids=assignee_ids, request_options=request_options
        )
        return _response.data

    def delete_a_task_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Task:
        """
        Delete a Task by ID

        Parameters
        ----------
        id : str
            (Required)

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_tasks.delete_a_task_by_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_task_by_id(id, request_options=request_options)
        return _response.data

    def resolve_task_by_id(
        self, id: str, *, done: typing.Optional[bool] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Task:
        """
        Resolve Task by ID

        Parameters
        ----------
        id : str
            (Required)

        done : typing.Optional[bool]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_tasks.resolve_task_by_id(
            id="id",
        )
        """
        _response = self._raw_client.resolve_task_by_id(id, done=done, request_options=request_options)
        return _response.data

    def copy_task_by_id(
        self, id: str, *, name: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Task:
        """
        Copy Task by ID

        Parameters
        ----------
        id : str
            (Required)

        name : typing.Optional[str]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_tasks.copy_task_by_id(
            id="id",
        )
        """
        _response = self._raw_client.copy_task_by_id(id, name=name, request_options=request_options)
        return _response.data

    def get_files_from_a_task(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> TaskFile:
        """
        Get files from a Task

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskFile
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_tasks.get_files_from_a_task(
            id="id",
        )
        """
        _response = self._raw_client.get_files_from_a_task(id, request_options=request_options)
        return _response.data

    def create_a_file_in_a_task(
        self, id: str, *, file: typing.Optional[bytes] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Task:
        """
        Create a File in a Task

        Parameters
        ----------
        id : str
            (Required)

        file : typing.Optional[bytes]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_tasks.create_a_file_in_a_task(
            id="id",
        )
        """
        _response = self._raw_client.create_a_file_in_a_task(id, file=file, request_options=request_options)
        return _response.data

    def get_a_file_from_one_task(
        self, task_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskFile:
        """
        Get files from one Task

        Parameters
        ----------
        task_id : str
            (Required)

        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskFile
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_tasks.get_a_file_from_one_task(
            task_id="task_id",
            id="id",
        )
        """
        _response = self._raw_client.get_a_file_from_one_task(task_id, id, request_options=request_options)
        return _response.data

    def delete_a_file_in_a_task(
        self, task_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskFile:
        """
        Delete a File in a Task

        Parameters
        ----------
        task_id : str
            (Required)

        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskFile
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_tasks.delete_a_file_in_a_task(
            task_id="task_id",
            id="id",
        )
        """
        _response = self._raw_client.delete_a_file_in_a_task(task_id, id, request_options=request_options)
        return _response.data


class AsyncCoreTasksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoreTasksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoreTasksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoreTasksClient
        """
        return self._raw_client

    async def get_tasks(
        self, *, assignee_id: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Task]:
        """
        Get Tasks

        Parameters
        ----------
        assignee_id : typing.Optional[int]
            Retrieves the list of tasks by assignee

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_tasks.get_tasks()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tasks(assignee_id=assignee_id, request_options=request_options)
        return _response.data

    async def create_a_task(
        self,
        *,
        name: str,
        due_on: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        assignee_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Task:
        """
        Create a Task

        Parameters
        ----------
        name : str

        due_on : typing.Optional[str]

        content : typing.Optional[str]

        assignee_ids : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Task
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_tasks.create_a_task(
                name="Upload information task",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_task(
            name=name, due_on=due_on, content=content, assignee_ids=assignee_ids, request_options=request_options
        )
        return _response.data

    async def get_a_task_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Task:
        """
        Get a Task by ID

        Parameters
        ----------
        id : str
            (Required)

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_tasks.get_a_task_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_task_by_id(id, request_options=request_options)
        return _response.data

    async def update_a_task_by_id(
        self,
        id: str,
        *,
        due_on: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        assignee_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Task:
        """
        Update a Task by ID

        Parameters
        ----------
        id : str
            (Required)

        due_on : typing.Optional[str]

        name : typing.Optional[str]

        content : typing.Optional[str]

        assignee_ids : typing.Optional[typing.Sequence[int]]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_tasks.update_a_task_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_task_by_id(
            id, due_on=due_on, name=name, content=content, assignee_ids=assignee_ids, request_options=request_options
        )
        return _response.data

    async def delete_a_task_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Task:
        """
        Delete a Task by ID

        Parameters
        ----------
        id : str
            (Required)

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_tasks.delete_a_task_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_task_by_id(id, request_options=request_options)
        return _response.data

    async def resolve_task_by_id(
        self, id: str, *, done: typing.Optional[bool] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Task:
        """
        Resolve Task by ID

        Parameters
        ----------
        id : str
            (Required)

        done : typing.Optional[bool]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_tasks.resolve_task_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resolve_task_by_id(id, done=done, request_options=request_options)
        return _response.data

    async def copy_task_by_id(
        self, id: str, *, name: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Task:
        """
        Copy Task by ID

        Parameters
        ----------
        id : str
            (Required)

        name : typing.Optional[str]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_tasks.copy_task_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.copy_task_by_id(id, name=name, request_options=request_options)
        return _response.data

    async def get_files_from_a_task(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskFile:
        """
        Get files from a Task

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskFile
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_tasks.get_files_from_a_task(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_files_from_a_task(id, request_options=request_options)
        return _response.data

    async def create_a_file_in_a_task(
        self, id: str, *, file: typing.Optional[bytes] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Task:
        """
        Create a File in a Task

        Parameters
        ----------
        id : str
            (Required)

        file : typing.Optional[bytes]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_tasks.create_a_file_in_a_task(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_file_in_a_task(id, file=file, request_options=request_options)
        return _response.data

    async def get_a_file_from_one_task(
        self, task_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskFile:
        """
        Get files from one Task

        Parameters
        ----------
        task_id : str
            (Required)

        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskFile
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_tasks.get_a_file_from_one_task(
                task_id="task_id",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_file_from_one_task(task_id, id, request_options=request_options)
        return _response.data

    async def delete_a_file_in_a_task(
        self, task_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskFile:
        """
        Delete a File in a Task

        Parameters
        ----------
        task_id : str
            (Required)

        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskFile
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_tasks.delete_a_file_in_a_task(
                task_id="task_id",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_file_in_a_task(task_id, id, request_options=request_options)
        return _response.data
