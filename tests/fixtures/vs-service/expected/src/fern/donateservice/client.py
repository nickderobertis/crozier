

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.donate_service_admin_list_all_purchases_request_limit import DonateServiceAdminListAllPurchasesRequestLimit
from ..types.donate_service_admin_list_pending_purchases_request_limit import (
    DonateServiceAdminListPendingPurchasesRequestLimit,
)
from ..types.donate_service_list_wallets_request_limit import DonateServiceListWalletsRequestLimit
from ..types.donate_v1add_coins_response import DonateV1AddCoinsResponse
from ..types.donate_v1admin_get_player_balance_response import DonateV1AdminGetPlayerBalanceResponse
from ..types.donate_v1admin_list_all_purchases_response import DonateV1AdminListAllPurchasesResponse
from ..types.donate_v1admin_list_pending_purchases_response import DonateV1AdminListPendingPurchasesResponse
from ..types.donate_v1admin_list_purchases_response import DonateV1AdminListPurchasesResponse
from ..types.donate_v1buy_item_response import DonateV1BuyItemResponse
from ..types.donate_v1create_shop_item_response import DonateV1CreateShopItemResponse
from ..types.donate_v1deduct_coins_response import DonateV1DeductCoinsResponse
from ..types.donate_v1delete_shop_item_response import DonateV1DeleteShopItemResponse
from ..types.donate_v1get_my_balance_response import DonateV1GetMyBalanceResponse
from ..types.donate_v1item_type import DonateV1ItemType
from ..types.donate_v1kit_entry import DonateV1KitEntry
from ..types.donate_v1list_my_purchases_response import DonateV1ListMyPurchasesResponse
from ..types.donate_v1list_shop_items_response import DonateV1ListShopItemsResponse
from ..types.donate_v1list_transactions_response import DonateV1ListTransactionsResponse
from ..types.donate_v1list_wallets_response import DonateV1ListWalletsResponse
from ..types.donate_v1mark_purchase_issued_response import DonateV1MarkPurchaseIssuedResponse
from ..types.donate_v1privilege import DonateV1Privilege
from ..types.donate_v1refund_response import DonateV1RefundResponse
from ..types.donate_v1update_shop_item_response import DonateV1UpdateShopItemResponse
from ..types.google_protobuf_timestamp import GoogleProtobufTimestamp
from .raw_client import AsyncRawDonateserviceClient, RawDonateserviceClient
from .types.donate_service_add_coins_request_amount import DonateServiceAddCoinsRequestAmount
from .types.donate_service_deduct_coins_request_amount import DonateServiceDeductCoinsRequestAmount
from .types.donate_service_update_shop_item_request_price import DonateServiceUpdateShopItemRequestPrice
from .types.donate_v1create_shop_item_request_price import DonateV1CreateShopItemRequestPrice


OMIT = typing.cast(typing.Any, ...)


class DonateserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDonateserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDonateserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDonateserviceClient
        """
        return self._raw_client

    def getmybalance(self, *, request_options: typing.Optional[RequestOptions] = None) -> DonateV1GetMyBalanceResponse:
        """
        Player: get the caller's current coin balance.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1GetMyBalanceResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.donateservice.getmybalance()
        """
        _response = self._raw_client.getmybalance(request_options=request_options)
        return _response.data

    def listmypurchases(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DonateV1ListMyPurchasesResponse:
        """
        Player: list the caller's own purchases.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1ListMyPurchasesResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.donateservice.listmypurchases()
        """
        _response = self._raw_client.listmypurchases(request_options=request_options)
        return _response.data

    def admingetplayerbalance(
        self, player_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DonateV1AdminGetPlayerBalanceResponse:
        """
        Admin: get a player's current coin balance.

         Returns 0 coins if the wallet does not exist yet.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        player_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1AdminGetPlayerBalanceResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.donateservice.admingetplayerbalance(
            player_id="player_id",
        )
        """
        _response = self._raw_client.admingetplayerbalance(player_id, request_options=request_options)
        return _response.data

    def addcoins(
        self,
        player_id_path_param: str,
        *,
        player_id: typing.Optional[str] = OMIT,
        player_name: typing.Optional[str] = OMIT,
        amount: typing.Optional[DonateServiceAddCoinsRequestAmount] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1AddCoinsResponse:
        """
        Admin: manually credit coins to a player's wallet.

         Errors:
           - INVALID_ARGUMENT (400): amount must be positive
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        player_id_path_param : str

        player_id : typing.Optional[str]

        player_name : typing.Optional[str]

        amount : typing.Optional[DonateServiceAddCoinsRequestAmount]

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1AddCoinsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.donateservice.addcoins(
            player_id_path_param="player_id",
        )
        """
        _response = self._raw_client.addcoins(
            player_id_path_param,
            player_id=player_id,
            player_name=player_name,
            amount=amount,
            reason=reason,
            request_options=request_options,
        )
        return _response.data

    def deductcoins(
        self,
        player_id_path_param: str,
        *,
        player_id: typing.Optional[str] = OMIT,
        amount: typing.Optional[DonateServiceDeductCoinsRequestAmount] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1DeductCoinsResponse:
        """
        Admin: manually deduct coins from a player's wallet.

         Errors:
           - INVALID_ARGUMENT (400): amount must be positive
           - NOT_FOUND (404): wallet not found
           - FAILED_PRECONDITION (412): insufficient funds
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        player_id_path_param : str

        player_id : typing.Optional[str]

        amount : typing.Optional[DonateServiceDeductCoinsRequestAmount]

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1DeductCoinsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.donateservice.deductcoins(
            player_id_path_param="player_id",
        )
        """
        _response = self._raw_client.deductcoins(
            player_id_path_param, player_id=player_id, amount=amount, reason=reason, request_options=request_options
        )
        return _response.data

    def adminlistpurchases(
        self, player_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DonateV1AdminListPurchasesResponse:
        """
        Admin: list all purchases for a player.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        player_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1AdminListPurchasesResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.donateservice.adminlistpurchases(
            player_id="player_id",
        )
        """
        _response = self._raw_client.adminlistpurchases(player_id, request_options=request_options)
        return _response.data

    def listtransactions(
        self, player_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DonateV1ListTransactionsResponse:
        """
        Admin: list all coin transactions for a player.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        player_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1ListTransactionsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.donateservice.listtransactions(
            player_id="player_id",
        )
        """
        _response = self._raw_client.listtransactions(player_id, request_options=request_options)
        return _response.data

    def adminlistallpurchases(
        self,
        *,
        limit: typing.Optional[DonateServiceAdminListAllPurchasesRequestLimit] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1AdminListAllPurchasesResponse:
        """
        Admin: list every purchase across all players, cursor-paginated.

         Returns newest purchases first. Pass the returned next_page_token to fetch the next page.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        limit : typing.Optional[DonateServiceAdminListAllPurchasesRequestLimit]

        page_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1AdminListAllPurchasesResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.donateservice.adminlistallpurchases()
        """
        _response = self._raw_client.adminlistallpurchases(
            limit=limit, page_token=page_token, request_options=request_options
        )
        return _response.data

    def adminlistpendingpurchases(
        self,
        *,
        limit: typing.Optional[DonateServiceAdminListPendingPurchasesRequestLimit] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1AdminListPendingPurchasesResponse:
        """
        Admin: list purchases that have not been marked as issued yet (pending manual delivery).

         Returns only active (non-refunded) purchases.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        limit : typing.Optional[DonateServiceAdminListPendingPurchasesRequestLimit]

        page_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1AdminListPendingPurchasesResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.donateservice.adminlistpendingpurchases()
        """
        _response = self._raw_client.adminlistpendingpurchases(
            limit=limit, page_token=page_token, request_options=request_options
        )
        return _response.data

    def markpurchaseissued(
        self,
        purchase_id_path_param: str,
        *,
        purchase_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1MarkPurchaseIssuedResponse:
        """
        Admin: mark a purchase as manually issued by the calling admin.

         Idempotent — calling on an already-issued purchase returns the existing record unchanged.

         Errors:
           - NOT_FOUND (404): purchase not found
           - FAILED_PRECONDITION (412): purchase is refunded
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        purchase_id_path_param : str

        purchase_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1MarkPurchaseIssuedResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.donateservice.markpurchaseissued(
            purchase_id_path_param="purchase_id",
        )
        """
        _response = self._raw_client.markpurchaseissued(
            purchase_id_path_param, purchase_id=purchase_id, request_options=request_options
        )
        return _response.data

    def refund(
        self,
        purchase_id_path_param: str,
        *,
        purchase_id: typing.Optional[str] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1RefundResponse:
        """
        Admin: refund a purchase — restores coins to the player's wallet.

         Errors:
           - NOT_FOUND (404): purchase not found
           - FAILED_PRECONDITION (412): already refunded
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        purchase_id_path_param : str

        purchase_id : typing.Optional[str]

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1RefundResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.donateservice.refund(
            purchase_id_path_param="purchase_id",
        )
        """
        _response = self._raw_client.refund(
            purchase_id_path_param, purchase_id=purchase_id, reason=reason, request_options=request_options
        )
        return _response.data

    def listshopitems(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DonateV1ListShopItemsResponse:
        """
        Player: list all available shop items.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1ListShopItemsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.donateservice.listshopitems()
        """
        _response = self._raw_client.listshopitems(request_options=request_options)
        return _response.data

    def createshopitem(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        image_url: typing.Optional[str] = OMIT,
        price: typing.Optional[DonateV1CreateShopItemRequestPrice] = OMIT,
        code: typing.Optional[str] = OMIT,
        item_type: typing.Optional[DonateV1ItemType] = OMIT,
        entries: typing.Optional[typing.Sequence[DonateV1KitEntry]] = OMIT,
        has_discount: typing.Optional[bool] = OMIT,
        discount_percent: typing.Optional[int] = OMIT,
        privileges: typing.Optional[typing.Sequence[DonateV1Privilege]] = OMIT,
        discount_starts_at: typing.Optional[GoogleProtobufTimestamp] = OMIT,
        discount_ends_at: typing.Optional[GoogleProtobufTimestamp] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1CreateShopItemResponse:
        """
        Admin: create a new shop item.

         Errors:
           - INVALID_ARGUMENT (400): missing or invalid fields
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        name : typing.Optional[str]

        description : typing.Optional[str]

        image_url : typing.Optional[str]

        price : typing.Optional[DonateV1CreateShopItemRequestPrice]

        code : typing.Optional[str]

        item_type : typing.Optional[DonateV1ItemType]

        entries : typing.Optional[typing.Sequence[DonateV1KitEntry]]

        has_discount : typing.Optional[bool]

        discount_percent : typing.Optional[int]

        privileges : typing.Optional[typing.Sequence[DonateV1Privilege]]

        discount_starts_at : typing.Optional[GoogleProtobufTimestamp]

        discount_ends_at : typing.Optional[GoogleProtobufTimestamp]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1CreateShopItemResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.donateservice.createshopitem()
        """
        _response = self._raw_client.createshopitem(
            name=name,
            description=description,
            image_url=image_url,
            price=price,
            code=code,
            item_type=item_type,
            entries=entries,
            has_discount=has_discount,
            discount_percent=discount_percent,
            privileges=privileges,
            discount_starts_at=discount_starts_at,
            discount_ends_at=discount_ends_at,
            request_options=request_options,
        )
        return _response.data

    def updateshopitem(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        image_url: typing.Optional[str] = OMIT,
        price: typing.Optional[DonateServiceUpdateShopItemRequestPrice] = OMIT,
        is_available: typing.Optional[bool] = OMIT,
        code: typing.Optional[str] = OMIT,
        item_type: typing.Optional[DonateV1ItemType] = OMIT,
        entries: typing.Optional[typing.Sequence[DonateV1KitEntry]] = OMIT,
        has_discount: typing.Optional[bool] = OMIT,
        discount_percent: typing.Optional[int] = OMIT,
        privileges: typing.Optional[typing.Sequence[DonateV1Privilege]] = OMIT,
        discount_starts_at: typing.Optional[GoogleProtobufTimestamp] = OMIT,
        discount_ends_at: typing.Optional[GoogleProtobufTimestamp] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1UpdateShopItemResponse:
        """
        Admin: update an existing shop item.

         Errors:
           - INVALID_ARGUMENT (400): missing or invalid fields
           - NOT_FOUND (404): item not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        image_url : typing.Optional[str]
            Leave empty to keep the existing image.

        price : typing.Optional[DonateServiceUpdateShopItemRequestPrice]

        is_available : typing.Optional[bool]

        code : typing.Optional[str]

        item_type : typing.Optional[DonateV1ItemType]

        entries : typing.Optional[typing.Sequence[DonateV1KitEntry]]

        has_discount : typing.Optional[bool]

        discount_percent : typing.Optional[int]

        privileges : typing.Optional[typing.Sequence[DonateV1Privilege]]

        discount_starts_at : typing.Optional[GoogleProtobufTimestamp]

        discount_ends_at : typing.Optional[GoogleProtobufTimestamp]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1UpdateShopItemResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.donateservice.updateshopitem(
            id="id",
        )
        """
        _response = self._raw_client.updateshopitem(
            id,
            name=name,
            description=description,
            image_url=image_url,
            price=price,
            is_available=is_available,
            code=code,
            item_type=item_type,
            entries=entries,
            has_discount=has_discount,
            discount_percent=discount_percent,
            privileges=privileges,
            discount_starts_at=discount_starts_at,
            discount_ends_at=discount_ends_at,
            request_options=request_options,
        )
        return _response.data

    def deleteshopitem(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DonateV1DeleteShopItemResponse:
        """
        Admin: delete a shop item.

         Errors:
           - NOT_FOUND (404): item not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1DeleteShopItemResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.donateservice.deleteshopitem(
            id="id",
        )
        """
        _response = self._raw_client.deleteshopitem(id, request_options=request_options)
        return _response.data

    def buyitem(
        self,
        item_id_path_param: str,
        *,
        item_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1BuyItemResponse:
        """
        Player: purchase a shop item using coins.

         Errors:
           - NOT_FOUND (404): item not found or unavailable
           - FAILED_PRECONDITION (412): insufficient coins
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        item_id_path_param : str

        item_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1BuyItemResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.donateservice.buyitem(
            item_id_path_param="item_id",
        )
        """
        _response = self._raw_client.buyitem(item_id_path_param, item_id=item_id, request_options=request_options)
        return _response.data

    def listwallets(
        self,
        *,
        page_token: typing.Optional[str] = None,
        limit: typing.Optional[DonateServiceListWalletsRequestLimit] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1ListWalletsResponse:
        """
        Admin: list all player wallets sorted by coins descending, cursor-paginated.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        page_token : typing.Optional[str]

        limit : typing.Optional[DonateServiceListWalletsRequestLimit]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1ListWalletsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.donateservice.listwallets()
        """
        _response = self._raw_client.listwallets(page_token=page_token, limit=limit, request_options=request_options)
        return _response.data


class AsyncDonateserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDonateserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDonateserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDonateserviceClient
        """
        return self._raw_client

    async def getmybalance(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DonateV1GetMyBalanceResponse:
        """
        Player: get the caller's current coin balance.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1GetMyBalanceResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.donateservice.getmybalance()


        asyncio.run(main())
        """
        _response = await self._raw_client.getmybalance(request_options=request_options)
        return _response.data

    async def listmypurchases(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DonateV1ListMyPurchasesResponse:
        """
        Player: list the caller's own purchases.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1ListMyPurchasesResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.donateservice.listmypurchases()


        asyncio.run(main())
        """
        _response = await self._raw_client.listmypurchases(request_options=request_options)
        return _response.data

    async def admingetplayerbalance(
        self, player_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DonateV1AdminGetPlayerBalanceResponse:
        """
        Admin: get a player's current coin balance.

         Returns 0 coins if the wallet does not exist yet.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        player_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1AdminGetPlayerBalanceResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.donateservice.admingetplayerbalance(
                player_id="player_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.admingetplayerbalance(player_id, request_options=request_options)
        return _response.data

    async def addcoins(
        self,
        player_id_path_param: str,
        *,
        player_id: typing.Optional[str] = OMIT,
        player_name: typing.Optional[str] = OMIT,
        amount: typing.Optional[DonateServiceAddCoinsRequestAmount] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1AddCoinsResponse:
        """
        Admin: manually credit coins to a player's wallet.

         Errors:
           - INVALID_ARGUMENT (400): amount must be positive
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        player_id_path_param : str

        player_id : typing.Optional[str]

        player_name : typing.Optional[str]

        amount : typing.Optional[DonateServiceAddCoinsRequestAmount]

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1AddCoinsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.donateservice.addcoins(
                player_id_path_param="player_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.addcoins(
            player_id_path_param,
            player_id=player_id,
            player_name=player_name,
            amount=amount,
            reason=reason,
            request_options=request_options,
        )
        return _response.data

    async def deductcoins(
        self,
        player_id_path_param: str,
        *,
        player_id: typing.Optional[str] = OMIT,
        amount: typing.Optional[DonateServiceDeductCoinsRequestAmount] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1DeductCoinsResponse:
        """
        Admin: manually deduct coins from a player's wallet.

         Errors:
           - INVALID_ARGUMENT (400): amount must be positive
           - NOT_FOUND (404): wallet not found
           - FAILED_PRECONDITION (412): insufficient funds
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        player_id_path_param : str

        player_id : typing.Optional[str]

        amount : typing.Optional[DonateServiceDeductCoinsRequestAmount]

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1DeductCoinsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.donateservice.deductcoins(
                player_id_path_param="player_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deductcoins(
            player_id_path_param, player_id=player_id, amount=amount, reason=reason, request_options=request_options
        )
        return _response.data

    async def adminlistpurchases(
        self, player_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DonateV1AdminListPurchasesResponse:
        """
        Admin: list all purchases for a player.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        player_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1AdminListPurchasesResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.donateservice.adminlistpurchases(
                player_id="player_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.adminlistpurchases(player_id, request_options=request_options)
        return _response.data

    async def listtransactions(
        self, player_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DonateV1ListTransactionsResponse:
        """
        Admin: list all coin transactions for a player.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        player_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1ListTransactionsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.donateservice.listtransactions(
                player_id="player_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.listtransactions(player_id, request_options=request_options)
        return _response.data

    async def adminlistallpurchases(
        self,
        *,
        limit: typing.Optional[DonateServiceAdminListAllPurchasesRequestLimit] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1AdminListAllPurchasesResponse:
        """
        Admin: list every purchase across all players, cursor-paginated.

         Returns newest purchases first. Pass the returned next_page_token to fetch the next page.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        limit : typing.Optional[DonateServiceAdminListAllPurchasesRequestLimit]

        page_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1AdminListAllPurchasesResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.donateservice.adminlistallpurchases()


        asyncio.run(main())
        """
        _response = await self._raw_client.adminlistallpurchases(
            limit=limit, page_token=page_token, request_options=request_options
        )
        return _response.data

    async def adminlistpendingpurchases(
        self,
        *,
        limit: typing.Optional[DonateServiceAdminListPendingPurchasesRequestLimit] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1AdminListPendingPurchasesResponse:
        """
        Admin: list purchases that have not been marked as issued yet (pending manual delivery).

         Returns only active (non-refunded) purchases.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        limit : typing.Optional[DonateServiceAdminListPendingPurchasesRequestLimit]

        page_token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1AdminListPendingPurchasesResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.donateservice.adminlistpendingpurchases()


        asyncio.run(main())
        """
        _response = await self._raw_client.adminlistpendingpurchases(
            limit=limit, page_token=page_token, request_options=request_options
        )
        return _response.data

    async def markpurchaseissued(
        self,
        purchase_id_path_param: str,
        *,
        purchase_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1MarkPurchaseIssuedResponse:
        """
        Admin: mark a purchase as manually issued by the calling admin.

         Idempotent — calling on an already-issued purchase returns the existing record unchanged.

         Errors:
           - NOT_FOUND (404): purchase not found
           - FAILED_PRECONDITION (412): purchase is refunded
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        purchase_id_path_param : str

        purchase_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1MarkPurchaseIssuedResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.donateservice.markpurchaseissued(
                purchase_id_path_param="purchase_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.markpurchaseissued(
            purchase_id_path_param, purchase_id=purchase_id, request_options=request_options
        )
        return _response.data

    async def refund(
        self,
        purchase_id_path_param: str,
        *,
        purchase_id: typing.Optional[str] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1RefundResponse:
        """
        Admin: refund a purchase — restores coins to the player's wallet.

         Errors:
           - NOT_FOUND (404): purchase not found
           - FAILED_PRECONDITION (412): already refunded
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        purchase_id_path_param : str

        purchase_id : typing.Optional[str]

        reason : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1RefundResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.donateservice.refund(
                purchase_id_path_param="purchase_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.refund(
            purchase_id_path_param, purchase_id=purchase_id, reason=reason, request_options=request_options
        )
        return _response.data

    async def listshopitems(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DonateV1ListShopItemsResponse:
        """
        Player: list all available shop items.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1ListShopItemsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.donateservice.listshopitems()


        asyncio.run(main())
        """
        _response = await self._raw_client.listshopitems(request_options=request_options)
        return _response.data

    async def createshopitem(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        image_url: typing.Optional[str] = OMIT,
        price: typing.Optional[DonateV1CreateShopItemRequestPrice] = OMIT,
        code: typing.Optional[str] = OMIT,
        item_type: typing.Optional[DonateV1ItemType] = OMIT,
        entries: typing.Optional[typing.Sequence[DonateV1KitEntry]] = OMIT,
        has_discount: typing.Optional[bool] = OMIT,
        discount_percent: typing.Optional[int] = OMIT,
        privileges: typing.Optional[typing.Sequence[DonateV1Privilege]] = OMIT,
        discount_starts_at: typing.Optional[GoogleProtobufTimestamp] = OMIT,
        discount_ends_at: typing.Optional[GoogleProtobufTimestamp] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1CreateShopItemResponse:
        """
        Admin: create a new shop item.

         Errors:
           - INVALID_ARGUMENT (400): missing or invalid fields
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        name : typing.Optional[str]

        description : typing.Optional[str]

        image_url : typing.Optional[str]

        price : typing.Optional[DonateV1CreateShopItemRequestPrice]

        code : typing.Optional[str]

        item_type : typing.Optional[DonateV1ItemType]

        entries : typing.Optional[typing.Sequence[DonateV1KitEntry]]

        has_discount : typing.Optional[bool]

        discount_percent : typing.Optional[int]

        privileges : typing.Optional[typing.Sequence[DonateV1Privilege]]

        discount_starts_at : typing.Optional[GoogleProtobufTimestamp]

        discount_ends_at : typing.Optional[GoogleProtobufTimestamp]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1CreateShopItemResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.donateservice.createshopitem()


        asyncio.run(main())
        """
        _response = await self._raw_client.createshopitem(
            name=name,
            description=description,
            image_url=image_url,
            price=price,
            code=code,
            item_type=item_type,
            entries=entries,
            has_discount=has_discount,
            discount_percent=discount_percent,
            privileges=privileges,
            discount_starts_at=discount_starts_at,
            discount_ends_at=discount_ends_at,
            request_options=request_options,
        )
        return _response.data

    async def updateshopitem(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        image_url: typing.Optional[str] = OMIT,
        price: typing.Optional[DonateServiceUpdateShopItemRequestPrice] = OMIT,
        is_available: typing.Optional[bool] = OMIT,
        code: typing.Optional[str] = OMIT,
        item_type: typing.Optional[DonateV1ItemType] = OMIT,
        entries: typing.Optional[typing.Sequence[DonateV1KitEntry]] = OMIT,
        has_discount: typing.Optional[bool] = OMIT,
        discount_percent: typing.Optional[int] = OMIT,
        privileges: typing.Optional[typing.Sequence[DonateV1Privilege]] = OMIT,
        discount_starts_at: typing.Optional[GoogleProtobufTimestamp] = OMIT,
        discount_ends_at: typing.Optional[GoogleProtobufTimestamp] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1UpdateShopItemResponse:
        """
        Admin: update an existing shop item.

         Errors:
           - INVALID_ARGUMENT (400): missing or invalid fields
           - NOT_FOUND (404): item not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        image_url : typing.Optional[str]
            Leave empty to keep the existing image.

        price : typing.Optional[DonateServiceUpdateShopItemRequestPrice]

        is_available : typing.Optional[bool]

        code : typing.Optional[str]

        item_type : typing.Optional[DonateV1ItemType]

        entries : typing.Optional[typing.Sequence[DonateV1KitEntry]]

        has_discount : typing.Optional[bool]

        discount_percent : typing.Optional[int]

        privileges : typing.Optional[typing.Sequence[DonateV1Privilege]]

        discount_starts_at : typing.Optional[GoogleProtobufTimestamp]

        discount_ends_at : typing.Optional[GoogleProtobufTimestamp]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1UpdateShopItemResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.donateservice.updateshopitem(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.updateshopitem(
            id,
            name=name,
            description=description,
            image_url=image_url,
            price=price,
            is_available=is_available,
            code=code,
            item_type=item_type,
            entries=entries,
            has_discount=has_discount,
            discount_percent=discount_percent,
            privileges=privileges,
            discount_starts_at=discount_starts_at,
            discount_ends_at=discount_ends_at,
            request_options=request_options,
        )
        return _response.data

    async def deleteshopitem(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DonateV1DeleteShopItemResponse:
        """
        Admin: delete a shop item.

         Errors:
           - NOT_FOUND (404): item not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1DeleteShopItemResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.donateservice.deleteshopitem(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deleteshopitem(id, request_options=request_options)
        return _response.data

    async def buyitem(
        self,
        item_id_path_param: str,
        *,
        item_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1BuyItemResponse:
        """
        Player: purchase a shop item using coins.

         Errors:
           - NOT_FOUND (404): item not found or unavailable
           - FAILED_PRECONDITION (412): insufficient coins
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        item_id_path_param : str

        item_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1BuyItemResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.donateservice.buyitem(
                item_id_path_param="item_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.buyitem(item_id_path_param, item_id=item_id, request_options=request_options)
        return _response.data

    async def listwallets(
        self,
        *,
        page_token: typing.Optional[str] = None,
        limit: typing.Optional[DonateServiceListWalletsRequestLimit] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DonateV1ListWalletsResponse:
        """
        Admin: list all player wallets sorted by coins descending, cursor-paginated.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        page_token : typing.Optional[str]

        limit : typing.Optional[DonateServiceListWalletsRequestLimit]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DonateV1ListWalletsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.donateservice.listwallets()


        asyncio.run(main())
        """
        _response = await self._raw_client.listwallets(
            page_token=page_token, limit=limit, request_options=request_options
        )
        return _response.data
