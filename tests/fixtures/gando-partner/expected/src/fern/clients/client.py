

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.partner_client_patch_body import PartnerClientPatchBody
from ..types.partner_create_client_body import PartnerCreateClientBody
from .raw_client import AsyncRawClientsClient, RawClientsClient
from .types.clients_create_response import ClientsCreateResponse
from .types.clients_list_response import ClientsListResponse
from .types.clients_update_response import ClientsUpdateResponse


OMIT = typing.cast(typing.Any, ...)


class ClientsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawClientsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawClientsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawClientsClient
        """
        return self._raw_client

    def list(
        self,
        *,
        account_id: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ClientsListResponse:
        """
        Returns paginated clients for all active linked rental operator accounts, or for a specific linked account when `accountId` is provided.

        Parameters
        ----------
        account_id : typing.Optional[str]
            Filter clients to this linked rental operator account

        page : typing.Optional[int]
            Page number (1-based)

        limit : typing.Optional[int]
            Items per page (max 100)

        search : typing.Optional[str]
            Case-insensitive search on name, email, or company

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClientsListResponse
            Paginated clients

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.clients.list()
        """
        _response = self._raw_client.list(
            account_id=account_id, page=page, limit=limit, search=search, request_options=request_options
        )
        return _response.data

    def create(
        self,
        *,
        request: PartnerCreateClientBody,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ClientsCreateResponse:
        """
        Creates a client and returns its id. This id can then be sent as optional `client_id` in `POST /api/partner/deposits`. This endpoint is idempotent by email within account: when a client already exists, it returns 200 with the existing id.

        Parameters
        ----------
        request : PartnerCreateClientBody

        idempotency_key : typing.Optional[str]
            Optional UUID v4 for request deduplication (24h). Same key + same body replays the cached response; same key + different body returns 409 `idempotency_key_conflict`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClientsCreateResponse
            Client already exists (idempotent create)

        Examples
        --------
        from fern import FernApi, PartnerCreateClientBody_Particulier

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.clients.create(
            request=PartnerCreateClientBody_Particulier(
                account_id="acc_7k2m9x",
                first_name="Jean",
                last_name="Dupont",
                email="jean.dupont@example.com",
                phone="+33612345678",
                country="FR",
                city="Paris",
                postal_code="75001",
            ),
        )
        """
        _response = self._raw_client.create(
            request=request, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    def update(
        self, id: str, *, request: PartnerClientPatchBody, request_options: typing.Optional[RequestOptions] = None
    ) -> ClientsUpdateResponse:
        """
        Updates a client that belongs to one of the partner's linked rental operator accounts.

        Parameters
        ----------
        id : str
            Client unique identifier

        request : PartnerClientPatchBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClientsUpdateResponse
            Client updated

        Examples
        --------
        from fern import FernApi, PartnerClientPatchBody_Particulier

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.clients.update(
            id="id",
            request=PartnerClientPatchBody_Particulier(
                phone="+33698765432",
                city="Paris",
                postal_code="75008",
            ),
        )
        """
        _response = self._raw_client.update(id, request=request, request_options=request_options)
        return _response.data


class AsyncClientsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawClientsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawClientsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawClientsClient
        """
        return self._raw_client

    async def list(
        self,
        *,
        account_id: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ClientsListResponse:
        """
        Returns paginated clients for all active linked rental operator accounts, or for a specific linked account when `accountId` is provided.

        Parameters
        ----------
        account_id : typing.Optional[str]
            Filter clients to this linked rental operator account

        page : typing.Optional[int]
            Page number (1-based)

        limit : typing.Optional[int]
            Items per page (max 100)

        search : typing.Optional[str]
            Case-insensitive search on name, email, or company

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClientsListResponse
            Paginated clients

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.clients.list()


        asyncio.run(main())
        """
        _response = await self._raw_client.list(
            account_id=account_id, page=page, limit=limit, search=search, request_options=request_options
        )
        return _response.data

    async def create(
        self,
        *,
        request: PartnerCreateClientBody,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ClientsCreateResponse:
        """
        Creates a client and returns its id. This id can then be sent as optional `client_id` in `POST /api/partner/deposits`. This endpoint is idempotent by email within account: when a client already exists, it returns 200 with the existing id.

        Parameters
        ----------
        request : PartnerCreateClientBody

        idempotency_key : typing.Optional[str]
            Optional UUID v4 for request deduplication (24h). Same key + same body replays the cached response; same key + different body returns 409 `idempotency_key_conflict`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClientsCreateResponse
            Client already exists (idempotent create)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, PartnerCreateClientBody_Particulier

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.clients.create(
                request=PartnerCreateClientBody_Particulier(
                    account_id="acc_7k2m9x",
                    first_name="Jean",
                    last_name="Dupont",
                    email="jean.dupont@example.com",
                    phone="+33612345678",
                    country="FR",
                    city="Paris",
                    postal_code="75001",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create(
            request=request, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    async def update(
        self, id: str, *, request: PartnerClientPatchBody, request_options: typing.Optional[RequestOptions] = None
    ) -> ClientsUpdateResponse:
        """
        Updates a client that belongs to one of the partner's linked rental operator accounts.

        Parameters
        ----------
        id : str
            Client unique identifier

        request : PartnerClientPatchBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClientsUpdateResponse
            Client updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, PartnerClientPatchBody_Particulier

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.clients.update(
                id="id",
                request=PartnerClientPatchBody_Particulier(
                    phone="+33698765432",
                    city="Paris",
                    postal_code="75008",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update(id, request=request, request_options=request_options)
        return _response.data
