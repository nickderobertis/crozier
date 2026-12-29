

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.one_of_task import OneOfTask
from ..types.one_of_tasks import OneOfTasks
from .raw_client import AsyncRawTasksClient, RawTasksClient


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

    def get_tasks(self, *, request_options: typing.Optional[RequestOptions] = None) -> OneOfTasks:
        """
        Get a list of all tasks

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OneOfTasks
            Tasks get successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tasks.get_tasks()
        """
        _response = self._raw_client.get_tasks(request_options=request_options)
        return _response.data

    def create_task(self, *, request: OneOfTask, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Creating a new task

        Parameters
        ----------
        request : OneOfTask

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, PingParameters, TaskPing

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tasks.create_task(
            request=TaskPing(
                action="ping",
                parameters=PingParameters(
                    address="192.168.0.1",
                    interval=1,
                    count=4,
                ),
                address="192.168.0.1",
            ),
        )
        """
        _response = self._raw_client.create_task(request=request, request_options=request_options)
        return _response.data

    def get_task(self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> OneOfTask:
        """
        Get a specific task

        Parameters
        ----------
        task_id : str
            The task id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OneOfTask
            Task get successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tasks.get_task(
            task_id="taskId",
        )
        """
        _response = self._raw_client.get_task(task_id, request_options=request_options)
        return _response.data

    def remove_task(self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Remove a specific task

        Parameters
        ----------
        task_id : str
            The task id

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
        client.tasks.remove_task(
            task_id="taskId",
        )
        """
        _response = self._raw_client.remove_task(task_id, request_options=request_options)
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

    async def get_tasks(self, *, request_options: typing.Optional[RequestOptions] = None) -> OneOfTasks:
        """
        Get a list of all tasks

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OneOfTasks
            Tasks get successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tasks.get_tasks()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tasks(request_options=request_options)
        return _response.data

    async def create_task(self, *, request: OneOfTask, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Creating a new task

        Parameters
        ----------
        request : OneOfTask

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, PingParameters, TaskPing

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tasks.create_task(
                request=TaskPing(
                    action="ping",
                    parameters=PingParameters(
                        address="192.168.0.1",
                        interval=1,
                        count=4,
                    ),
                    address="192.168.0.1",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_task(request=request, request_options=request_options)
        return _response.data

    async def get_task(self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> OneOfTask:
        """
        Get a specific task

        Parameters
        ----------
        task_id : str
            The task id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OneOfTask
            Task get successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tasks.get_task(
                task_id="taskId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task(task_id, request_options=request_options)
        return _response.data

    async def remove_task(self, task_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Remove a specific task

        Parameters
        ----------
        task_id : str
            The task id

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
            await client.tasks.remove_task(
                task_id="taskId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_task(task_id, request_options=request_options)
        return _response.data
