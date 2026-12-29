

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.authorized_request_params import AuthorizedRequestParams
from ..types.credential_offer_grants import CredentialOfferGrants
from ..types.credential_offer_status import CredentialOfferStatus
from ..types.credentials_dto import CredentialsDto
from .raw_client import AsyncRawIssuanceManagementClient, RawIssuanceManagementClient
from .types.issuance_management_controller_list_offers_request_order import (
    IssuanceManagementControllerListOffersRequestOrder,
)


OMIT = typing.cast(typing.Any, ...)


class IssuanceManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawIssuanceManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawIssuanceManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawIssuanceManagementClient
        """
        return self._raw_client

    def issuance_management_controller_request_dcp_credential(
        self,
        *,
        issuer_id: str,
        pre_authorized_code: str,
        credential_type: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Requests a new credential via the Decentralized Claims Protocol

        Parameters
        ----------
        issuer_id : str

        pre_authorized_code : str

        credential_type : typing.Sequence[str]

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
        client.issuance_management.issuance_management_controller_request_dcp_credential(
            issuer_id="did:web:issuer.example",
            pre_authorized_code="pre-auth-code-xyz",
            credential_type=["ExampleCredential"],
        )
        """
        _response = self._raw_client.issuance_management_controller_request_dcp_credential(
            issuer_id=issuer_id,
            pre_authorized_code=pre_authorized_code,
            credential_type=credential_type,
            request_options=request_options,
        )
        return _response.data

    def issuance_management_controller_request_oid4vci_credential(
        self,
        *,
        issuer_url: str,
        pre_authorized_code: typing.Optional[str] = OMIT,
        authorized: typing.Optional[AuthorizedRequestParams] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CredentialsDto]:
        """
        Requests a new credential via the OpenID 4 Verifiable Credential Issuance protocol.

        Parameters
        ----------
        issuer_url : str

        pre_authorized_code : typing.Optional[str]

        authorized : typing.Optional[AuthorizedRequestParams]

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
        client.issuance_management.issuance_management_controller_request_oid4vci_credential(
            issuer_url="https://issuer.example.com",
        )
        """
        _response = self._raw_client.issuance_management_controller_request_oid4vci_credential(
            issuer_url=issuer_url,
            pre_authorized_code=pre_authorized_code,
            authorized=authorized,
            request_options=request_options,
        )
        return _response.data

    def issuance_management_controller_list_offers(
        self,
        *,
        order: typing.Optional[IssuanceManagementControllerListOffersRequestOrder] = None,
        order_by: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CredentialOfferStatus]:
        """
        Retrieves all credentials offered this wallet has offered to holders

        Parameters
        ----------
        order : typing.Optional[IssuanceManagementControllerListOffersRequestOrder]

        order_by : typing.Optional[str]

        page : typing.Optional[float]

        per_page : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CredentialOfferStatus]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.issuance_management.issuance_management_controller_list_offers()
        """
        _response = self._raw_client.issuance_management_controller_list_offers(
            order=order, order_by=order_by, page=page, per_page=per_page, request_options=request_options
        )
        return _response.data

    def issuance_management_controller_offer_endpoint(
        self,
        *,
        credential_issuer: str,
        credential_configuration_ids: typing.Sequence[str],
        mobile: typing.Optional[bool] = None,
        grants: typing.Optional[CredentialOfferGrants] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialOfferStatus:
        """
        Creates a new credential offer

        Parameters
        ----------
        credential_issuer : str

        credential_configuration_ids : typing.Sequence[str]

        mobile : typing.Optional[bool]
            Whether the offer is for mobile or server applications

        grants : typing.Optional[CredentialOfferGrants]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialOfferStatus


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.issuance_management.issuance_management_controller_offer_endpoint(
            mobile=True,
            credential_issuer="credential-issuer-sample",
            credential_configuration_ids=["config-id-1", "config-id-2"],
        )
        """
        _response = self._raw_client.issuance_management_controller_offer_endpoint(
            credential_issuer=credential_issuer,
            credential_configuration_ids=credential_configuration_ids,
            mobile=mobile,
            grants=grants,
            request_options=request_options,
        )
        return _response.data

    def issuance_management_controller_list_general_offers(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CredentialOfferStatus]:
        """
        Retrieves a specific credential offer

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CredentialOfferStatus]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.issuance_management.issuance_management_controller_list_general_offers(
            id="id",
        )
        """
        _response = self._raw_client.issuance_management_controller_list_general_offers(
            id, request_options=request_options
        )
        return _response.data

    def issuance_management_controller_public_offer_endpoint(
        self,
        *,
        credential_issuer: str,
        credential_configuration_ids: typing.Sequence[str],
        mobile: typing.Optional[bool] = None,
        grants: typing.Optional[CredentialOfferGrants] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialOfferStatus:
        """
        Creates a new credential offer, allowed for unauthenticated requests

        Parameters
        ----------
        credential_issuer : str

        credential_configuration_ids : typing.Sequence[str]

        mobile : typing.Optional[bool]
            Whether the offer is for mobile or server applications

        grants : typing.Optional[CredentialOfferGrants]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialOfferStatus


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.issuance_management.issuance_management_controller_public_offer_endpoint(
            mobile=True,
            credential_issuer="credential-issuer-sample",
            credential_configuration_ids=["config-id-1", "config-id-2"],
        )
        """
        _response = self._raw_client.issuance_management_controller_public_offer_endpoint(
            credential_issuer=credential_issuer,
            credential_configuration_ids=credential_configuration_ids,
            mobile=mobile,
            grants=grants,
            request_options=request_options,
        )
        return _response.data

    def issuance_management_controller_revoke_offer(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CredentialOfferStatus:
        """
        Revokes an existing credential offer, so that it cannot be used anymore by the holder

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialOfferStatus


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.issuance_management.issuance_management_controller_revoke_offer(
            id="id",
        )
        """
        _response = self._raw_client.issuance_management_controller_revoke_offer(id, request_options=request_options)
        return _response.data


class AsyncIssuanceManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawIssuanceManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawIssuanceManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawIssuanceManagementClient
        """
        return self._raw_client

    async def issuance_management_controller_request_dcp_credential(
        self,
        *,
        issuer_id: str,
        pre_authorized_code: str,
        credential_type: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Requests a new credential via the Decentralized Claims Protocol

        Parameters
        ----------
        issuer_id : str

        pre_authorized_code : str

        credential_type : typing.Sequence[str]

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
            await client.issuance_management.issuance_management_controller_request_dcp_credential(
                issuer_id="did:web:issuer.example",
                pre_authorized_code="pre-auth-code-xyz",
                credential_type=["ExampleCredential"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.issuance_management_controller_request_dcp_credential(
            issuer_id=issuer_id,
            pre_authorized_code=pre_authorized_code,
            credential_type=credential_type,
            request_options=request_options,
        )
        return _response.data

    async def issuance_management_controller_request_oid4vci_credential(
        self,
        *,
        issuer_url: str,
        pre_authorized_code: typing.Optional[str] = OMIT,
        authorized: typing.Optional[AuthorizedRequestParams] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CredentialsDto]:
        """
        Requests a new credential via the OpenID 4 Verifiable Credential Issuance protocol.

        Parameters
        ----------
        issuer_url : str

        pre_authorized_code : typing.Optional[str]

        authorized : typing.Optional[AuthorizedRequestParams]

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
            await client.issuance_management.issuance_management_controller_request_oid4vci_credential(
                issuer_url="https://issuer.example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.issuance_management_controller_request_oid4vci_credential(
            issuer_url=issuer_url,
            pre_authorized_code=pre_authorized_code,
            authorized=authorized,
            request_options=request_options,
        )
        return _response.data

    async def issuance_management_controller_list_offers(
        self,
        *,
        order: typing.Optional[IssuanceManagementControllerListOffersRequestOrder] = None,
        order_by: typing.Optional[str] = None,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CredentialOfferStatus]:
        """
        Retrieves all credentials offered this wallet has offered to holders

        Parameters
        ----------
        order : typing.Optional[IssuanceManagementControllerListOffersRequestOrder]

        order_by : typing.Optional[str]

        page : typing.Optional[float]

        per_page : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CredentialOfferStatus]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.issuance_management.issuance_management_controller_list_offers()


        asyncio.run(main())
        """
        _response = await self._raw_client.issuance_management_controller_list_offers(
            order=order, order_by=order_by, page=page, per_page=per_page, request_options=request_options
        )
        return _response.data

    async def issuance_management_controller_offer_endpoint(
        self,
        *,
        credential_issuer: str,
        credential_configuration_ids: typing.Sequence[str],
        mobile: typing.Optional[bool] = None,
        grants: typing.Optional[CredentialOfferGrants] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialOfferStatus:
        """
        Creates a new credential offer

        Parameters
        ----------
        credential_issuer : str

        credential_configuration_ids : typing.Sequence[str]

        mobile : typing.Optional[bool]
            Whether the offer is for mobile or server applications

        grants : typing.Optional[CredentialOfferGrants]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialOfferStatus


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.issuance_management.issuance_management_controller_offer_endpoint(
                mobile=True,
                credential_issuer="credential-issuer-sample",
                credential_configuration_ids=["config-id-1", "config-id-2"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.issuance_management_controller_offer_endpoint(
            credential_issuer=credential_issuer,
            credential_configuration_ids=credential_configuration_ids,
            mobile=mobile,
            grants=grants,
            request_options=request_options,
        )
        return _response.data

    async def issuance_management_controller_list_general_offers(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CredentialOfferStatus]:
        """
        Retrieves a specific credential offer

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CredentialOfferStatus]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.issuance_management.issuance_management_controller_list_general_offers(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.issuance_management_controller_list_general_offers(
            id, request_options=request_options
        )
        return _response.data

    async def issuance_management_controller_public_offer_endpoint(
        self,
        *,
        credential_issuer: str,
        credential_configuration_ids: typing.Sequence[str],
        mobile: typing.Optional[bool] = None,
        grants: typing.Optional[CredentialOfferGrants] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CredentialOfferStatus:
        """
        Creates a new credential offer, allowed for unauthenticated requests

        Parameters
        ----------
        credential_issuer : str

        credential_configuration_ids : typing.Sequence[str]

        mobile : typing.Optional[bool]
            Whether the offer is for mobile or server applications

        grants : typing.Optional[CredentialOfferGrants]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialOfferStatus


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.issuance_management.issuance_management_controller_public_offer_endpoint(
                mobile=True,
                credential_issuer="credential-issuer-sample",
                credential_configuration_ids=["config-id-1", "config-id-2"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.issuance_management_controller_public_offer_endpoint(
            credential_issuer=credential_issuer,
            credential_configuration_ids=credential_configuration_ids,
            mobile=mobile,
            grants=grants,
            request_options=request_options,
        )
        return _response.data

    async def issuance_management_controller_revoke_offer(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CredentialOfferStatus:
        """
        Revokes an existing credential offer, so that it cannot be used anymore by the holder

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CredentialOfferStatus


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.issuance_management.issuance_management_controller_revoke_offer(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.issuance_management_controller_revoke_offer(
            id, request_options=request_options
        )
        return _response.data
