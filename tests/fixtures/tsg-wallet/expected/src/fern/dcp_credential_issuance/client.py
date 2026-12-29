

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.credential_container import CredentialContainer
from ..types.credential_issuer_metadata import CredentialIssuerMetadata
from ..types.credential_object import CredentialObject
from ..types.credential_request_credential import CredentialRequestCredential
from ..types.dcp_credential_status import DcpCredentialStatus
from .raw_client import AsyncRawDcpCredentialIssuanceClient, RawDcpCredentialIssuanceClient
from .types.credential_message_status import CredentialMessageStatus


OMIT = typing.cast(typing.Any, ...)


class DcpCredentialIssuanceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDcpCredentialIssuanceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDcpCredentialIssuanceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDcpCredentialIssuanceClient
        """
        return self._raw_client

    def dcp_holder_controller_store_credential(
        self,
        *,
        context: typing.Sequence[str],
        type: str,
        issuer_pid: str,
        holder_pid: str,
        status: CredentialMessageStatus,
        rejection_reason: typing.Optional[str] = OMIT,
        credentials: typing.Optional[typing.Sequence[CredentialContainer]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Stores a new credential

        Parameters
        ----------
        context : typing.Sequence[str]

        type : str

        issuer_pid : str

        holder_pid : str

        status : CredentialMessageStatus

        rejection_reason : typing.Optional[str]

        credentials : typing.Optional[typing.Sequence[CredentialContainer]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.dcp_credential_issuance import CredentialMessageStatus

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.dcp_credential_issuance.dcp_holder_controller_store_credential(
            context=["https://w3id.org/dspace-dcp/v1.0/dcp.jsonld"],
            type="CredentialMessage",
            issuer_pid="issuerPid",
            holder_pid="holderPid",
            status=CredentialMessageStatus.ISSUED,
        )
        """
        _response = self._raw_client.dcp_holder_controller_store_credential(
            context=context,
            type=type,
            issuer_pid=issuer_pid,
            holder_pid=holder_pid,
            status=status,
            rejection_reason=rejection_reason,
            credentials=credentials,
            request_options=request_options,
        )
        return _response.data

    def dcp_holder_controller_credential_offer(
        self,
        *,
        context: typing.Sequence[str],
        type: str,
        issuer: str,
        credentials: typing.Sequence[CredentialObject],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Offers a new or updated credential

        Parameters
        ----------
        context : typing.Sequence[str]

        type : str

        issuer : str

        credentials : typing.Sequence[CredentialObject]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import CredentialObject, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.dcp_credential_issuance.dcp_holder_controller_credential_offer(
            context=["https://w3id.org/dspace-dcp/v1.0/dcp.jsonld"],
            type="CredentialOfferMessage",
            issuer="issuer",
            credentials=[
                CredentialObject(
                    id="db8a34c7-aa42-4aae-bb57-69cd805ef01a",
                    type="CredentialObject",
                    credential_type=["credentialType"],
                    offer_reason="offerReason",
                    binding_methods=["bindingMethods"],
                    profile="profile",
                )
            ],
        )
        """
        _response = self._raw_client.dcp_holder_controller_credential_offer(
            context=context, type=type, issuer=issuer, credentials=credentials, request_options=request_options
        )
        return _response.data

    def dcp_issuer_controller_metadata(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CredentialIssuerMetadata:
        """
        Returns the metadata of the issuer

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialIssuerMetadata


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.dcp_credential_issuance.dcp_issuer_controller_metadata()
        """
        _response = self._raw_client.dcp_issuer_controller_metadata(request_options=request_options)
        return _response.data

    def dcp_issuer_controller_credential_request(
        self,
        *,
        context: typing.Sequence[str],
        type: str,
        holder_pid: str,
        credentials: typing.Sequence[CredentialRequestCredential],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Requests a new credential

        Parameters
        ----------
        context : typing.Sequence[str]

        type : str

        holder_pid : str

        credentials : typing.Sequence[CredentialRequestCredential]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import CredentialRequestCredential, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.dcp_credential_issuance.dcp_issuer_controller_credential_request(
            context=["https://w3id.org/dspace-dcp/v1.0/dcp.jsonld"],
            type="CredentialRequestMessage",
            holder_pid="holderPid",
            credentials=[
                CredentialRequestCredential(
                    id="id",
                )
            ],
        )
        """
        _response = self._raw_client.dcp_issuer_controller_credential_request(
            context=context, type=type, holder_pid=holder_pid, credentials=credentials, request_options=request_options
        )
        return _response.data

    def dcp_issuer_controller_credential_status(
        self, request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DcpCredentialStatus:
        """
        Returns the status of a credential request

        Parameters
        ----------
        request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DcpCredentialStatus


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.dcp_credential_issuance.dcp_issuer_controller_credential_status(
            request_id="requestId",
        )
        """
        _response = self._raw_client.dcp_issuer_controller_credential_status(
            request_id, request_options=request_options
        )
        return _response.data


class AsyncDcpCredentialIssuanceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDcpCredentialIssuanceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDcpCredentialIssuanceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDcpCredentialIssuanceClient
        """
        return self._raw_client

    async def dcp_holder_controller_store_credential(
        self,
        *,
        context: typing.Sequence[str],
        type: str,
        issuer_pid: str,
        holder_pid: str,
        status: CredentialMessageStatus,
        rejection_reason: typing.Optional[str] = OMIT,
        credentials: typing.Optional[typing.Sequence[CredentialContainer]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Stores a new credential

        Parameters
        ----------
        context : typing.Sequence[str]

        type : str

        issuer_pid : str

        holder_pid : str

        status : CredentialMessageStatus

        rejection_reason : typing.Optional[str]

        credentials : typing.Optional[typing.Sequence[CredentialContainer]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.dcp_credential_issuance import CredentialMessageStatus

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.dcp_credential_issuance.dcp_holder_controller_store_credential(
                context=["https://w3id.org/dspace-dcp/v1.0/dcp.jsonld"],
                type="CredentialMessage",
                issuer_pid="issuerPid",
                holder_pid="holderPid",
                status=CredentialMessageStatus.ISSUED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dcp_holder_controller_store_credential(
            context=context,
            type=type,
            issuer_pid=issuer_pid,
            holder_pid=holder_pid,
            status=status,
            rejection_reason=rejection_reason,
            credentials=credentials,
            request_options=request_options,
        )
        return _response.data

    async def dcp_holder_controller_credential_offer(
        self,
        *,
        context: typing.Sequence[str],
        type: str,
        issuer: str,
        credentials: typing.Sequence[CredentialObject],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Offers a new or updated credential

        Parameters
        ----------
        context : typing.Sequence[str]

        type : str

        issuer : str

        credentials : typing.Sequence[CredentialObject]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CredentialObject

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.dcp_credential_issuance.dcp_holder_controller_credential_offer(
                context=["https://w3id.org/dspace-dcp/v1.0/dcp.jsonld"],
                type="CredentialOfferMessage",
                issuer="issuer",
                credentials=[
                    CredentialObject(
                        id="db8a34c7-aa42-4aae-bb57-69cd805ef01a",
                        type="CredentialObject",
                        credential_type=["credentialType"],
                        offer_reason="offerReason",
                        binding_methods=["bindingMethods"],
                        profile="profile",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dcp_holder_controller_credential_offer(
            context=context, type=type, issuer=issuer, credentials=credentials, request_options=request_options
        )
        return _response.data

    async def dcp_issuer_controller_metadata(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CredentialIssuerMetadata:
        """
        Returns the metadata of the issuer

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialIssuerMetadata


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.dcp_credential_issuance.dcp_issuer_controller_metadata()


        asyncio.run(main())
        """
        _response = await self._raw_client.dcp_issuer_controller_metadata(request_options=request_options)
        return _response.data

    async def dcp_issuer_controller_credential_request(
        self,
        *,
        context: typing.Sequence[str],
        type: str,
        holder_pid: str,
        credentials: typing.Sequence[CredentialRequestCredential],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Requests a new credential

        Parameters
        ----------
        context : typing.Sequence[str]

        type : str

        holder_pid : str

        credentials : typing.Sequence[CredentialRequestCredential]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CredentialRequestCredential

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.dcp_credential_issuance.dcp_issuer_controller_credential_request(
                context=["https://w3id.org/dspace-dcp/v1.0/dcp.jsonld"],
                type="CredentialRequestMessage",
                holder_pid="holderPid",
                credentials=[
                    CredentialRequestCredential(
                        id="id",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dcp_issuer_controller_credential_request(
            context=context, type=type, holder_pid=holder_pid, credentials=credentials, request_options=request_options
        )
        return _response.data

    async def dcp_issuer_controller_credential_status(
        self, request_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DcpCredentialStatus:
        """
        Returns the status of a credential request

        Parameters
        ----------
        request_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DcpCredentialStatus


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.dcp_credential_issuance.dcp_issuer_controller_credential_status(
                request_id="requestId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dcp_issuer_controller_credential_status(
            request_id, request_options=request_options
        )
        return _response.data
