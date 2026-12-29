

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.manual_job_name import ManualJobName
from ..types.queue_command import QueueCommand
from ..types.queue_name import QueueName
from ..types.queue_response_legacy_dto import QueueResponseLegacyDto
from ..types.queues_response_legacy_dto import QueuesResponseLegacyDto
from .raw_client import AsyncRawJobsClient, RawJobsClient


OMIT = typing.cast(typing.Any, ...)


class JobsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawJobsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawJobsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawJobsClient
        """
        return self._raw_client

    def get_queues_legacy(self, *, request_options: typing.Optional[RequestOptions] = None) -> QueuesResponseLegacyDto:
        """
        Retrieve the counts of the current queue, as well as the current status.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QueuesResponseLegacyDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.jobs.get_queues_legacy()
        """
        _response = self._raw_client.get_queues_legacy(request_options=request_options)
        return _response.data

    def create_job(self, *, name: ManualJobName, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Run a specific job. Most jobs are queued automatically, but this endpoint allows for manual creation of a handful of jobs, including various cleanup tasks, as well as creating a new database backup.

        Parameters
        ----------
        name : ManualJobName

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, ManualJobName

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.jobs.create_job(
            name=ManualJobName.PERSON_CLEANUP,
        )
        """
        _response = self._raw_client.create_job(name=name, request_options=request_options)
        return _response.data

    def run_queue_command_legacy(
        self,
        name: QueueName,
        *,
        command: QueueCommand,
        force: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> QueueResponseLegacyDto:
        """
        Queue all assets for a specific job type. Defaults to only queueing assets that have not yet been processed, but the force command can be used to re-process all assets.

        Parameters
        ----------
        name : QueueName

        command : QueueCommand

        force : typing.Optional[bool]
            Force the command execution (if applicable)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QueueResponseLegacyDto


        Examples
        --------
        from fern import FernApi, QueueCommand, QueueName

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.jobs.run_queue_command_legacy(
            name=QueueName.THUMBNAIL_GENERATION,
            command=QueueCommand.START,
        )
        """
        _response = self._raw_client.run_queue_command_legacy(
            name, command=command, force=force, request_options=request_options
        )
        return _response.data


class AsyncJobsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawJobsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawJobsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawJobsClient
        """
        return self._raw_client

    async def get_queues_legacy(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> QueuesResponseLegacyDto:
        """
        Retrieve the counts of the current queue, as well as the current status.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QueuesResponseLegacyDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jobs.get_queues_legacy()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_queues_legacy(request_options=request_options)
        return _response.data

    async def create_job(self, *, name: ManualJobName, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Run a specific job. Most jobs are queued automatically, but this endpoint allows for manual creation of a handful of jobs, including various cleanup tasks, as well as creating a new database backup.

        Parameters
        ----------
        name : ManualJobName

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ManualJobName

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jobs.create_job(
                name=ManualJobName.PERSON_CLEANUP,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_job(name=name, request_options=request_options)
        return _response.data

    async def run_queue_command_legacy(
        self,
        name: QueueName,
        *,
        command: QueueCommand,
        force: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> QueueResponseLegacyDto:
        """
        Queue all assets for a specific job type. Defaults to only queueing assets that have not yet been processed, but the force command can be used to re-process all assets.

        Parameters
        ----------
        name : QueueName

        command : QueueCommand

        force : typing.Optional[bool]
            Force the command execution (if applicable)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QueueResponseLegacyDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, QueueCommand, QueueName

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jobs.run_queue_command_legacy(
                name=QueueName.THUMBNAIL_GENERATION,
                command=QueueCommand.START,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_queue_command_legacy(
            name, command=command, force=force, request_options=request_options
        )
        return _response.data
