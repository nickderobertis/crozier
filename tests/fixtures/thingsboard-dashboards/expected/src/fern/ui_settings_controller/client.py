

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawUiSettingsControllerClient, RawUiSettingsControllerClient


class UiSettingsControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUiSettingsControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUiSettingsControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUiSettingsControllerClient
        """
        return self._raw_client

    def get_help_base_url(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Get UI help base url used to fetch help assets. The actual value of the base url is configurable in the system configuration file.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.ui_settings_controller.get_help_base_url()
        """
        _response = self._raw_client.get_help_base_url(request_options=request_options)
        return _response.data


class AsyncUiSettingsControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUiSettingsControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUiSettingsControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUiSettingsControllerClient
        """
        return self._raw_client

    async def get_help_base_url(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Get UI help base url used to fetch help assets. The actual value of the base url is configurable in the system configuration file.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.ui_settings_controller.get_help_base_url()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_help_base_url(request_options=request_options)
        return _response.data
