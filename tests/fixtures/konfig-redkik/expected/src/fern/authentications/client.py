

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.access_token import AccessToken
from ..types.o_auth_token_response import OAuthTokenResponse
from ..types.render_data_response import RenderDataResponse
from .raw_client import AsyncRawAuthenticationsClient, RawAuthenticationsClient


OMIT = typing.cast(typing.Any, ...)


class AuthenticationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthenticationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthenticationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthenticationsClient
        """
        return self._raw_client

    def oauth_authorize(
        self,
        *,
        response_type: str,
        client_id: str,
        redirect_uri: typing.Optional[str] = None,
        scope: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        code_challenge: typing.Optional[str] = None,
        code_challenge_method: typing.Optional[str] = None,
        error_code: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RenderDataResponse:
        """
        Parameters
        ----------
        response_type : str

        client_id : str

        redirect_uri : typing.Optional[str]

        scope : typing.Optional[str]

        state : typing.Optional[str]

        code_challenge : typing.Optional[str]

        code_challenge_method : typing.Optional[str]

        error_code : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderDataResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.authentications.oauth_authorize(
            response_type="response_type",
            client_id="client_id",
        )
        """
        _response = self._raw_client.oauth_authorize(
            response_type=response_type,
            client_id=client_id,
            redirect_uri=redirect_uri,
            scope=scope,
            state=state,
            code_challenge=code_challenge,
            code_challenge_method=code_challenge_method,
            error_code=error_code,
            request_options=request_options,
        )
        return _response.data

    def oauth_forgotten(
        self, *, code: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> RenderDataResponse:
        """
        Parameters
        ----------
        code : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderDataResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.authentications.oauth_forgotten()
        """
        _response = self._raw_client.oauth_forgotten(code=code, request_options=request_options)
        return _response.data

    def oauth_login(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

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
        client.authentications.oauth_login(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.oauth_login(request=request, request_options=request_options)
        return _response.data

    def oauth_reset_request(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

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
        client.authentications.oauth_reset_request(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.oauth_reset_request(request=request, request_options=request_options)
        return _response.data

    def oauth_access_token_request(
        self,
        *,
        grant_type: str,
        authorization: typing.Optional[str] = None,
        client_id: typing.Optional[str] = OMIT,
        client_secret: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        refresh_token: typing.Optional[str] = OMIT,
        code: typing.Optional[str] = OMIT,
        redirect_uri: typing.Optional[str] = OMIT,
        code_verifier: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OAuthTokenResponse:
        """
        Parameters
        ----------
        grant_type : str

        authorization : typing.Optional[str]

        client_id : typing.Optional[str]

        client_secret : typing.Optional[str]

        email : typing.Optional[str]

        password : typing.Optional[str]

        refresh_token : typing.Optional[str]

        code : typing.Optional[str]

        redirect_uri : typing.Optional[str]

        code_verifier : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthTokenResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.authentications.oauth_access_token_request(
            grant_type="grant_type",
        )
        """
        _response = self._raw_client.oauth_access_token_request(
            grant_type=grant_type,
            authorization=authorization,
            client_id=client_id,
            client_secret=client_secret,
            email=email,
            password=password,
            refresh_token=refresh_token,
            code=code,
            redirect_uri=redirect_uri,
            code_verifier=code_verifier,
            request_options=request_options,
        )
        return _response.data

    def oauth_exchange(
        self, *, authorization: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AccessToken:
        """
        Parameters
        ----------
        authorization : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccessToken
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.authentications.oauth_exchange()
        """
        _response = self._raw_client.oauth_exchange(authorization=authorization, request_options=request_options)
        return _response.data

    def oauth_logout(
        self, *, authorization: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        authorization : typing.Optional[str]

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
        client.authentications.oauth_logout()
        """
        _response = self._raw_client.oauth_logout(authorization=authorization, request_options=request_options)
        return _response.data

    def oauth_mfa_form(
        self,
        *,
        code: typing.Optional[str] = None,
        csrf_token: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        error: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        code : typing.Optional[str]

        csrf_token : typing.Optional[str]

        state : typing.Optional[str]

        error : typing.Optional[str]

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
        client.authentications.oauth_mfa_form()
        """
        _response = self._raw_client.oauth_mfa_form(
            code=code, csrf_token=csrf_token, state=state, error=error, request_options=request_options
        )
        return _response.data

    def oauth_check_mfa_code(
        self,
        *,
        mfa_code: str,
        csrf_token: str,
        code: str,
        state: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        mfa_code : str

        csrf_token : str

        code : str

        state : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.authentications.oauth_check_mfa_code(
            mfa_code="mfaCode",
            csrf_token="csrf_token",
            code="code",
            state="state",
        )
        """
        _response = self._raw_client.oauth_check_mfa_code(
            mfa_code=mfa_code, csrf_token=csrf_token, code=code, state=state, request_options=request_options
        )
        return _response.data


class AsyncAuthenticationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthenticationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthenticationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthenticationsClient
        """
        return self._raw_client

    async def oauth_authorize(
        self,
        *,
        response_type: str,
        client_id: str,
        redirect_uri: typing.Optional[str] = None,
        scope: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        code_challenge: typing.Optional[str] = None,
        code_challenge_method: typing.Optional[str] = None,
        error_code: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RenderDataResponse:
        """
        Parameters
        ----------
        response_type : str

        client_id : str

        redirect_uri : typing.Optional[str]

        scope : typing.Optional[str]

        state : typing.Optional[str]

        code_challenge : typing.Optional[str]

        code_challenge_method : typing.Optional[str]

        error_code : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderDataResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentications.oauth_authorize(
                response_type="response_type",
                client_id="client_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.oauth_authorize(
            response_type=response_type,
            client_id=client_id,
            redirect_uri=redirect_uri,
            scope=scope,
            state=state,
            code_challenge=code_challenge,
            code_challenge_method=code_challenge_method,
            error_code=error_code,
            request_options=request_options,
        )
        return _response.data

    async def oauth_forgotten(
        self, *, code: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> RenderDataResponse:
        """
        Parameters
        ----------
        code : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RenderDataResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentications.oauth_forgotten()


        asyncio.run(main())
        """
        _response = await self._raw_client.oauth_forgotten(code=code, request_options=request_options)
        return _response.data

    async def oauth_login(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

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
            await client.authentications.oauth_login(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.oauth_login(request=request, request_options=request_options)
        return _response.data

    async def oauth_reset_request(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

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
            await client.authentications.oauth_reset_request(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.oauth_reset_request(request=request, request_options=request_options)
        return _response.data

    async def oauth_access_token_request(
        self,
        *,
        grant_type: str,
        authorization: typing.Optional[str] = None,
        client_id: typing.Optional[str] = OMIT,
        client_secret: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        refresh_token: typing.Optional[str] = OMIT,
        code: typing.Optional[str] = OMIT,
        redirect_uri: typing.Optional[str] = OMIT,
        code_verifier: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OAuthTokenResponse:
        """
        Parameters
        ----------
        grant_type : str

        authorization : typing.Optional[str]

        client_id : typing.Optional[str]

        client_secret : typing.Optional[str]

        email : typing.Optional[str]

        password : typing.Optional[str]

        refresh_token : typing.Optional[str]

        code : typing.Optional[str]

        redirect_uri : typing.Optional[str]

        code_verifier : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OAuthTokenResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentications.oauth_access_token_request(
                grant_type="grant_type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.oauth_access_token_request(
            grant_type=grant_type,
            authorization=authorization,
            client_id=client_id,
            client_secret=client_secret,
            email=email,
            password=password,
            refresh_token=refresh_token,
            code=code,
            redirect_uri=redirect_uri,
            code_verifier=code_verifier,
            request_options=request_options,
        )
        return _response.data

    async def oauth_exchange(
        self, *, authorization: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AccessToken:
        """
        Parameters
        ----------
        authorization : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccessToken
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentications.oauth_exchange()


        asyncio.run(main())
        """
        _response = await self._raw_client.oauth_exchange(authorization=authorization, request_options=request_options)
        return _response.data

    async def oauth_logout(
        self, *, authorization: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        authorization : typing.Optional[str]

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
            await client.authentications.oauth_logout()


        asyncio.run(main())
        """
        _response = await self._raw_client.oauth_logout(authorization=authorization, request_options=request_options)
        return _response.data

    async def oauth_mfa_form(
        self,
        *,
        code: typing.Optional[str] = None,
        csrf_token: typing.Optional[str] = None,
        state: typing.Optional[str] = None,
        error: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        code : typing.Optional[str]

        csrf_token : typing.Optional[str]

        state : typing.Optional[str]

        error : typing.Optional[str]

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
            await client.authentications.oauth_mfa_form()


        asyncio.run(main())
        """
        _response = await self._raw_client.oauth_mfa_form(
            code=code, csrf_token=csrf_token, state=state, error=error, request_options=request_options
        )
        return _response.data

    async def oauth_check_mfa_code(
        self,
        *,
        mfa_code: str,
        csrf_token: str,
        code: str,
        state: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        mfa_code : str

        csrf_token : str

        code : str

        state : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentications.oauth_check_mfa_code(
                mfa_code="mfaCode",
                csrf_token="csrf_token",
                code="code",
                state="state",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.oauth_check_mfa_code(
            mfa_code=mfa_code, csrf_token=csrf_token, code=code, state=state, request_options=request_options
        )
        return _response.data
