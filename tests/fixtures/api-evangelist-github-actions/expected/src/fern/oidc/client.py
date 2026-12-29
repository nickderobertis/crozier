

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.oidc_custom_sub import OidcCustomSub
from ..types.oidc_custom_sub_org import OidcCustomSubOrg
from .raw_client import AsyncRawOidcClient, RawOidcClient


OMIT = typing.cast(typing.Any, ...)


class OidcClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOidcClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOidcClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOidcClient
        """
        return self._raw_client

    def get_custom_oidc_sub_claim_for_repo(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OidcCustomSub:
        """
        Gets the customization template for an OpenID Connect (OIDC) subject claim.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OidcCustomSub
            Successfully retrieved OIDC customization

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.oidc.get_custom_oidc_sub_claim_for_repo(
            owner="owner",
            repo="repo",
        )
        """
        _response = self._raw_client.get_custom_oidc_sub_claim_for_repo(owner, repo, request_options=request_options)
        return _response.data

    def set_custom_oidc_sub_claim_for_repo(
        self,
        owner: str,
        repo: str,
        *,
        use_default: typing.Optional[bool] = OMIT,
        include_claim_keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sets the customization template for an OpenID Connect (OIDC) subject claim.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        use_default : typing.Optional[bool]

        include_claim_keys : typing.Optional[typing.Sequence[str]]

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
        client.oidc.set_custom_oidc_sub_claim_for_repo(
            owner="owner",
            repo="repo",
            use_default=True,
            include_claim_keys=["example_value"],
        )
        """
        _response = self._raw_client.set_custom_oidc_sub_claim_for_repo(
            owner, repo, use_default=use_default, include_claim_keys=include_claim_keys, request_options=request_options
        )
        return _response.data

    def get_custom_oidc_sub_claim_for_org(
        self, org: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OidcCustomSubOrg:
        """
        Gets the customization template for an OpenID Connect (OIDC) subject claim for an organization.

        Parameters
        ----------
        org : str
            The organization name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OidcCustomSubOrg
            Successfully retrieved OIDC customization

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.oidc.get_custom_oidc_sub_claim_for_org(
            org="org",
        )
        """
        _response = self._raw_client.get_custom_oidc_sub_claim_for_org(org, request_options=request_options)
        return _response.data

    def set_custom_oidc_sub_claim_for_org(
        self,
        org: str,
        *,
        include_claim_keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates or updates the customization template for an OpenID Connect (OIDC) subject claim for an organization.

        Parameters
        ----------
        org : str
            The organization name.

        include_claim_keys : typing.Optional[typing.Sequence[str]]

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
        client.oidc.set_custom_oidc_sub_claim_for_org(
            org="org",
            include_claim_keys=["example_value"],
        )
        """
        _response = self._raw_client.set_custom_oidc_sub_claim_for_org(
            org, include_claim_keys=include_claim_keys, request_options=request_options
        )
        return _response.data


class AsyncOidcClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOidcClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOidcClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOidcClient
        """
        return self._raw_client

    async def get_custom_oidc_sub_claim_for_repo(
        self, owner: str, repo: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OidcCustomSub:
        """
        Gets the customization template for an OpenID Connect (OIDC) subject claim.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OidcCustomSub
            Successfully retrieved OIDC customization

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.oidc.get_custom_oidc_sub_claim_for_repo(
                owner="owner",
                repo="repo",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_custom_oidc_sub_claim_for_repo(
            owner, repo, request_options=request_options
        )
        return _response.data

    async def set_custom_oidc_sub_claim_for_repo(
        self,
        owner: str,
        repo: str,
        *,
        use_default: typing.Optional[bool] = OMIT,
        include_claim_keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sets the customization template for an OpenID Connect (OIDC) subject claim.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        use_default : typing.Optional[bool]

        include_claim_keys : typing.Optional[typing.Sequence[str]]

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
            await client.oidc.set_custom_oidc_sub_claim_for_repo(
                owner="owner",
                repo="repo",
                use_default=True,
                include_claim_keys=["example_value"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_custom_oidc_sub_claim_for_repo(
            owner, repo, use_default=use_default, include_claim_keys=include_claim_keys, request_options=request_options
        )
        return _response.data

    async def get_custom_oidc_sub_claim_for_org(
        self, org: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OidcCustomSubOrg:
        """
        Gets the customization template for an OpenID Connect (OIDC) subject claim for an organization.

        Parameters
        ----------
        org : str
            The organization name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OidcCustomSubOrg
            Successfully retrieved OIDC customization

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.oidc.get_custom_oidc_sub_claim_for_org(
                org="org",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_custom_oidc_sub_claim_for_org(org, request_options=request_options)
        return _response.data

    async def set_custom_oidc_sub_claim_for_org(
        self,
        org: str,
        *,
        include_claim_keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creates or updates the customization template for an OpenID Connect (OIDC) subject claim for an organization.

        Parameters
        ----------
        org : str
            The organization name.

        include_claim_keys : typing.Optional[typing.Sequence[str]]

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
            await client.oidc.set_custom_oidc_sub_claim_for_org(
                org="org",
                include_claim_keys=["example_value"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_custom_oidc_sub_claim_for_org(
            org, include_claim_keys=include_claim_keys, request_options=request_options
        )
        return _response.data
