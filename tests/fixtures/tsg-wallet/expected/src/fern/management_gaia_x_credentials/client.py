

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.credential_subject import CredentialSubject
from ..types.credentials_dto import CredentialsDto
from ..types.verifiable_credential import VerifiableCredential
from .raw_client import AsyncRawManagementGaiaXCredentialsClient, RawManagementGaiaXCredentialsClient


OMIT = typing.cast(typing.Any, ...)


class ManagementGaiaXCredentialsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManagementGaiaXCredentialsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManagementGaiaXCredentialsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManagementGaiaXCredentialsClient
        """
        return self._raw_client

    def gaia_x_management_controller_request_legal_registration_number_credential(
        self,
        *,
        vc_id: str,
        clearing_house: str,
        credential_subject: CredentialSubject,
        additional_info: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialsDto:
        """
        Self-issue a Legal Registration Number credential following the Gaia-X Trust Framework

        Parameters
        ----------
        vc_id : str
            Unique identifier for the VC

        clearing_house : str
            Clearing house identifier

        credential_subject : CredentialSubject
            The credential subject details

        additional_info : typing.Optional[str]
            Additional optional information

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialsDto


        Examples
        --------
        from fern import CredentialSubject, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_gaia_x_credentials.gaia_x_management_controller_request_legal_registration_number_credential(
            vc_id="vc-123",
            clearing_house="clearing-house-01",
            credential_subject=CredentialSubject(
                id="did:example:subject-1",
            ),
        )
        """
        _response = self._raw_client.gaia_x_management_controller_request_legal_registration_number_credential(
            vc_id=vc_id,
            clearing_house=clearing_house,
            credential_subject=credential_subject,
            additional_info=additional_info,
            request_options=request_options,
        )
        return _response.data

    def gaia_x_management_controller_request_compliance_credential(
        self,
        *,
        vc_id: str,
        clearing_house: str,
        credentials: typing.Sequence[VerifiableCredential],
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialsDto:
        """
        Request a compliance credential from a Gaia-X Digital Clearing House based on existing credentials within this wallet

        Parameters
        ----------
        vc_id : str
            Unique identifier for the VC

        clearing_house : str
            Clearing house identifier

        credentials : typing.Sequence[VerifiableCredential]
            An array of verifiable credentials

        note : typing.Optional[str]
            Additional optional note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialsDto


        Examples
        --------
        from fern import (
            DataIntegrityProof,
            DataIntegrityProofType,
            FernApi,
            VerifiableCredential,
            VerifiableCredentialContextItem,
            VerifiableCredentialCredentialSubject,
        )

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_gaia_x_credentials.gaia_x_management_controller_request_compliance_credential(
            vc_id="vc-456",
            clearing_house="clearing-house-02",
            credentials=[
                VerifiableCredential(
                    context=[
                        VerifiableCredentialContextItem.HTTPS_WWW_W3ORG_NS_CREDENTIALS_V2
                    ],
                    type=["VerifiableCredential", "TestCredential"],
                    credential_subject=VerifiableCredentialCredentialSubject(
                        id="did:example:subject-1",
                    ),
                    issuer="issuer-1",
                    proof=[
                        DataIntegrityProof(
                            type=DataIntegrityProofType.DATA_INTEGRITY_PROOF,
                            proof_purpose="assertionMethod",
                            verification_method="did:example:123456#key-1",
                            cryptosuite="eddsa-jcs-2022",
                            created="created",
                            proof_value="",
                        )
                    ],
                ),
                VerifiableCredential(
                    context=[
                        VerifiableCredentialContextItem.HTTPS_WWW_W3ORG_NS_CREDENTIALS_V2
                    ],
                    type=["VerifiableCredential", "TestCredential"],
                    credential_subject=VerifiableCredentialCredentialSubject(
                        id="did:example:subject-1",
                    ),
                    issuer="issuer-2",
                    proof=[
                        DataIntegrityProof(
                            type=DataIntegrityProofType.DATA_INTEGRITY_PROOF,
                            proof_purpose="assertionMethod",
                            verification_method="did:example:123456#key-1",
                            cryptosuite="eddsa-jcs-2022",
                            created="created",
                            proof_value="",
                        )
                    ],
                ),
            ],
        )
        """
        _response = self._raw_client.gaia_x_management_controller_request_compliance_credential(
            vc_id=vc_id,
            clearing_house=clearing_house,
            credentials=credentials,
            note=note,
            request_options=request_options,
        )
        return _response.data


class AsyncManagementGaiaXCredentialsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManagementGaiaXCredentialsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManagementGaiaXCredentialsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManagementGaiaXCredentialsClient
        """
        return self._raw_client

    async def gaia_x_management_controller_request_legal_registration_number_credential(
        self,
        *,
        vc_id: str,
        clearing_house: str,
        credential_subject: CredentialSubject,
        additional_info: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialsDto:
        """
        Self-issue a Legal Registration Number credential following the Gaia-X Trust Framework

        Parameters
        ----------
        vc_id : str
            Unique identifier for the VC

        clearing_house : str
            Clearing house identifier

        credential_subject : CredentialSubject
            The credential subject details

        additional_info : typing.Optional[str]
            Additional optional information

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialsDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CredentialSubject

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_gaia_x_credentials.gaia_x_management_controller_request_legal_registration_number_credential(
                vc_id="vc-123",
                clearing_house="clearing-house-01",
                credential_subject=CredentialSubject(
                    id="did:example:subject-1",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.gaia_x_management_controller_request_legal_registration_number_credential(
            vc_id=vc_id,
            clearing_house=clearing_house,
            credential_subject=credential_subject,
            additional_info=additional_info,
            request_options=request_options,
        )
        return _response.data

    async def gaia_x_management_controller_request_compliance_credential(
        self,
        *,
        vc_id: str,
        clearing_house: str,
        credentials: typing.Sequence[VerifiableCredential],
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialsDto:
        """
        Request a compliance credential from a Gaia-X Digital Clearing House based on existing credentials within this wallet

        Parameters
        ----------
        vc_id : str
            Unique identifier for the VC

        clearing_house : str
            Clearing house identifier

        credentials : typing.Sequence[VerifiableCredential]
            An array of verifiable credentials

        note : typing.Optional[str]
            Additional optional note

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialsDto


        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            DataIntegrityProof,
            DataIntegrityProofType,
            VerifiableCredential,
            VerifiableCredentialContextItem,
            VerifiableCredentialCredentialSubject,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_gaia_x_credentials.gaia_x_management_controller_request_compliance_credential(
                vc_id="vc-456",
                clearing_house="clearing-house-02",
                credentials=[
                    VerifiableCredential(
                        context=[
                            VerifiableCredentialContextItem.HTTPS_WWW_W3ORG_NS_CREDENTIALS_V2
                        ],
                        type=["VerifiableCredential", "TestCredential"],
                        credential_subject=VerifiableCredentialCredentialSubject(
                            id="did:example:subject-1",
                        ),
                        issuer="issuer-1",
                        proof=[
                            DataIntegrityProof(
                                type=DataIntegrityProofType.DATA_INTEGRITY_PROOF,
                                proof_purpose="assertionMethod",
                                verification_method="did:example:123456#key-1",
                                cryptosuite="eddsa-jcs-2022",
                                created="created",
                                proof_value="",
                            )
                        ],
                    ),
                    VerifiableCredential(
                        context=[
                            VerifiableCredentialContextItem.HTTPS_WWW_W3ORG_NS_CREDENTIALS_V2
                        ],
                        type=["VerifiableCredential", "TestCredential"],
                        credential_subject=VerifiableCredentialCredentialSubject(
                            id="did:example:subject-1",
                        ),
                        issuer="issuer-2",
                        proof=[
                            DataIntegrityProof(
                                type=DataIntegrityProofType.DATA_INTEGRITY_PROOF,
                                proof_purpose="assertionMethod",
                                verification_method="did:example:123456#key-1",
                                cryptosuite="eddsa-jcs-2022",
                                created="created",
                                proof_value="",
                            )
                        ],
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.gaia_x_management_controller_request_compliance_credential(
            vc_id=vc_id,
            clearing_house=clearing_house,
            credentials=credentials,
            note=note,
            request_options=request_options,
        )
        return _response.data
