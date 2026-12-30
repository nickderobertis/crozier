

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.runtime_config_dto import RuntimeConfigDto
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

    def config_controller_get_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RuntimeConfigDto:
        """
        Retrieve dynamic settings for this wallet

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RuntimeConfigDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settings.config_controller_get_settings()
        """
        _response = self._raw_client.config_controller_get_settings(request_options=request_options)
        return _response.data

    def config_controller_update_settings(
        self,
        *,
        gaia_x_support: bool,
        title: str,
        accept_unauthenticated_credential_requests: bool,
        issue_mobile_credentials: bool,
        issue_debug_credentials: bool,
        color: str,
        dark_theme_url: typing.Optional[str] = OMIT,
        light_theme_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RuntimeConfigDto:
        """
        Update the dynamic settings for this wallet

        Parameters
        ----------
        gaia_x_support : bool

        title : str

        accept_unauthenticated_credential_requests : bool

        issue_mobile_credentials : bool

        issue_debug_credentials : bool

        color : str

        dark_theme_url : typing.Optional[str]

        light_theme_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RuntimeConfigDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settings.config_controller_update_settings(
            gaia_x_support=False,
            title="My Company Wallet",
            accept_unauthenticated_credential_requests=False,
            issue_mobile_credentials=False,
            issue_debug_credentials=False,
            color="#3B8BF6",
        )
        """
        _response = self._raw_client.config_controller_update_settings(
            gaia_x_support=gaia_x_support,
            title=title,
            accept_unauthenticated_credential_requests=accept_unauthenticated_credential_requests,
            issue_mobile_credentials=issue_mobile_credentials,
            issue_debug_credentials=issue_debug_credentials,
            color=color,
            dark_theme_url=dark_theme_url,
            light_theme_url=light_theme_url,
            request_options=request_options,
        )
        return _response.data

    def config_controller_upload_file(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Uploads logo for the control plane, receive a base64 encoded url.

        Parameters
        ----------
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
            base_url="https://yourhost.com/path/to/api",
        )
        client.settings.config_controller_upload_file()
        """
        _response = self._raw_client.config_controller_upload_file(request_options=request_options)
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

    async def config_controller_get_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RuntimeConfigDto:
        """
        Retrieve dynamic settings for this wallet

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RuntimeConfigDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settings.config_controller_get_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.config_controller_get_settings(request_options=request_options)
        return _response.data

    async def config_controller_update_settings(
        self,
        *,
        gaia_x_support: bool,
        title: str,
        accept_unauthenticated_credential_requests: bool,
        issue_mobile_credentials: bool,
        issue_debug_credentials: bool,
        color: str,
        dark_theme_url: typing.Optional[str] = OMIT,
        light_theme_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RuntimeConfigDto:
        """
        Update the dynamic settings for this wallet

        Parameters
        ----------
        gaia_x_support : bool

        title : str

        accept_unauthenticated_credential_requests : bool

        issue_mobile_credentials : bool

        issue_debug_credentials : bool

        color : str

        dark_theme_url : typing.Optional[str]

        light_theme_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RuntimeConfigDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settings.config_controller_update_settings(
                gaia_x_support=False,
                title="My Company Wallet",
                accept_unauthenticated_credential_requests=False,
                issue_mobile_credentials=False,
                issue_debug_credentials=False,
                color="#3B8BF6",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.config_controller_update_settings(
            gaia_x_support=gaia_x_support,
            title=title,
            accept_unauthenticated_credential_requests=accept_unauthenticated_credential_requests,
            issue_mobile_credentials=issue_mobile_credentials,
            issue_debug_credentials=issue_debug_credentials,
            color=color,
            dark_theme_url=dark_theme_url,
            light_theme_url=light_theme_url,
            request_options=request_options,
        )
        return _response.data

    async def config_controller_upload_file(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Uploads logo for the control plane, receive a base64 encoded url.

        Parameters
        ----------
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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settings.config_controller_upload_file()


        asyncio.run(main())
        """
        _response = await self._raw_client.config_controller_upload_file(request_options=request_options)
        return _response.data
