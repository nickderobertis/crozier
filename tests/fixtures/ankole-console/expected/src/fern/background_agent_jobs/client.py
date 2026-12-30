

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.background_agent_job_health_response import BackgroundAgentJobHealthResponse
from ..types.background_agent_job_list_response import BackgroundAgentJobListResponse
from ..types.background_agent_job_response import BackgroundAgentJobResponse
from .raw_client import AsyncRawBackgroundAgentJobsClient, RawBackgroundAgentJobsClient
from .types.ankole_web_background_agent_job_controller_index_request_status import (
    AnkoleWebBackgroundAgentJobControllerIndexRequestStatus,
)


OMIT = typing.cast(typing.Any, ...)


class BackgroundAgentJobsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBackgroundAgentJobsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBackgroundAgentJobsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBackgroundAgentJobsClient
        """
        return self._raw_client

    def ankole_web_background_agent_job_controller_index(
        self,
        *,
        status: typing.Optional[AnkoleWebBackgroundAgentJobControllerIndexRequestStatus] = None,
        agent: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BackgroundAgentJobListResponse:
        """
        Parameters
        ----------
        status : typing.Optional[AnkoleWebBackgroundAgentJobControllerIndexRequestStatus]


        agent : typing.Optional[str]


        q : typing.Optional[str]
            Matches an exact Job ID or a case-insensitive title fragment.

        cursor : typing.Optional[str]


        limit : typing.Optional[int]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BackgroundAgentJobListResponse
            Background Agent Jobs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.background_agent_jobs.ankole_web_background_agent_job_controller_index()
        """
        _response = self._raw_client.ankole_web_background_agent_job_controller_index(
            status=status, agent=agent, q=q, cursor=cursor, limit=limit, request_options=request_options
        )
        return _response.data

    def ankole_web_background_agent_job_controller_show(
        self,
        job_id: int,
        *,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BackgroundAgentJobResponse:
        """
        Parameters
        ----------
        job_id : int


        cursor : typing.Optional[str]
            The `turns_next_cursor` of the preceding page; omit it for the newest Turns.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BackgroundAgentJobResponse
            Background Agent Job

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.background_agent_jobs.ankole_web_background_agent_job_controller_show(
            job_id=1,
        )
        """
        _response = self._raw_client.ankole_web_background_agent_job_controller_show(
            job_id, cursor=cursor, request_options=request_options
        )
        return _response.data

    def ankole_web_background_agent_job_controller_complete(
        self, job_id: int, *, result_summary: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BackgroundAgentJobResponse:
        """
        Parameters
        ----------
        job_id : int


        result_summary : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BackgroundAgentJobResponse
            Background Agent Job

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.background_agent_jobs.ankole_web_background_agent_job_controller_complete(
            job_id=1,
            result_summary="result_summary",
        )
        """
        _response = self._raw_client.ankole_web_background_agent_job_controller_complete(
            job_id, result_summary=result_summary, request_options=request_options
        )
        return _response.data

    def ankole_web_background_agent_job_controller_cancel(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BackgroundAgentJobResponse:
        """
        Parameters
        ----------
        job_id : int


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BackgroundAgentJobResponse
            Background Agent Job

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.background_agent_jobs.ankole_web_background_agent_job_controller_cancel(
            job_id=1,
        )
        """
        _response = self._raw_client.ankole_web_background_agent_job_controller_cancel(
            job_id, request_options=request_options
        )
        return _response.data

    def ankole_web_background_agent_job_controller_health(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BackgroundAgentJobHealthResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BackgroundAgentJobHealthResponse
            Background Agent Job health

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.background_agent_jobs.ankole_web_background_agent_job_controller_health()
        """
        _response = self._raw_client.ankole_web_background_agent_job_controller_health(request_options=request_options)
        return _response.data


class AsyncBackgroundAgentJobsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBackgroundAgentJobsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBackgroundAgentJobsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBackgroundAgentJobsClient
        """
        return self._raw_client

    async def ankole_web_background_agent_job_controller_index(
        self,
        *,
        status: typing.Optional[AnkoleWebBackgroundAgentJobControllerIndexRequestStatus] = None,
        agent: typing.Optional[str] = None,
        q: typing.Optional[str] = None,
        cursor: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BackgroundAgentJobListResponse:
        """
        Parameters
        ----------
        status : typing.Optional[AnkoleWebBackgroundAgentJobControllerIndexRequestStatus]


        agent : typing.Optional[str]


        q : typing.Optional[str]
            Matches an exact Job ID or a case-insensitive title fragment.

        cursor : typing.Optional[str]


        limit : typing.Optional[int]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BackgroundAgentJobListResponse
            Background Agent Jobs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.background_agent_jobs.ankole_web_background_agent_job_controller_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_background_agent_job_controller_index(
            status=status, agent=agent, q=q, cursor=cursor, limit=limit, request_options=request_options
        )
        return _response.data

    async def ankole_web_background_agent_job_controller_show(
        self,
        job_id: int,
        *,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BackgroundAgentJobResponse:
        """
        Parameters
        ----------
        job_id : int


        cursor : typing.Optional[str]
            The `turns_next_cursor` of the preceding page; omit it for the newest Turns.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BackgroundAgentJobResponse
            Background Agent Job

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.background_agent_jobs.ankole_web_background_agent_job_controller_show(
                job_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_background_agent_job_controller_show(
            job_id, cursor=cursor, request_options=request_options
        )
        return _response.data

    async def ankole_web_background_agent_job_controller_complete(
        self, job_id: int, *, result_summary: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BackgroundAgentJobResponse:
        """
        Parameters
        ----------
        job_id : int


        result_summary : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BackgroundAgentJobResponse
            Background Agent Job

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.background_agent_jobs.ankole_web_background_agent_job_controller_complete(
                job_id=1,
                result_summary="result_summary",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_background_agent_job_controller_complete(
            job_id, result_summary=result_summary, request_options=request_options
        )
        return _response.data

    async def ankole_web_background_agent_job_controller_cancel(
        self, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BackgroundAgentJobResponse:
        """
        Parameters
        ----------
        job_id : int


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BackgroundAgentJobResponse
            Background Agent Job

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.background_agent_jobs.ankole_web_background_agent_job_controller_cancel(
                job_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_background_agent_job_controller_cancel(
            job_id, request_options=request_options
        )
        return _response.data

    async def ankole_web_background_agent_job_controller_health(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BackgroundAgentJobHealthResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BackgroundAgentJobHealthResponse
            Background Agent Job health

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.background_agent_jobs.ankole_web_background_agent_job_controller_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_background_agent_job_controller_health(
            request_options=request_options
        )
        return _response.data
