

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.motd_banner_settings import MotdBannerSettings
from .raw_client import AsyncRawLoginBannerSettingsClient, RawLoginBannerSettingsClient


OMIT = typing.cast(typing.Any, ...)


class LoginBannerSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLoginBannerSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLoginBannerSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLoginBannerSettingsClient
        """
        return self._raw_client

    def list_login_banner_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[MotdBannerSettings]:
        """
        Retrieve a list of login banner settings.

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
        typing.List[MotdBannerSettings]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.login_banner_settings.list_login_banner_settings()
        """
        _response = self._raw_client.list_login_banner_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    def create_login_banner_settings(
        self, *, request: MotdBannerSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> MotdBannerSettings:
        """
        Create new login banner settings.

        Parameters
        ----------
        request : MotdBannerSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MotdBannerSettings
            Created

        Examples
        --------
        from fern import FernApi, MotdBannerSettingsFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.login_banner_settings.create_login_banner_settings(
            request=MotdBannerSettingsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.create_login_banner_settings(request=request, request_options=request_options)
        return _response.data

    def get_login_banner_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MotdBannerSettings:
        """
        Retrieve existing login banner settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MotdBannerSettings
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.login_banner_settings.get_login_banner_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.get_login_banner_settings_by_id(id, request_options=request_options)
        return _response.data

    def update_login_banner_settings_by_id(
        self, id: str, *, request: MotdBannerSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> MotdBannerSettings:
        """
        Update the login banner settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : MotdBannerSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MotdBannerSettings
            OK

        Examples
        --------
        from fern import FernApi, MotdBannerSettingsFolder

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.login_banner_settings.update_login_banner_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
            request=MotdBannerSettingsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.update_login_banner_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    def delete_login_banner_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the login banner settings.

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
        client.login_banner_settings.delete_login_banner_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.delete_login_banner_settings_by_id(id, request_options=request_options)
        return _response.data


class AsyncLoginBannerSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLoginBannerSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLoginBannerSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLoginBannerSettingsClient
        """
        return self._raw_client

    async def list_login_banner_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[MotdBannerSettings]:
        """
        Retrieve a list of login banner settings.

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
        typing.List[MotdBannerSettings]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.login_banner_settings.list_login_banner_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_login_banner_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    async def create_login_banner_settings(
        self, *, request: MotdBannerSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> MotdBannerSettings:
        """
        Create new login banner settings.

        Parameters
        ----------
        request : MotdBannerSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MotdBannerSettings
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MotdBannerSettingsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.login_banner_settings.create_login_banner_settings(
                request=MotdBannerSettingsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_login_banner_settings(
            request=request, request_options=request_options
        )
        return _response.data

    async def get_login_banner_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MotdBannerSettings:
        """
        Retrieve existing login banner settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MotdBannerSettings
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.login_banner_settings.get_login_banner_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_login_banner_settings_by_id(id, request_options=request_options)
        return _response.data

    async def update_login_banner_settings_by_id(
        self, id: str, *, request: MotdBannerSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> MotdBannerSettings:
        """
        Update the login banner settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : MotdBannerSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MotdBannerSettings
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MotdBannerSettingsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.login_banner_settings.update_login_banner_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
                request=MotdBannerSettingsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_login_banner_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_login_banner_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the login banner settings.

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
            await client.login_banner_settings.delete_login_banner_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_login_banner_settings_by_id(id, request_options=request_options)
        return _response.data
