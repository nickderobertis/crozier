

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.authentication_settings import AuthenticationSettings
from .raw_client import AsyncRawAuthenticationSettingsClient, RawAuthenticationSettingsClient


OMIT = typing.cast(typing.Any, ...)


class AuthenticationSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthenticationSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthenticationSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthenticationSettingsClient
        """
        return self._raw_client

    def list_authentication_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AuthenticationSettings]:
        """
        Retrieve a list of device authentication settings.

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
        typing.List[AuthenticationSettings]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.authentication_settings.list_authentication_settings()
        """
        _response = self._raw_client.list_authentication_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    def create_authentication_settings(
        self, *, request: AuthenticationSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthenticationSettings:
        """
        Create new device authentication settings.

        Parameters
        ----------
        request : AuthenticationSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthenticationSettings
            Created

        Examples
        --------
        from fern import AuthenticationSettingsFolder, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.authentication_settings.create_authentication_settings(
            request=AuthenticationSettingsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.create_authentication_settings(request=request, request_options=request_options)
        return _response.data

    def get_authentication_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthenticationSettings:
        """
        Retrieve existing device authentication settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthenticationSettings
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.authentication_settings.get_authentication_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.get_authentication_settings_by_id(id, request_options=request_options)
        return _response.data

    def update_authentication_settings_by_id(
        self, id: str, *, request: AuthenticationSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthenticationSettings:
        """
        Update the device authentication settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : AuthenticationSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthenticationSettings
            OK

        Examples
        --------
        from fern import AuthenticationSettingsFolder, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.authentication_settings.update_authentication_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
            request=AuthenticationSettingsFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.update_authentication_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    def delete_authentication_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the device authentication settings.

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
        client.authentication_settings.delete_authentication_settings_by_id(
            id="123e4567-e89b-12d3-a456-426655440000",
        )
        """
        _response = self._raw_client.delete_authentication_settings_by_id(id, request_options=request_options)
        return _response.data


class AsyncAuthenticationSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthenticationSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthenticationSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthenticationSettingsClient
        """
        return self._raw_client

    async def list_authentication_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AuthenticationSettings]:
        """
        Retrieve a list of device authentication settings.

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
        typing.List[AuthenticationSettings]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication_settings.list_authentication_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_authentication_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    async def create_authentication_settings(
        self, *, request: AuthenticationSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthenticationSettings:
        """
        Create new device authentication settings.

        Parameters
        ----------
        request : AuthenticationSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthenticationSettings
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AuthenticationSettingsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication_settings.create_authentication_settings(
                request=AuthenticationSettingsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_authentication_settings(
            request=request, request_options=request_options
        )
        return _response.data

    async def get_authentication_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthenticationSettings:
        """
        Retrieve existing device authentication settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthenticationSettings
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication_settings.get_authentication_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_authentication_settings_by_id(id, request_options=request_options)
        return _response.data

    async def update_authentication_settings_by_id(
        self, id: str, *, request: AuthenticationSettings, request_options: typing.Optional[RequestOptions] = None
    ) -> AuthenticationSettings:
        """
        Update the device authentication settings.

        Parameters
        ----------
        id : str
            The UUID of the configuration resource

        request : AuthenticationSettings

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AuthenticationSettings
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AuthenticationSettingsFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authentication_settings.update_authentication_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
                request=AuthenticationSettingsFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_authentication_settings_by_id(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_authentication_settings_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the device authentication settings.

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
            await client.authentication_settings.delete_authentication_settings_by_id(
                id="123e4567-e89b-12d3-a456-426655440000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_authentication_settings_by_id(id, request_options=request_options)
        return _response.data
