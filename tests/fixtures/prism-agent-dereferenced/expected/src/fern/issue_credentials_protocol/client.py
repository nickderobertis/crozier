

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.issue_credential_record import IssueCredentialRecord
from ..types.issue_credential_record_page import IssueCredentialRecordPage
from .raw_client import AsyncRawIssueCredentialsProtocolClient, RawIssueCredentialsProtocolClient


OMIT = typing.cast(typing.Any, ...)


class IssueCredentialsProtocolClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawIssueCredentialsProtocolClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawIssueCredentialsProtocolClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawIssueCredentialsProtocolClient
        """
        return self._raw_client

    def create_credential_offer(
        self,
        *,
        claims: typing.Any,
        issuing_did: str,
        connection_id: str,
        validity_period: typing.Optional[float] = OMIT,
        schema_id: typing.Optional[str] = OMIT,
        automatic_issuance: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IssueCredentialRecord:
        """
        Creates a new credential offer in the database

        Parameters
        ----------
        claims : typing.Any

        issuing_did : str
            The issuer DID of the verifiable credential object.

        connection_id : str
            The unique identifier of a DIDComm connection that already exists between the issuer and the holder, and that will be used to execute the issue credential protocol.

        validity_period : typing.Optional[float]
            The validity period in seconds of the verifiable credential that will be issued.

        schema_id : typing.Optional[str]
            The unique identifier of the schema used for this credential offer.

        automatic_issuance : typing.Optional[bool]
            Specifies whether or not the credential should be automatically generated and issued when receiving the `CredentialRequest` from the holder. If set to `false`, a manual approval by the issuer via API call will be required for the VC to be issued.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueCredentialRecord
            The issue credential record.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.issue_credentials_protocol.create_credential_offer(
            validity_period=3600.0,
            schema_id="https://agent-host.com/prism-agent/schema-registry/schemas/d9569cec-c81e-4779-aa86-0d5994d82676",
            claims="(firstname,Alice)",
            automatic_issuance=True,
            issuing_did="did:prism:issuerofverifiablecredentials",
            connection_id="connectionId",
        )
        """
        _response = self._raw_client.create_credential_offer(
            claims=claims,
            issuing_did=issuing_did,
            connection_id=connection_id,
            validity_period=validity_period,
            schema_id=schema_id,
            automatic_issuance=automatic_issuance,
            request_options=request_options,
        )
        return _response.data

    def get_credential_records(
        self,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        thid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IssueCredentialRecordPage:
        """
        Get the list of issue credential records paginated

        Parameters
        ----------
        offset : typing.Optional[int]

        limit : typing.Optional[int]

        thid : typing.Optional[str]
            The thid of a DIDComm communication.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueCredentialRecordPage
            The list of issue credential records.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.issue_credentials_protocol.get_credential_records()
        """
        _response = self._raw_client.get_credential_records(
            offset=offset, limit=limit, thid=thid, request_options=request_options
        )
        return _response.data

    def get_credential_record(
        self, record_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IssueCredentialRecord:
        """
        Gets issue credential records by record id

        Parameters
        ----------
        record_id : str
            The unique identifier of the issue credential record.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueCredentialRecord
            The issue credential record.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.issue_credentials_protocol.get_credential_record(
            record_id="recordId",
        )
        """
        _response = self._raw_client.get_credential_record(record_id, request_options=request_options)
        return _response.data

    def accept_credential_offer(
        self, record_id: str, *, subject_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> IssueCredentialRecord:
        """
        Accepts a credential offer received from a VC issuer and sends back a credential request.

        Parameters
        ----------
        record_id : str
            The unique identifier of the issue credential record.

        subject_id : str
            The short-form subject Prism DID to which the verifiable credential should be issued.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueCredentialRecord
            The issue credential offer was successfully accepted.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.issue_credentials_protocol.accept_credential_offer(
            record_id="recordId",
            subject_id="did:prism:3bb0505d13fcb04d28a48234edb27b0d4e6d7e18a81e2c1abab58f3bbc21ce6f",
        )
        """
        _response = self._raw_client.accept_credential_offer(
            record_id, subject_id=subject_id, request_options=request_options
        )
        return _response.data

    def issue_credential(
        self, record_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IssueCredentialRecord:
        """
        Sends credential to a holder (holder DID is specified in credential as subjectDid). Credential is constructed from the credential records found by credential id.

        Parameters
        ----------
        record_id : str
            The unique identifier of the issue credential record.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueCredentialRecord
            The request was processed successfully and the credential will be issued asynchronously.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.issue_credentials_protocol.issue_credential(
            record_id="recordId",
        )
        """
        _response = self._raw_client.issue_credential(record_id, request_options=request_options)
        return _response.data


class AsyncIssueCredentialsProtocolClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawIssueCredentialsProtocolClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawIssueCredentialsProtocolClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawIssueCredentialsProtocolClient
        """
        return self._raw_client

    async def create_credential_offer(
        self,
        *,
        claims: typing.Any,
        issuing_did: str,
        connection_id: str,
        validity_period: typing.Optional[float] = OMIT,
        schema_id: typing.Optional[str] = OMIT,
        automatic_issuance: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IssueCredentialRecord:
        """
        Creates a new credential offer in the database

        Parameters
        ----------
        claims : typing.Any

        issuing_did : str
            The issuer DID of the verifiable credential object.

        connection_id : str
            The unique identifier of a DIDComm connection that already exists between the issuer and the holder, and that will be used to execute the issue credential protocol.

        validity_period : typing.Optional[float]
            The validity period in seconds of the verifiable credential that will be issued.

        schema_id : typing.Optional[str]
            The unique identifier of the schema used for this credential offer.

        automatic_issuance : typing.Optional[bool]
            Specifies whether or not the credential should be automatically generated and issued when receiving the `CredentialRequest` from the holder. If set to `false`, a manual approval by the issuer via API call will be required for the VC to be issued.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueCredentialRecord
            The issue credential record.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.issue_credentials_protocol.create_credential_offer(
                validity_period=3600.0,
                schema_id="https://agent-host.com/prism-agent/schema-registry/schemas/d9569cec-c81e-4779-aa86-0d5994d82676",
                claims="(firstname,Alice)",
                automatic_issuance=True,
                issuing_did="did:prism:issuerofverifiablecredentials",
                connection_id="connectionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_credential_offer(
            claims=claims,
            issuing_did=issuing_did,
            connection_id=connection_id,
            validity_period=validity_period,
            schema_id=schema_id,
            automatic_issuance=automatic_issuance,
            request_options=request_options,
        )
        return _response.data

    async def get_credential_records(
        self,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        thid: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IssueCredentialRecordPage:
        """
        Get the list of issue credential records paginated

        Parameters
        ----------
        offset : typing.Optional[int]

        limit : typing.Optional[int]

        thid : typing.Optional[str]
            The thid of a DIDComm communication.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueCredentialRecordPage
            The list of issue credential records.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.issue_credentials_protocol.get_credential_records()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_credential_records(
            offset=offset, limit=limit, thid=thid, request_options=request_options
        )
        return _response.data

    async def get_credential_record(
        self, record_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IssueCredentialRecord:
        """
        Gets issue credential records by record id

        Parameters
        ----------
        record_id : str
            The unique identifier of the issue credential record.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueCredentialRecord
            The issue credential record.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.issue_credentials_protocol.get_credential_record(
                record_id="recordId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_credential_record(record_id, request_options=request_options)
        return _response.data

    async def accept_credential_offer(
        self, record_id: str, *, subject_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> IssueCredentialRecord:
        """
        Accepts a credential offer received from a VC issuer and sends back a credential request.

        Parameters
        ----------
        record_id : str
            The unique identifier of the issue credential record.

        subject_id : str
            The short-form subject Prism DID to which the verifiable credential should be issued.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueCredentialRecord
            The issue credential offer was successfully accepted.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.issue_credentials_protocol.accept_credential_offer(
                record_id="recordId",
                subject_id="did:prism:3bb0505d13fcb04d28a48234edb27b0d4e6d7e18a81e2c1abab58f3bbc21ce6f",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.accept_credential_offer(
            record_id, subject_id=subject_id, request_options=request_options
        )
        return _response.data

    async def issue_credential(
        self, record_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IssueCredentialRecord:
        """
        Sends credential to a holder (holder DID is specified in credential as subjectDid). Credential is constructed from the credential records found by credential id.

        Parameters
        ----------
        record_id : str
            The unique identifier of the issue credential record.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueCredentialRecord
            The request was processed successfully and the credential will be issued asynchronously.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.issue_credentials_protocol.issue_credential(
                record_id="recordId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.issue_credential(record_id, request_options=request_options)
        return _response.data
