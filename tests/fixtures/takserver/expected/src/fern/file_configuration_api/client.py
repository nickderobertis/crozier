

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.file_configuration_model import FileConfigurationModel
from .raw_client import AsyncRawFileConfigurationApiClient, RawFileConfigurationApiClient


OMIT = typing.cast(typing.Any, ...)


class FileConfigurationApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFileConfigurationApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFileConfigurationApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFileConfigurationApiClient
        """
        return self._raw_client

    def get_file_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FileConfigurationModel:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FileConfigurationModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.file_configuration_api.get_file_configuration()
        """
        _response = self._raw_client.get_file_configuration(request_options=request_options)
        return _response.data

    def set_file_configuration(
        self, *, upload_size_limit: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        upload_size_limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.file_configuration_api.set_file_configuration()
        """
        _response = self._raw_client.set_file_configuration(
            upload_size_limit=upload_size_limit, request_options=request_options
        )
        return _response.data


class AsyncFileConfigurationApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFileConfigurationApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFileConfigurationApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFileConfigurationApiClient
        """
        return self._raw_client

    async def get_file_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FileConfigurationModel:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FileConfigurationModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.file_configuration_api.get_file_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_file_configuration(request_options=request_options)
        return _response.data

    async def set_file_configuration(
        self, *, upload_size_limit: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        upload_size_limit : typing.Optional[int]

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
            await client.file_configuration_api.set_file_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.set_file_configuration(
            upload_size_limit=upload_size_limit, request_options=request_options
        )
        return _response.data
