

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.bulk_runner_status import BulkRunnerStatus
from ..types.tasks_active import TasksActive
from .raw_client import AsyncRawTasksClient, RawTasksClient
from .types.get_api_sync_status_response import GetApiSyncStatusResponse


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

    def inspect_bulk_wayback_import_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BulkRunnerStatus:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BulkRunnerStatus
            Current run state, including resume metadata.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.tasks.inspect_bulk_wayback_import_status()
        """
        _response = self._raw_client.inspect_bulk_wayback_import_status(request_options=request_options)
        return _response.data

    def start_a_bulk_wayback_import(
        self, *, stream: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Walks every tracked app. With `?stream=1`, emits NDJSON events:
        `batch-start`, `app-start`, `target`, `app-done`, `summary`.

        Parameters
        ----------
        stream : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.tasks.start_a_bulk_wayback_import()
        """
        _response = self._raw_client.start_a_bulk_wayback_import(stream=stream, request_options=request_options)
        return _response.data

    def wipe_every_wayback_row(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.tasks.wipe_every_wayback_row()
        """
        _response = self._raw_client.wipe_every_wayback_row(request_options=request_options)
        return _response.data

    def unified_bulk_runner_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> TasksActive:
        """
        Single snapshot of all three bulk runners. Polled every 4 seconds by
        the in-app TaskCenter widget.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TasksActive
            Status of sync, wayback, and policy runners.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.tasks.unified_bulk_runner_status()
        """
        _response = self._raw_client.unified_bulk_runner_status(request_options=request_options)
        return _response.data

    def read_scheduled_sync_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiSyncStatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiSyncStatusResponse
            Current scheduler state.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.tasks.read_scheduled_sync_status()
        """
        _response = self._raw_client.read_scheduled_sync_status(request_options=request_options)
        return _response.data

    def start_a_live_app_store_sync(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Re-scrapes every tracked app. Honours the `sync_running` mutex; returns 409 if a sync is already in flight.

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.tasks.start_a_live_app_store_sync()
        """
        _response = self._raw_client.start_a_live_app_store_sync(request_options=request_options)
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

    async def inspect_bulk_wayback_import_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BulkRunnerStatus:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BulkRunnerStatus
            Current run state, including resume metadata.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.tasks.inspect_bulk_wayback_import_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.inspect_bulk_wayback_import_status(request_options=request_options)
        return _response.data

    async def start_a_bulk_wayback_import(
        self, *, stream: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Walks every tracked app. With `?stream=1`, emits NDJSON events:
        `batch-start`, `app-start`, `target`, `app-done`, `summary`.

        Parameters
        ----------
        stream : typing.Optional[int]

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.tasks.start_a_bulk_wayback_import()


        asyncio.run(main())
        """
        _response = await self._raw_client.start_a_bulk_wayback_import(stream=stream, request_options=request_options)
        return _response.data

    async def wipe_every_wayback_row(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.tasks.wipe_every_wayback_row()


        asyncio.run(main())
        """
        _response = await self._raw_client.wipe_every_wayback_row(request_options=request_options)
        return _response.data

    async def unified_bulk_runner_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TasksActive:
        """
        Single snapshot of all three bulk runners. Polled every 4 seconds by
        the in-app TaskCenter widget.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TasksActive
            Status of sync, wayback, and policy runners.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.tasks.unified_bulk_runner_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.unified_bulk_runner_status(request_options=request_options)
        return _response.data

    async def read_scheduled_sync_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiSyncStatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiSyncStatusResponse
            Current scheduler state.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.tasks.read_scheduled_sync_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_scheduled_sync_status(request_options=request_options)
        return _response.data

    async def start_a_live_app_store_sync(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Re-scrapes every tracked app. Honours the `sync_running` mutex; returns 409 if a sync is already in flight.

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.tasks.start_a_live_app_store_sync()


        asyncio.run(main())
        """
        _response = await self._raw_client.start_a_live_app_store_sync(request_options=request_options)
        return _response.data
