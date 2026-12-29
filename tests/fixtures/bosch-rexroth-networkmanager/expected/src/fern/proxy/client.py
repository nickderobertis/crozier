

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.proxy import Proxy
from ..types.proxy_server import ProxyServer
from .raw_client import AsyncRawProxyClient, RawProxyClient


OMIT = typing.cast(typing.Any, ...)


class ProxyClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProxyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProxyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProxyClient
        """
        return self._raw_client

    def get_proxies(self, *, request_options: typing.Optional[RequestOptions] = None) -> Proxy:
        """
        Retrieve all proxy related information

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Proxy
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.proxy.get_proxies()
        """
        _response = self._raw_client.get_proxies(request_options=request_options)
        return _response.data

    def put_proxies(
        self,
        *,
        http: ProxyServer,
        https: ProxyServer,
        enabled: bool,
        bypass: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sends all proxy related informations

        Parameters
        ----------
        http : ProxyServer

        https : ProxyServer

        enabled : bool
            Enable/disable proxy usage

        bypass : typing.Optional[str]
            Comma separated list of hosts to bypass proxy settings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, ProxyServer

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.proxy.put_proxies(
            http=ProxyServer(
                protocol="http",
                host="proxy.intranet.company.com",
                port=3128,
                authentication=True,
                username="admin",
                password="password",
            ),
            https=ProxyServer(
                protocol="http",
                host="proxy.intranet.company.com",
                port=3128,
                authentication=True,
                username="admin",
                password="password",
            ),
            enabled=True,
            bypass="localhost, .local, 127.0.0.1, .example.com, fec0::1, 192.168.0.0/16, 2::/64",
        )
        """
        _response = self._raw_client.put_proxies(
            http=http, https=https, enabled=enabled, bypass=bypass, request_options=request_options
        )
        return _response.data


class AsyncProxyClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProxyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProxyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProxyClient
        """
        return self._raw_client

    async def get_proxies(self, *, request_options: typing.Optional[RequestOptions] = None) -> Proxy:
        """
        Retrieve all proxy related information

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Proxy
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.proxy.get_proxies()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_proxies(request_options=request_options)
        return _response.data

    async def put_proxies(
        self,
        *,
        http: ProxyServer,
        https: ProxyServer,
        enabled: bool,
        bypass: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sends all proxy related informations

        Parameters
        ----------
        http : ProxyServer

        https : ProxyServer

        enabled : bool
            Enable/disable proxy usage

        bypass : typing.Optional[str]
            Comma separated list of hosts to bypass proxy settings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ProxyServer

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.proxy.put_proxies(
                http=ProxyServer(
                    protocol="http",
                    host="proxy.intranet.company.com",
                    port=3128,
                    authentication=True,
                    username="admin",
                    password="password",
                ),
                https=ProxyServer(
                    protocol="http",
                    host="proxy.intranet.company.com",
                    port=3128,
                    authentication=True,
                    username="admin",
                    password="password",
                ),
                enabled=True,
                bypass="localhost, .local, 127.0.0.1, .example.com, fec0::1, 192.168.0.0/16, 2::/64",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_proxies(
            http=http, https=https, enabled=enabled, bypass=bypass, request_options=request_options
        )
        return _response.data
