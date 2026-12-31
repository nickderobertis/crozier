

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.content_cloud_settings import ContentCloudSettings
from .raw_client import AsyncRawContentCloudSettingsClient, RawContentCloudSettingsClient


OMIT = typing.cast(typing.Any, ...)


class ContentCloudSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawContentCloudSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawContentCloudSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawContentCloudSettingsClient
        """
        return self._raw_client

    def list_content_cloud_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ContentCloudSettings]:
        """
        Retrieve a list of Content Cloud settings.

        Parameters
        ----------
        folder : typing.Optional[str]
            The folder in which the resource is defined

        snippet : typing.Optional[str]
            The snippet in which the resource is defined

        device : typing.Optional[str]
            The device in which the resource is defined

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ContentCloudSettings]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.content_cloud_settings.list_content_cloud_settings()
        """
        _response = self._raw_client.list_content_cloud_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    def create_content_cloud_settings(
        self, *, request: ContentCloudSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> ContentCloudSettings:
        """
        Create new Content Cloud settings.

        Parameters
        ----------
        request : ContentCloudSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentCloudSettings
            Created

        Examples
        --------
        from fern import ContentCloudSettingsFolder, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.content_cloud_settings.create_content_cloud_settings(
            request=ContentCloudSettingsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.create_content_cloud_settings(request=request, request_options=request_options)
        return _response.data

    def get_content_cloud_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContentCloudSettings:
        """
        Retrieve existing Content Cloud settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentCloudSettings
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.content_cloud_settings.get_content_cloud_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.get_content_cloud_settings_by_id(id, request_options=request_options)
        return _response.data

    def update_content_cloud_settings_by_id(
        self, id: str, *, request: ContentCloudSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> ContentCloudSettings:
        """
        Update the Content Cloud settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : ContentCloudSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentCloudSettings
            OK

        Examples
        --------
        from fern import ContentCloudSettingsFolder, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.content_cloud_settings.update_content_cloud_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
            request=ContentCloudSettingsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.update_content_cloud_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    def delete_content_cloud_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the Content Cloud settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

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
        client.content_cloud_settings.delete_content_cloud_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.delete_content_cloud_settings_by_id(id, request_options=request_options)
        return _response.data


class AsyncContentCloudSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawContentCloudSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawContentCloudSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawContentCloudSettingsClient
        """
        return self._raw_client

    async def list_content_cloud_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ContentCloudSettings]:
        """
        Retrieve a list of Content Cloud settings.

        Parameters
        ----------
        folder : typing.Optional[str]
            The folder in which the resource is defined

        snippet : typing.Optional[str]
            The snippet in which the resource is defined

        device : typing.Optional[str]
            The device in which the resource is defined

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ContentCloudSettings]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.content_cloud_settings.list_content_cloud_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_content_cloud_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    async def create_content_cloud_settings(
        self, *, request: ContentCloudSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> ContentCloudSettings:
        """
        Create new Content Cloud settings.

        Parameters
        ----------
        request : ContentCloudSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentCloudSettings
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ContentCloudSettingsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.content_cloud_settings.create_content_cloud_settings(
                request=ContentCloudSettingsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_content_cloud_settings(
            request=request, request_options=request_options
        )
        return _response.data

    async def get_content_cloud_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContentCloudSettings:
        """
        Retrieve existing Content Cloud settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentCloudSettings
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.content_cloud_settings.get_content_cloud_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_content_cloud_settings_by_id(id, request_options=request_options)
        return _response.data

    async def update_content_cloud_settings_by_id(
        self, id: str, *, request: ContentCloudSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> ContentCloudSettings:
        """
        Update the Content Cloud settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : ContentCloudSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentCloudSettings
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ContentCloudSettingsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.content_cloud_settings.update_content_cloud_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
                request=ContentCloudSettingsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_content_cloud_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_content_cloud_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the Content Cloud settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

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
            await client.content_cloud_settings.delete_content_cloud_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_content_cloud_settings_by_id(id, request_options=request_options)
        return _response.data
