

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.automation_job_list_response import AutomationJobListResponse
from ..types.automation_job_response import AutomationJobResponse
from .raw_client import AsyncRawAutomationJobsClient, RawAutomationJobsClient


class AutomationJobsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAutomationJobsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAutomationJobsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAutomationJobsClient
        """
        return self._raw_client

    def ankole_web_automation_job_controller_show(
        self,
        agent_uid: str,
        automation_job_id: int,
        *,
        runs: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AutomationJobResponse:
        """
        Parameters
        ----------
        agent_uid : str


        automation_job_id : int


        runs : typing.Optional[int]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AutomationJobResponse
            Automation job

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.automation_jobs.ankole_web_automation_job_controller_show(
            agent_uid="agent_uid",
            automation_job_id=1,
        )
        """
        _response = self._raw_client.ankole_web_automation_job_controller_show(
            agent_uid, automation_job_id, runs=runs, request_options=request_options
        )
        return _response.data

    def ankole_web_automation_job_controller_index(
        self,
        *,
        agent: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AutomationJobListResponse:
        """
        Parameters
        ----------
        agent : typing.Optional[str]


        limit : typing.Optional[int]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AutomationJobListResponse
            Automation jobs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.automation_jobs.ankole_web_automation_job_controller_index()
        """
        _response = self._raw_client.ankole_web_automation_job_controller_index(
            agent=agent, limit=limit, request_options=request_options
        )
        return _response.data


class AsyncAutomationJobsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAutomationJobsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAutomationJobsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAutomationJobsClient
        """
        return self._raw_client

    async def ankole_web_automation_job_controller_show(
        self,
        agent_uid: str,
        automation_job_id: int,
        *,
        runs: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AutomationJobResponse:
        """
        Parameters
        ----------
        agent_uid : str


        automation_job_id : int


        runs : typing.Optional[int]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AutomationJobResponse
            Automation job

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.automation_jobs.ankole_web_automation_job_controller_show(
                agent_uid="agent_uid",
                automation_job_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_automation_job_controller_show(
            agent_uid, automation_job_id, runs=runs, request_options=request_options
        )
        return _response.data

    async def ankole_web_automation_job_controller_index(
        self,
        *,
        agent: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AutomationJobListResponse:
        """
        Parameters
        ----------
        agent : typing.Optional[str]


        limit : typing.Optional[int]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AutomationJobListResponse
            Automation jobs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.automation_jobs.ankole_web_automation_job_controller_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_automation_job_controller_index(
            agent=agent, limit=limit, request_options=request_options
        )
        return _response.data
