

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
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
from .types.donate_service_add_coins_request_amount import DonateServiceAddCoinsRequestAmount
from .types.donate_service_deduct_coins_request_amount import DonateServiceDeductCoinsRequestAmount
from .types.donate_service_update_shop_item_request_price import DonateServiceUpdateShopItemRequestPrice
from .types.donate_v1create_shop_item_request_price import DonateV1CreateShopItemRequestPrice
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDonateserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def getmybalance(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DonateV1GetMyBalanceResponse]:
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
        HttpResponse[DonateV1GetMyBalanceResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/donate/me/balance",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1GetMyBalanceResponse,
                    parse_obj_as(
                        type_=DonateV1GetMyBalanceResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def listmypurchases(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DonateV1ListMyPurchasesResponse]:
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
        HttpResponse[DonateV1ListMyPurchasesResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/donate/me/purchases",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1ListMyPurchasesResponse,
                    parse_obj_as(
                        type_=DonateV1ListMyPurchasesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def admingetplayerbalance(
        self, player_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DonateV1AdminGetPlayerBalanceResponse]:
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
        HttpResponse[DonateV1AdminGetPlayerBalanceResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/donate/players/{encode_path_param(player_id)}/balance",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1AdminGetPlayerBalanceResponse,
                    parse_obj_as(
                        type_=DonateV1AdminGetPlayerBalanceResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def addcoins(
        self,
        player_id_path_param: str,
        *,
        player_id: typing.Optional[str] = OMIT,
        player_name: typing.Optional[str] = OMIT,
        amount: typing.Optional[DonateServiceAddCoinsRequestAmount] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DonateV1AddCoinsResponse]:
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
        HttpResponse[DonateV1AddCoinsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/donate/players/{encode_path_param(player_id_path_param)}/coins:add",
            method="POST",
            json={
                "player_id": player_id,
                "player_name": player_name,
                "amount": convert_and_respect_annotation_metadata(
                    object_=amount, annotation=DonateServiceAddCoinsRequestAmount, direction="write"
                ),
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1AddCoinsResponse,
                    parse_obj_as(
                        type_=DonateV1AddCoinsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def deductcoins(
        self,
        player_id_path_param: str,
        *,
        player_id: typing.Optional[str] = OMIT,
        amount: typing.Optional[DonateServiceDeductCoinsRequestAmount] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DonateV1DeductCoinsResponse]:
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
        HttpResponse[DonateV1DeductCoinsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/donate/players/{encode_path_param(player_id_path_param)}/coins:deduct",
            method="POST",
            json={
                "player_id": player_id,
                "amount": convert_and_respect_annotation_metadata(
                    object_=amount, annotation=DonateServiceDeductCoinsRequestAmount, direction="write"
                ),
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1DeductCoinsResponse,
                    parse_obj_as(
                        type_=DonateV1DeductCoinsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def adminlistpurchases(
        self, player_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DonateV1AdminListPurchasesResponse]:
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
        HttpResponse[DonateV1AdminListPurchasesResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/donate/players/{encode_path_param(player_id)}/purchases",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1AdminListPurchasesResponse,
                    parse_obj_as(
                        type_=DonateV1AdminListPurchasesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def listtransactions(
        self, player_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DonateV1ListTransactionsResponse]:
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
        HttpResponse[DonateV1ListTransactionsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/donate/players/{encode_path_param(player_id)}/transactions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1ListTransactionsResponse,
                    parse_obj_as(
                        type_=DonateV1ListTransactionsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def adminlistallpurchases(
        self,
        *,
        limit: typing.Optional[DonateServiceAdminListAllPurchasesRequestLimit] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DonateV1AdminListAllPurchasesResponse]:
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
        HttpResponse[DonateV1AdminListAllPurchasesResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/donate/purchases",
            method="GET",
            params={
                "limit": limit,
                "page_token": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1AdminListAllPurchasesResponse,
                    parse_obj_as(
                        type_=DonateV1AdminListAllPurchasesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def adminlistpendingpurchases(
        self,
        *,
        limit: typing.Optional[DonateServiceAdminListPendingPurchasesRequestLimit] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DonateV1AdminListPendingPurchasesResponse]:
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
        HttpResponse[DonateV1AdminListPendingPurchasesResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/donate/purchases/pending",
            method="GET",
            params={
                "limit": limit,
                "page_token": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1AdminListPendingPurchasesResponse,
                    parse_obj_as(
                        type_=DonateV1AdminListPendingPurchasesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def markpurchaseissued(
        self,
        purchase_id_path_param: str,
        *,
        purchase_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DonateV1MarkPurchaseIssuedResponse]:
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
        HttpResponse[DonateV1MarkPurchaseIssuedResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/donate/purchases/{encode_path_param(purchase_id_path_param)}:mark-issued",
            method="POST",
            json={
                "purchase_id": purchase_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1MarkPurchaseIssuedResponse,
                    parse_obj_as(
                        type_=DonateV1MarkPurchaseIssuedResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def refund(
        self,
        purchase_id_path_param: str,
        *,
        purchase_id: typing.Optional[str] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DonateV1RefundResponse]:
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
        HttpResponse[DonateV1RefundResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/donate/purchases/{encode_path_param(purchase_id_path_param)}:refund",
            method="POST",
            json={
                "purchase_id": purchase_id,
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1RefundResponse,
                    parse_obj_as(
                        type_=DonateV1RefundResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def listshopitems(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DonateV1ListShopItemsResponse]:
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
        HttpResponse[DonateV1ListShopItemsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/donate/shop/items",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1ListShopItemsResponse,
                    parse_obj_as(
                        type_=DonateV1ListShopItemsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[DonateV1CreateShopItemResponse]:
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
        HttpResponse[DonateV1CreateShopItemResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/donate/shop/items",
            method="POST",
            json={
                "name": name,
                "description": description,
                "image_url": image_url,
                "price": convert_and_respect_annotation_metadata(
                    object_=price, annotation=DonateV1CreateShopItemRequestPrice, direction="write"
                ),
                "code": code,
                "item_type": item_type,
                "entries": convert_and_respect_annotation_metadata(
                    object_=entries, annotation=typing.Sequence[DonateV1KitEntry], direction="write"
                ),
                "has_discount": has_discount,
                "discount_percent": discount_percent,
                "privileges": convert_and_respect_annotation_metadata(
                    object_=privileges, annotation=typing.Sequence[DonateV1Privilege], direction="write"
                ),
                "discount_starts_at": discount_starts_at,
                "discount_ends_at": discount_ends_at,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1CreateShopItemResponse,
                    parse_obj_as(
                        type_=DonateV1CreateShopItemResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[DonateV1UpdateShopItemResponse]:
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
        HttpResponse[DonateV1UpdateShopItemResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/donate/shop/items/{encode_path_param(id)}",
            method="PUT",
            json={
                "name": name,
                "description": description,
                "image_url": image_url,
                "price": convert_and_respect_annotation_metadata(
                    object_=price, annotation=DonateServiceUpdateShopItemRequestPrice, direction="write"
                ),
                "is_available": is_available,
                "code": code,
                "item_type": item_type,
                "entries": convert_and_respect_annotation_metadata(
                    object_=entries, annotation=typing.Sequence[DonateV1KitEntry], direction="write"
                ),
                "has_discount": has_discount,
                "discount_percent": discount_percent,
                "privileges": convert_and_respect_annotation_metadata(
                    object_=privileges, annotation=typing.Sequence[DonateV1Privilege], direction="write"
                ),
                "discount_starts_at": discount_starts_at,
                "discount_ends_at": discount_ends_at,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1UpdateShopItemResponse,
                    parse_obj_as(
                        type_=DonateV1UpdateShopItemResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def deleteshopitem(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DonateV1DeleteShopItemResponse]:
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
        HttpResponse[DonateV1DeleteShopItemResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/donate/shop/items/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1DeleteShopItemResponse,
                    parse_obj_as(
                        type_=DonateV1DeleteShopItemResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def buyitem(
        self,
        item_id_path_param: str,
        *,
        item_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DonateV1BuyItemResponse]:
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
        HttpResponse[DonateV1BuyItemResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/donate/shop/items/{encode_path_param(item_id_path_param)}:buy",
            method="POST",
            json={
                "item_id": item_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1BuyItemResponse,
                    parse_obj_as(
                        type_=DonateV1BuyItemResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def listwallets(
        self,
        *,
        page_token: typing.Optional[str] = None,
        limit: typing.Optional[DonateServiceListWalletsRequestLimit] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DonateV1ListWalletsResponse]:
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
        HttpResponse[DonateV1ListWalletsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/donate/wallets",
            method="GET",
            params={
                "page_token": page_token,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1ListWalletsResponse,
                    parse_obj_as(
                        type_=DonateV1ListWalletsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawDonateserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def getmybalance(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DonateV1GetMyBalanceResponse]:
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
        AsyncHttpResponse[DonateV1GetMyBalanceResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/donate/me/balance",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1GetMyBalanceResponse,
                    parse_obj_as(
                        type_=DonateV1GetMyBalanceResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def listmypurchases(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DonateV1ListMyPurchasesResponse]:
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
        AsyncHttpResponse[DonateV1ListMyPurchasesResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/donate/me/purchases",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1ListMyPurchasesResponse,
                    parse_obj_as(
                        type_=DonateV1ListMyPurchasesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def admingetplayerbalance(
        self, player_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DonateV1AdminGetPlayerBalanceResponse]:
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
        AsyncHttpResponse[DonateV1AdminGetPlayerBalanceResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/donate/players/{encode_path_param(player_id)}/balance",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1AdminGetPlayerBalanceResponse,
                    parse_obj_as(
                        type_=DonateV1AdminGetPlayerBalanceResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def addcoins(
        self,
        player_id_path_param: str,
        *,
        player_id: typing.Optional[str] = OMIT,
        player_name: typing.Optional[str] = OMIT,
        amount: typing.Optional[DonateServiceAddCoinsRequestAmount] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DonateV1AddCoinsResponse]:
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
        AsyncHttpResponse[DonateV1AddCoinsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/donate/players/{encode_path_param(player_id_path_param)}/coins:add",
            method="POST",
            json={
                "player_id": player_id,
                "player_name": player_name,
                "amount": convert_and_respect_annotation_metadata(
                    object_=amount, annotation=DonateServiceAddCoinsRequestAmount, direction="write"
                ),
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1AddCoinsResponse,
                    parse_obj_as(
                        type_=DonateV1AddCoinsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def deductcoins(
        self,
        player_id_path_param: str,
        *,
        player_id: typing.Optional[str] = OMIT,
        amount: typing.Optional[DonateServiceDeductCoinsRequestAmount] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DonateV1DeductCoinsResponse]:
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
        AsyncHttpResponse[DonateV1DeductCoinsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/donate/players/{encode_path_param(player_id_path_param)}/coins:deduct",
            method="POST",
            json={
                "player_id": player_id,
                "amount": convert_and_respect_annotation_metadata(
                    object_=amount, annotation=DonateServiceDeductCoinsRequestAmount, direction="write"
                ),
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1DeductCoinsResponse,
                    parse_obj_as(
                        type_=DonateV1DeductCoinsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def adminlistpurchases(
        self, player_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DonateV1AdminListPurchasesResponse]:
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
        AsyncHttpResponse[DonateV1AdminListPurchasesResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/donate/players/{encode_path_param(player_id)}/purchases",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1AdminListPurchasesResponse,
                    parse_obj_as(
                        type_=DonateV1AdminListPurchasesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def listtransactions(
        self, player_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DonateV1ListTransactionsResponse]:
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
        AsyncHttpResponse[DonateV1ListTransactionsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/donate/players/{encode_path_param(player_id)}/transactions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1ListTransactionsResponse,
                    parse_obj_as(
                        type_=DonateV1ListTransactionsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def adminlistallpurchases(
        self,
        *,
        limit: typing.Optional[DonateServiceAdminListAllPurchasesRequestLimit] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DonateV1AdminListAllPurchasesResponse]:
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
        AsyncHttpResponse[DonateV1AdminListAllPurchasesResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/donate/purchases",
            method="GET",
            params={
                "limit": limit,
                "page_token": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1AdminListAllPurchasesResponse,
                    parse_obj_as(
                        type_=DonateV1AdminListAllPurchasesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def adminlistpendingpurchases(
        self,
        *,
        limit: typing.Optional[DonateServiceAdminListPendingPurchasesRequestLimit] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DonateV1AdminListPendingPurchasesResponse]:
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
        AsyncHttpResponse[DonateV1AdminListPendingPurchasesResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/donate/purchases/pending",
            method="GET",
            params={
                "limit": limit,
                "page_token": page_token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1AdminListPendingPurchasesResponse,
                    parse_obj_as(
                        type_=DonateV1AdminListPendingPurchasesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def markpurchaseissued(
        self,
        purchase_id_path_param: str,
        *,
        purchase_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DonateV1MarkPurchaseIssuedResponse]:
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
        AsyncHttpResponse[DonateV1MarkPurchaseIssuedResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/donate/purchases/{encode_path_param(purchase_id_path_param)}:mark-issued",
            method="POST",
            json={
                "purchase_id": purchase_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1MarkPurchaseIssuedResponse,
                    parse_obj_as(
                        type_=DonateV1MarkPurchaseIssuedResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def refund(
        self,
        purchase_id_path_param: str,
        *,
        purchase_id: typing.Optional[str] = OMIT,
        reason: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DonateV1RefundResponse]:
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
        AsyncHttpResponse[DonateV1RefundResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/donate/purchases/{encode_path_param(purchase_id_path_param)}:refund",
            method="POST",
            json={
                "purchase_id": purchase_id,
                "reason": reason,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1RefundResponse,
                    parse_obj_as(
                        type_=DonateV1RefundResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def listshopitems(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DonateV1ListShopItemsResponse]:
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
        AsyncHttpResponse[DonateV1ListShopItemsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/donate/shop/items",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1ListShopItemsResponse,
                    parse_obj_as(
                        type_=DonateV1ListShopItemsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[DonateV1CreateShopItemResponse]:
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
        AsyncHttpResponse[DonateV1CreateShopItemResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/donate/shop/items",
            method="POST",
            json={
                "name": name,
                "description": description,
                "image_url": image_url,
                "price": convert_and_respect_annotation_metadata(
                    object_=price, annotation=DonateV1CreateShopItemRequestPrice, direction="write"
                ),
                "code": code,
                "item_type": item_type,
                "entries": convert_and_respect_annotation_metadata(
                    object_=entries, annotation=typing.Sequence[DonateV1KitEntry], direction="write"
                ),
                "has_discount": has_discount,
                "discount_percent": discount_percent,
                "privileges": convert_and_respect_annotation_metadata(
                    object_=privileges, annotation=typing.Sequence[DonateV1Privilege], direction="write"
                ),
                "discount_starts_at": discount_starts_at,
                "discount_ends_at": discount_ends_at,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1CreateShopItemResponse,
                    parse_obj_as(
                        type_=DonateV1CreateShopItemResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[DonateV1UpdateShopItemResponse]:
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
        AsyncHttpResponse[DonateV1UpdateShopItemResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/donate/shop/items/{encode_path_param(id)}",
            method="PUT",
            json={
                "name": name,
                "description": description,
                "image_url": image_url,
                "price": convert_and_respect_annotation_metadata(
                    object_=price, annotation=DonateServiceUpdateShopItemRequestPrice, direction="write"
                ),
                "is_available": is_available,
                "code": code,
                "item_type": item_type,
                "entries": convert_and_respect_annotation_metadata(
                    object_=entries, annotation=typing.Sequence[DonateV1KitEntry], direction="write"
                ),
                "has_discount": has_discount,
                "discount_percent": discount_percent,
                "privileges": convert_and_respect_annotation_metadata(
                    object_=privileges, annotation=typing.Sequence[DonateV1Privilege], direction="write"
                ),
                "discount_starts_at": discount_starts_at,
                "discount_ends_at": discount_ends_at,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1UpdateShopItemResponse,
                    parse_obj_as(
                        type_=DonateV1UpdateShopItemResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def deleteshopitem(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DonateV1DeleteShopItemResponse]:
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
        AsyncHttpResponse[DonateV1DeleteShopItemResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/donate/shop/items/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1DeleteShopItemResponse,
                    parse_obj_as(
                        type_=DonateV1DeleteShopItemResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def buyitem(
        self,
        item_id_path_param: str,
        *,
        item_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DonateV1BuyItemResponse]:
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
        AsyncHttpResponse[DonateV1BuyItemResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/donate/shop/items/{encode_path_param(item_id_path_param)}:buy",
            method="POST",
            json={
                "item_id": item_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1BuyItemResponse,
                    parse_obj_as(
                        type_=DonateV1BuyItemResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def listwallets(
        self,
        *,
        page_token: typing.Optional[str] = None,
        limit: typing.Optional[DonateServiceListWalletsRequestLimit] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DonateV1ListWalletsResponse]:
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
        AsyncHttpResponse[DonateV1ListWalletsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/donate/wallets",
            method="GET",
            params={
                "page_token": page_token,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DonateV1ListWalletsResponse,
                    parse_obj_as(
                        type_=DonateV1ListWalletsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
