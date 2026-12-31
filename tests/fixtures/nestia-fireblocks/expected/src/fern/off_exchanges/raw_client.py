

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
from ..types.create_transaction_response import CreateTransactionResponse
from ..types.exchange_account import ExchangeAccount
from ..types.get_settlement_response import GetSettlementResponse
from ..types.settlement_response import SettlementResponse
from ..types.transaction_request import TransactionRequest
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawOffExchangesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def add_collateral(
        self,
        *,
        transaction_request: typing.Optional[TransactionRequest] = OMIT,
        is_src_collateral: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateTransactionResponse]:
        """
        add collateral, create deposit request

        Parameters
        ----------
        transaction_request : typing.Optional[TransactionRequest]

        is_src_collateral : typing.Optional[bool]
            optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateTransactionResponse]
            A transaction object
        """
        _response = self._client_wrapper.httpx_client.request(
            "off_exchange/add",
            method="POST",
            json={
                "transactionRequest": convert_and_respect_annotation_metadata(
                    object_=transaction_request, annotation=TransactionRequest, direction="write"
                ),
                "isSrcCollateral": is_src_collateral,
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
                    CreateTransactionResponse,
                    parse_obj_as(
                        type_=CreateTransactionResponse,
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

    def remove_collateral(
        self,
        *,
        transaction_request: typing.Optional[TransactionRequest] = OMIT,
        is_dst_collateral: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateTransactionResponse]:
        """
        remove collateral, create withdraw request

        Parameters
        ----------
        transaction_request : typing.Optional[TransactionRequest]

        is_dst_collateral : typing.Optional[bool]
            optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateTransactionResponse]
            A transaction object
        """
        _response = self._client_wrapper.httpx_client.request(
            "off_exchange/remove",
            method="POST",
            json={
                "transactionRequest": convert_and_respect_annotation_metadata(
                    object_=transaction_request, annotation=TransactionRequest, direction="write"
                ),
                "isDstCollateral": is_dst_collateral,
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
                    CreateTransactionResponse,
                    parse_obj_as(
                        type_=CreateTransactionResponse,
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

    def create_settlement_for_a_trader(
        self,
        *,
        main_exchange_account_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SettlementResponse]:
        """
        create settlement for a trader

        Parameters
        ----------
        main_exchange_account_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SettlementResponse]
            A settlement object
        """
        _response = self._client_wrapper.httpx_client.request(
            "off_exchange/settlements/trader",
            method="POST",
            json={
                "mainExchangeAccountId": main_exchange_account_id,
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
                    SettlementResponse,
                    parse_obj_as(
                        type_=SettlementResponse,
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

    def get_settlements_transactions_from_exchange(
        self, *, main_exchange_account_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetSettlementResponse]:
        """
        get settlements transactions from exchange

        Parameters
        ----------
        main_exchange_account_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetSettlementResponse]
            A settlement transactions
        """
        _response = self._client_wrapper.httpx_client.request(
            "off_exchange/settlements/transactions",
            method="GET",
            params={
                "mainExchangeAccountId": main_exchange_account_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSettlementResponse,
                    parse_obj_as(
                        type_=GetSettlementResponse,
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

    def find_a_specific_collateral_exchange_account(
        self, main_exchange_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ExchangeAccount]:
        """
        Returns a collateral account by mainExchangeAccountId.

        Parameters
        ----------
        main_exchange_account_id : str
            The id of the main exchange account for which the requested collateral account is associated with

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExchangeAccount]
            An ExchangeAccount object
        """
        _response = self._client_wrapper.httpx_client.request(
            f"off_exchange/collateral_accounts/{encode_path_param(main_exchange_account_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExchangeAccount,
                    parse_obj_as(
                        type_=ExchangeAccount,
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


class AsyncRawOffExchangesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def add_collateral(
        self,
        *,
        transaction_request: typing.Optional[TransactionRequest] = OMIT,
        is_src_collateral: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateTransactionResponse]:
        """
        add collateral, create deposit request

        Parameters
        ----------
        transaction_request : typing.Optional[TransactionRequest]

        is_src_collateral : typing.Optional[bool]
            optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateTransactionResponse]
            A transaction object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "off_exchange/add",
            method="POST",
            json={
                "transactionRequest": convert_and_respect_annotation_metadata(
                    object_=transaction_request, annotation=TransactionRequest, direction="write"
                ),
                "isSrcCollateral": is_src_collateral,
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
                    CreateTransactionResponse,
                    parse_obj_as(
                        type_=CreateTransactionResponse,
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

    async def remove_collateral(
        self,
        *,
        transaction_request: typing.Optional[TransactionRequest] = OMIT,
        is_dst_collateral: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateTransactionResponse]:
        """
        remove collateral, create withdraw request

        Parameters
        ----------
        transaction_request : typing.Optional[TransactionRequest]

        is_dst_collateral : typing.Optional[bool]
            optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateTransactionResponse]
            A transaction object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "off_exchange/remove",
            method="POST",
            json={
                "transactionRequest": convert_and_respect_annotation_metadata(
                    object_=transaction_request, annotation=TransactionRequest, direction="write"
                ),
                "isDstCollateral": is_dst_collateral,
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
                    CreateTransactionResponse,
                    parse_obj_as(
                        type_=CreateTransactionResponse,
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

    async def create_settlement_for_a_trader(
        self,
        *,
        main_exchange_account_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SettlementResponse]:
        """
        create settlement for a trader

        Parameters
        ----------
        main_exchange_account_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SettlementResponse]
            A settlement object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "off_exchange/settlements/trader",
            method="POST",
            json={
                "mainExchangeAccountId": main_exchange_account_id,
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
                    SettlementResponse,
                    parse_obj_as(
                        type_=SettlementResponse,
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

    async def get_settlements_transactions_from_exchange(
        self, *, main_exchange_account_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetSettlementResponse]:
        """
        get settlements transactions from exchange

        Parameters
        ----------
        main_exchange_account_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetSettlementResponse]
            A settlement transactions
        """
        _response = await self._client_wrapper.httpx_client.request(
            "off_exchange/settlements/transactions",
            method="GET",
            params={
                "mainExchangeAccountId": main_exchange_account_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSettlementResponse,
                    parse_obj_as(
                        type_=GetSettlementResponse,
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

    async def find_a_specific_collateral_exchange_account(
        self, main_exchange_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ExchangeAccount]:
        """
        Returns a collateral account by mainExchangeAccountId.

        Parameters
        ----------
        main_exchange_account_id : str
            The id of the main exchange account for which the requested collateral account is associated with

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExchangeAccount]
            An ExchangeAccount object
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"off_exchange/collateral_accounts/{encode_path_param(main_exchange_account_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExchangeAccount,
                    parse_obj_as(
                        type_=ExchangeAccount,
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
