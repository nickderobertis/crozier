

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.server_cert import ServerCert
from .raw_client import AsyncRawHubServerCertificatesConfigurationClient, RawHubServerCertificatesConfigurationClient


class HubServerCertificatesConfigurationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawHubServerCertificatesConfigurationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawHubServerCertificatesConfigurationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawHubServerCertificatesConfigurationClient
        """
        return self._raw_client

    def get_hub_server_certs(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerCert:
        """
        TBD

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerCert
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hub_server_certificates_configuration.get_hub_server_certs()
        """
        _response = self._raw_client.get_hub_server_certs(request_options=request_options)
        return _response.data

    def create_hub_server_certs(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerCert:
        """
        TBD

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerCert
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hub_server_certificates_configuration.create_hub_server_certs()
        """
        _response = self._raw_client.create_hub_server_certs(request_options=request_options)
        return _response.data

    def delete_hub_server_certs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        TBD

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
        )
        client.hub_server_certificates_configuration.delete_hub_server_certs()
        """
        _response = self._raw_client.delete_hub_server_certs(request_options=request_options)
        return _response.data


class AsyncHubServerCertificatesConfigurationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawHubServerCertificatesConfigurationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawHubServerCertificatesConfigurationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawHubServerCertificatesConfigurationClient
        """
        return self._raw_client

    async def get_hub_server_certs(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerCert:
        """
        TBD

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerCert
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hub_server_certificates_configuration.get_hub_server_certs()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_hub_server_certs(request_options=request_options)
        return _response.data

    async def create_hub_server_certs(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerCert:
        """
        TBD

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerCert
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hub_server_certificates_configuration.create_hub_server_certs()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_hub_server_certs(request_options=request_options)
        return _response.data

    async def delete_hub_server_certs(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        TBD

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
        )


        async def main() -> None:
            await client.hub_server_certificates_configuration.delete_hub_server_certs()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_hub_server_certs(request_options=request_options)
        return _response.data
