

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.autoscale import Autoscale
from .raw_client import AsyncRawAutoscaleSettingsClient, RawAutoscaleSettingsClient


OMIT = typing.cast(typing.Any, ...)


class AutoscaleSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAutoscaleSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAutoscaleSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAutoscaleSettingsClient
        """
        return self._raw_client

    def get_autoscale_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Autoscale:
        """
        Retrieve the device autoscale (virtualization) settings for the
        specified location.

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
        Autoscale
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.autoscale_settings.get_autoscale_settings()
        """
        _response = self._raw_client.get_autoscale_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    def create_autoscale_settings(
        self, *, request: Autoscale, request_options: typing.Optional[RequestOptions] = None
    ) -> Autoscale:
        """
        Create new device autoscale (virtualization) settings.

        Parameters
        ----------
        request : Autoscale

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Autoscale
            Created

        Examples
        --------
        from fern import AutoscaleFolder, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.autoscale_settings.create_autoscale_settings(
            request=AutoscaleFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.create_autoscale_settings(request=request, request_options=request_options)
        return _response.data

    def update_autoscale_settings(
        self, *, request: Autoscale, request_options: typing.Optional[RequestOptions] = None
    ) -> Autoscale:
        """
        Update the device autoscale (virtualization) settings.

        Parameters
        ----------
        request : Autoscale

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Autoscale
            OK

        Examples
        --------
        from fern import AutoscaleFolder, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.autoscale_settings.update_autoscale_settings(
            request=AutoscaleFolder(
                folder="My Folder",
            ),
        )
        """
        _response = self._raw_client.update_autoscale_settings(request=request, request_options=request_options)
        return _response.data

    def delete_autoscale_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete the device autoscale (virtualization) settings.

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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.autoscale_settings.delete_autoscale_settings()
        """
        _response = self._raw_client.delete_autoscale_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data


class AsyncAutoscaleSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAutoscaleSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAutoscaleSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAutoscaleSettingsClient
        """
        return self._raw_client

    async def get_autoscale_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Autoscale:
        """
        Retrieve the device autoscale (virtualization) settings for the
        specified location.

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
        Autoscale
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.autoscale_settings.get_autoscale_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_autoscale_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data

    async def create_autoscale_settings(
        self, *, request: Autoscale, request_options: typing.Optional[RequestOptions] = None
    ) -> Autoscale:
        """
        Create new device autoscale (virtualization) settings.

        Parameters
        ----------
        request : Autoscale

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Autoscale
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AutoscaleFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.autoscale_settings.create_autoscale_settings(
                request=AutoscaleFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_autoscale_settings(request=request, request_options=request_options)
        return _response.data

    async def update_autoscale_settings(
        self, *, request: Autoscale, request_options: typing.Optional[RequestOptions] = None
    ) -> Autoscale:
        """
        Update the device autoscale (virtualization) settings.

        Parameters
        ----------
        request : Autoscale

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Autoscale
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AutoscaleFolder

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.autoscale_settings.update_autoscale_settings(
                request=AutoscaleFolder(
                    folder="My Folder",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_autoscale_settings(request=request, request_options=request_options)
        return _response.data

    async def delete_autoscale_settings(
        self,
        *,
        folder: typing.Optional[str] = None,
        snippet: typing.Optional[str] = None,
        device: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete the device autoscale (virtualization) settings.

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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.autoscale_settings.delete_autoscale_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_autoscale_settings(
            folder=folder, snippet=snippet, device=device, request_options=request_options
        )
        return _response.data
