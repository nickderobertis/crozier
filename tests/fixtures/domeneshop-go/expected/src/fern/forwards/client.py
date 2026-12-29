

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.http_forward import HttpForward
from .raw_client import AsyncRawForwardsClient, RawForwardsClient


OMIT = typing.cast(typing.Any, ...)


class ForwardsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawForwardsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawForwardsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawForwardsClient
        """
        return self._raw_client

    def list_forwards(
        self, domain_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[HttpForward]:
        """
        List all forwards for the specified domain.

        Parameters
        ----------
        domain_id : int
            ID of the domain

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HttpForward]
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.forwards.list_forwards(
            domain_id=1,
        )
        """
        _response = self._raw_client.list_forwards(domain_id, request_options=request_options)
        return _response.data

    def add_forward(self, domain_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Create a forwarding for the specified domain, to a given URL.

        The forward must not collide with any existing forwarding or DNS record
        of types `A`, `AAAA`, `ANAME` or `CNAME`.

        Parameters
        ----------
        domain_id : int
            ID of the domain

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
        client.forwards.add_forward(
            domain_id=1,
        )
        """
        _response = self._raw_client.add_forward(domain_id, request_options=request_options)
        return _response.data

    def find_forward_by_host(
        self, domain_id: int, host: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpForward:
        """
        Parameters
        ----------
        domain_id : int
            ID of the domain

        host : str
            Subdomain of the forward, `@` for the root domain

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpForward
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.forwards.find_forward_by_host(
            domain_id=1,
            host="www",
        )
        """
        _response = self._raw_client.find_forward_by_host(domain_id, host, request_options=request_options)
        return _response.data

    def update_forward_by_host(
        self,
        domain_id: int,
        host_: str,
        *,
        host: typing.Optional[str] = OMIT,
        frame: typing.Optional[bool] = OMIT,
        url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpForward:
        """
        Update a forwarding for the specified domain, to a given URL.

        The `host` field must not be changed. In that case, delete the
        existing forwarding and recreate it for the new host/subdomain.

        Parameters
        ----------
        domain_id : int
            ID of the domain

        host_ : str
            Subdomain of the forward, `@` for the root domain

        host : typing.Optional[str]
            The subdomain this forward applies to, without the domain part.

            For instance, `www` in the context of the `example.com` domain signifies a forward for `www.example.com`.

        frame : typing.Optional[bool]
            Whether to enable frame forwarding using an iframe embed. **NOT** recommended for a variety of reasons.

        url : typing.Optional[str]
            The URL to forward to. Must include scheme, e.g. `https://` or `ftp://`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpForward
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.forwards.update_forward_by_host(
            domain_id=1,
            host_="www",
            host="@",
            frame=False,
            url="https://www.example.com",
        )
        """
        _response = self._raw_client.update_forward_by_host(
            domain_id, host_, host=host, frame=frame, url=url, request_options=request_options
        )
        return _response.data

    def delete_forward_by_host(
        self, domain_id: int, host: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        domain_id : int
            ID of the domain

        host : str
            Subdomain of the forward, `@` for the root domain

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
        client.forwards.delete_forward_by_host(
            domain_id=1,
            host="www",
        )
        """
        _response = self._raw_client.delete_forward_by_host(domain_id, host, request_options=request_options)
        return _response.data


class AsyncForwardsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawForwardsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawForwardsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawForwardsClient
        """
        return self._raw_client

    async def list_forwards(
        self, domain_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[HttpForward]:
        """
        List all forwards for the specified domain.

        Parameters
        ----------
        domain_id : int
            ID of the domain

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HttpForward]
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.forwards.list_forwards(
                domain_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_forwards(domain_id, request_options=request_options)
        return _response.data

    async def add_forward(self, domain_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Create a forwarding for the specified domain, to a given URL.

        The forward must not collide with any existing forwarding or DNS record
        of types `A`, `AAAA`, `ANAME` or `CNAME`.

        Parameters
        ----------
        domain_id : int
            ID of the domain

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
            await client.forwards.add_forward(
                domain_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_forward(domain_id, request_options=request_options)
        return _response.data

    async def find_forward_by_host(
        self, domain_id: int, host: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpForward:
        """
        Parameters
        ----------
        domain_id : int
            ID of the domain

        host : str
            Subdomain of the forward, `@` for the root domain

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpForward
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.forwards.find_forward_by_host(
                domain_id=1,
                host="www",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_forward_by_host(domain_id, host, request_options=request_options)
        return _response.data

    async def update_forward_by_host(
        self,
        domain_id: int,
        host_: str,
        *,
        host: typing.Optional[str] = OMIT,
        frame: typing.Optional[bool] = OMIT,
        url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpForward:
        """
        Update a forwarding for the specified domain, to a given URL.

        The `host` field must not be changed. In that case, delete the
        existing forwarding and recreate it for the new host/subdomain.

        Parameters
        ----------
        domain_id : int
            ID of the domain

        host_ : str
            Subdomain of the forward, `@` for the root domain

        host : typing.Optional[str]
            The subdomain this forward applies to, without the domain part.

            For instance, `www` in the context of the `example.com` domain signifies a forward for `www.example.com`.

        frame : typing.Optional[bool]
            Whether to enable frame forwarding using an iframe embed. **NOT** recommended for a variety of reasons.

        url : typing.Optional[str]
            The URL to forward to. Must include scheme, e.g. `https://` or `ftp://`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpForward
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.forwards.update_forward_by_host(
                domain_id=1,
                host_="www",
                host="@",
                frame=False,
                url="https://www.example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_forward_by_host(
            domain_id, host_, host=host, frame=frame, url=url, request_options=request_options
        )
        return _response.data

    async def delete_forward_by_host(
        self, domain_id: int, host: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        domain_id : int
            ID of the domain

        host : str
            Subdomain of the forward, `@` for the root domain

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
            await client.forwards.delete_forward_by_host(
                domain_id=1,
                host="www",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_forward_by_host(domain_id, host, request_options=request_options)
        return _response.data
