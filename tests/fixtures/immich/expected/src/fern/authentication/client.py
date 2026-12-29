

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.auth_status_response_dto import AuthStatusResponseDto
from ..types.login_response_dto import LoginResponseDto
from ..types.logout_response_dto import LogoutResponseDto
from ..types.o_auth_authorize_response_dto import OAuthAuthorizeResponseDto
from ..types.user_admin_response_dto import UserAdminResponseDto
from ..types.validate_access_token_response_dto import ValidateAccessTokenResponseDto
from .raw_client import AsyncRawAuthenticationClient, RawAuthenticationClient


OMIT = typing.cast(typing.Any, ...)


class AuthenticationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthenticationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthenticationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthenticationClient
        """
        return self._raw_client

    def sign_up_admin(
        self, *, email: str, name: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UserAdminResponseDto:
        """
        Create the first admin user in the system.

        Parameters
        ----------
        email : str
            User email

        name : str
            User name

        password : str
            User password

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserAdminResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.sign_up_admin(
            email="testuser@email.com",
            name="Admin",
            password="password",
        )
        """
        _response = self._raw_client.sign_up_admin(
            email=email, name=name, password=password, request_options=request_options
        )
        return _response.data

    def change_password(
        self,
        *,
        new_password: str,
        password: str,
        invalidate_sessions: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserAdminResponseDto:
        """
        Change the password of the current user.

        Parameters
        ----------
        new_password : str
            New password (min 8 characters)

        password : str
            Current password

        invalidate_sessions : typing.Optional[bool]
            Invalidate all other sessions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserAdminResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.change_password(
            new_password="password",
            password="password",
        )
        """
        _response = self._raw_client.change_password(
            new_password=new_password,
            password=password,
            invalidate_sessions=invalidate_sessions,
            request_options=request_options,
        )
        return _response.data

    def login(
        self, *, email: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> LoginResponseDto:
        """
        Login with username and password and receive a session token.

        Parameters
        ----------
        email : str
            User email

        password : str
            User password

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LoginResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.login(
            email="testuser@email.com",
            password="password",
        )
        """
        _response = self._raw_client.login(email=email, password=password, request_options=request_options)
        return _response.data

    def logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> LogoutResponseDto:
        """
        Logout the current user and invalidate the session token.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LogoutResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.logout()
        """
        _response = self._raw_client.logout(request_options=request_options)
        return _response.data

    def setup_pin_code(self, *, pin_code: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Setup a new pin code for the current user.

        Parameters
        ----------
        pin_code : str
            PIN code (4-6 digits)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.setup_pin_code(
            pin_code="123456",
        )
        """
        _response = self._raw_client.setup_pin_code(pin_code=pin_code, request_options=request_options)
        return _response.data

    def change_pin_code(
        self,
        *,
        new_pin_code: str,
        password: typing.Optional[str] = OMIT,
        pin_code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Change the pin code for the current user.

        Parameters
        ----------
        new_pin_code : str
            New PIN code (4-6 digits)

        password : typing.Optional[str]
            User password (required if PIN code is not provided)

        pin_code : typing.Optional[str]
            New PIN code (4-6 digits)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.change_pin_code(
            new_pin_code="newPinCode",
        )
        """
        _response = self._raw_client.change_pin_code(
            new_pin_code=new_pin_code, password=password, pin_code=pin_code, request_options=request_options
        )
        return _response.data

    def reset_pin_code(
        self,
        *,
        password: typing.Optional[str] = OMIT,
        pin_code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Reset the pin code for the current user by providing the account password

        Parameters
        ----------
        password : typing.Optional[str]
            User password (required if PIN code is not provided)

        pin_code : typing.Optional[str]
            New PIN code (4-6 digits)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.reset_pin_code()
        """
        _response = self._raw_client.reset_pin_code(
            password=password, pin_code=pin_code, request_options=request_options
        )
        return _response.data

    def lock_auth_session(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Remove elevated access to locked assets from the current session.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.lock_auth_session()
        """
        _response = self._raw_client.lock_auth_session(request_options=request_options)
        return _response.data

    def unlock_auth_session(
        self,
        *,
        password: typing.Optional[str] = OMIT,
        pin_code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Temporarily grant the session elevated access to locked assets by providing the correct PIN code.

        Parameters
        ----------
        password : typing.Optional[str]
            User password (required if PIN code is not provided)

        pin_code : typing.Optional[str]
            New PIN code (4-6 digits)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.unlock_auth_session()
        """
        _response = self._raw_client.unlock_auth_session(
            password=password, pin_code=pin_code, request_options=request_options
        )
        return _response.data

    def get_auth_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> AuthStatusResponseDto:
        """
        Get information about the current session, including whether the user has a password, and if the session can access locked assets.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthStatusResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.get_auth_status()
        """
        _response = self._raw_client.get_auth_status(request_options=request_options)
        return _response.data

    def validate_access_token(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ValidateAccessTokenResponseDto:
        """
        Validate the current authorization method is still valid.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidateAccessTokenResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.validate_access_token()
        """
        _response = self._raw_client.validate_access_token(request_options=request_options)
        return _response.data

    def start_o_auth(
        self,
        *,
        redirect_uri: str,
        code_challenge: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OAuthAuthorizeResponseDto:
        """
        Initiate the OAuth authorization process.

        Parameters
        ----------
        redirect_uri : str
            OAuth redirect URI

        code_challenge : typing.Optional[str]
            OAuth code challenge (PKCE)

        state : typing.Optional[str]
            OAuth state parameter

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthAuthorizeResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.start_o_auth(
            redirect_uri="redirectUri",
        )
        """
        _response = self._raw_client.start_o_auth(
            redirect_uri=redirect_uri, code_challenge=code_challenge, state=state, request_options=request_options
        )
        return _response.data

    def logout_o_auth(self, *, logout_token: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Logout the OAuth account and invalidate the session specified by the sid claim or all sessions if the sid claim is not present.

        Parameters
        ----------
        logout_token : str
            OAuth logout token

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.logout_o_auth(
            logout_token="logout_token",
        )
        """
        _response = self._raw_client.logout_o_auth(logout_token=logout_token, request_options=request_options)
        return _response.data

    def finish_o_auth(
        self,
        *,
        url: str,
        code_verifier: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LoginResponseDto:
        """
        Complete the OAuth authorization process by exchanging the authorization code for a session token.

        Parameters
        ----------
        url : str
            OAuth callback URL

        code_verifier : typing.Optional[str]
            OAuth code verifier (PKCE)

        state : typing.Optional[str]
            OAuth state parameter

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LoginResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.finish_o_auth(
            url="url",
        )
        """
        _response = self._raw_client.finish_o_auth(
            url=url, code_verifier=code_verifier, state=state, request_options=request_options
        )
        return _response.data

    def link_o_auth_account(
        self,
        *,
        url: str,
        code_verifier: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserAdminResponseDto:
        """
        Link an OAuth account to the authenticated user.

        Parameters
        ----------
        url : str
            OAuth callback URL

        code_verifier : typing.Optional[str]
            OAuth code verifier (PKCE)

        state : typing.Optional[str]
            OAuth state parameter

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserAdminResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.link_o_auth_account(
            url="url",
        )
        """
        _response = self._raw_client.link_o_auth_account(
            url=url, code_verifier=code_verifier, state=state, request_options=request_options
        )
        return _response.data

    def redirect_o_auth_to_mobile(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Requests to this URL are automatically forwarded to the mobile app, and is used in some cases for OAuth redirecting.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.redirect_o_auth_to_mobile()
        """
        _response = self._raw_client.redirect_o_auth_to_mobile(request_options=request_options)
        return _response.data

    def unlink_o_auth_account(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserAdminResponseDto:
        """
        Unlink the OAuth account from the authenticated user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserAdminResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.authentication.unlink_o_auth_account()
        """
        _response = self._raw_client.unlink_o_auth_account(request_options=request_options)
        return _response.data


class AsyncAuthenticationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthenticationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthenticationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthenticationClient
        """
        return self._raw_client

    async def sign_up_admin(
        self, *, email: str, name: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> UserAdminResponseDto:
        """
        Create the first admin user in the system.

        Parameters
        ----------
        email : str
            User email

        name : str
            User name

        password : str
            User password

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserAdminResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.sign_up_admin(
                email="testuser@email.com",
                name="Admin",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sign_up_admin(
            email=email, name=name, password=password, request_options=request_options
        )
        return _response.data

    async def change_password(
        self,
        *,
        new_password: str,
        password: str,
        invalidate_sessions: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserAdminResponseDto:
        """
        Change the password of the current user.

        Parameters
        ----------
        new_password : str
            New password (min 8 characters)

        password : str
            Current password

        invalidate_sessions : typing.Optional[bool]
            Invalidate all other sessions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserAdminResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.change_password(
                new_password="password",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.change_password(
            new_password=new_password,
            password=password,
            invalidate_sessions=invalidate_sessions,
            request_options=request_options,
        )
        return _response.data

    async def login(
        self, *, email: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> LoginResponseDto:
        """
        Login with username and password and receive a session token.

        Parameters
        ----------
        email : str
            User email

        password : str
            User password

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LoginResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.login(
                email="testuser@email.com",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.login(email=email, password=password, request_options=request_options)
        return _response.data

    async def logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> LogoutResponseDto:
        """
        Logout the current user and invalidate the session token.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LogoutResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.logout()


        asyncio.run(main())
        """
        _response = await self._raw_client.logout(request_options=request_options)
        return _response.data

    async def setup_pin_code(self, *, pin_code: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Setup a new pin code for the current user.

        Parameters
        ----------
        pin_code : str
            PIN code (4-6 digits)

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.setup_pin_code(
                pin_code="123456",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.setup_pin_code(pin_code=pin_code, request_options=request_options)
        return _response.data

    async def change_pin_code(
        self,
        *,
        new_pin_code: str,
        password: typing.Optional[str] = OMIT,
        pin_code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Change the pin code for the current user.

        Parameters
        ----------
        new_pin_code : str
            New PIN code (4-6 digits)

        password : typing.Optional[str]
            User password (required if PIN code is not provided)

        pin_code : typing.Optional[str]
            New PIN code (4-6 digits)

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.change_pin_code(
                new_pin_code="newPinCode",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.change_pin_code(
            new_pin_code=new_pin_code, password=password, pin_code=pin_code, request_options=request_options
        )
        return _response.data

    async def reset_pin_code(
        self,
        *,
        password: typing.Optional[str] = OMIT,
        pin_code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Reset the pin code for the current user by providing the account password

        Parameters
        ----------
        password : typing.Optional[str]
            User password (required if PIN code is not provided)

        pin_code : typing.Optional[str]
            New PIN code (4-6 digits)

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.reset_pin_code()


        asyncio.run(main())
        """
        _response = await self._raw_client.reset_pin_code(
            password=password, pin_code=pin_code, request_options=request_options
        )
        return _response.data

    async def lock_auth_session(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Remove elevated access to locked assets from the current session.

        Parameters
        ----------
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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.lock_auth_session()


        asyncio.run(main())
        """
        _response = await self._raw_client.lock_auth_session(request_options=request_options)
        return _response.data

    async def unlock_auth_session(
        self,
        *,
        password: typing.Optional[str] = OMIT,
        pin_code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Temporarily grant the session elevated access to locked assets by providing the correct PIN code.

        Parameters
        ----------
        password : typing.Optional[str]
            User password (required if PIN code is not provided)

        pin_code : typing.Optional[str]
            New PIN code (4-6 digits)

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.unlock_auth_session()


        asyncio.run(main())
        """
        _response = await self._raw_client.unlock_auth_session(
            password=password, pin_code=pin_code, request_options=request_options
        )
        return _response.data

    async def get_auth_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthStatusResponseDto:
        """
        Get information about the current session, including whether the user has a password, and if the session can access locked assets.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthStatusResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.get_auth_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_auth_status(request_options=request_options)
        return _response.data

    async def validate_access_token(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ValidateAccessTokenResponseDto:
        """
        Validate the current authorization method is still valid.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidateAccessTokenResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.validate_access_token()


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_access_token(request_options=request_options)
        return _response.data

    async def start_o_auth(
        self,
        *,
        redirect_uri: str,
        code_challenge: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OAuthAuthorizeResponseDto:
        """
        Initiate the OAuth authorization process.

        Parameters
        ----------
        redirect_uri : str
            OAuth redirect URI

        code_challenge : typing.Optional[str]
            OAuth code challenge (PKCE)

        state : typing.Optional[str]
            OAuth state parameter

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthAuthorizeResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.start_o_auth(
                redirect_uri="redirectUri",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_o_auth(
            redirect_uri=redirect_uri, code_challenge=code_challenge, state=state, request_options=request_options
        )
        return _response.data

    async def logout_o_auth(
        self, *, logout_token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Logout the OAuth account and invalidate the session specified by the sid claim or all sessions if the sid claim is not present.

        Parameters
        ----------
        logout_token : str
            OAuth logout token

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.logout_o_auth(
                logout_token="logout_token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.logout_o_auth(logout_token=logout_token, request_options=request_options)
        return _response.data

    async def finish_o_auth(
        self,
        *,
        url: str,
        code_verifier: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LoginResponseDto:
        """
        Complete the OAuth authorization process by exchanging the authorization code for a session token.

        Parameters
        ----------
        url : str
            OAuth callback URL

        code_verifier : typing.Optional[str]
            OAuth code verifier (PKCE)

        state : typing.Optional[str]
            OAuth state parameter

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LoginResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.finish_o_auth(
                url="url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.finish_o_auth(
            url=url, code_verifier=code_verifier, state=state, request_options=request_options
        )
        return _response.data

    async def link_o_auth_account(
        self,
        *,
        url: str,
        code_verifier: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserAdminResponseDto:
        """
        Link an OAuth account to the authenticated user.

        Parameters
        ----------
        url : str
            OAuth callback URL

        code_verifier : typing.Optional[str]
            OAuth code verifier (PKCE)

        state : typing.Optional[str]
            OAuth state parameter

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserAdminResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.link_o_auth_account(
                url="url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.link_o_auth_account(
            url=url, code_verifier=code_verifier, state=state, request_options=request_options
        )
        return _response.data

    async def redirect_o_auth_to_mobile(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Requests to this URL are automatically forwarded to the mobile app, and is used in some cases for OAuth redirecting.

        Parameters
        ----------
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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.redirect_o_auth_to_mobile()


        asyncio.run(main())
        """
        _response = await self._raw_client.redirect_o_auth_to_mobile(request_options=request_options)
        return _response.data

    async def unlink_o_auth_account(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserAdminResponseDto:
        """
        Unlink the OAuth account from the authenticated user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserAdminResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication.unlink_o_auth_account()


        asyncio.run(main())
        """
        _response = await self._raw_client.unlink_o_auth_account(request_options=request_options)
        return _response.data
