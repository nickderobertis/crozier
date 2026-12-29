

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.basic_result import BasicResult
from ..types.invite_result import InviteResult
from .raw_client import AsyncRawRegistrationClient, RawRegistrationClient


OMIT = typing.cast(typing.Any, ...)


class RegistrationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRegistrationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRegistrationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRegistrationClient
        """
        return self._raw_client

    def open_signup_register(
        self,
        *,
        login: str,
        password: str,
        invite: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BasicResult:
        """
        Create a new account.

        Parameters
        ----------
        login : str

        password : str

        invite : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.registration.open_signup_register(
            login="login",
            password="password",
        )
        """
        _response = self._raw_client.open_signup_register(
            login=login, password=password, invite=invite, request_options=request_options
        )
        return _response.data

    def admin_signup_newinivite(
        self, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> InviteResult:
        """
        When signup mode is set to "invite", sharry requires an
        invitation key when signing up. These keys can be created
        here. Creating such keys requires an admin user. It also asks
        for a password that must be set in the configuration file.

        Parameters
        ----------
        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InviteResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.registration.admin_signup_newinivite(
            password="password",
        )
        """
        _response = self._raw_client.admin_signup_newinivite(password=password, request_options=request_options)
        return _response.data


class AsyncRegistrationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRegistrationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRegistrationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRegistrationClient
        """
        return self._raw_client

    async def open_signup_register(
        self,
        *,
        login: str,
        password: str,
        invite: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BasicResult:
        """
        Create a new account.

        Parameters
        ----------
        login : str

        password : str

        invite : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.registration.open_signup_register(
                login="login",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.open_signup_register(
            login=login, password=password, invite=invite, request_options=request_options
        )
        return _response.data

    async def admin_signup_newinivite(
        self, *, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> InviteResult:
        """
        When signup mode is set to "invite", sharry requires an
        invitation key when signing up. These keys can be created
        here. Creating such keys requires an admin user. It also asks
        for a password that must be set in the configuration file.

        Parameters
        ----------
        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InviteResult
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.registration.admin_signup_newinivite(
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_signup_newinivite(password=password, request_options=request_options)
        return _response.data
