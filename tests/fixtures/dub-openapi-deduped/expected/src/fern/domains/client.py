

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.domain_schema import DomainSchema
from .raw_client import AsyncRawDomainsClient, RawDomainsClient
from .types.delete_domain_response import DeleteDomainResponse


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

    def list_domains(
        self,
        *,
        archived: typing.Optional[bool] = None,
        search: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        page_size: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[DomainSchema]:
        """
        Retrieve a list of domains associated with the authenticated workspace.

        Parameters
        ----------
        archived : typing.Optional[bool]
            Whether to include archived domains in the response. Defaults to `false` if not provided.

        search : typing.Optional[str]
            The search term to filter the domains by.

        page : typing.Optional[float]
            The page number for pagination.

        page_size : typing.Optional[float]
            The number of items per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DomainSchema]
            The domains were retrieved.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.domains.list_domains(
            page=1.0,
            page_size=50.0,
        )
        """
        _response = self._raw_client.list_domains(
            archived=archived, search=search, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    def create_domain(
        self,
        *,
        slug: str,
        expired_url: typing.Optional[str] = OMIT,
        not_found_url: typing.Optional[str] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        placeholder: typing.Optional[str] = OMIT,
        logo: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DomainSchema:
        """
        Create a domain for the authenticated workspace.

        Parameters
        ----------
        slug : str
            Name of the domain.

        expired_url : typing.Optional[str]
            Redirect users to a specific URL when any link under this domain has expired.

        not_found_url : typing.Optional[str]
            Redirect users to a specific URL when a link under this domain doesn't exist.

        archived : typing.Optional[bool]
            Whether to archive this domain. `false` will unarchive a previously archived domain.

        placeholder : typing.Optional[str]
            Provide context to your teammates in the link creation modal by showing them an example of a link to be shortened.

        logo : typing.Optional[str]
            The logo of the domain.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DomainSchema
            The domain was created.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.domains.create_domain(
            slug="acme.com",
        )
        """
        _response = self._raw_client.create_domain(
            slug=slug,
            expired_url=expired_url,
            not_found_url=not_found_url,
            archived=archived,
            placeholder=placeholder,
            logo=logo,
            request_options=request_options,
        )
        return _response.data

    def delete_domain(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteDomainResponse:
        """
        Delete a domain from a workspace. It cannot be undone. This will also delete all the links associated with the domain.

        Parameters
        ----------
        slug : str
            The domain name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteDomainResponse
            The domain was deleted.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.domains.delete_domain(
            slug="acme.com",
        )
        """
        _response = self._raw_client.delete_domain(slug, request_options=request_options)
        return _response.data

    def update_domain(
        self,
        slug_path_param: str,
        *,
        slug: typing.Optional[str] = OMIT,
        expired_url: typing.Optional[str] = OMIT,
        not_found_url: typing.Optional[str] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        placeholder: typing.Optional[str] = OMIT,
        logo: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DomainSchema:
        """
        Update a domain for the authenticated workspace.

        Parameters
        ----------
        slug_path_param : str
            The domain name.

        slug : typing.Optional[str]
            Name of the domain.

        expired_url : typing.Optional[str]
            Redirect users to a specific URL when any link under this domain has expired.

        not_found_url : typing.Optional[str]
            Redirect users to a specific URL when a link under this domain doesn't exist.

        archived : typing.Optional[bool]
            Whether to archive this domain. `false` will unarchive a previously archived domain.

        placeholder : typing.Optional[str]
            Provide context to your teammates in the link creation modal by showing them an example of a link to be shortened.

        logo : typing.Optional[str]
            The logo of the domain.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DomainSchema
            The domain was updated.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.domains.update_domain(
            slug_path_param="acme.com",
        )
        """
        _response = self._raw_client.update_domain(
            slug_path_param,
            slug=slug,
            expired_url=expired_url,
            not_found_url=not_found_url,
            archived=archived,
            placeholder=placeholder,
            logo=logo,
            request_options=request_options,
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

    async def list_domains(
        self,
        *,
        archived: typing.Optional[bool] = None,
        search: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        page_size: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[DomainSchema]:
        """
        Retrieve a list of domains associated with the authenticated workspace.

        Parameters
        ----------
        archived : typing.Optional[bool]
            Whether to include archived domains in the response. Defaults to `false` if not provided.

        search : typing.Optional[str]
            The search term to filter the domains by.

        page : typing.Optional[float]
            The page number for pagination.

        page_size : typing.Optional[float]
            The number of items per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DomainSchema]
            The domains were retrieved.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.domains.list_domains(
                page=1.0,
                page_size=50.0,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_domains(
            archived=archived, search=search, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def create_domain(
        self,
        *,
        slug: str,
        expired_url: typing.Optional[str] = OMIT,
        not_found_url: typing.Optional[str] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        placeholder: typing.Optional[str] = OMIT,
        logo: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DomainSchema:
        """
        Create a domain for the authenticated workspace.

        Parameters
        ----------
        slug : str
            Name of the domain.

        expired_url : typing.Optional[str]
            Redirect users to a specific URL when any link under this domain has expired.

        not_found_url : typing.Optional[str]
            Redirect users to a specific URL when a link under this domain doesn't exist.

        archived : typing.Optional[bool]
            Whether to archive this domain. `false` will unarchive a previously archived domain.

        placeholder : typing.Optional[str]
            Provide context to your teammates in the link creation modal by showing them an example of a link to be shortened.

        logo : typing.Optional[str]
            The logo of the domain.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DomainSchema
            The domain was created.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.domains.create_domain(
                slug="acme.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_domain(
            slug=slug,
            expired_url=expired_url,
            not_found_url=not_found_url,
            archived=archived,
            placeholder=placeholder,
            logo=logo,
            request_options=request_options,
        )
        return _response.data

    async def delete_domain(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteDomainResponse:
        """
        Delete a domain from a workspace. It cannot be undone. This will also delete all the links associated with the domain.

        Parameters
        ----------
        slug : str
            The domain name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteDomainResponse
            The domain was deleted.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.domains.delete_domain(
                slug="acme.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_domain(slug, request_options=request_options)
        return _response.data

    async def update_domain(
        self,
        slug_path_param: str,
        *,
        slug: typing.Optional[str] = OMIT,
        expired_url: typing.Optional[str] = OMIT,
        not_found_url: typing.Optional[str] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        placeholder: typing.Optional[str] = OMIT,
        logo: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DomainSchema:
        """
        Update a domain for the authenticated workspace.

        Parameters
        ----------
        slug_path_param : str
            The domain name.

        slug : typing.Optional[str]
            Name of the domain.

        expired_url : typing.Optional[str]
            Redirect users to a specific URL when any link under this domain has expired.

        not_found_url : typing.Optional[str]
            Redirect users to a specific URL when a link under this domain doesn't exist.

        archived : typing.Optional[bool]
            Whether to archive this domain. `false` will unarchive a previously archived domain.

        placeholder : typing.Optional[str]
            Provide context to your teammates in the link creation modal by showing them an example of a link to be shortened.

        logo : typing.Optional[str]
            The logo of the domain.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DomainSchema
            The domain was updated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.domains.update_domain(
                slug_path_param="acme.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_domain(
            slug_path_param,
            slug=slug,
            expired_url=expired_url,
            not_found_url=not_found_url,
            archived=archived,
            placeholder=placeholder,
            logo=logo,
            request_options=request_options,
        )
        return _response.data
