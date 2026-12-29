

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawDdnsClient, RawDdnsClient


class DdnsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDdnsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDdnsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDdnsClient
        """
        return self._raw_client

    def update(
        self,
        *,
        hostname: str,
        myip: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update DNS using the "IP update protocol".

        A DNS record for the given hostname will be created if it does not exist, or updated if it does. The record
        type (`A` or `AAAA` will automatically be detected).

        If the DDNS implementation does not allow you to specify authentication, it can usually be specified inline
        in the URL:

          ```
          https://{token}:{secret}@api.domeneshop.no/v0/dyndns/update?hostname=example.com&myip=127.0.0.1
          ```

        Parameters
        ----------
        hostname : str
            The fully qualified domain (FQDN) to be updated, without trailing dot. Multiple hostnames may be provided, delimited by commas

        myip : typing.Optional[str]
            The new IPv4 or IPv6 address to set. If not provided, the IP of the client making the API request will be used. Multiple IPv4 and IPv6 addresses (up to 9) can be provided, delimited by commas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.ddns.update(
            hostname="www.example.com",
            myip="127.0.0.1",
        )
        """
        _response = self._raw_client.update(hostname=hostname, myip=myip, request_options=request_options)
        return _response.data


class AsyncDdnsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDdnsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDdnsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDdnsClient
        """
        return self._raw_client

    async def update(
        self,
        *,
        hostname: str,
        myip: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update DNS using the "IP update protocol".

        A DNS record for the given hostname will be created if it does not exist, or updated if it does. The record
        type (`A` or `AAAA` will automatically be detected).

        If the DDNS implementation does not allow you to specify authentication, it can usually be specified inline
        in the URL:

          ```
          https://{token}:{secret}@api.domeneshop.no/v0/dyndns/update?hostname=example.com&myip=127.0.0.1
          ```

        Parameters
        ----------
        hostname : str
            The fully qualified domain (FQDN) to be updated, without trailing dot. Multiple hostnames may be provided, delimited by commas

        myip : typing.Optional[str]
            The new IPv4 or IPv6 address to set. If not provided, the IP of the client making the API request will be used. Multiple IPv4 and IPv6 addresses (up to 9) can be provided, delimited by commas.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.ddns.update(
                hostname="www.example.com",
                myip="127.0.0.1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update(hostname=hostname, myip=myip, request_options=request_options)
        return _response.data
