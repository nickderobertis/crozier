

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ca_info import CaInfo
from ..types.validation_list import ValidationList
from ..types.validation_state import ValidationState
from .raw_client import AsyncRawDfspCertificateAuthorityClient, RawDfspCertificateAuthorityClient


OMIT = typing.cast(typing.Any, ...)


class DfspCertificateAuthorityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDfspCertificateAuthorityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDfspCertificateAuthorityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDfspCertificateAuthorityClient
        """
        return self._raw_client

    def get_dfs_pca(self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> CaInfo:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaInfo
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_certificate_authority.get_dfs_pca(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.get_dfs_pca(dfsp_id, request_options=request_options)
        return _response.data

    def set_dfs_pca(
        self,
        dfsp_id: str,
        *,
        root_certificate: typing.Optional[str] = OMIT,
        intermediate_chain: typing.Optional[str] = OMIT,
        private_key: typing.Optional[str] = OMIT,
        validations: typing.Optional[ValidationList] = OMIT,
        validation_state: typing.Optional[ValidationState] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CaInfo:
        """
        Saves the DFSP certificates. Both parameters are optional. It replaces the previous CA if there was one.

        * rootCertificate: a root certificate used by the DFSP. Can be a self-signed certificate, or a globally trusted CA like Digicert.
        * intermediateChain: list of intermediate certificates.

        The following combinations are possible

        * no rootCertificate and no intermediateChain: The DFSP uses a trusted CA to sign its certificates.
        * rootCertificate and no intermediateChain: The DFSP uses a self-signed CA to sign its certificates.
        * no rootCertificate and intermediateChain: The DFSP uses a chain of intermediate certificates ultimately signed by a trusted CA to sign its certificates.
        * rootCertificate and intermediateChain: The DFSP uses a chain of intermediate certificates ultimately signed by a self-signed CA to sign its certificates.

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        root_certificate : typing.Optional[str]
            PEM-encoded certificate

        intermediate_chain : typing.Optional[str]
            PEM-encoded certificate

        private_key : typing.Optional[str]
            PEM-encoded private key

        validations : typing.Optional[ValidationList]

        validation_state : typing.Optional[ValidationState]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaInfo
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_certificate_authority.set_dfs_pca(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.set_dfs_pca(
            dfsp_id,
            root_certificate=root_certificate,
            intermediate_chain=intermediate_chain,
            private_key=private_key,
            validations=validations,
            validation_state=validation_state,
            request_options=request_options,
        )
        return _response.data


class AsyncDfspCertificateAuthorityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDfspCertificateAuthorityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDfspCertificateAuthorityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDfspCertificateAuthorityClient
        """
        return self._raw_client

    async def get_dfs_pca(self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> CaInfo:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaInfo
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_certificate_authority.get_dfs_pca(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfs_pca(dfsp_id, request_options=request_options)
        return _response.data

    async def set_dfs_pca(
        self,
        dfsp_id: str,
        *,
        root_certificate: typing.Optional[str] = OMIT,
        intermediate_chain: typing.Optional[str] = OMIT,
        private_key: typing.Optional[str] = OMIT,
        validations: typing.Optional[ValidationList] = OMIT,
        validation_state: typing.Optional[ValidationState] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CaInfo:
        """
        Saves the DFSP certificates. Both parameters are optional. It replaces the previous CA if there was one.

        * rootCertificate: a root certificate used by the DFSP. Can be a self-signed certificate, or a globally trusted CA like Digicert.
        * intermediateChain: list of intermediate certificates.

        The following combinations are possible

        * no rootCertificate and no intermediateChain: The DFSP uses a trusted CA to sign its certificates.
        * rootCertificate and no intermediateChain: The DFSP uses a self-signed CA to sign its certificates.
        * no rootCertificate and intermediateChain: The DFSP uses a chain of intermediate certificates ultimately signed by a trusted CA to sign its certificates.
        * rootCertificate and intermediateChain: The DFSP uses a chain of intermediate certificates ultimately signed by a self-signed CA to sign its certificates.

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        root_certificate : typing.Optional[str]
            PEM-encoded certificate

        intermediate_chain : typing.Optional[str]
            PEM-encoded certificate

        private_key : typing.Optional[str]
            PEM-encoded private key

        validations : typing.Optional[ValidationList]

        validation_state : typing.Optional[ValidationState]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CaInfo
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_certificate_authority.set_dfs_pca(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_dfs_pca(
            dfsp_id,
            root_certificate=root_certificate,
            intermediate_chain=intermediate_chain,
            private_key=private_key,
            validations=validations,
            validation_state=validation_state,
            request_options=request_options,
        )
        return _response.data
