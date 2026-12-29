

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.capabilities import Capabilities
from ..types.model_info import ModelInfo
from ..types.recipe_info import RecipeInfo
from ..types.server_status import ServerStatus
from .raw_client import AsyncRawSystemClient, RawSystemClient


class SystemClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSystemClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSystemClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSystemClient
        """
        return self._raw_client

    def models(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[ModelInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ModelInfo]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.system.models()
        """
        _response = self._raw_client.models(request_options=request_options)
        return _response.data

    def recipes(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[RecipeInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RecipeInfo]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.system.recipes()
        """
        _response = self._raw_client.recipes(request_options=request_options)
        return _response.data

    def system_about(
        self, *, activity: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        activity : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.system.system_about()
        """
        _response = self._raw_client.system_about(activity=activity, request_options=request_options)
        return _response.data

    def capabilities(self, *, request_options: typing.Optional[RequestOptions] = None) -> Capabilities:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Capabilities
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.system.capabilities()
        """
        _response = self._raw_client.capabilities(request_options=request_options)
        return _response.data

    def server_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerStatus:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerStatus
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.system.server_status()
        """
        _response = self._raw_client.server_status(request_options=request_options)
        return _response.data


class AsyncSystemClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSystemClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSystemClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSystemClient
        """
        return self._raw_client

    async def models(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[ModelInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ModelInfo]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.system.models()


        asyncio.run(main())
        """
        _response = await self._raw_client.models(request_options=request_options)
        return _response.data

    async def recipes(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[RecipeInfo]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RecipeInfo]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.system.recipes()


        asyncio.run(main())
        """
        _response = await self._raw_client.recipes(request_options=request_options)
        return _response.data

    async def system_about(
        self, *, activity: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        activity : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.system.system_about()


        asyncio.run(main())
        """
        _response = await self._raw_client.system_about(activity=activity, request_options=request_options)
        return _response.data

    async def capabilities(self, *, request_options: typing.Optional[RequestOptions] = None) -> Capabilities:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Capabilities
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.system.capabilities()


        asyncio.run(main())
        """
        _response = await self._raw_client.capabilities(request_options=request_options)
        return _response.data

    async def server_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerStatus:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerStatus
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.system.server_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.server_status(request_options=request_options)
        return _response.data
