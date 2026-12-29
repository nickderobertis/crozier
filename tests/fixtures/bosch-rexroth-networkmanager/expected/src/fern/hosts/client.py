

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.host_entries import HostEntries
from .raw_client import AsyncRawHostsClient, RawHostsClient


OMIT = typing.cast(typing.Any, ...)


class HostsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawHostsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawHostsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawHostsClient
        """
        return self._raw_client

    def get_hosts(self, *, request_options: typing.Optional[RequestOptions] = None) -> HostEntries:
        """
        Get the hosts table entries

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HostEntries
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hosts.get_hosts()
        """
        _response = self._raw_client.get_hosts(request_options=request_options)
        return _response.data

    def put_hosts(self, *, request: HostEntries, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Sends all proxy related informations

        Parameters
        ----------
        request : HostEntries

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, HostEntry

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hosts.put_hosts(
            request=[
                HostEntry(
                    address="127.0.0.1",
                    hostname="localhost",
                ),
                HostEntry(
                    address="::1",
                    hostname="localhost",
                ),
            ],
        )
        """
        _response = self._raw_client.put_hosts(request=request, request_options=request_options)
        return _response.data


class AsyncHostsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawHostsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawHostsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawHostsClient
        """
        return self._raw_client

    async def get_hosts(self, *, request_options: typing.Optional[RequestOptions] = None) -> HostEntries:
        """
        Get the hosts table entries

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HostEntries
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hosts.get_hosts()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_hosts(request_options=request_options)
        return _response.data

    async def put_hosts(self, *, request: HostEntries, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Sends all proxy related informations

        Parameters
        ----------
        request : HostEntries

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, HostEntry

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hosts.put_hosts(
                request=[
                    HostEntry(
                        address="127.0.0.1",
                        hostname="localhost",
                    ),
                    HostEntry(
                        address="::1",
                        hostname="localhost",
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_hosts(request=request, request_options=request_options)
        return _response.data
