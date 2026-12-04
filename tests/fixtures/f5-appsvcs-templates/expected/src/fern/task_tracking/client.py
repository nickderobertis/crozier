

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.task import Task
from ..types.task_list import TaskList
from ..types.uuid_ import Uuid
from .raw_client import AsyncRawTaskTrackingClient, RawTaskTrackingClient


class TaskTrackingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTaskTrackingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTaskTrackingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTaskTrackingClient
        """
        return self._raw_client

    def get_fast_tasks(self, *, request_options: typing.Optional[RequestOptions] = None) -> TaskList:
        """
        List all running and completed Tasks.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskList
            An array of Tasks and their status.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.task_tracking.get_fast_tasks()
        """
        _response = self._raw_client.get_fast_tasks(request_options=request_options)
        return _response.data

    def get_fast_task_by_id(self, task_id: Uuid, *, request_options: typing.Optional[RequestOptions] = None) -> Task:
        """
        Get detailed information about a specific Task. Tasks are tracked on a best effort basis, an interruption in service to the iControl LX platform may result in lost results.

        Parameters
        ----------
        task_id : Uuid
            The ID of the Task to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Task
            The specified Task and its status.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.task_tracking.get_fast_task_by_id(
            task_id="taskId",
        )
        """
        _response = self._raw_client.get_fast_task_by_id(task_id, request_options=request_options)
        return _response.data


class AsyncTaskTrackingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTaskTrackingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTaskTrackingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTaskTrackingClient
        """
        return self._raw_client

    async def get_fast_tasks(self, *, request_options: typing.Optional[RequestOptions] = None) -> TaskList:
        """
        List all running and completed Tasks.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskList
            An array of Tasks and their status.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.task_tracking.get_fast_tasks()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_fast_tasks(request_options=request_options)
        return _response.data

    async def get_fast_task_by_id(
        self, task_id: Uuid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Task:
        """
        Get detailed information about a specific Task. Tasks are tracked on a best effort basis, an interruption in service to the iControl LX platform may result in lost results.

        Parameters
        ----------
        task_id : Uuid
            The ID of the Task to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Task
            The specified Task and its status.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.task_tracking.get_fast_task_by_id(
                task_id="taskId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_fast_task_by_id(task_id, request_options=request_options)
        return _response.data
