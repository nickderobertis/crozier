

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.base_attribute_dto import BaseAttributeDto
from ..types.certificate_data_response_dto import CertificateDataResponseDto
from ..types.certificate_identification_response_dto import CertificateIdentificationResponseDto
from ..types.certificate_operation_status_response_dto import CertificateOperationStatusResponseDto
from ..types.certificate_request_format import CertificateRequestFormat
from ..types.certificate_revocation_reason import CertificateRevocationReason
from ..types.metadata_attribute import MetadataAttribute
from ..types.request_attribute import RequestAttribute
from .raw_client import AsyncRawCertificateManagementClient, RawCertificateManagementClient


OMIT = typing.cast(typing.Any, ...)


class CertificateManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCertificateManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCertificateManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCertificateManagementClient
        """
        return self._raw_client

    def revoke_certificate(
        self,
        uuid_: str,
        *,
        reason: CertificateRevocationReason,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        attributes: typing.Sequence[RequestAttribute],
        certificate: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Revoke a certificate. The Authority Provider may complete the operation synchronously or asynchronously.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        reason : CertificateRevocationReason
            Revocation reason

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        attributes : typing.Sequence[RequestAttribute]
            List of Attributes to revoke Certificate

        certificate : str
            Base64 Certificate content. (Certificate to be revoked)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import (
            AttributeContentType,
            CertificateRevocationReason,
            FernApi,
            RequestAttribute_V2,
        )

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.certificate_management.revoke_certificate(
            uuid_="uuid",
            reason=CertificateRevocationReason.UNSPECIFIED,
            ra_profile_attributes=[
                RequestAttribute_V2(
                    uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                    name="Attribute",
                    content_type=AttributeContentType.STRING,
                )
            ],
            attributes=[
                RequestAttribute_V2(
                    uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                    name="Attribute",
                    content_type=AttributeContentType.STRING,
                )
            ],
            certificate="certificate",
        )
        """
        _response = self._raw_client.revoke_certificate(
            uuid_,
            reason=reason,
            ra_profile_attributes=ra_profile_attributes,
            attributes=attributes,
            certificate=certificate,
            request_options=request_options,
        )
        return _response.data

    def get_revoke_certificate_status(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        meta: typing.Optional[typing.Sequence[MetadataAttribute]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CertificateOperationStatusResponseDto:
        """
        Return the current status of an asynchronous certificate revocation.

        Called for an asynchronous revocation that previously responded
        `202 Accepted`. For revocation, the `certificateData` field of the response
        is unused (revocation completion carries no payload).

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profile attributes

        meta : typing.Optional[typing.Sequence[MetadataAttribute]]
            Technology-specific metadata that was returned by the Authority Provider in the original `202 Accepted` response, sent back here so the Authority Provider can resolve the in-flight operation and report its status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateOperationStatusResponseDto
            Status retrieved. Response carries one of `IN_PROGRESS`, `COMPLETED`, or `FAILED`.

        Examples
        --------
        from fern import AttributeContentType, FernApi, RequestAttribute_V2

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.certificate_management.get_revoke_certificate_status(
            uuid_="uuid",
            ra_profile_attributes=[
                RequestAttribute_V2(
                    uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                    name="Attribute",
                    content_type=AttributeContentType.STRING,
                )
            ],
        )
        """
        _response = self._raw_client.get_revoke_certificate_status(
            uuid_, ra_profile_attributes=ra_profile_attributes, meta=meta, request_options=request_options
        )
        return _response.data

    def cancel_revoke_certificate(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        meta: typing.Optional[typing.Sequence[MetadataAttribute]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Abort an in-flight certificate revocation.

        Called for an asynchronous revocation that previously responded
        `202 Accepted`. The request body carries the RA profile attributes and the
        same `MetadataAttribute` entries returned in the original `202 Accepted`
        response.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profile attributes

        meta : typing.Optional[typing.Sequence[MetadataAttribute]]
            Technology-specific metadata that was returned by the Authority Provider in the original `202 Accepted` response, sent back here so the Authority Provider can identify the in-flight operation it must abort.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import AttributeContentType, FernApi, RequestAttribute_V2

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.certificate_management.cancel_revoke_certificate(
            uuid_="uuid",
            ra_profile_attributes=[
                RequestAttribute_V2(
                    uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                    name="Attribute",
                    content_type=AttributeContentType.STRING,
                )
            ],
        )
        """
        _response = self._raw_client.cancel_revoke_certificate(
            uuid_, ra_profile_attributes=ra_profile_attributes, meta=meta, request_options=request_options
        )
        return _response.data

    def validate_revoke_certificate_attributes(
        self,
        uuid_: str,
        *,
        request: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request : typing.Sequence[RequestAttribute]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import AttributeContentType, FernApi, RequestAttribute_V2

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.certificate_management.validate_revoke_certificate_attributes(
            uuid_="uuid",
            request=[
                RequestAttribute_V2(
                    uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                    name="Attribute",
                    content_type=AttributeContentType.STRING,
                )
            ],
        )
        """
        _response = self._raw_client.validate_revoke_certificate_attributes(
            uuid_, request=request, request_options=request_options
        )
        return _response.data

    def renew_certificate(
        self,
        uuid_: str,
        *,
        request: str,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        certificate: str,
        meta: typing.Sequence[MetadataAttribute],
        format: typing.Optional[CertificateRequestFormat] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CertificateDataResponseDto:
        """
        Renew a certificate. The Authority Provider may complete the operation synchronously or asynchronously.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request : str
            Certificate signing request encoded as Base64 string

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        certificate : str
            Base64 Certificate content. (Certificate to be renewed)

        meta : typing.Sequence[MetadataAttribute]
            Metadata for the Certificate

        format : typing.Optional[CertificateRequestFormat]
            Certificate signing request format

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateDataResponseDto
            Certificate renewed synchronously; response carries the new certificate.

        Examples
        --------
        from fern import (
            AttributeContentType,
            AttributeType,
            FernApi,
            MetadataAttributeProperties,
            MetadataAttributeV2,
            RequestAttribute_V2,
        )

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.certificate_management.renew_certificate(
            uuid_="uuid",
            request="request",
            ra_profile_attributes=[
                RequestAttribute_V2(
                    uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                    name="Attribute",
                    content_type=AttributeContentType.STRING,
                )
            ],
            certificate="certificate",
            meta=[
                MetadataAttributeV2(
                    uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                    name="Attribute",
                    version=1,
                    type=AttributeType.DATA,
                    content_type=AttributeContentType.STRING,
                    properties=MetadataAttributeProperties(
                        label="Attribute Name",
                        visible=True,
                    ),
                )
            ],
        )
        """
        _response = self._raw_client.renew_certificate(
            uuid_,
            request=request,
            ra_profile_attributes=ra_profile_attributes,
            certificate=certificate,
            meta=meta,
            format=format,
            request_options=request_options,
        )
        return _response.data

    def issue_certificate(
        self,
        uuid_: str,
        *,
        request: str,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        attributes: typing.Sequence[RequestAttribute],
        format: typing.Optional[CertificateRequestFormat] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CertificateDataResponseDto:
        """
        Issue a certificate. The Authority Provider may complete the operation synchronously or asynchronously.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request : str
            Certificate signing request encoded as Base64 string

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        attributes : typing.Sequence[RequestAttribute]
            List of Attributes to issue Certificate

        format : typing.Optional[CertificateRequestFormat]
            Certificate signing request format

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateDataResponseDto
            Certificate issued synchronously; response carries the issued certificate.

        Examples
        --------
        from fern import AttributeContentType, FernApi, RequestAttribute_V2

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.certificate_management.issue_certificate(
            uuid_="uuid",
            request="request",
            ra_profile_attributes=[
                RequestAttribute_V2(
                    uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                    name="Attribute",
                    content_type=AttributeContentType.STRING,
                )
            ],
            attributes=[
                RequestAttribute_V2(
                    uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                    name="Attribute",
                    content_type=AttributeContentType.STRING,
                )
            ],
        )
        """
        _response = self._raw_client.issue_certificate(
            uuid_,
            request=request,
            ra_profile_attributes=ra_profile_attributes,
            attributes=attributes,
            format=format,
            request_options=request_options,
        )
        return _response.data

    def get_issue_certificate_status(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        meta: typing.Optional[typing.Sequence[MetadataAttribute]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CertificateOperationStatusResponseDto:
        """
        Return the current status of an asynchronous certificate issuance.

        Called for an asynchronous issuance or renewal that previously responded
        `202 Accepted`. The request body carries the RA profile attributes and the
        same `MetadataAttribute` entries returned in the original `202 Accepted`
        response, so the Authority Provider can resolve the operation.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profile attributes

        meta : typing.Optional[typing.Sequence[MetadataAttribute]]
            Technology-specific metadata that was returned by the Authority Provider in the original `202 Accepted` response, sent back here so the Authority Provider can resolve the in-flight operation and report its status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateOperationStatusResponseDto
            Status retrieved. Response carries one of `IN_PROGRESS`, `COMPLETED`, or `FAILED`. When `COMPLETED`, the response includes the issued certificate (Base64) in `certificateData`.

        Examples
        --------
        from fern import AttributeContentType, FernApi, RequestAttribute_V2

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.certificate_management.get_issue_certificate_status(
            uuid_="uuid",
            ra_profile_attributes=[
                RequestAttribute_V2(
                    uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                    name="Attribute",
                    content_type=AttributeContentType.STRING,
                )
            ],
        )
        """
        _response = self._raw_client.get_issue_certificate_status(
            uuid_, ra_profile_attributes=ra_profile_attributes, meta=meta, request_options=request_options
        )
        return _response.data

    def cancel_issue_certificate(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        meta: typing.Optional[typing.Sequence[MetadataAttribute]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Abort an in-flight certificate issuance or renewal.

        Called for an asynchronous issuance, renewal, or rekey that previously
        responded `202 Accepted`. The request body carries the RA profile
        attributes and the same `MetadataAttribute` entries returned in the
        original `202 Accepted` response, so the Authority Provider can resolve
        the operation it must abort.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profile attributes

        meta : typing.Optional[typing.Sequence[MetadataAttribute]]
            Technology-specific metadata that was returned by the Authority Provider in the original `202 Accepted` response, sent back here so the Authority Provider can identify the in-flight operation it must abort.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import AttributeContentType, FernApi, RequestAttribute_V2

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.certificate_management.cancel_issue_certificate(
            uuid_="uuid",
            ra_profile_attributes=[
                RequestAttribute_V2(
                    uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                    name="Attribute",
                    content_type=AttributeContentType.STRING,
                )
            ],
        )
        """
        _response = self._raw_client.cancel_issue_certificate(
            uuid_, ra_profile_attributes=ra_profile_attributes, meta=meta, request_options=request_options
        )
        return _response.data

    def validate_issue_certificate_attributes(
        self,
        uuid_: str,
        *,
        request: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request : typing.Sequence[RequestAttribute]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import AttributeContentType, FernApi, RequestAttribute_V2

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.certificate_management.validate_issue_certificate_attributes(
            uuid_="uuid",
            request=[
                RequestAttribute_V2(
                    uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                    name="Attribute",
                    content_type=AttributeContentType.STRING,
                )
            ],
        )
        """
        _response = self._raw_client.validate_issue_certificate_attributes(
            uuid_, request=request, request_options=request_options
        )
        return _response.data

    def identify_certificate(
        self,
        uuid_: str,
        *,
        certificate: str,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CertificateIdentificationResponseDto:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        certificate : str
            Base64 Certificate content. (certificate to be identified)

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateIdentificationResponseDto
            Certificate identified

        Examples
        --------
        from fern import AttributeContentType, FernApi, RequestAttribute_V2

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.certificate_management.identify_certificate(
            uuid_="uuid",
            certificate="certificate",
            ra_profile_attributes=[
                RequestAttribute_V2(
                    uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                    name="Attribute",
                    content_type=AttributeContentType.STRING,
                )
            ],
        )
        """
        _response = self._raw_client.identify_certificate(
            uuid_, certificate=certificate, ra_profile_attributes=ra_profile_attributes, request_options=request_options
        )
        return _response.data

    def list_revoke_certificate_attributes(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BaseAttributeDto]:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BaseAttributeDto]
            Revoke certificate attribute list retrieved

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.certificate_management.list_revoke_certificate_attributes(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.list_revoke_certificate_attributes(uuid_, request_options=request_options)
        return _response.data

    def list_issue_certificate_attributes(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BaseAttributeDto]:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BaseAttributeDto]
            Issue certificate attribute list retrieved

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.certificate_management.list_issue_certificate_attributes(
            uuid_="uuid",
        )
        """
        _response = self._raw_client.list_issue_certificate_attributes(uuid_, request_options=request_options)
        return _response.data


class AsyncCertificateManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCertificateManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCertificateManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCertificateManagementClient
        """
        return self._raw_client

    async def revoke_certificate(
        self,
        uuid_: str,
        *,
        reason: CertificateRevocationReason,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        attributes: typing.Sequence[RequestAttribute],
        certificate: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Revoke a certificate. The Authority Provider may complete the operation synchronously or asynchronously.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        reason : CertificateRevocationReason
            Revocation reason

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        attributes : typing.Sequence[RequestAttribute]
            List of Attributes to revoke Certificate

        certificate : str
            Base64 Certificate content. (Certificate to be revoked)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            AttributeContentType,
            CertificateRevocationReason,
            RequestAttribute_V2,
        )

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.certificate_management.revoke_certificate(
                uuid_="uuid",
                reason=CertificateRevocationReason.UNSPECIFIED,
                ra_profile_attributes=[
                    RequestAttribute_V2(
                        uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                        name="Attribute",
                        content_type=AttributeContentType.STRING,
                    )
                ],
                attributes=[
                    RequestAttribute_V2(
                        uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                        name="Attribute",
                        content_type=AttributeContentType.STRING,
                    )
                ],
                certificate="certificate",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revoke_certificate(
            uuid_,
            reason=reason,
            ra_profile_attributes=ra_profile_attributes,
            attributes=attributes,
            certificate=certificate,
            request_options=request_options,
        )
        return _response.data

    async def get_revoke_certificate_status(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        meta: typing.Optional[typing.Sequence[MetadataAttribute]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CertificateOperationStatusResponseDto:
        """
        Return the current status of an asynchronous certificate revocation.

        Called for an asynchronous revocation that previously responded
        `202 Accepted`. For revocation, the `certificateData` field of the response
        is unused (revocation completion carries no payload).

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profile attributes

        meta : typing.Optional[typing.Sequence[MetadataAttribute]]
            Technology-specific metadata that was returned by the Authority Provider in the original `202 Accepted` response, sent back here so the Authority Provider can resolve the in-flight operation and report its status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateOperationStatusResponseDto
            Status retrieved. Response carries one of `IN_PROGRESS`, `COMPLETED`, or `FAILED`.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AttributeContentType, RequestAttribute_V2

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.certificate_management.get_revoke_certificate_status(
                uuid_="uuid",
                ra_profile_attributes=[
                    RequestAttribute_V2(
                        uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                        name="Attribute",
                        content_type=AttributeContentType.STRING,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_revoke_certificate_status(
            uuid_, ra_profile_attributes=ra_profile_attributes, meta=meta, request_options=request_options
        )
        return _response.data

    async def cancel_revoke_certificate(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        meta: typing.Optional[typing.Sequence[MetadataAttribute]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Abort an in-flight certificate revocation.

        Called for an asynchronous revocation that previously responded
        `202 Accepted`. The request body carries the RA profile attributes and the
        same `MetadataAttribute` entries returned in the original `202 Accepted`
        response.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profile attributes

        meta : typing.Optional[typing.Sequence[MetadataAttribute]]
            Technology-specific metadata that was returned by the Authority Provider in the original `202 Accepted` response, sent back here so the Authority Provider can identify the in-flight operation it must abort.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AttributeContentType, RequestAttribute_V2

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.certificate_management.cancel_revoke_certificate(
                uuid_="uuid",
                ra_profile_attributes=[
                    RequestAttribute_V2(
                        uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                        name="Attribute",
                        content_type=AttributeContentType.STRING,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_revoke_certificate(
            uuid_, ra_profile_attributes=ra_profile_attributes, meta=meta, request_options=request_options
        )
        return _response.data

    async def validate_revoke_certificate_attributes(
        self,
        uuid_: str,
        *,
        request: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request : typing.Sequence[RequestAttribute]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AttributeContentType, RequestAttribute_V2

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.certificate_management.validate_revoke_certificate_attributes(
                uuid_="uuid",
                request=[
                    RequestAttribute_V2(
                        uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                        name="Attribute",
                        content_type=AttributeContentType.STRING,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_revoke_certificate_attributes(
            uuid_, request=request, request_options=request_options
        )
        return _response.data

    async def renew_certificate(
        self,
        uuid_: str,
        *,
        request: str,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        certificate: str,
        meta: typing.Sequence[MetadataAttribute],
        format: typing.Optional[CertificateRequestFormat] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CertificateDataResponseDto:
        """
        Renew a certificate. The Authority Provider may complete the operation synchronously or asynchronously.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request : str
            Certificate signing request encoded as Base64 string

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        certificate : str
            Base64 Certificate content. (Certificate to be renewed)

        meta : typing.Sequence[MetadataAttribute]
            Metadata for the Certificate

        format : typing.Optional[CertificateRequestFormat]
            Certificate signing request format

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateDataResponseDto
            Certificate renewed synchronously; response carries the new certificate.

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            AttributeContentType,
            AttributeType,
            MetadataAttributeProperties,
            MetadataAttributeV2,
            RequestAttribute_V2,
        )

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.certificate_management.renew_certificate(
                uuid_="uuid",
                request="request",
                ra_profile_attributes=[
                    RequestAttribute_V2(
                        uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                        name="Attribute",
                        content_type=AttributeContentType.STRING,
                    )
                ],
                certificate="certificate",
                meta=[
                    MetadataAttributeV2(
                        uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                        name="Attribute",
                        version=1,
                        type=AttributeType.DATA,
                        content_type=AttributeContentType.STRING,
                        properties=MetadataAttributeProperties(
                            label="Attribute Name",
                            visible=True,
                        ),
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.renew_certificate(
            uuid_,
            request=request,
            ra_profile_attributes=ra_profile_attributes,
            certificate=certificate,
            meta=meta,
            format=format,
            request_options=request_options,
        )
        return _response.data

    async def issue_certificate(
        self,
        uuid_: str,
        *,
        request: str,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        attributes: typing.Sequence[RequestAttribute],
        format: typing.Optional[CertificateRequestFormat] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CertificateDataResponseDto:
        """
        Issue a certificate. The Authority Provider may complete the operation synchronously or asynchronously.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request : str
            Certificate signing request encoded as Base64 string

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        attributes : typing.Sequence[RequestAttribute]
            List of Attributes to issue Certificate

        format : typing.Optional[CertificateRequestFormat]
            Certificate signing request format

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateDataResponseDto
            Certificate issued synchronously; response carries the issued certificate.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AttributeContentType, RequestAttribute_V2

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.certificate_management.issue_certificate(
                uuid_="uuid",
                request="request",
                ra_profile_attributes=[
                    RequestAttribute_V2(
                        uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                        name="Attribute",
                        content_type=AttributeContentType.STRING,
                    )
                ],
                attributes=[
                    RequestAttribute_V2(
                        uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                        name="Attribute",
                        content_type=AttributeContentType.STRING,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.issue_certificate(
            uuid_,
            request=request,
            ra_profile_attributes=ra_profile_attributes,
            attributes=attributes,
            format=format,
            request_options=request_options,
        )
        return _response.data

    async def get_issue_certificate_status(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        meta: typing.Optional[typing.Sequence[MetadataAttribute]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CertificateOperationStatusResponseDto:
        """
        Return the current status of an asynchronous certificate issuance.

        Called for an asynchronous issuance or renewal that previously responded
        `202 Accepted`. The request body carries the RA profile attributes and the
        same `MetadataAttribute` entries returned in the original `202 Accepted`
        response, so the Authority Provider can resolve the operation.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profile attributes

        meta : typing.Optional[typing.Sequence[MetadataAttribute]]
            Technology-specific metadata that was returned by the Authority Provider in the original `202 Accepted` response, sent back here so the Authority Provider can resolve the in-flight operation and report its status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateOperationStatusResponseDto
            Status retrieved. Response carries one of `IN_PROGRESS`, `COMPLETED`, or `FAILED`. When `COMPLETED`, the response includes the issued certificate (Base64) in `certificateData`.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AttributeContentType, RequestAttribute_V2

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.certificate_management.get_issue_certificate_status(
                uuid_="uuid",
                ra_profile_attributes=[
                    RequestAttribute_V2(
                        uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                        name="Attribute",
                        content_type=AttributeContentType.STRING,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_issue_certificate_status(
            uuid_, ra_profile_attributes=ra_profile_attributes, meta=meta, request_options=request_options
        )
        return _response.data

    async def cancel_issue_certificate(
        self,
        uuid_: str,
        *,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        meta: typing.Optional[typing.Sequence[MetadataAttribute]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Abort an in-flight certificate issuance or renewal.

        Called for an asynchronous issuance, renewal, or rekey that previously
        responded `202 Accepted`. The request body carries the RA profile
        attributes and the same `MetadataAttribute` entries returned in the
        original `202 Accepted` response, so the Authority Provider can resolve
        the operation it must abort.

        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profile attributes

        meta : typing.Optional[typing.Sequence[MetadataAttribute]]
            Technology-specific metadata that was returned by the Authority Provider in the original `202 Accepted` response, sent back here so the Authority Provider can identify the in-flight operation it must abort.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AttributeContentType, RequestAttribute_V2

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.certificate_management.cancel_issue_certificate(
                uuid_="uuid",
                ra_profile_attributes=[
                    RequestAttribute_V2(
                        uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                        name="Attribute",
                        content_type=AttributeContentType.STRING,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_issue_certificate(
            uuid_, ra_profile_attributes=ra_profile_attributes, meta=meta, request_options=request_options
        )
        return _response.data

    async def validate_issue_certificate_attributes(
        self,
        uuid_: str,
        *,
        request: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request : typing.Sequence[RequestAttribute]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AttributeContentType, RequestAttribute_V2

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.certificate_management.validate_issue_certificate_attributes(
                uuid_="uuid",
                request=[
                    RequestAttribute_V2(
                        uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                        name="Attribute",
                        content_type=AttributeContentType.STRING,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_issue_certificate_attributes(
            uuid_, request=request, request_options=request_options
        )
        return _response.data

    async def identify_certificate(
        self,
        uuid_: str,
        *,
        certificate: str,
        ra_profile_attributes: typing.Sequence[RequestAttribute],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CertificateIdentificationResponseDto:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        certificate : str
            Base64 Certificate content. (certificate to be identified)

        ra_profile_attributes : typing.Sequence[RequestAttribute]
            List of RA Profiles attributes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CertificateIdentificationResponseDto
            Certificate identified

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AttributeContentType, RequestAttribute_V2

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.certificate_management.identify_certificate(
                uuid_="uuid",
                certificate="certificate",
                ra_profile_attributes=[
                    RequestAttribute_V2(
                        uuid_="b11c9be1-b619-4ef5-be1b-a1cd9ef265b7",
                        name="Attribute",
                        content_type=AttributeContentType.STRING,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.identify_certificate(
            uuid_, certificate=certificate, ra_profile_attributes=ra_profile_attributes, request_options=request_options
        )
        return _response.data

    async def list_revoke_certificate_attributes(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BaseAttributeDto]:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BaseAttributeDto]
            Revoke certificate attribute list retrieved

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.certificate_management.list_revoke_certificate_attributes(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_revoke_certificate_attributes(uuid_, request_options=request_options)
        return _response.data

    async def list_issue_certificate_attributes(
        self, uuid_: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BaseAttributeDto]:
        """
        Parameters
        ----------
        uuid_ : str
            Authority Instance UUID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BaseAttributeDto]
            Issue certificate attribute list retrieved

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.certificate_management.list_issue_certificate_attributes(
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_issue_certificate_attributes(uuid_, request_options=request_options)
        return _response.data
