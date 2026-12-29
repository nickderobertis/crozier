

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_server_envelope_list_task_get import ApiServerEnvelopeListTaskGet
from ..types.task_result import TaskResult
from ..types.task_status import TaskStatus
from .raw_client import AsyncRawTasksClient, RawTasksClient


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

    def list_tasks(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiServerEnvelopeListTaskGet:
        """
        List all tasks

        New in *version 0.10-rc1*

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiServerEnvelopeListTaskGet
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.tasks.list_tasks()
        """
        _response = self._raw_client.list_tasks(request_options=request_options)
        return _response.data

    def get_task_status(self, task_uuid: str, *, request_options: typing.Optional[RequestOptions] = None) -> TaskStatus:
        """
        Get task status

        New in *version 0.10-rc1*

        Parameters
        ----------
        task_uuid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskStatus
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.tasks.get_task_status(
            task_uuid="task_uuid",
        )
        """
        _response = self._raw_client.get_task_status(task_uuid, request_options=request_options)
        return _response.data

    def cancel_task(self, task_uuid: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Cancel task

        New in *version 0.10-rc1*

        Parameters
        ----------
        task_uuid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.tasks.cancel_task(
            task_uuid="task_uuid",
        )
        """
        _response = self._raw_client.cancel_task(task_uuid, request_options=request_options)
        return _response.data

    def get_task_result(self, task_uuid: str, *, request_options: typing.Optional[RequestOptions] = None) -> TaskResult:
        """
        Get task result

        New in *version 0.10-rc1*

        Parameters
        ----------
        task_uuid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskResult
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.tasks.get_task_result(
            task_uuid="task_uuid",
        )
        """
        _response = self._raw_client.get_task_result(task_uuid, request_options=request_options)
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

    async def list_tasks(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiServerEnvelopeListTaskGet:
        """
        List all tasks

        New in *version 0.10-rc1*

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiServerEnvelopeListTaskGet
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.tasks.list_tasks()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tasks(request_options=request_options)
        return _response.data

    async def get_task_status(
        self, task_uuid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskStatus:
        """
        Get task status

        New in *version 0.10-rc1*

        Parameters
        ----------
        task_uuid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskStatus
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.tasks.get_task_status(
                task_uuid="task_uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_status(task_uuid, request_options=request_options)
        return _response.data

    async def cancel_task(self, task_uuid: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Cancel task

        New in *version 0.10-rc1*

        Parameters
        ----------
        task_uuid : str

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.tasks.cancel_task(
                task_uuid="task_uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_task(task_uuid, request_options=request_options)
        return _response.data

    async def get_task_result(
        self, task_uuid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskResult:
        """
        Get task result

        New in *version 0.10-rc1*

        Parameters
        ----------
        task_uuid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskResult
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.tasks.get_task_result(
                task_uuid="task_uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_result(task_uuid, request_options=request_options)
        return _response.data
