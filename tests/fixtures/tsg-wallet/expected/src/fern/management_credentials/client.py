

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.credential_config_dto import CredentialConfigDto
from ..types.credential_config_dto_proof_type import CredentialConfigDtoProofType
from ..types.credential_subject import CredentialSubject
from ..types.credentials_dto import CredentialsDto
from ..types.data_integrity_proof import DataIntegrityProof
from ..types.verifiable_credential_context_item import VerifiableCredentialContextItem
from ..types.verifiable_credential_credential_status import VerifiableCredentialCredentialStatus
from ..types.verifiable_credential_credential_subject import VerifiableCredentialCredentialSubject
from .raw_client import AsyncRawManagementCredentialsClient, RawManagementCredentialsClient
from .types.credentials_management_controller_get_credentials_request_order import (
    CredentialsManagementControllerGetCredentialsRequestOrder,
)


OMIT = typing.cast(typing.Any, ...)


class ManagementCredentialsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawManagementCredentialsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawManagementCredentialsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawManagementCredentialsClient
        """
        return self._raw_client

    def credentials_management_controller_get_credentials(
        self,
        *,
        order: typing.Optional[CredentialsManagementControllerGetCredentialsRequestOrder] = None,
        order_by: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CredentialsDto]:
        """
        List all credentials, that the current user is allowed to view, in this wallet

        Parameters
        ----------
        order : typing.Optional[CredentialsManagementControllerGetCredentialsRequestOrder]

        order_by : typing.Optional[str]

        page : typing.Optional[float]

        per_page : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CredentialsDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_credentials.credentials_management_controller_get_credentials()
        """
        _response = self._raw_client.credentials_management_controller_get_credentials(
            order=order, order_by=order_by, page=page, per_page=per_page, request_options=request_options
        )
        return _response.data

    def credentials_management_controller_add_credential(
        self,
        *,
        id: str,
        proof_type: CredentialConfigDtoProofType,
        credential_subject: CredentialSubject,
        revocable: bool,
        context: typing.Optional[typing.Sequence[str]] = OMIT,
        type: typing.Optional[typing.Sequence[str]] = OMIT,
        key_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialsDto:
        """
        Issue a new credential within this wallet

        Parameters
        ----------
        id : str
            Unique identifier for the credential configuration

        proof_type : CredentialConfigDtoProofType
            Type of proof used for the credential

        credential_subject : CredentialSubject
            The credential subject details

        revocable : bool
            Indicates whether the credential is revocable

        context : typing.Optional[typing.Sequence[str]]
            A list of JSON-LD contexts applied to the credential

        type : typing.Optional[typing.Sequence[str]]
            Types that classify the credential

        key_id : typing.Optional[str]
            Optional key identifier associated with the credential

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialsDto


        Examples
        --------
        from fern import CredentialConfigDtoProofType, CredentialSubject, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_credentials.credentials_management_controller_add_credential(
            id="credential-id-789",
            proof_type=CredentialConfigDtoProofType.LDP,
            credential_subject=CredentialSubject(
                id="did:example:subject-1",
            ),
            revocable=True,
        )
        """
        _response = self._raw_client.credentials_management_controller_add_credential(
            id=id,
            proof_type=proof_type,
            credential_subject=credential_subject,
            revocable=revocable,
            context=context,
            type=type,
            key_id=key_id,
            request_options=request_options,
        )
        return _response.data

    def credentials_management_controller_get_dataspace_credentials(
        self, *, issuer_ids: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CredentialsDto]:
        """
        List all credentials in this dataspace.

        Parameters
        ----------
        issuer_ids : typing.Optional[str]
            Comma-separated list of issuer IDs to retrieve dataspace credentials from

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CredentialsDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_credentials.credentials_management_controller_get_dataspace_credentials()
        """
        _response = self._raw_client.credentials_management_controller_get_dataspace_credentials(
            issuer_ids=issuer_ids, request_options=request_options
        )
        return _response.data

    def credentials_management_controller_get_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CredentialConfigDto:
        """
        Retrieves credential configuration that can be used by this wallet. Contains both trust anchors and issue configurations.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialConfigDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_credentials.credentials_management_controller_get_config()
        """
        _response = self._raw_client.credentials_management_controller_get_config(request_options=request_options)
        return _response.data

    def credentials_management_controller_import_credential(
        self,
        *,
        context: typing.Sequence[VerifiableCredentialContextItem],
        type: typing.Sequence[str],
        credential_subject: VerifiableCredentialCredentialSubject,
        issuer: str,
        proof: typing.Sequence[DataIntegrityProof],
        id: typing.Optional[str] = OMIT,
        issuance_date: typing.Optional[str] = OMIT,
        expiration_date: typing.Optional[str] = OMIT,
        valid_from: typing.Optional[str] = OMIT,
        valid_until: typing.Optional[str] = OMIT,
        evidence: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credential_status: typing.Optional[VerifiableCredentialCredentialStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialsDto:
        """
        Import a credential issued by an external credential issuer

        Parameters
        ----------
        context : typing.Sequence[VerifiableCredentialContextItem]

        type : typing.Sequence[str]

        credential_subject : VerifiableCredentialCredentialSubject

        issuer : str

        proof : typing.Sequence[DataIntegrityProof]

        id : typing.Optional[str]

        issuance_date : typing.Optional[str]

        expiration_date : typing.Optional[str]

        valid_from : typing.Optional[str]

        valid_until : typing.Optional[str]

        evidence : typing.Optional[typing.Dict[str, typing.Any]]

        credential_status : typing.Optional[VerifiableCredentialCredentialStatus]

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
            VerifiableCredentialContextItem,
            VerifiableCredentialCredentialSubject,
        )

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_credentials.credentials_management_controller_import_credential(
            context=[VerifiableCredentialContextItem.HTTPS_WWW_W3ORG_NS_CREDENTIALS_V2],
            type=["VerifiableCredential", "TestCredential"],
            credential_subject=VerifiableCredentialCredentialSubject(
                id="did:example:subject-1",
            ),
            issuer="did:example:issuer",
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
        )
        """
        _response = self._raw_client.credentials_management_controller_import_credential(
            context=context,
            type=type,
            credential_subject=credential_subject,
            issuer=issuer,
            proof=proof,
            id=id,
            issuance_date=issuance_date,
            expiration_date=expiration_date,
            valid_from=valid_from,
            valid_until=valid_until,
            evidence=evidence,
            credential_status=credential_status,
            request_options=request_options,
        )
        return _response.data

    def credentials_management_controller_get_credential(
        self, credential_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CredentialsDto:
        """
        Retrieve a specific credential within this wallet

        Parameters
        ----------
        credential_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialsDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_credentials.credentials_management_controller_get_credential(
            credential_id="credentialId",
        )
        """
        _response = self._raw_client.credentials_management_controller_get_credential(
            credential_id, request_options=request_options
        )
        return _response.data

    def credentials_management_controller_update_credential(
        self,
        credential_id: str,
        *,
        id: str,
        proof_type: CredentialConfigDtoProofType,
        credential_subject: CredentialSubject,
        revocable: bool,
        context: typing.Optional[typing.Sequence[str]] = OMIT,
        type: typing.Optional[typing.Sequence[str]] = OMIT,
        key_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialsDto:
        """
        Update a credential within this wallet. __*Note*__: this will either self-issue or import a credential.

        Parameters
        ----------
        credential_id : str

        id : str
            Unique identifier for the credential configuration

        proof_type : CredentialConfigDtoProofType
            Type of proof used for the credential

        credential_subject : CredentialSubject
            The credential subject details

        revocable : bool
            Indicates whether the credential is revocable

        context : typing.Optional[typing.Sequence[str]]
            A list of JSON-LD contexts applied to the credential

        type : typing.Optional[typing.Sequence[str]]
            Types that classify the credential

        key_id : typing.Optional[str]
            Optional key identifier associated with the credential

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialsDto


        Examples
        --------
        from fern import CredentialConfigDtoProofType, CredentialSubject, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_credentials.credentials_management_controller_update_credential(
            credential_id="credentialId",
            id="credential-id-789",
            proof_type=CredentialConfigDtoProofType.LDP,
            credential_subject=CredentialSubject(
                id="did:example:subject-1",
            ),
            revocable=True,
        )
        """
        _response = self._raw_client.credentials_management_controller_update_credential(
            credential_id,
            id=id,
            proof_type=proof_type,
            credential_subject=credential_subject,
            revocable=revocable,
            context=context,
            type=type,
            key_id=key_id,
            request_options=request_options,
        )
        return _response.data

    def credentials_management_controller_delete_credential(
        self, credential_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes an existing credential within this wallet

        Parameters
        ----------
        credential_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_credentials.credentials_management_controller_delete_credential(
            credential_id="credentialId",
        )
        """
        _response = self._raw_client.credentials_management_controller_delete_credential(
            credential_id, request_options=request_options
        )
        return _response.data

    def credentials_management_controller_revoke_credential(
        self, credential_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Revoke credential via BitstringStatusList

        Parameters
        ----------
        credential_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.management_credentials.credentials_management_controller_revoke_credential(
            credential_id="credentialId",
        )
        """
        _response = self._raw_client.credentials_management_controller_revoke_credential(
            credential_id, request_options=request_options
        )
        return _response.data


class AsyncManagementCredentialsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawManagementCredentialsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawManagementCredentialsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawManagementCredentialsClient
        """
        return self._raw_client

    async def credentials_management_controller_get_credentials(
        self,
        *,
        order: typing.Optional[CredentialsManagementControllerGetCredentialsRequestOrder] = None,
        order_by: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CredentialsDto]:
        """
        List all credentials, that the current user is allowed to view, in this wallet

        Parameters
        ----------
        order : typing.Optional[CredentialsManagementControllerGetCredentialsRequestOrder]

        order_by : typing.Optional[str]

        page : typing.Optional[float]

        per_page : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CredentialsDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_credentials.credentials_management_controller_get_credentials()


        asyncio.run(main())
        """
        _response = await self._raw_client.credentials_management_controller_get_credentials(
            order=order, order_by=order_by, page=page, per_page=per_page, request_options=request_options
        )
        return _response.data

    async def credentials_management_controller_add_credential(
        self,
        *,
        id: str,
        proof_type: CredentialConfigDtoProofType,
        credential_subject: CredentialSubject,
        revocable: bool,
        context: typing.Optional[typing.Sequence[str]] = OMIT,
        type: typing.Optional[typing.Sequence[str]] = OMIT,
        key_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialsDto:
        """
        Issue a new credential within this wallet

        Parameters
        ----------
        id : str
            Unique identifier for the credential configuration

        proof_type : CredentialConfigDtoProofType
            Type of proof used for the credential

        credential_subject : CredentialSubject
            The credential subject details

        revocable : bool
            Indicates whether the credential is revocable

        context : typing.Optional[typing.Sequence[str]]
            A list of JSON-LD contexts applied to the credential

        type : typing.Optional[typing.Sequence[str]]
            Types that classify the credential

        key_id : typing.Optional[str]
            Optional key identifier associated with the credential

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialsDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CredentialConfigDtoProofType, CredentialSubject

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_credentials.credentials_management_controller_add_credential(
                id="credential-id-789",
                proof_type=CredentialConfigDtoProofType.LDP,
                credential_subject=CredentialSubject(
                    id="did:example:subject-1",
                ),
                revocable=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.credentials_management_controller_add_credential(
            id=id,
            proof_type=proof_type,
            credential_subject=credential_subject,
            revocable=revocable,
            context=context,
            type=type,
            key_id=key_id,
            request_options=request_options,
        )
        return _response.data

    async def credentials_management_controller_get_dataspace_credentials(
        self, *, issuer_ids: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CredentialsDto]:
        """
        List all credentials in this dataspace.

        Parameters
        ----------
        issuer_ids : typing.Optional[str]
            Comma-separated list of issuer IDs to retrieve dataspace credentials from

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CredentialsDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_credentials.credentials_management_controller_get_dataspace_credentials()


        asyncio.run(main())
        """
        _response = await self._raw_client.credentials_management_controller_get_dataspace_credentials(
            issuer_ids=issuer_ids, request_options=request_options
        )
        return _response.data

    async def credentials_management_controller_get_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CredentialConfigDto:
        """
        Retrieves credential configuration that can be used by this wallet. Contains both trust anchors and issue configurations.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialConfigDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_credentials.credentials_management_controller_get_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.credentials_management_controller_get_config(request_options=request_options)
        return _response.data

    async def credentials_management_controller_import_credential(
        self,
        *,
        context: typing.Sequence[VerifiableCredentialContextItem],
        type: typing.Sequence[str],
        credential_subject: VerifiableCredentialCredentialSubject,
        issuer: str,
        proof: typing.Sequence[DataIntegrityProof],
        id: typing.Optional[str] = OMIT,
        issuance_date: typing.Optional[str] = OMIT,
        expiration_date: typing.Optional[str] = OMIT,
        valid_from: typing.Optional[str] = OMIT,
        valid_until: typing.Optional[str] = OMIT,
        evidence: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        credential_status: typing.Optional[VerifiableCredentialCredentialStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialsDto:
        """
        Import a credential issued by an external credential issuer

        Parameters
        ----------
        context : typing.Sequence[VerifiableCredentialContextItem]

        type : typing.Sequence[str]

        credential_subject : VerifiableCredentialCredentialSubject

        issuer : str

        proof : typing.Sequence[DataIntegrityProof]

        id : typing.Optional[str]

        issuance_date : typing.Optional[str]

        expiration_date : typing.Optional[str]

        valid_from : typing.Optional[str]

        valid_until : typing.Optional[str]

        evidence : typing.Optional[typing.Dict[str, typing.Any]]

        credential_status : typing.Optional[VerifiableCredentialCredentialStatus]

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
            VerifiableCredentialContextItem,
            VerifiableCredentialCredentialSubject,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_credentials.credentials_management_controller_import_credential(
                context=[
                    VerifiableCredentialContextItem.HTTPS_WWW_W3ORG_NS_CREDENTIALS_V2
                ],
                type=["VerifiableCredential", "TestCredential"],
                credential_subject=VerifiableCredentialCredentialSubject(
                    id="did:example:subject-1",
                ),
                issuer="did:example:issuer",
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
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.credentials_management_controller_import_credential(
            context=context,
            type=type,
            credential_subject=credential_subject,
            issuer=issuer,
            proof=proof,
            id=id,
            issuance_date=issuance_date,
            expiration_date=expiration_date,
            valid_from=valid_from,
            valid_until=valid_until,
            evidence=evidence,
            credential_status=credential_status,
            request_options=request_options,
        )
        return _response.data

    async def credentials_management_controller_get_credential(
        self, credential_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CredentialsDto:
        """
        Retrieve a specific credential within this wallet

        Parameters
        ----------
        credential_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialsDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_credentials.credentials_management_controller_get_credential(
                credential_id="credentialId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.credentials_management_controller_get_credential(
            credential_id, request_options=request_options
        )
        return _response.data

    async def credentials_management_controller_update_credential(
        self,
        credential_id: str,
        *,
        id: str,
        proof_type: CredentialConfigDtoProofType,
        credential_subject: CredentialSubject,
        revocable: bool,
        context: typing.Optional[typing.Sequence[str]] = OMIT,
        type: typing.Optional[typing.Sequence[str]] = OMIT,
        key_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialsDto:
        """
        Update a credential within this wallet. __*Note*__: this will either self-issue or import a credential.

        Parameters
        ----------
        credential_id : str

        id : str
            Unique identifier for the credential configuration

        proof_type : CredentialConfigDtoProofType
            Type of proof used for the credential

        credential_subject : CredentialSubject
            The credential subject details

        revocable : bool
            Indicates whether the credential is revocable

        context : typing.Optional[typing.Sequence[str]]
            A list of JSON-LD contexts applied to the credential

        type : typing.Optional[typing.Sequence[str]]
            Types that classify the credential

        key_id : typing.Optional[str]
            Optional key identifier associated with the credential

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialsDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CredentialConfigDtoProofType, CredentialSubject

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_credentials.credentials_management_controller_update_credential(
                credential_id="credentialId",
                id="credential-id-789",
                proof_type=CredentialConfigDtoProofType.LDP,
                credential_subject=CredentialSubject(
                    id="did:example:subject-1",
                ),
                revocable=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.credentials_management_controller_update_credential(
            credential_id,
            id=id,
            proof_type=proof_type,
            credential_subject=credential_subject,
            revocable=revocable,
            context=context,
            type=type,
            key_id=key_id,
            request_options=request_options,
        )
        return _response.data

    async def credentials_management_controller_delete_credential(
        self, credential_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes an existing credential within this wallet

        Parameters
        ----------
        credential_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_credentials.credentials_management_controller_delete_credential(
                credential_id="credentialId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.credentials_management_controller_delete_credential(
            credential_id, request_options=request_options
        )
        return _response.data

    async def credentials_management_controller_revoke_credential(
        self, credential_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Revoke credential via BitstringStatusList

        Parameters
        ----------
        credential_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.management_credentials.credentials_management_controller_revoke_credential(
                credential_id="credentialId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.credentials_management_controller_revoke_credential(
            credential_id, request_options=request_options
        )
        return _response.data
