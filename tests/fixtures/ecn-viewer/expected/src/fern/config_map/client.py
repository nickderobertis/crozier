

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.config_map_list_response import ConfigMapListResponse
from ..types.config_map_response import ConfigMapResponse
from .raw_client import AsyncRawConfigMapClient, RawConfigMapClient


OMIT = typing.cast(typing.Any, ...)


class ConfigMapClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawConfigMapClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawConfigMapClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawConfigMapClient
        """
        return self._raw_client

    def list_config_maps(self, *, request_options: typing.Optional[RequestOptions] = None) -> ConfigMapListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigMapListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.config_map.list_config_maps()
        """
        _response = self._raw_client.list_config_maps(request_options=request_options)
        return _response.data

    def create_config_map(
        self, *, name: str, data: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> ConfigMapResponse:
        """
        Parameters
        ----------
        name : str

        data : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigMapResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.config_map.create_config_map(
            name="name",
            data={"key": "value"},
        )
        """
        _response = self._raw_client.create_config_map(name=name, data=data, request_options=request_options)
        return _response.data

    def create_config_map_from_yaml(
        self, *, config_map: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> ConfigMapResponse:
        """
        Parameters
        ----------
        config_map : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigMapResponse
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.config_map.create_config_map_from_yaml()
        """
        _response = self._raw_client.create_config_map_from_yaml(config_map=config_map, request_options=request_options)
        return _response.data

    def get_config_map(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ConfigMapResponse:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigMapResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.config_map.get_config_map(
            name="name",
        )
        """
        _response = self._raw_client.get_config_map(name, request_options=request_options)
        return _response.data

    def delete_config_map(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        name : str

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
        client.config_map.delete_config_map(
            name="name",
        )
        """
        _response = self._raw_client.delete_config_map(name, request_options=request_options)
        return _response.data

    def update_config_map(
        self, name: str, *, data: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> ConfigMapResponse:
        """
        Parameters
        ----------
        name : str

        data : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigMapResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.config_map.update_config_map(
            name="name",
            data={"key": "value"},
        )
        """
        _response = self._raw_client.update_config_map(name, data=data, request_options=request_options)
        return _response.data

    def update_config_map_from_yaml(
        self,
        name: str,
        *,
        config_map: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConfigMapResponse:
        """
        Parameters
        ----------
        name : str

        config_map : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigMapResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.config_map.update_config_map_from_yaml(
            name="name",
        )
        """
        _response = self._raw_client.update_config_map_from_yaml(
            name, config_map=config_map, request_options=request_options
        )
        return _response.data


class AsyncConfigMapClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawConfigMapClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawConfigMapClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawConfigMapClient
        """
        return self._raw_client

    async def list_config_maps(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ConfigMapListResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigMapListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.config_map.list_config_maps()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_config_maps(request_options=request_options)
        return _response.data

    async def create_config_map(
        self, *, name: str, data: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> ConfigMapResponse:
        """
        Parameters
        ----------
        name : str

        data : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigMapResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.config_map.create_config_map(
                name="name",
                data={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_config_map(name=name, data=data, request_options=request_options)
        return _response.data

    async def create_config_map_from_yaml(
        self, *, config_map: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> ConfigMapResponse:
        """
        Parameters
        ----------
        config_map : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigMapResponse
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.config_map.create_config_map_from_yaml()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_config_map_from_yaml(
            config_map=config_map, request_options=request_options
        )
        return _response.data

    async def get_config_map(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ConfigMapResponse:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigMapResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.config_map.get_config_map(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_config_map(name, request_options=request_options)
        return _response.data

    async def delete_config_map(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        name : str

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
            await client.config_map.delete_config_map(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_config_map(name, request_options=request_options)
        return _response.data

    async def update_config_map(
        self, name: str, *, data: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> ConfigMapResponse:
        """
        Parameters
        ----------
        name : str

        data : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigMapResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.config_map.update_config_map(
                name="name",
                data={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_config_map(name, data=data, request_options=request_options)
        return _response.data

    async def update_config_map_from_yaml(
        self,
        name: str,
        *,
        config_map: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConfigMapResponse:
        """
        Parameters
        ----------
        name : str

        config_map : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConfigMapResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.config_map.update_config_map_from_yaml(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_config_map_from_yaml(
            name, config_map=config_map, request_options=request_options
        )
        return _response.data
