

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.domain import Domain
from .raw_client import AsyncRawDomainsClient, RawDomainsClient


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

    def get_domains(
        self, *, domain: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Domain]:
        """
        Parameters
        ----------
        domain : typing.Optional[str]
            Only return domains whose `domain` field includes this string

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Domain]
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.domains.get_domains(
            domain=".no",
        )
        """
        _response = self._raw_client.get_domains(domain=domain, request_options=request_options)
        return _response.data

    def find_domain_by_id(self, domain_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Domain:
        """
        Parameters
        ----------
        domain_id : int
            ID of the domain

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Domain
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.domains.find_domain_by_id(
            domain_id=1,
        )
        """
        _response = self._raw_client.find_domain_by_id(domain_id, request_options=request_options)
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

    async def get_domains(
        self, *, domain: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Domain]:
        """
        Parameters
        ----------
        domain : typing.Optional[str]
            Only return domains whose `domain` field includes this string

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Domain]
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
            await client.domains.get_domains(
                domain=".no",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_domains(domain=domain, request_options=request_options)
        return _response.data

    async def find_domain_by_id(
        self, domain_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Domain:
        """
        Parameters
        ----------
        domain_id : int
            ID of the domain

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Domain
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
            await client.domains.find_domain_by_id(
                domain_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_domain_by_id(domain_id, request_options=request_options)
        return _response.data
