

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.volume_mount import VolumeMount
from .raw_client import AsyncRawVolumeMountsClient, RawVolumeMountsClient
from .types.get_volume_mount_link_response import GetVolumeMountLinkResponse


OMIT = typing.cast(typing.Any, ...)


class VolumeMountsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVolumeMountsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVolumeMountsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVolumeMountsClient
        """
        return self._raw_client

    def list_volume_mounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[VolumeMount]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[VolumeMount]
            List of volume mounts

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.volume_mounts.list_volume_mounts()
        """
        _response = self._raw_client.list_volume_mounts(request_options=request_options)
        return _response.data

    def create_volume_mount(
        self,
        *,
        name: str,
        secret_name: typing.Optional[str] = OMIT,
        config_map_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VolumeMount:
        """
        Parameters
        ----------
        name : str

        secret_name : typing.Optional[str]

        config_map_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VolumeMount
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.volume_mounts.create_volume_mount(
            name="name",
        )
        """
        _response = self._raw_client.create_volume_mount(
            name=name, secret_name=secret_name, config_map_name=config_map_name, request_options=request_options
        )
        return _response.data

    def create_volume_mount_yaml(self, *, request_options: typing.Optional[RequestOptions] = None) -> VolumeMount:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VolumeMount
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.volume_mounts.create_volume_mount_yaml()
        """
        _response = self._raw_client.create_volume_mount_yaml(request_options=request_options)
        return _response.data

    def get_volume_mount(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> VolumeMount:
        """
        Parameters
        ----------
        name : str
            Volume mount name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VolumeMount
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.volume_mounts.get_volume_mount(
            name="name",
        )
        """
        _response = self._raw_client.get_volume_mount(name, request_options=request_options)
        return _response.data

    def delete_volume_mount(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        name : str
            Volume mount name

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
        client.volume_mounts.delete_volume_mount(
            name="name",
        )
        """
        _response = self._raw_client.delete_volume_mount(name, request_options=request_options)
        return _response.data

    def update_volume_mount(
        self,
        name_path_param: str,
        *,
        name: typing.Optional[str] = OMIT,
        secret_name: typing.Optional[str] = OMIT,
        config_map_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VolumeMount:
        """
        Parameters
        ----------
        name_path_param : str
            Volume mount name

        name : typing.Optional[str]

        secret_name : typing.Optional[str]

        config_map_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VolumeMount
            Updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.volume_mounts.update_volume_mount(
            name_path_param="name",
        )
        """
        _response = self._raw_client.update_volume_mount(
            name_path_param,
            name=name,
            secret_name=secret_name,
            config_map_name=config_map_name,
            request_options=request_options,
        )
        return _response.data

    def update_volume_mount_yaml(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VolumeMount:
        """
        Parameters
        ----------
        name : str
            Volume mount name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VolumeMount
            Updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.volume_mounts.update_volume_mount_yaml(
            name="name",
        )
        """
        _response = self._raw_client.update_volume_mount_yaml(name, request_options=request_options)
        return _response.data

    def get_volume_mount_link(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetVolumeMountLinkResponse:
        """
        Parameters
        ----------
        name : str
            Volume mount name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetVolumeMountLinkResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.volume_mounts.get_volume_mount_link(
            name="name",
        )
        """
        _response = self._raw_client.get_volume_mount_link(name, request_options=request_options)
        return _response.data

    def link_volume_mount(
        self, name: str, *, fog_uuids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> VolumeMount:
        """
        Parameters
        ----------
        name : str
            Volume mount name

        fog_uuids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VolumeMount
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.volume_mounts.link_volume_mount(
            name="name",
            fog_uuids=["fogUuids"],
        )
        """
        _response = self._raw_client.link_volume_mount(name, fog_uuids=fog_uuids, request_options=request_options)
        return _response.data

    def unlink_volume_mount(
        self, name: str, *, fog_uuids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> VolumeMount:
        """
        Parameters
        ----------
        name : str
            Volume mount name

        fog_uuids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VolumeMount
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.volume_mounts.unlink_volume_mount(
            name="name",
            fog_uuids=["fogUuids"],
        )
        """
        _response = self._raw_client.unlink_volume_mount(name, fog_uuids=fog_uuids, request_options=request_options)
        return _response.data


class AsyncVolumeMountsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVolumeMountsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVolumeMountsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVolumeMountsClient
        """
        return self._raw_client

    async def list_volume_mounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[VolumeMount]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[VolumeMount]
            List of volume mounts

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.volume_mounts.list_volume_mounts()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_volume_mounts(request_options=request_options)
        return _response.data

    async def create_volume_mount(
        self,
        *,
        name: str,
        secret_name: typing.Optional[str] = OMIT,
        config_map_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VolumeMount:
        """
        Parameters
        ----------
        name : str

        secret_name : typing.Optional[str]

        config_map_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VolumeMount
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.volume_mounts.create_volume_mount(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_volume_mount(
            name=name, secret_name=secret_name, config_map_name=config_map_name, request_options=request_options
        )
        return _response.data

    async def create_volume_mount_yaml(self, *, request_options: typing.Optional[RequestOptions] = None) -> VolumeMount:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VolumeMount
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.volume_mounts.create_volume_mount_yaml()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_volume_mount_yaml(request_options=request_options)
        return _response.data

    async def get_volume_mount(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VolumeMount:
        """
        Parameters
        ----------
        name : str
            Volume mount name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VolumeMount
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.volume_mounts.get_volume_mount(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_volume_mount(name, request_options=request_options)
        return _response.data

    async def delete_volume_mount(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        name : str
            Volume mount name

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
            await client.volume_mounts.delete_volume_mount(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_volume_mount(name, request_options=request_options)
        return _response.data

    async def update_volume_mount(
        self,
        name_path_param: str,
        *,
        name: typing.Optional[str] = OMIT,
        secret_name: typing.Optional[str] = OMIT,
        config_map_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VolumeMount:
        """
        Parameters
        ----------
        name_path_param : str
            Volume mount name

        name : typing.Optional[str]

        secret_name : typing.Optional[str]

        config_map_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VolumeMount
            Updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.volume_mounts.update_volume_mount(
                name_path_param="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_volume_mount(
            name_path_param,
            name=name,
            secret_name=secret_name,
            config_map_name=config_map_name,
            request_options=request_options,
        )
        return _response.data

    async def update_volume_mount_yaml(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VolumeMount:
        """
        Parameters
        ----------
        name : str
            Volume mount name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VolumeMount
            Updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.volume_mounts.update_volume_mount_yaml(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_volume_mount_yaml(name, request_options=request_options)
        return _response.data

    async def get_volume_mount_link(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetVolumeMountLinkResponse:
        """
        Parameters
        ----------
        name : str
            Volume mount name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetVolumeMountLinkResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.volume_mounts.get_volume_mount_link(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_volume_mount_link(name, request_options=request_options)
        return _response.data

    async def link_volume_mount(
        self, name: str, *, fog_uuids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> VolumeMount:
        """
        Parameters
        ----------
        name : str
            Volume mount name

        fog_uuids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VolumeMount
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.volume_mounts.link_volume_mount(
                name="name",
                fog_uuids=["fogUuids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.link_volume_mount(name, fog_uuids=fog_uuids, request_options=request_options)
        return _response.data

    async def unlink_volume_mount(
        self, name: str, *, fog_uuids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> VolumeMount:
        """
        Parameters
        ----------
        name : str
            Volume mount name

        fog_uuids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VolumeMount
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.volume_mounts.unlink_volume_mount(
                name="name",
                fog_uuids=["fogUuids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unlink_volume_mount(
            name, fog_uuids=fog_uuids, request_options=request_options
        )
        return _response.data
