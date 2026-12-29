

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_proposals_response import GetProposalsResponse
from .raw_client import AsyncRawMiscClient, RawMiscClient


OMIT = typing.cast(typing.Any, ...)


class MiscClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMiscClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMiscClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMiscClient
        """
        return self._raw_client

    def index(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Returns golem-workers status and version.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.misc.index()
        """
        _response = self._raw_client.index(request_options=request_options)
        return _response.data

    def get_proposals(
        self,
        *,
        market_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetProposalsResponse:
        """
        Get proposals based on the provided parameters.

        Parameters
        ----------
        market_config : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetProposalsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.misc.get_proposals(
            market_config={
                "demand": {"payloads": ["golem_workers.payloads.ClusterNodePayload"]}
            },
        )
        """
        _response = self._raw_client.get_proposals(market_config=market_config, request_options=request_options)
        return _response.data

    def events(
        self,
        *,
        node_id: typing.Optional[str] = None,
        cluster_id: typing.Optional[str] = None,
        event_types: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Server-Sent Events (SSE) endpoint for receiving real-time node events

        Parameters
        ----------
        node_id : typing.Optional[str]
            Filter events by node ID

        cluster_id : typing.Optional[str]
            Filter events by cluster ID

        event_types : typing.Optional[typing.Sequence[str]]
            Filter events by event types (e.g. provisioning_started, started, stopped)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.misc.events()
        """
        _response = self._raw_client.events(
            node_id=node_id, cluster_id=cluster_id, event_types=event_types, request_options=request_options
        )
        return _response.data


class AsyncMiscClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMiscClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMiscClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMiscClient
        """
        return self._raw_client

    async def index(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Returns golem-workers status and version.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.misc.index()


        asyncio.run(main())
        """
        _response = await self._raw_client.index(request_options=request_options)
        return _response.data

    async def get_proposals(
        self,
        *,
        market_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetProposalsResponse:
        """
        Get proposals based on the provided parameters.

        Parameters
        ----------
        market_config : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetProposalsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.misc.get_proposals(
                market_config={
                    "demand": {
                        "payloads": ["golem_workers.payloads.ClusterNodePayload"]
                    }
                },
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_proposals(market_config=market_config, request_options=request_options)
        return _response.data

    async def events(
        self,
        *,
        node_id: typing.Optional[str] = None,
        cluster_id: typing.Optional[str] = None,
        event_types: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Server-Sent Events (SSE) endpoint for receiving real-time node events

        Parameters
        ----------
        node_id : typing.Optional[str]
            Filter events by node ID

        cluster_id : typing.Optional[str]
            Filter events by cluster ID

        event_types : typing.Optional[typing.Sequence[str]]
            Filter events by event types (e.g. provisioning_started, started, stopped)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.misc.events()


        asyncio.run(main())
        """
        _response = await self._raw_client.events(
            node_id=node_id, cluster_id=cluster_id, event_types=event_types, request_options=request_options
        )
        return _response.data
