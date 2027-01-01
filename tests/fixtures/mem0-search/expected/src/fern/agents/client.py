

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.create_agent import CreateAgent
from ..types.create_agent_metadata import CreateAgentMetadata
from .raw_client import AsyncRawAgentsClient, RawAgentsClient


OMIT = typing.cast(typing.Any, ...)


class AgentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAgentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAgentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAgentsClient
        """
        return self._raw_client

    def create(
        self,
        *,
        agent_id: str,
        name: typing.Optional[str] = OMIT,
        metadata: typing.Optional[CreateAgentMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateAgent:
        """
        Create a new Agent.

        Parameters
        ----------
        agent_id : str

        name : typing.Optional[str]

        metadata : typing.Optional[CreateAgentMetadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateAgent


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.agents.create(
            agent_id="agent_id",
        )
        """
        _response = self._raw_client.create(
            agent_id=agent_id, name=name, metadata=metadata, request_options=request_options
        )
        return _response.data


class AsyncAgentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAgentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAgentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAgentsClient
        """
        return self._raw_client

    async def create(
        self,
        *,
        agent_id: str,
        name: typing.Optional[str] = OMIT,
        metadata: typing.Optional[CreateAgentMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateAgent:
        """
        Create a new Agent.

        Parameters
        ----------
        agent_id : str

        name : typing.Optional[str]

        metadata : typing.Optional[CreateAgentMetadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateAgent


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.agents.create(
                agent_id="agent_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create(
            agent_id=agent_id, name=name, metadata=metadata, request_options=request_options
        )
        return _response.data
