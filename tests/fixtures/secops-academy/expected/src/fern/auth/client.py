

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.auth_response import AuthResponse
from .raw_client import AsyncRawAuthClient, RawAuthClient


OMIT = typing.cast(typing.Any, ...)


class AuthClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthClient
        """
        return self._raw_client

    def register_user(
        self, *, name: str, email: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthResponse:
        """
        Crea una cuenta de estudiante en la plataforma.

        Parameters
        ----------
        name : str

        email : str

        password : str
            Mínimo 8 caracteres, debe incluir letras y números.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthResponse
            Usuario registrado exitosamente

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.auth.register_user(
            name="Ana Gómez",
            email="ana.gomez@example.com",
            password="SecurePass123!",
        )
        """
        _response = self._raw_client.register_user(
            name=name, email=email, password=password, request_options=request_options
        )
        return _response.data

    def login_user(
        self, *, email: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthResponse:
        """
        Autentica al usuario y retorna un token JWT.

        Parameters
        ----------
        email : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthResponse
            Inicio de sesión exitoso

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.auth.login_user(
            email="ana.gomez@example.com",
            password="SecurePass123!",
        )
        """
        _response = self._raw_client.login_user(email=email, password=password, request_options=request_options)
        return _response.data


class AsyncAuthClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthClient
        """
        return self._raw_client

    async def register_user(
        self, *, name: str, email: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthResponse:
        """
        Crea una cuenta de estudiante en la plataforma.

        Parameters
        ----------
        name : str

        email : str

        password : str
            Mínimo 8 caracteres, debe incluir letras y números.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthResponse
            Usuario registrado exitosamente

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auth.register_user(
                name="Ana Gómez",
                email="ana.gomez@example.com",
                password="SecurePass123!",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.register_user(
            name=name, email=email, password=password, request_options=request_options
        )
        return _response.data

    async def login_user(
        self, *, email: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthResponse:
        """
        Autentica al usuario y retorna un token JWT.

        Parameters
        ----------
        email : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthResponse
            Inicio de sesión exitoso

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auth.login_user(
                email="ana.gomez@example.com",
                password="SecurePass123!",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.login_user(email=email, password=password, request_options=request_options)
        return _response.data
