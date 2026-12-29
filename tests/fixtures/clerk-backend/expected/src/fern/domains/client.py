

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.deleted_object import DeletedObject
from ..types.domain import Domain
from ..types.domains import Domains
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

    def getalldomains(self, *, request_options: typing.Optional[RequestOptions] = None) -> Domains:
        """
        Use this endpoint to get a list of all domains for an instance.
        The response will contain the primary domain for the instance and any satellite domains. Each domain in the response contains information about the URLs where Clerk operates and the required CNAME targets.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Domains
            A list of domains

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.domains.getalldomains()
        """
        _response = self._raw_client.getalldomains(request_options=request_options)
        return _response.data

    def addsatellitedomain(
        self,
        *,
        name: str,
        is_satellite: bool,
        proxy_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Domain:
        """
        Add a new domain for your instance.
        Useful in the case of multi-domain instances, allows adding satellite domains to an instance.
        The new domain must have a `name`. The domain name can contain the port for development instances, like `localhost:3000`.
        At the moment, instances can have only one primary domain, so the `is_satellite` parameter must be set to `true`.
        If you're planning to configure the new satellite domain to run behind a proxy, pass the `proxy_url` parameter accordingly.

        Parameters
        ----------
        name : str
            The new domain name. Can contain the port for development instances.

        is_satellite : bool
            Marks the new domain as satellite. Only `true` is accepted at the moment.

        proxy_url : typing.Optional[str]
            The full URL of the proxy which will forward requests to the Clerk Frontend API for this domain. Applicable only to production instances.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Domain
            A domain

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.domains.addsatellitedomain(
            name="name",
            is_satellite=True,
        )
        """
        _response = self._raw_client.addsatellitedomain(
            name=name, is_satellite=is_satellite, proxy_url=proxy_url, request_options=request_options
        )
        return _response.data

    def deletesatellitedomain(
        self, domain_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeletedObject:
        """
        Deletes a satellite domain for the instance.
        It is currently not possible to delete the instance's primary domain.

        Parameters
        ----------
        domain_id : str
            The ID of the domain that will be deleted. Must be a satellite domain.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeletedObject
            Deleted Object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.domains.deletesatellitedomain(
            domain_id="domain_id",
        )
        """
        _response = self._raw_client.deletesatellitedomain(domain_id, request_options=request_options)
        return _response.data

    def updatedomain(
        self,
        domain_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        proxy_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Domain:
        """
        The `proxy_url` can be updated only for production instances.
        Update one of the instance's domains. Both primary and satellite domains can be updated.
        If you choose to use Clerk via proxy, use this endpoint to specify the `proxy_url`.
        Whenever you decide you'd rather switch to DNS setup for Clerk, simply set `proxy_url`
        to `null` for the domain. When you update a production instance's primary domain name,
        you have to make sure that you've completed all the necessary setup steps for DNS and
        emails to work. Expect downtime otherwise. Updating a primary domain's name will also
        update the instance's home origin, affecting the default application paths.

        Parameters
        ----------
        domain_id : str
            The ID of the domain that will be updated.

        name : typing.Optional[str]
            The new domain name. For development instances, can contain the port,
            i.e `myhostname:3000`. For production instances, must be a valid FQDN,
            i.e `mysite.com`. Cannot contain protocol scheme.

        proxy_url : typing.Optional[str]
            The full URL of the proxy that will forward requests to Clerk's Frontend API.
            Can only be updated for production instances.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Domain
            A domain

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.domains.updatedomain(
            domain_id="domain_id",
        )
        """
        _response = self._raw_client.updatedomain(
            domain_id, name=name, proxy_url=proxy_url, request_options=request_options
        )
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

    async def getalldomains(self, *, request_options: typing.Optional[RequestOptions] = None) -> Domains:
        """
        Use this endpoint to get a list of all domains for an instance.
        The response will contain the primary domain for the instance and any satellite domains. Each domain in the response contains information about the URLs where Clerk operates and the required CNAME targets.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Domains
            A list of domains

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.domains.getalldomains()


        asyncio.run(main())
        """
        _response = await self._raw_client.getalldomains(request_options=request_options)
        return _response.data

    async def addsatellitedomain(
        self,
        *,
        name: str,
        is_satellite: bool,
        proxy_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Domain:
        """
        Add a new domain for your instance.
        Useful in the case of multi-domain instances, allows adding satellite domains to an instance.
        The new domain must have a `name`. The domain name can contain the port for development instances, like `localhost:3000`.
        At the moment, instances can have only one primary domain, so the `is_satellite` parameter must be set to `true`.
        If you're planning to configure the new satellite domain to run behind a proxy, pass the `proxy_url` parameter accordingly.

        Parameters
        ----------
        name : str
            The new domain name. Can contain the port for development instances.

        is_satellite : bool
            Marks the new domain as satellite. Only `true` is accepted at the moment.

        proxy_url : typing.Optional[str]
            The full URL of the proxy which will forward requests to the Clerk Frontend API for this domain. Applicable only to production instances.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Domain
            A domain

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.domains.addsatellitedomain(
                name="name",
                is_satellite=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.addsatellitedomain(
            name=name, is_satellite=is_satellite, proxy_url=proxy_url, request_options=request_options
        )
        return _response.data

    async def deletesatellitedomain(
        self, domain_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeletedObject:
        """
        Deletes a satellite domain for the instance.
        It is currently not possible to delete the instance's primary domain.

        Parameters
        ----------
        domain_id : str
            The ID of the domain that will be deleted. Must be a satellite domain.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeletedObject
            Deleted Object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.domains.deletesatellitedomain(
                domain_id="domain_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deletesatellitedomain(domain_id, request_options=request_options)
        return _response.data

    async def updatedomain(
        self,
        domain_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        proxy_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Domain:
        """
        The `proxy_url` can be updated only for production instances.
        Update one of the instance's domains. Both primary and satellite domains can be updated.
        If you choose to use Clerk via proxy, use this endpoint to specify the `proxy_url`.
        Whenever you decide you'd rather switch to DNS setup for Clerk, simply set `proxy_url`
        to `null` for the domain. When you update a production instance's primary domain name,
        you have to make sure that you've completed all the necessary setup steps for DNS and
        emails to work. Expect downtime otherwise. Updating a primary domain's name will also
        update the instance's home origin, affecting the default application paths.

        Parameters
        ----------
        domain_id : str
            The ID of the domain that will be updated.

        name : typing.Optional[str]
            The new domain name. For development instances, can contain the port,
            i.e `myhostname:3000`. For production instances, must be a valid FQDN,
            i.e `mysite.com`. Cannot contain protocol scheme.

        proxy_url : typing.Optional[str]
            The full URL of the proxy that will forward requests to Clerk's Frontend API.
            Can only be updated for production instances.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Domain
            A domain

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.domains.updatedomain(
                domain_id="domain_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.updatedomain(
            domain_id, name=name, proxy_url=proxy_url, request_options=request_options
        )
        return _response.data
