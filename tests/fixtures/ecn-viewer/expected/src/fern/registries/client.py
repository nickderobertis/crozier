

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.registries_list_response import RegistriesListResponse
from ..types.registry_response import RegistryResponse
from .raw_client import AsyncRawRegistriesClient, RawRegistriesClient


OMIT = typing.cast(typing.Any, ...)


class RegistriesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRegistriesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRegistriesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRegistriesClient
        """
        return self._raw_client

    def get_registry_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> RegistriesListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegistriesListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.registries.get_registry_list()
        """
        _response = self._raw_client.get_registry_list(request_options=request_options)
        return _response.data

    def create_registry(
        self,
        *,
        url: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        url : typing.Optional[str]

        is_public : typing.Optional[bool]

        username : typing.Optional[str]

        password : typing.Optional[str]

        email : typing.Optional[str]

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
        client.registries.create_registry()
        """
        _response = self._raw_client.create_registry(
            url=url,
            is_public=is_public,
            username=username,
            password=password,
            email=email,
            request_options=request_options,
        )
        return _response.data

    def get_registry(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> RegistryResponse:
        """
        Parameters
        ----------
        id : str
            Registry id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegistryResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.registries.get_registry(
            id="id",
        )
        """
        _response = self._raw_client.get_registry(id, request_options=request_options)
        return _response.data

    def delete_registry(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str
            Registry id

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
        client.registries.delete_registry(
            id="id",
        )
        """
        _response = self._raw_client.delete_registry(id, request_options=request_options)
        return _response.data

    def update_registry(
        self,
        id: str,
        *,
        url: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : str
            Registry id

        url : typing.Optional[str]

        is_public : typing.Optional[bool]

        username : typing.Optional[str]

        password : typing.Optional[str]

        email : typing.Optional[str]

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
        client.registries.update_registry(
            id="id",
        )
        """
        _response = self._raw_client.update_registry(
            id,
            url=url,
            is_public=is_public,
            username=username,
            password=password,
            email=email,
            request_options=request_options,
        )
        return _response.data


class AsyncRegistriesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRegistriesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRegistriesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRegistriesClient
        """
        return self._raw_client

    async def get_registry_list(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RegistriesListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegistriesListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.registries.get_registry_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_registry_list(request_options=request_options)
        return _response.data

    async def create_registry(
        self,
        *,
        url: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        url : typing.Optional[str]

        is_public : typing.Optional[bool]

        username : typing.Optional[str]

        password : typing.Optional[str]

        email : typing.Optional[str]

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
            await client.registries.create_registry()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_registry(
            url=url,
            is_public=is_public,
            username=username,
            password=password,
            email=email,
            request_options=request_options,
        )
        return _response.data

    async def get_registry(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RegistryResponse:
        """
        Parameters
        ----------
        id : str
            Registry id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegistryResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.registries.get_registry(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_registry(id, request_options=request_options)
        return _response.data

    async def delete_registry(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str
            Registry id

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
            await client.registries.delete_registry(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_registry(id, request_options=request_options)
        return _response.data

    async def update_registry(
        self,
        id: str,
        *,
        url: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        username: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : str
            Registry id

        url : typing.Optional[str]

        is_public : typing.Optional[bool]

        username : typing.Optional[str]

        password : typing.Optional[str]

        email : typing.Optional[str]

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
            await client.registries.update_registry(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_registry(
            id,
            url=url,
            is_public=is_public,
            username=username,
            password=password,
            email=email,
            request_options=request_options,
        )
        return _response.data
