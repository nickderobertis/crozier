

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.general_settings import GeneralSettings
from .raw_client import AsyncRawGeneralSettingsClient, RawGeneralSettingsClient


OMIT = typing.cast(typing.Any, ...)


class GeneralSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawGeneralSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawGeneralSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawGeneralSettingsClient
        """
        return self._raw_client

    def list_general_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GeneralSettings]:
        """
        Retrieve a list of general settings.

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
        typing.List[GeneralSettings]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.general_settings.list_general_settings()
        """
        _response = self._raw_client.list_general_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    def create_general_settings(
        self, *, request: GeneralSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> GeneralSettings:
        """
        Create new general settings.

        Parameters
        ----------
        request : GeneralSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneralSettings
            Created

        Examples
        --------
        from fern import FernApi, GeneralSettingsFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.general_settings.create_general_settings(
            request=GeneralSettingsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.create_general_settings(request=request, request_options=request_options)
        return _response.data

    def get_general_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GeneralSettings:
        """
        Retrieve existing general settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneralSettings
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.general_settings.get_general_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.get_general_settings_by_id(id, request_options=request_options)
        return _response.data

    def update_general_settings_by_id(
        self, id: str, *, request: GeneralSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> GeneralSettings:
        """
        Update the device redistribution collector settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : GeneralSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneralSettings
            OK

        Examples
        --------
        from fern import FernApi, GeneralSettingsFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.general_settings.update_general_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
            request=GeneralSettingsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.update_general_settings_by_id(id, request=request, request_options=request_options)
        return _response.data

    def delete_general_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the general settings.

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
        client.general_settings.delete_general_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.delete_general_settings_by_id(id, request_options=request_options)
        return _response.data


class AsyncGeneralSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawGeneralSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawGeneralSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawGeneralSettingsClient
        """
        return self._raw_client

    async def list_general_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GeneralSettings]:
        """
        Retrieve a list of general settings.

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
        typing.List[GeneralSettings]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.general_settings.list_general_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_general_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    async def create_general_settings(
        self, *, request: GeneralSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> GeneralSettings:
        """
        Create new general settings.

        Parameters
        ----------
        request : GeneralSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneralSettings
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GeneralSettingsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.general_settings.create_general_settings(
                request=GeneralSettingsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_general_settings(request=request, request_options=request_options)
        return _response.data

    async def get_general_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GeneralSettings:
        """
        Retrieve existing general settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneralSettings
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.general_settings.get_general_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_general_settings_by_id(id, request_options=request_options)
        return _response.data

    async def update_general_settings_by_id(
        self, id: str, *, request: GeneralSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> GeneralSettings:
        """
        Update the device redistribution collector settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : GeneralSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneralSettings
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GeneralSettingsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.general_settings.update_general_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
                request=GeneralSettingsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_general_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_general_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the general settings.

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
            await client.general_settings.delete_general_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_general_settings_by_id(id, request_options=request_options)
        return _response.data
