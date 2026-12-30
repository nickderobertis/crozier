

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.access_token import AccessToken
from ..types.credential_issuer_metadata import CredentialIssuerMetadata
from ..types.credentials_dto import CredentialsDto
from ..types.nonce_response import NonceResponse
from .raw_client import AsyncRawOpenId4VerifiableCredentialIssuanceClient, RawOpenId4VerifiableCredentialIssuanceClient
from .types.credential_request_credential_response_encryption import CredentialRequestCredentialResponseEncryption
from .types.credential_request_proofs_item import CredentialRequestProofsItem
from .types.oid4vci_holder_controller_request_credential_request_authorized import (
    Oid4VciHolderControllerRequestCredentialRequestAuthorized,
)
from .types.oid4vci_issuer_controller_credential_endpoint_response import (
    Oid4VciIssuerControllerCredentialEndpointResponse,
)


OMIT = typing.cast(typing.Any, ...)


class OpenId4VerifiableCredentialIssuanceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOpenId4VerifiableCredentialIssuanceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOpenId4VerifiableCredentialIssuanceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOpenId4VerifiableCredentialIssuanceClient
        """
        return self._raw_client

    def oid4vci_holder_controller_request_credential(
        self,
        *,
        issuer_url: typing.Optional[str] = OMIT,
        pre_authorized_code: typing.Optional[str] = OMIT,
        authorized: typing.Optional[Oid4VciHolderControllerRequestCredentialRequestAuthorized] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialsDto:
        """
        Requests a new credential via the OID4VCI Pre-authorized-code flow.

        Parameters
        ----------
        issuer_url : typing.Optional[str]

        pre_authorized_code : typing.Optional[str]

        authorized : typing.Optional[Oid4VciHolderControllerRequestCredentialRequestAuthorized]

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
        client.open_id4verifiable_credential_issuance.oid4vci_holder_controller_request_credential()
        """
        _response = self._raw_client.oid4vci_holder_controller_request_credential(
            issuer_url=issuer_url,
            pre_authorized_code=pre_authorized_code,
            authorized=authorized,
            request_options=request_options,
        )
        return _response.data

    def oid4vci_issuer_controller_issuer_metadata(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CredentialIssuerMetadata:
        """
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
        client.open_id4verifiable_credential_issuance.oid4vci_issuer_controller_issuer_metadata()
        """
        _response = self._raw_client.oid4vci_issuer_controller_issuer_metadata(request_options=request_options)
        return _response.data

    def oid4vci_issuer_controller_token_endpoint(
        self,
        *,
        pre_authorized_code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AccessToken:
        """
        Requests an access token based on a pre authorizated code the holder has received off-line

        Parameters
        ----------
        pre_authorized_code : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccessToken


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.open_id4verifiable_credential_issuance.oid4vci_issuer_controller_token_endpoint()
        """
        _response = self._raw_client.oid4vci_issuer_controller_token_endpoint(
            pre_authorized_code=pre_authorized_code, request_options=request_options
        )
        return _response.data

    def oid4vci_issuer_controller_nonce_endpoint(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NonceResponse:
        """
        Requests a nonce for the OID4VCI flow. This is used to prevent replay attacks.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NonceResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.open_id4verifiable_credential_issuance.oid4vci_issuer_controller_nonce_endpoint()
        """
        _response = self._raw_client.oid4vci_issuer_controller_nonce_endpoint(request_options=request_options)
        return _response.data

    def oid4vci_issuer_controller_credential_endpoint(
        self,
        *,
        credential_identifier: typing.Optional[str] = OMIT,
        credential_configuration_id: typing.Optional[str] = OMIT,
        proofs: typing.Optional[typing.Sequence[CredentialRequestProofsItem]] = OMIT,
        credential_response_encryption: typing.Optional[CredentialRequestCredentialResponseEncryption] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Oid4VciIssuerControllerCredentialEndpointResponse:
        """
        Requests a new credential based on a Credential Request via the OID4VCI flow

        Parameters
        ----------
        credential_identifier : typing.Optional[str]

        credential_configuration_id : typing.Optional[str]

        proofs : typing.Optional[typing.Sequence[CredentialRequestProofsItem]]

        credential_response_encryption : typing.Optional[CredentialRequestCredentialResponseEncryption]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Oid4VciIssuerControllerCredentialEndpointResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.open_id4verifiable_credential_issuance.oid4vci_issuer_controller_credential_endpoint()
        """
        _response = self._raw_client.oid4vci_issuer_controller_credential_endpoint(
            credential_identifier=credential_identifier,
            credential_configuration_id=credential_configuration_id,
            proofs=proofs,
            credential_response_encryption=credential_response_encryption,
            request_options=request_options,
        )
        return _response.data


class AsyncOpenId4VerifiableCredentialIssuanceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOpenId4VerifiableCredentialIssuanceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOpenId4VerifiableCredentialIssuanceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOpenId4VerifiableCredentialIssuanceClient
        """
        return self._raw_client

    async def oid4vci_holder_controller_request_credential(
        self,
        *,
        issuer_url: typing.Optional[str] = OMIT,
        pre_authorized_code: typing.Optional[str] = OMIT,
        authorized: typing.Optional[Oid4VciHolderControllerRequestCredentialRequestAuthorized] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialsDto:
        """
        Requests a new credential via the OID4VCI Pre-authorized-code flow.

        Parameters
        ----------
        issuer_url : typing.Optional[str]

        pre_authorized_code : typing.Optional[str]

        authorized : typing.Optional[Oid4VciHolderControllerRequestCredentialRequestAuthorized]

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
            await client.open_id4verifiable_credential_issuance.oid4vci_holder_controller_request_credential()


        asyncio.run(main())
        """
        _response = await self._raw_client.oid4vci_holder_controller_request_credential(
            issuer_url=issuer_url,
            pre_authorized_code=pre_authorized_code,
            authorized=authorized,
            request_options=request_options,
        )
        return _response.data

    async def oid4vci_issuer_controller_issuer_metadata(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CredentialIssuerMetadata:
        """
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
            await client.open_id4verifiable_credential_issuance.oid4vci_issuer_controller_issuer_metadata()


        asyncio.run(main())
        """
        _response = await self._raw_client.oid4vci_issuer_controller_issuer_metadata(request_options=request_options)
        return _response.data

    async def oid4vci_issuer_controller_token_endpoint(
        self,
        *,
        pre_authorized_code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AccessToken:
        """
        Requests an access token based on a pre authorizated code the holder has received off-line

        Parameters
        ----------
        pre_authorized_code : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccessToken


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.open_id4verifiable_credential_issuance.oid4vci_issuer_controller_token_endpoint()


        asyncio.run(main())
        """
        _response = await self._raw_client.oid4vci_issuer_controller_token_endpoint(
            pre_authorized_code=pre_authorized_code, request_options=request_options
        )
        return _response.data

    async def oid4vci_issuer_controller_nonce_endpoint(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NonceResponse:
        """
        Requests a nonce for the OID4VCI flow. This is used to prevent replay attacks.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NonceResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.open_id4verifiable_credential_issuance.oid4vci_issuer_controller_nonce_endpoint()


        asyncio.run(main())
        """
        _response = await self._raw_client.oid4vci_issuer_controller_nonce_endpoint(request_options=request_options)
        return _response.data

    async def oid4vci_issuer_controller_credential_endpoint(
        self,
        *,
        credential_identifier: typing.Optional[str] = OMIT,
        credential_configuration_id: typing.Optional[str] = OMIT,
        proofs: typing.Optional[typing.Sequence[CredentialRequestProofsItem]] = OMIT,
        credential_response_encryption: typing.Optional[CredentialRequestCredentialResponseEncryption] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Oid4VciIssuerControllerCredentialEndpointResponse:
        """
        Requests a new credential based on a Credential Request via the OID4VCI flow

        Parameters
        ----------
        credential_identifier : typing.Optional[str]

        credential_configuration_id : typing.Optional[str]

        proofs : typing.Optional[typing.Sequence[CredentialRequestProofsItem]]

        credential_response_encryption : typing.Optional[CredentialRequestCredentialResponseEncryption]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Oid4VciIssuerControllerCredentialEndpointResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.open_id4verifiable_credential_issuance.oid4vci_issuer_controller_credential_endpoint()


        asyncio.run(main())
        """
        _response = await self._raw_client.oid4vci_issuer_controller_credential_endpoint(
            credential_identifier=credential_identifier,
            credential_configuration_id=credential_configuration_id,
            proofs=proofs,
            credential_response_encryption=credential_response_encryption,
            request_options=request_options,
        )
        return _response.data
