

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawHomeApiClient, RawHomeApiClient


class HomeApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawHomeApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawHomeApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawHomeApiClient
        """
        return self._raw_client

    def get_ver(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.home_api.get_ver()
        """
        _response = self._raw_client.get_ver(request_options=request_options)
        return _response.data

    def get_user_roles(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.home_api.get_user_roles()
        """
        _response = self._raw_client.get_user_roles(request_options=request_options)
        return _response.data

    def is_admin(self, *, request_options: typing.Optional[RequestOptions] = None) -> bool:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.home_api.is_admin()
        """
        _response = self._raw_client.is_admin(request_options=request_options)
        return _response.data

    def get_home(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.home_api.get_home()
        """
        _response = self._raw_client.get_home(request_options=request_options)
        return _response.data


class AsyncHomeApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawHomeApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawHomeApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawHomeApiClient
        """
        return self._raw_client

    async def get_ver(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.home_api.get_ver()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_ver(request_options=request_options)
        return _response.data

    async def get_user_roles(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.home_api.get_user_roles()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_roles(request_options=request_options)
        return _response.data

    async def is_admin(self, *, request_options: typing.Optional[RequestOptions] = None) -> bool:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.home_api.is_admin()


        asyncio.run(main())
        """
        _response = await self._raw_client.is_admin(request_options=request_options)
        return _response.data

    async def get_home(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.home_api.get_home()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_home(request_options=request_options)
        return _response.data
