

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.agent_session_list_response import AgentSessionListResponse
from .raw_client import AsyncRawSessionsClient, RawSessionsClient


class SessionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSessionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSessionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSessionsClient
        """
        return self._raw_client

    def ankole_web_agent_session_controller_index(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentSessionListResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentSessionListResponse
            Agent sessions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.sessions.ankole_web_agent_session_controller_index(
            agent_uid="agent_uid",
        )
        """
        _response = self._raw_client.ankole_web_agent_session_controller_index(
            agent_uid, request_options=request_options
        )
        return _response.data


class AsyncSessionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSessionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSessionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSessionsClient
        """
        return self._raw_client

    async def ankole_web_agent_session_controller_index(
        self, agent_uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AgentSessionListResponse:
        """
        Parameters
        ----------
        agent_uid : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AgentSessionListResponse
            Agent sessions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.sessions.ankole_web_agent_session_controller_index(
                agent_uid="agent_uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_agent_session_controller_index(
            agent_uid, request_options=request_options
        )
        return _response.data
