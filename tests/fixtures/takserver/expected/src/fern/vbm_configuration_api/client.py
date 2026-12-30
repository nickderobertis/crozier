

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.vbm_configuration_model import VbmConfigurationModel
from .raw_client import AsyncRawVbmConfigurationApiClient, RawVbmConfigurationApiClient


OMIT = typing.cast(typing.Any, ...)


class VbmConfigurationApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVbmConfigurationApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVbmConfigurationApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVbmConfigurationApiClient
        """
        return self._raw_client

    def get_vbm_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VbmConfigurationModel:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VbmConfigurationModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.vbm_configuration_api.get_vbm_configuration()
        """
        _response = self._raw_client.get_vbm_configuration(request_options=request_options)
        return _response.data

    def set_vbm_configuration(
        self,
        *,
        vbm_enabled: typing.Optional[bool] = OMIT,
        chat_disabled: typing.Optional[bool] = OMIT,
        ism_strict_enforcing: typing.Optional[bool] = OMIT,
        ism_url: typing.Optional[str] = OMIT,
        network_classification: typing.Optional[str] = OMIT,
        sadisabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        vbm_enabled : typing.Optional[bool]

        chat_disabled : typing.Optional[bool]

        ism_strict_enforcing : typing.Optional[bool]

        ism_url : typing.Optional[str]

        network_classification : typing.Optional[str]

        sadisabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.vbm_configuration_api.set_vbm_configuration()
        """
        _response = self._raw_client.set_vbm_configuration(
            vbm_enabled=vbm_enabled,
            chat_disabled=chat_disabled,
            ism_strict_enforcing=ism_strict_enforcing,
            ism_url=ism_url,
            network_classification=network_classification,
            sadisabled=sadisabled,
            request_options=request_options,
        )
        return _response.data

    def get_vbm_network_classification(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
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

        client = FernApi()
        client.vbm_configuration_api.get_vbm_network_classification()
        """
        _response = self._raw_client.get_vbm_network_classification(request_options=request_options)
        return _response.data


class AsyncVbmConfigurationApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVbmConfigurationApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVbmConfigurationApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVbmConfigurationApiClient
        """
        return self._raw_client

    async def get_vbm_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VbmConfigurationModel:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VbmConfigurationModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.vbm_configuration_api.get_vbm_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_vbm_configuration(request_options=request_options)
        return _response.data

    async def set_vbm_configuration(
        self,
        *,
        vbm_enabled: typing.Optional[bool] = OMIT,
        chat_disabled: typing.Optional[bool] = OMIT,
        ism_strict_enforcing: typing.Optional[bool] = OMIT,
        ism_url: typing.Optional[str] = OMIT,
        network_classification: typing.Optional[str] = OMIT,
        sadisabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        vbm_enabled : typing.Optional[bool]

        chat_disabled : typing.Optional[bool]

        ism_strict_enforcing : typing.Optional[bool]

        ism_url : typing.Optional[str]

        network_classification : typing.Optional[str]

        sadisabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.vbm_configuration_api.set_vbm_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.set_vbm_configuration(
            vbm_enabled=vbm_enabled,
            chat_disabled=chat_disabled,
            ism_strict_enforcing=ism_strict_enforcing,
            ism_url=ism_url,
            network_classification=network_classification,
            sadisabled=sadisabled,
            request_options=request_options,
        )
        return _response.data

    async def get_vbm_network_classification(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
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

        client = AsyncFernApi()


        async def main() -> None:
            await client.vbm_configuration_api.get_vbm_network_classification()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_vbm_network_classification(request_options=request_options)
        return _response.data
