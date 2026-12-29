

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.workspace_settings import WorkspaceSettings
from ..types.workspace_settings_language import WorkspaceSettingsLanguage
from .raw_client import AsyncRawSettingsClient, RawSettingsClient


OMIT = typing.cast(typing.Any, ...)


class SettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSettingsClient
        """
        return self._raw_client

    def settings_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> WorkspaceSettings:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceSettings
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.settings.settings_get()
        """
        _response = self._raw_client.settings_get(request_options=request_options)
        return _response.data

    def settings_put(
        self,
        *,
        language: typing.Optional[WorkspaceSettingsLanguage] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkspaceSettings:
        """
        Parameters
        ----------
        language : typing.Optional[WorkspaceSettingsLanguage]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceSettings
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.settings.settings_put()
        """
        _response = self._raw_client.settings_put(language=language, request_options=request_options)
        return _response.data


class AsyncSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSettingsClient
        """
        return self._raw_client

    async def settings_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> WorkspaceSettings:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceSettings
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settings.settings_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.settings_get(request_options=request_options)
        return _response.data

    async def settings_put(
        self,
        *,
        language: typing.Optional[WorkspaceSettingsLanguage] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkspaceSettings:
        """
        Parameters
        ----------
        language : typing.Optional[WorkspaceSettingsLanguage]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkspaceSettings
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settings.settings_put()


        asyncio.run(main())
        """
        _response = await self._raw_client.settings_put(language=language, request_options=request_options)
        return _response.data
