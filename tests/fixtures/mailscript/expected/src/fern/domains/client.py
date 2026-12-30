

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.check_domain_verify import CheckDomainVerify
from ..types.domain_response import DomainResponse
from ..types.get_all_domains_response import GetAllDomainsResponse
from .raw_client import AsyncRawDomainsClient, RawDomainsClient


OMIT = typing.cast(typing.Any, ...)


class DomainsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDomainsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDomainsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDomainsClient
        """
        return self._raw_client

    def get_all_domains(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetAllDomainsResponse:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllDomainsResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.domains.get_all_domains()
        """
        _response = self._raw_client.get_all_domains(request_options=request_options)
        return _response.data

    def add_domain(self, *, domain: str, request_options: typing.Optional[RequestOptions] = None) -> DomainResponse:
        """


        Parameters
        ----------
        domain : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DomainResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.domains.add_domain(
            domain="domain",
        )
        """
        _response = self._raw_client.add_domain(domain=domain, request_options=request_options)
        return _response.data

    def remove_domain_verify(self, domain: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        domain : str
            Full Top-level domain name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.domains.remove_domain_verify(
            domain="domain",
        )
        """
        _response = self._raw_client.remove_domain_verify(domain, request_options=request_options)
        return _response.data

    def get_domain_verify(
        self, domain: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DomainResponse:
        """


        Parameters
        ----------
        domain : str
            Full Top-level domain name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DomainResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.domains.get_domain_verify(
            domain="domain",
        )
        """
        _response = self._raw_client.get_domain_verify(domain, request_options=request_options)
        return _response.data

    def check_domain_verify(
        self, domain: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CheckDomainVerify:
        """


        Parameters
        ----------
        domain : str
            Full Top-level domain name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CheckDomainVerify
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.domains.check_domain_verify(
            domain="domain",
        )
        """
        _response = self._raw_client.check_domain_verify(domain, request_options=request_options)
        return _response.data


class AsyncDomainsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDomainsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDomainsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDomainsClient
        """
        return self._raw_client

    async def get_all_domains(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAllDomainsResponse:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllDomainsResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.domains.get_all_domains()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_domains(request_options=request_options)
        return _response.data

    async def add_domain(
        self, *, domain: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DomainResponse:
        """


        Parameters
        ----------
        domain : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DomainResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.domains.add_domain(
                domain="domain",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_domain(domain=domain, request_options=request_options)
        return _response.data

    async def remove_domain_verify(
        self, domain: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """


        Parameters
        ----------
        domain : str
            Full Top-level domain name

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.domains.remove_domain_verify(
                domain="domain",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_domain_verify(domain, request_options=request_options)
        return _response.data

    async def get_domain_verify(
        self, domain: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DomainResponse:
        """


        Parameters
        ----------
        domain : str
            Full Top-level domain name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DomainResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.domains.get_domain_verify(
                domain="domain",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_domain_verify(domain, request_options=request_options)
        return _response.data

    async def check_domain_verify(
        self, domain: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CheckDomainVerify:
        """


        Parameters
        ----------
        domain : str
            Full Top-level domain name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CheckDomainVerify
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.domains.check_domain_verify(
                domain="domain",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_domain_verify(domain, request_options=request_options)
        return _response.data
