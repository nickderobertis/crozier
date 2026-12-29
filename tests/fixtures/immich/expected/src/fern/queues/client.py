

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.queue_job_response_dto import QueueJobResponseDto
from ..types.queue_job_status import QueueJobStatus
from ..types.queue_name import QueueName
from ..types.queue_response_dto import QueueResponseDto
from .raw_client import AsyncRawQueuesClient, RawQueuesClient


OMIT = typing.cast(typing.Any, ...)


class QueuesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawQueuesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawQueuesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawQueuesClient
        """
        return self._raw_client

    def get_queues(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[QueueResponseDto]:
        """
        Retrieves a list of queues.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[QueueResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.queues.get_queues()
        """
        _response = self._raw_client.get_queues(request_options=request_options)
        return _response.data

    def get_queue(
        self, name: QueueName, *, request_options: typing.Optional[RequestOptions] = None
    ) -> QueueResponseDto:
        """
        Retrieves a specific queue by its name.

        Parameters
        ----------
        name : QueueName

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QueueResponseDto


        Examples
        --------
        from fern import FernApi, QueueName

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.queues.get_queue(
            name=QueueName.THUMBNAIL_GENERATION,
        )
        """
        _response = self._raw_client.get_queue(name, request_options=request_options)
        return _response.data

    def update_queue(
        self,
        name: QueueName,
        *,
        is_paused: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> QueueResponseDto:
        """
        Change the paused status of a specific queue.

        Parameters
        ----------
        name : QueueName

        is_paused : typing.Optional[bool]
            Whether to pause the queue

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QueueResponseDto


        Examples
        --------
        from fern import FernApi, QueueName

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.queues.update_queue(
            name=QueueName.THUMBNAIL_GENERATION,
        )
        """
        _response = self._raw_client.update_queue(name, is_paused=is_paused, request_options=request_options)
        return _response.data

    def get_queue_jobs(
        self,
        name: QueueName,
        *,
        status: typing.Optional[typing.Union[QueueJobStatus, typing.Sequence[QueueJobStatus]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[QueueJobResponseDto]:
        """
        Retrieves a list of queue jobs from the specified queue.

        Parameters
        ----------
        name : QueueName

        status : typing.Optional[typing.Union[QueueJobStatus, typing.Sequence[QueueJobStatus]]]
            Filter jobs by status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[QueueJobResponseDto]


        Examples
        --------
        from fern import FernApi, QueueName

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.queues.get_queue_jobs(
            name=QueueName.THUMBNAIL_GENERATION,
        )
        """
        _response = self._raw_client.get_queue_jobs(name, status=status, request_options=request_options)
        return _response.data

    def empty_queue(
        self,
        name: QueueName,
        *,
        failed: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Removes all jobs from the specified queue.

        Parameters
        ----------
        name : QueueName

        failed : typing.Optional[bool]
            If true, will also remove failed jobs from the queue.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, QueueName

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.queues.empty_queue(
            name=QueueName.THUMBNAIL_GENERATION,
        )
        """
        _response = self._raw_client.empty_queue(name, failed=failed, request_options=request_options)
        return _response.data


class AsyncQueuesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawQueuesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawQueuesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawQueuesClient
        """
        return self._raw_client

    async def get_queues(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[QueueResponseDto]:
        """
        Retrieves a list of queues.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[QueueResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.queues.get_queues()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_queues(request_options=request_options)
        return _response.data

    async def get_queue(
        self, name: QueueName, *, request_options: typing.Optional[RequestOptions] = None
    ) -> QueueResponseDto:
        """
        Retrieves a specific queue by its name.

        Parameters
        ----------
        name : QueueName

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QueueResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, QueueName

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.queues.get_queue(
                name=QueueName.THUMBNAIL_GENERATION,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_queue(name, request_options=request_options)
        return _response.data

    async def update_queue(
        self,
        name: QueueName,
        *,
        is_paused: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> QueueResponseDto:
        """
        Change the paused status of a specific queue.

        Parameters
        ----------
        name : QueueName

        is_paused : typing.Optional[bool]
            Whether to pause the queue

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QueueResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, QueueName

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.queues.update_queue(
                name=QueueName.THUMBNAIL_GENERATION,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_queue(name, is_paused=is_paused, request_options=request_options)
        return _response.data

    async def get_queue_jobs(
        self,
        name: QueueName,
        *,
        status: typing.Optional[typing.Union[QueueJobStatus, typing.Sequence[QueueJobStatus]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[QueueJobResponseDto]:
        """
        Retrieves a list of queue jobs from the specified queue.

        Parameters
        ----------
        name : QueueName

        status : typing.Optional[typing.Union[QueueJobStatus, typing.Sequence[QueueJobStatus]]]
            Filter jobs by status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[QueueJobResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, QueueName

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.queues.get_queue_jobs(
                name=QueueName.THUMBNAIL_GENERATION,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_queue_jobs(name, status=status, request_options=request_options)
        return _response.data

    async def empty_queue(
        self,
        name: QueueName,
        *,
        failed: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Removes all jobs from the specified queue.

        Parameters
        ----------
        name : QueueName

        failed : typing.Optional[bool]
            If true, will also remove failed jobs from the queue.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, QueueName

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.queues.empty_queue(
                name=QueueName.THUMBNAIL_GENERATION,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.empty_queue(name, failed=failed, request_options=request_options)
        return _response.data
