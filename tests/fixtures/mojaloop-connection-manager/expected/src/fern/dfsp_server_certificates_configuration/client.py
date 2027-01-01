

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.base_server_cert_intermediate_chain import BaseServerCertIntermediateChain
from ..types.dfsp_server_cert import DfspServerCert
from ..types.server_cert import ServerCert
from .raw_client import AsyncRawDfspServerCertificatesConfigurationClient, RawDfspServerCertificatesConfigurationClient


OMIT = typing.cast(typing.Any, ...)


class DfspServerCertificatesConfigurationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDfspServerCertificatesConfigurationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDfspServerCertificatesConfigurationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDfspServerCertificatesConfigurationClient
        """
        return self._raw_client

    def get_all_dfsp_server_certs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DfspServerCert]:
        """
        TBD

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DfspServerCert]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_server_certificates_configuration.get_all_dfsp_server_certs()
        """
        _response = self._raw_client.get_all_dfsp_server_certs(request_options=request_options)
        return _response.data

    def get_dfsp_server_certs(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerCert:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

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
        client.dfsp_server_certificates_configuration.get_dfsp_server_certs(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.get_dfsp_server_certs(dfsp_id, request_options=request_options)
        return _response.data

    def create_dfsp_server_certs(
        self,
        dfsp_id: str,
        *,
        root_certificate: typing.Optional[str] = OMIT,
        intermediate_chain: typing.Optional[BaseServerCertIntermediateChain] = OMIT,
        server_certificate: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerCert:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        root_certificate : typing.Optional[str]
            PEM-encoded root CA certificate

        intermediate_chain : typing.Optional[BaseServerCertIntermediateChain]
            PEM-encoded intermediate chain certificates (string or array of strings)

        server_certificate : typing.Optional[str]
            PEM-encoded server certificate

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
        client.dfsp_server_certificates_configuration.create_dfsp_server_certs(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.create_dfsp_server_certs(
            dfsp_id,
            root_certificate=root_certificate,
            intermediate_chain=intermediate_chain,
            server_certificate=server_certificate,
            request_options=request_options,
        )
        return _response.data

    def update_dfsp_server_certs(
        self,
        dfsp_id: str,
        *,
        root_certificate: typing.Optional[str] = OMIT,
        intermediate_chain: typing.Optional[BaseServerCertIntermediateChain] = OMIT,
        server_certificate: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerCert:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        root_certificate : typing.Optional[str]
            PEM-encoded root CA certificate

        intermediate_chain : typing.Optional[BaseServerCertIntermediateChain]
            PEM-encoded intermediate chain certificates (string or array of strings)

        server_certificate : typing.Optional[str]
            PEM-encoded server certificate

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
        client.dfsp_server_certificates_configuration.update_dfsp_server_certs(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.update_dfsp_server_certs(
            dfsp_id,
            root_certificate=root_certificate,
            intermediate_chain=intermediate_chain,
            server_certificate=server_certificate,
            request_options=request_options,
        )
        return _response.data

    def delete_dfsp_server_certs(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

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
        client.dfsp_server_certificates_configuration.delete_dfsp_server_certs(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.delete_dfsp_server_certs(dfsp_id, request_options=request_options)
        return _response.data


class AsyncDfspServerCertificatesConfigurationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDfspServerCertificatesConfigurationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDfspServerCertificatesConfigurationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDfspServerCertificatesConfigurationClient
        """
        return self._raw_client

    async def get_all_dfsp_server_certs(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DfspServerCert]:
        """
        TBD

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DfspServerCert]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_server_certificates_configuration.get_all_dfsp_server_certs()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_dfsp_server_certs(request_options=request_options)
        return _response.data

    async def get_dfsp_server_certs(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerCert:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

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
            await client.dfsp_server_certificates_configuration.get_dfsp_server_certs(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfsp_server_certs(dfsp_id, request_options=request_options)
        return _response.data

    async def create_dfsp_server_certs(
        self,
        dfsp_id: str,
        *,
        root_certificate: typing.Optional[str] = OMIT,
        intermediate_chain: typing.Optional[BaseServerCertIntermediateChain] = OMIT,
        server_certificate: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerCert:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        root_certificate : typing.Optional[str]
            PEM-encoded root CA certificate

        intermediate_chain : typing.Optional[BaseServerCertIntermediateChain]
            PEM-encoded intermediate chain certificates (string or array of strings)

        server_certificate : typing.Optional[str]
            PEM-encoded server certificate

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
            await client.dfsp_server_certificates_configuration.create_dfsp_server_certs(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_dfsp_server_certs(
            dfsp_id,
            root_certificate=root_certificate,
            intermediate_chain=intermediate_chain,
            server_certificate=server_certificate,
            request_options=request_options,
        )
        return _response.data

    async def update_dfsp_server_certs(
        self,
        dfsp_id: str,
        *,
        root_certificate: typing.Optional[str] = OMIT,
        intermediate_chain: typing.Optional[BaseServerCertIntermediateChain] = OMIT,
        server_certificate: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerCert:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        root_certificate : typing.Optional[str]
            PEM-encoded root CA certificate

        intermediate_chain : typing.Optional[BaseServerCertIntermediateChain]
            PEM-encoded intermediate chain certificates (string or array of strings)

        server_certificate : typing.Optional[str]
            PEM-encoded server certificate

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
            await client.dfsp_server_certificates_configuration.update_dfsp_server_certs(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_dfsp_server_certs(
            dfsp_id,
            root_certificate=root_certificate,
            intermediate_chain=intermediate_chain,
            server_certificate=server_certificate,
            request_options=request_options,
        )
        return _response.data

    async def delete_dfsp_server_certs(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        TBD

        Parameters
        ----------
        dfsp_id : str
            DFSP id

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
            await client.dfsp_server_certificates_configuration.delete_dfsp_server_certs(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_dfsp_server_certs(dfsp_id, request_options=request_options)
        return _response.data
