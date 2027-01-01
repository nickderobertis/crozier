

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.content_id_settings import ContentIdSettings
from .raw_client import AsyncRawContentIdSettingsClient, RawContentIdSettingsClient


OMIT = typing.cast(typing.Any, ...)


class ContentIdSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawContentIdSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawContentIdSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawContentIdSettingsClient
        """
        return self._raw_client

    def list_content_id_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ContentIdSettings]:
        """
        Retrieve a list of Content-ID settings.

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
        typing.List[ContentIdSettings]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.content_id_settings.list_content_id_settings()
        """
        _response = self._raw_client.list_content_id_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    def create_content_id_settings(
        self, *, request: ContentIdSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> ContentIdSettings:
        """
        Create new Content-ID settings.

        Parameters
        ----------
        request : ContentIdSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentIdSettings
            Created

        Examples
        --------
        from fern import ContentIdSettingsFolder, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.content_id_settings.create_content_id_settings(
            request=ContentIdSettingsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.create_content_id_settings(request=request, request_options=request_options)
        return _response.data

    def get_content_id_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContentIdSettings:
        """
        Retrieve existing Content-ID settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentIdSettings
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.content_id_settings.get_content_id_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.get_content_id_settings_by_id(id, request_options=request_options)
        return _response.data

    def update_content_id_settings_by_id(
        self, id: str, *, request: ContentIdSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> ContentIdSettings:
        """
        Update the Content-ID settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : ContentIdSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentIdSettings
            OK

        Examples
        --------
        from fern import ContentIdSettingsFolder, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.content_id_settings.update_content_id_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
            request=ContentIdSettingsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.update_content_id_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    def delete_content_id_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the Content-ID settings.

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
        client.content_id_settings.delete_content_id_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.delete_content_id_settings_by_id(id, request_options=request_options)
        return _response.data


class AsyncContentIdSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawContentIdSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawContentIdSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawContentIdSettingsClient
        """
        return self._raw_client

    async def list_content_id_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ContentIdSettings]:
        """
        Retrieve a list of Content-ID settings.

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
        typing.List[ContentIdSettings]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.content_id_settings.list_content_id_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_content_id_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    async def create_content_id_settings(
        self, *, request: ContentIdSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> ContentIdSettings:
        """
        Create new Content-ID settings.

        Parameters
        ----------
        request : ContentIdSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentIdSettings
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ContentIdSettingsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.content_id_settings.create_content_id_settings(
                request=ContentIdSettingsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_content_id_settings(request=request, request_options=request_options)
        return _response.data

    async def get_content_id_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContentIdSettings:
        """
        Retrieve existing Content-ID settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentIdSettings
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.content_id_settings.get_content_id_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_content_id_settings_by_id(id, request_options=request_options)
        return _response.data

    async def update_content_id_settings_by_id(
        self, id: str, *, request: ContentIdSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> ContentIdSettings:
        """
        Update the Content-ID settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : ContentIdSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContentIdSettings
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ContentIdSettingsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.content_id_settings.update_content_id_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
                request=ContentIdSettingsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_content_id_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_content_id_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the Content-ID settings.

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
            await client.content_id_settings.delete_content_id_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_content_id_settings_by_id(id, request_options=request_options)
        return _response.data
