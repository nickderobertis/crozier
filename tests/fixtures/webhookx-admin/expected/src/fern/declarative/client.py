

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawDeclarativeClient, RawDeclarativeClient
from .types.configuration_endpoints_item import ConfigurationEndpointsItem
from .types.configuration_sources_item import ConfigurationSourcesItem


OMIT = typing.cast(typing.Any, ...)


class DeclarativeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDeclarativeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDeclarativeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDeclarativeClient
        """
        return self._raw_client

    def sync_declarative_configuration(
        self,
        ws_id: str,
        *,
        endpoints: typing.Optional[typing.Sequence[ConfigurationEndpointsItem]] = OMIT,
        sources: typing.Optional[typing.Sequence[ConfigurationSourcesItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        endpoints : typing.Optional[typing.Sequence[ConfigurationEndpointsItem]]

        sources : typing.Optional[typing.Sequence[ConfigurationSourcesItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.declarative.sync_declarative_configuration(
            ws_id="default",
        )
        """
        _response = self._raw_client.sync_declarative_configuration(
            ws_id, endpoints=endpoints, sources=sources, request_options=request_options
        )
        return _response.data

    def dump_declarative_configuration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.declarative.dump_declarative_configuration(
            ws_id="ws_id",
        )
        """
        _response = self._raw_client.dump_declarative_configuration(ws_id, request_options=request_options)
        return _response.data


class AsyncDeclarativeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDeclarativeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDeclarativeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDeclarativeClient
        """
        return self._raw_client

    async def sync_declarative_configuration(
        self,
        ws_id: str,
        *,
        endpoints: typing.Optional[typing.Sequence[ConfigurationEndpointsItem]] = OMIT,
        sources: typing.Optional[typing.Sequence[ConfigurationSourcesItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        endpoints : typing.Optional[typing.Sequence[ConfigurationEndpointsItem]]

        sources : typing.Optional[typing.Sequence[ConfigurationSourcesItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.declarative.sync_declarative_configuration(
                ws_id="default",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sync_declarative_configuration(
            ws_id, endpoints=endpoints, sources=sources, request_options=request_options
        )
        return _response.data

    async def dump_declarative_configuration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.declarative.dump_declarative_configuration(
                ws_id="ws_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dump_declarative_configuration(ws_id, request_options=request_options)
        return _response.data
