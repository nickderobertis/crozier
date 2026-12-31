

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.exchange_account import ExchangeAccount
from ..types.exchange_asset import ExchangeAsset
from ..types.trading_account_type import TradingAccountType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawExchangeAccountsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_exchange_accounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[ExchangeAccount]]:
        """
        Returns all exchange accounts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ExchangeAccount]]
            An ExchangeAccount object
        """
        _response = self._client_wrapper.httpx_client.request(
            "exchange_accounts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ExchangeAccount],
                    parse_obj_as(
                        type_=typing.List[ExchangeAccount],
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

    def find_a_specific_exchange_account(
        self, exchange_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ExchangeAccount]:
        """
        Returns an exchange account by ID.

        Parameters
        ----------
        exchange_account_id : str
            The ID of the exchange account to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExchangeAccount]
            An ExchangeAccount object
        """
        _response = self._client_wrapper.httpx_client.request(
            f"exchange_accounts/{encode_path_param(exchange_account_id)}",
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

    def internal_tranfer_for_exchange_accounts(
        self,
        exchange_account_id: str,
        *,
        asset: typing.Optional[str] = OMIT,
        amount: typing.Optional[str] = OMIT,
        source_type: typing.Optional[TradingAccountType] = OMIT,
        dest_type: typing.Optional[TradingAccountType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Transfers funds between trading accounts under the same exchange account.

        Parameters
        ----------
        exchange_account_id : str
            The ID of the exchange account to return

        asset : typing.Optional[str]

        amount : typing.Optional[str]

        source_type : typing.Optional[TradingAccountType]

        dest_type : typing.Optional[TradingAccountType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"exchange_accounts/{encode_path_param(exchange_account_id)}/internal_transfer",
            method="POST",
            json={
                "asset": asset,
                "amount": amount,
                "sourceType": source_type,
                "destType": dest_type,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def convert_exchange_account_funds_from_the_source_asset_to_the_destination_asset_coinbase_usd_to_usdc_usdc_to_usd_and_bitso_mxn_to_usd_are_supported_conversions(
        self,
        exchange_account_id: str,
        *,
        src_asset: str,
        dest_asset: str,
        amount: float,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        exchange_account_id : str
            The ID of the exchange account. Please make sure the exchange supports conversions. To find the ID of your exchange account, use GET/exchange_accounts.

        src_asset : str
            Name of the source asset (must be in a currency that is supported for conversions in the selected exchange type that corresponds to your exchange ID)

        dest_asset : str
            Name of the destination asset (must be in a currency that is supported for conversions in the selected exchange type that corresponds to your exchange ID)

        amount : float
            The amount to transfer (in the currency of the source asset)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"exchange_accounts/{encode_path_param(exchange_account_id)}/convert",
            method="POST",
            json={
                "srcAsset": src_asset,
                "destAsset": dest_asset,
                "amount": amount,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def find_an_asset_for_an_exchange_account(
        self, exchange_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ExchangeAsset]:
        """
        Returns an asset for an exchange account.

        Parameters
        ----------
        exchange_account_id : str
            The ID of the exchange account to return

        asset_id : str
            The ID of the asset to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExchangeAsset]
            An ExchangeAccountAsset object
        """
        _response = self._client_wrapper.httpx_client.request(
            f"exchange_accounts/{encode_path_param(exchange_account_id)}/{encode_path_param(asset_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExchangeAsset,
                    parse_obj_as(
                        type_=ExchangeAsset,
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


class AsyncRawExchangeAccountsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_exchange_accounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[ExchangeAccount]]:
        """
        Returns all exchange accounts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ExchangeAccount]]
            An ExchangeAccount object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "exchange_accounts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ExchangeAccount],
                    parse_obj_as(
                        type_=typing.List[ExchangeAccount],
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

    async def find_a_specific_exchange_account(
        self, exchange_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ExchangeAccount]:
        """
        Returns an exchange account by ID.

        Parameters
        ----------
        exchange_account_id : str
            The ID of the exchange account to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExchangeAccount]
            An ExchangeAccount object
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"exchange_accounts/{encode_path_param(exchange_account_id)}",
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

    async def internal_tranfer_for_exchange_accounts(
        self,
        exchange_account_id: str,
        *,
        asset: typing.Optional[str] = OMIT,
        amount: typing.Optional[str] = OMIT,
        source_type: typing.Optional[TradingAccountType] = OMIT,
        dest_type: typing.Optional[TradingAccountType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Transfers funds between trading accounts under the same exchange account.

        Parameters
        ----------
        exchange_account_id : str
            The ID of the exchange account to return

        asset : typing.Optional[str]

        amount : typing.Optional[str]

        source_type : typing.Optional[TradingAccountType]

        dest_type : typing.Optional[TradingAccountType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"exchange_accounts/{encode_path_param(exchange_account_id)}/internal_transfer",
            method="POST",
            json={
                "asset": asset,
                "amount": amount,
                "sourceType": source_type,
                "destType": dest_type,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def convert_exchange_account_funds_from_the_source_asset_to_the_destination_asset_coinbase_usd_to_usdc_usdc_to_usd_and_bitso_mxn_to_usd_are_supported_conversions(
        self,
        exchange_account_id: str,
        *,
        src_asset: str,
        dest_asset: str,
        amount: float,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        exchange_account_id : str
            The ID of the exchange account. Please make sure the exchange supports conversions. To find the ID of your exchange account, use GET/exchange_accounts.

        src_asset : str
            Name of the source asset (must be in a currency that is supported for conversions in the selected exchange type that corresponds to your exchange ID)

        dest_asset : str
            Name of the destination asset (must be in a currency that is supported for conversions in the selected exchange type that corresponds to your exchange ID)

        amount : float
            The amount to transfer (in the currency of the source asset)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"exchange_accounts/{encode_path_param(exchange_account_id)}/convert",
            method="POST",
            json={
                "srcAsset": src_asset,
                "destAsset": dest_asset,
                "amount": amount,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def find_an_asset_for_an_exchange_account(
        self, exchange_account_id: str, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ExchangeAsset]:
        """
        Returns an asset for an exchange account.

        Parameters
        ----------
        exchange_account_id : str
            The ID of the exchange account to return

        asset_id : str
            The ID of the asset to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExchangeAsset]
            An ExchangeAccountAsset object
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"exchange_accounts/{encode_path_param(exchange_account_id)}/{encode_path_param(asset_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExchangeAsset,
                    parse_obj_as(
                        type_=ExchangeAsset,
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
