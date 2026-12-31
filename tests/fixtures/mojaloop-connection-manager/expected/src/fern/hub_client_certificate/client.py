

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.object_created_response import ObjectCreatedResponse
from ..types.outbound_enrollment import OutboundEnrollment
from .raw_client import AsyncRawHubClientCertificateClient, RawHubClientCertificateClient


OMIT = typing.cast(typing.Any, ...)


class HubClientCertificateClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawHubClientCertificateClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawHubClientCertificateClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawHubClientCertificateClient
        """
        return self._raw_client

    def get_dfsp_outbound_enrollments(
        self,
        dfsp_id: str,
        *,
        state: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[OutboundEnrollment]:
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
        typing.List[OutboundEnrollment]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hub_client_certificate.get_dfsp_outbound_enrollments(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.get_dfsp_outbound_enrollments(
            dfsp_id, state=state, request_options=request_options
        )
        return _response.data

    def create_csr_and_dfsp_outbound_enrollment(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ObjectCreatedResponse:
        """
        Creates a CSR, signed by the CA. Creates an OutboundEnrollment, associate the CSR to it, and set its state to CSR_LOADED.

        Parameters
        ----------
        dfsp_id : str
            DFSP id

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
        client.hub_client_certificate.create_csr_and_dfsp_outbound_enrollment(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.create_csr_and_dfsp_outbound_enrollment(dfsp_id, request_options=request_options)
        return _response.data

    def onboard_dfsp(self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Apply all certificates stored in Vault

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
        client.hub_client_certificate.onboard_dfsp(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.onboard_dfsp(dfsp_id, request_options=request_options)
        return _response.data

    def get_dfsp_outbound_enrollment(
        self, dfsp_id: str, en_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OutboundEnrollment:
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
        OutboundEnrollment
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hub_client_certificate.get_dfsp_outbound_enrollment(
            dfsp_id="dfspId",
            en_id="enId",
        )
        """
        _response = self._raw_client.get_dfsp_outbound_enrollment(dfsp_id, en_id, request_options=request_options)
        return _response.data

    def add_dfsp_outbound_enrollment_certificate(
        self,
        dfsp_id: str,
        en_id: str,
        *,
        certificate: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OutboundEnrollment:
        """
        Sets the certificate, and change the enrollment state to CERT_SIGNED. Returns the enrollment. This operation doesn't validate the certificate, see POST ./validate

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        en_id : str
            Enrollment id

        certificate : typing.Optional[str]
            PEM encoded

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OutboundEnrollment
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hub_client_certificate.add_dfsp_outbound_enrollment_certificate(
            dfsp_id="dfspId",
            en_id="enId",
        )
        """
        _response = self._raw_client.add_dfsp_outbound_enrollment_certificate(
            dfsp_id, en_id, certificate=certificate, request_options=request_options
        )
        return _response.data

    def validate_dfsp_outbound_enrollment_certificate(
        self, dfsp_id: str, en_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OutboundEnrollment:
        """
        Validate a DFSP Outbound enrollment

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
        OutboundEnrollment
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.hub_client_certificate.validate_dfsp_outbound_enrollment_certificate(
            dfsp_id="dfspId",
            en_id="enId",
        )
        """
        _response = self._raw_client.validate_dfsp_outbound_enrollment_certificate(
            dfsp_id, en_id, request_options=request_options
        )
        return _response.data


class AsyncHubClientCertificateClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawHubClientCertificateClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawHubClientCertificateClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawHubClientCertificateClient
        """
        return self._raw_client

    async def get_dfsp_outbound_enrollments(
        self,
        dfsp_id: str,
        *,
        state: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[OutboundEnrollment]:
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
        typing.List[OutboundEnrollment]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hub_client_certificate.get_dfsp_outbound_enrollments(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfsp_outbound_enrollments(
            dfsp_id, state=state, request_options=request_options
        )
        return _response.data

    async def create_csr_and_dfsp_outbound_enrollment(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ObjectCreatedResponse:
        """
        Creates a CSR, signed by the CA. Creates an OutboundEnrollment, associate the CSR to it, and set its state to CSR_LOADED.

        Parameters
        ----------
        dfsp_id : str
            DFSP id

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
            await client.hub_client_certificate.create_csr_and_dfsp_outbound_enrollment(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_csr_and_dfsp_outbound_enrollment(
            dfsp_id, request_options=request_options
        )
        return _response.data

    async def onboard_dfsp(self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Apply all certificates stored in Vault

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
            await client.hub_client_certificate.onboard_dfsp(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.onboard_dfsp(dfsp_id, request_options=request_options)
        return _response.data

    async def get_dfsp_outbound_enrollment(
        self, dfsp_id: str, en_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OutboundEnrollment:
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
        OutboundEnrollment
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hub_client_certificate.get_dfsp_outbound_enrollment(
                dfsp_id="dfspId",
                en_id="enId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfsp_outbound_enrollment(dfsp_id, en_id, request_options=request_options)
        return _response.data

    async def add_dfsp_outbound_enrollment_certificate(
        self,
        dfsp_id: str,
        en_id: str,
        *,
        certificate: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OutboundEnrollment:
        """
        Sets the certificate, and change the enrollment state to CERT_SIGNED. Returns the enrollment. This operation doesn't validate the certificate, see POST ./validate

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        en_id : str
            Enrollment id

        certificate : typing.Optional[str]
            PEM encoded

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OutboundEnrollment
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hub_client_certificate.add_dfsp_outbound_enrollment_certificate(
                dfsp_id="dfspId",
                en_id="enId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_dfsp_outbound_enrollment_certificate(
            dfsp_id, en_id, certificate=certificate, request_options=request_options
        )
        return _response.data

    async def validate_dfsp_outbound_enrollment_certificate(
        self, dfsp_id: str, en_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OutboundEnrollment:
        """
        Validate a DFSP Outbound enrollment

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
        OutboundEnrollment
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.hub_client_certificate.validate_dfsp_outbound_enrollment_certificate(
                dfsp_id="dfspId",
                en_id="enId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_dfsp_outbound_enrollment_certificate(
            dfsp_id, en_id, request_options=request_options
        )
        return _response.data
