

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.create_client_firstname import CreateClientFirstname
from ..types.create_client_lastname import CreateClientLastname
from ..types.create_client_mobile import CreateClientMobile
from ..types.return_created_client import ReturnCreatedClient
from .raw_client import AsyncRawClientClient, RawClientClient
from .types.delete_client_response import DeleteClientResponse
from .types.update_metadata_response import UpdateMetadataResponse


OMIT = typing.cast(typing.Any, ...)


class ClientClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawClientClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawClientClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawClientClient
        """
        return self._raw_client

    def create_client(
        self,
        *,
        username: str,
        email: str,
        password: str,
        mobile: typing.Optional[CreateClientMobile] = OMIT,
        firstname: typing.Optional[CreateClientFirstname] = OMIT,
        lastname: typing.Optional[CreateClientLastname] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReturnCreatedClient:
        """
        Client creation endpoint

        Parameters
        ----------
        username : str

        email : str

        password : str

        mobile : typing.Optional[CreateClientMobile]

        firstname : typing.Optional[CreateClientFirstname]

        lastname : typing.Optional[CreateClientLastname]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReturnCreatedClient
            created client

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.client.create_client(
            username="username",
            email="email",
            password="password",
        )
        """
        _response = self._raw_client.create_client(
            username=username,
            email=email,
            password=password,
            mobile=mobile,
            firstname=firstname,
            lastname=lastname,
            request_options=request_options,
        )
        return _response.data

    def provider_auth(
        self,
        *,
        username: str,
        email: str,
        password: str,
        mobile: typing.Optional[CreateClientMobile] = OMIT,
        firstname: typing.Optional[CreateClientFirstname] = OMIT,
        lastname: typing.Optional[CreateClientLastname] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReturnCreatedClient:
        """
        Client creation or login endpoint for credentials from provider

        Parameters
        ----------
        username : str

        email : str

        password : str

        mobile : typing.Optional[CreateClientMobile]

        firstname : typing.Optional[CreateClientFirstname]

        lastname : typing.Optional[CreateClientLastname]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReturnCreatedClient
            created client

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.client.provider_auth(
            username="username",
            email="email",
            password="password",
        )
        """
        _response = self._raw_client.provider_auth(
            username=username,
            email=email,
            password=password,
            mobile=mobile,
            firstname=firstname,
            lastname=lastname,
            request_options=request_options,
        )
        return _response.data

    def login(
        self,
        *,
        email: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Client login endpoint

        Parameters
        ----------
        email : typing.Optional[str]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.client.login()
        """
        _response = self._raw_client.login(email=email, password=password, request_options=request_options)
        return _response.data

    def me(self, *, authorization: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Client jwt check endpoint

        Parameters
        ----------
        authorization : str
            Access token for authentication

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.client.me(
            authorization="Authorization",
        )
        """
        _response = self._raw_client.me(authorization=authorization, request_options=request_options)
        return _response.data

    def get_client(
        self, username: str, *, authorization: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Client get endpoint

        Parameters
        ----------
        username : str
            The username of the client to retrieve

        authorization : str
            Access token for authentication

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.client.get_client(
            username="username",
            authorization="Authorization",
        )
        """
        _response = self._raw_client.get_client(username, authorization=authorization, request_options=request_options)
        return _response.data

    def update_metadata(
        self,
        *,
        authorization: str,
        firstname: str,
        lastname: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateMetadataResponse:
        """
        Client metadata update endpoint

        Parameters
        ----------
        authorization : str
            Access token for authentication

        firstname : str

        lastname : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateMetadataResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.client.update_metadata(
            authorization="Authorization",
            firstname="firstname",
            lastname="lastname",
        )
        """
        _response = self._raw_client.update_metadata(
            authorization=authorization, firstname=firstname, lastname=lastname, request_options=request_options
        )
        return _response.data

    def delete_client(
        self, *, authorization: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteClientResponse:
        """
        Client delete endpoint

        Parameters
        ----------
        authorization : str
            Access token for authentication

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteClientResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.client.delete_client(
            authorization="Authorization",
        )
        """
        _response = self._raw_client.delete_client(authorization=authorization, request_options=request_options)
        return _response.data


class AsyncClientClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawClientClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawClientClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawClientClient
        """
        return self._raw_client

    async def create_client(
        self,
        *,
        username: str,
        email: str,
        password: str,
        mobile: typing.Optional[CreateClientMobile] = OMIT,
        firstname: typing.Optional[CreateClientFirstname] = OMIT,
        lastname: typing.Optional[CreateClientLastname] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReturnCreatedClient:
        """
        Client creation endpoint

        Parameters
        ----------
        username : str

        email : str

        password : str

        mobile : typing.Optional[CreateClientMobile]

        firstname : typing.Optional[CreateClientFirstname]

        lastname : typing.Optional[CreateClientLastname]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReturnCreatedClient
            created client

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.client.create_client(
                username="username",
                email="email",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_client(
            username=username,
            email=email,
            password=password,
            mobile=mobile,
            firstname=firstname,
            lastname=lastname,
            request_options=request_options,
        )
        return _response.data

    async def provider_auth(
        self,
        *,
        username: str,
        email: str,
        password: str,
        mobile: typing.Optional[CreateClientMobile] = OMIT,
        firstname: typing.Optional[CreateClientFirstname] = OMIT,
        lastname: typing.Optional[CreateClientLastname] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReturnCreatedClient:
        """
        Client creation or login endpoint for credentials from provider

        Parameters
        ----------
        username : str

        email : str

        password : str

        mobile : typing.Optional[CreateClientMobile]

        firstname : typing.Optional[CreateClientFirstname]

        lastname : typing.Optional[CreateClientLastname]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReturnCreatedClient
            created client

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.client.provider_auth(
                username="username",
                email="email",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.provider_auth(
            username=username,
            email=email,
            password=password,
            mobile=mobile,
            firstname=firstname,
            lastname=lastname,
            request_options=request_options,
        )
        return _response.data

    async def login(
        self,
        *,
        email: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Client login endpoint

        Parameters
        ----------
        email : typing.Optional[str]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.client.login()


        asyncio.run(main())
        """
        _response = await self._raw_client.login(email=email, password=password, request_options=request_options)
        return _response.data

    async def me(self, *, authorization: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Client jwt check endpoint

        Parameters
        ----------
        authorization : str
            Access token for authentication

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.client.me(
                authorization="Authorization",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.me(authorization=authorization, request_options=request_options)
        return _response.data

    async def get_client(
        self, username: str, *, authorization: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Client get endpoint

        Parameters
        ----------
        username : str
            The username of the client to retrieve

        authorization : str
            Access token for authentication

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.client.get_client(
                username="username",
                authorization="Authorization",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_client(
            username, authorization=authorization, request_options=request_options
        )
        return _response.data

    async def update_metadata(
        self,
        *,
        authorization: str,
        firstname: str,
        lastname: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateMetadataResponse:
        """
        Client metadata update endpoint

        Parameters
        ----------
        authorization : str
            Access token for authentication

        firstname : str

        lastname : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateMetadataResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.client.update_metadata(
                authorization="Authorization",
                firstname="firstname",
                lastname="lastname",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_metadata(
            authorization=authorization, firstname=firstname, lastname=lastname, request_options=request_options
        )
        return _response.data

    async def delete_client(
        self, *, authorization: str, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteClientResponse:
        """
        Client delete endpoint

        Parameters
        ----------
        authorization : str
            Access token for authentication

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteClientResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.client.delete_client(
                authorization="Authorization",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_client(authorization=authorization, request_options=request_options)
        return _response.data
