

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.inbound_enrollment import InboundEnrollment
from ..types.object_created_response import ObjectCreatedResponse
from .raw_client import AsyncRawDfspClientCertificateClient, RawDfspClientCertificateClient


OMIT = typing.cast(typing.Any, ...)


class DfspClientCertificateClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDfspClientCertificateClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDfspClientCertificateClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDfspClientCertificateClient
        """
        return self._raw_client

    def get_dfsp_inbound_enrollments(
        self,
        dfsp_id: str,
        *,
        state: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[InboundEnrollment]:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        state : typing.Optional[str]
            state to filter enrollments by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[InboundEnrollment]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_client_certificate.get_dfsp_inbound_enrollments(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.get_dfsp_inbound_enrollments(dfsp_id, state=state, request_options=request_options)
        return _response.data

    def create_dfsp_inbound_enrollment(
        self, dfsp_id: str, *, client_csr: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ObjectCreatedResponse:
        """
        Create an InboundEnrollment, associate the CSR to it, and set its state to CSR_LOADED. It validates that the CSR Public Key length is at least 4096 bits and that the CSR signature algorithm is 'sha256WithRSAEncryption'

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        client_csr : str
            PEM encoded CSR

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ObjectCreatedResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_client_certificate.create_dfsp_inbound_enrollment(
            dfsp_id="dfspId",
            client_csr="clientCSR",
        )
        """
        _response = self._raw_client.create_dfsp_inbound_enrollment(
            dfsp_id, client_csr=client_csr, request_options=request_options
        )
        return _response.data

    def get_dfsp_inbound_enrollment(
        self, dfsp_id: str, en_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InboundEnrollment:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        en_id : str
            Enrollment id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InboundEnrollment
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_client_certificate.get_dfsp_inbound_enrollment(
            dfsp_id="dfspId",
            en_id="enId",
        )
        """
        _response = self._raw_client.get_dfsp_inbound_enrollment(dfsp_id, en_id, request_options=request_options)
        return _response.data

    def sign_dfsp_inbound_enrollment(
        self, dfsp_id: str, en_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InboundEnrollment:
        """
        The Connection Manager creates a Certificate based on the CSR, using the internal CA. It adds this certificate to the enrollment and updates its state to CERT_SIGNED

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        en_id : str
            Enrollment id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InboundEnrollment
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.dfsp_client_certificate.sign_dfsp_inbound_enrollment(
            dfsp_id="dfspId",
            en_id="enId",
        )
        """
        _response = self._raw_client.sign_dfsp_inbound_enrollment(dfsp_id, en_id, request_options=request_options)
        return _response.data


class AsyncDfspClientCertificateClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDfspClientCertificateClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDfspClientCertificateClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDfspClientCertificateClient
        """
        return self._raw_client

    async def get_dfsp_inbound_enrollments(
        self,
        dfsp_id: str,
        *,
        state: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[InboundEnrollment]:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        state : typing.Optional[str]
            state to filter enrollments by

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[InboundEnrollment]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_client_certificate.get_dfsp_inbound_enrollments(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfsp_inbound_enrollments(
            dfsp_id, state=state, request_options=request_options
        )
        return _response.data

    async def create_dfsp_inbound_enrollment(
        self, dfsp_id: str, *, client_csr: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ObjectCreatedResponse:
        """
        Create an InboundEnrollment, associate the CSR to it, and set its state to CSR_LOADED. It validates that the CSR Public Key length is at least 4096 bits and that the CSR signature algorithm is 'sha256WithRSAEncryption'

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        client_csr : str
            PEM encoded CSR

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ObjectCreatedResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_client_certificate.create_dfsp_inbound_enrollment(
                dfsp_id="dfspId",
                client_csr="clientCSR",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_dfsp_inbound_enrollment(
            dfsp_id, client_csr=client_csr, request_options=request_options
        )
        return _response.data

    async def get_dfsp_inbound_enrollment(
        self, dfsp_id: str, en_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InboundEnrollment:
        """
        Parameters
        ----------
        dfsp_id : str
            DFSP id

        en_id : str
            Enrollment id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InboundEnrollment
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_client_certificate.get_dfsp_inbound_enrollment(
                dfsp_id="dfspId",
                en_id="enId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfsp_inbound_enrollment(dfsp_id, en_id, request_options=request_options)
        return _response.data

    async def sign_dfsp_inbound_enrollment(
        self, dfsp_id: str, en_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InboundEnrollment:
        """
        The Connection Manager creates a Certificate based on the CSR, using the internal CA. It adds this certificate to the enrollment and updates its state to CERT_SIGNED

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        en_id : str
            Enrollment id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InboundEnrollment
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.dfsp_client_certificate.sign_dfsp_inbound_enrollment(
                dfsp_id="dfspId",
                en_id="enId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sign_dfsp_inbound_enrollment(dfsp_id, en_id, request_options=request_options)
        return _response.data
