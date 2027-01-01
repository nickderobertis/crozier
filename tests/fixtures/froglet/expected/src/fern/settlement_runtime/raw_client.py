

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from .types.get_runtime_deal_payment_intent_response import GetRuntimeDealPaymentIntentResponse
from .types.get_runtime_wallet_balance_response import GetRuntimeWalletBalanceResponse
from .types.runtime_accept_deal_response import RuntimeAcceptDealResponse
from .types.runtime_mock_pay_deal_response import RuntimeMockPayDealResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSettlementRuntimeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_runtime_wallet_balance(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetRuntimeWalletBalanceResponse]:
        """
        Returns the current Lightning wallet balance and payment-backend status. `balance_known` will be `false` if the backend cannot report a balance (e.g. in mock mode or when the LND connection is down).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetRuntimeWalletBalanceResponse]
            Wallet balance snapshot.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/runtime/wallet/balance",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetRuntimeWalletBalanceResponse,
                    parse_obj_as(
                        type_=GetRuntimeWalletBalanceResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_runtime_deal_payment_intent(
        self, deal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetRuntimeDealPaymentIntentResponse]:
        """
        Returns the current `LightningWalletIntent` for an outbound deal. Call this to obtain invoice details, check payment state, and determine whether the preimage can be released. Poll this endpoint as invoices are paid to observe state transitions.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetRuntimeDealPaymentIntentResponse]
            Payment intent.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/runtime/deals/{encode_path_param(deal_id)}/payment-intent",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetRuntimeDealPaymentIntentResponse,
                    parse_obj_as(
                        type_=GetRuntimeDealPaymentIntentResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_mock_pay_deal(
        self,
        deal_id: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RuntimeMockPayDealResponse]:
        """
        Simulates Lightning payment for an outbound deal on the runtime side. Only functional in `mock_hold_invoice` mode. Triggers the provider's mock-pay endpoint and returns the updated deal and payment intent.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RuntimeMockPayDealResponse]
            Updated deal record and payment intent.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/runtime/deals/{encode_path_param(deal_id)}/mock-pay",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RuntimeMockPayDealResponse,
                    parse_obj_as(
                        type_=RuntimeMockPayDealResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def runtime_accept_deal(
        self,
        deal_id: str,
        *,
        expected_result_hash: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RuntimeAcceptDealResponse]:
        """
        Releases the success preimage to the provider, finalizing the Lightning success-fee settlement. Call this after verifying the deal result to your satisfaction. Optionally supply `expected_result_hash` as an additional safety check.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        expected_result_hash : typing.Optional[str]
            Optional SHA-256 hash of the expected result. If supplied, the runtime verifies the actual result hash matches before releasing the preimage.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RuntimeAcceptDealResponse]
            Deal accepted; preimage released.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/runtime/deals/{encode_path_param(deal_id)}/accept",
            method="POST",
            json={
                "expected_result_hash": expected_result_hash,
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
                    RuntimeAcceptDealResponse,
                    parse_obj_as(
                        type_=RuntimeAcceptDealResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawSettlementRuntimeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_runtime_wallet_balance(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetRuntimeWalletBalanceResponse]:
        """
        Returns the current Lightning wallet balance and payment-backend status. `balance_known` will be `false` if the backend cannot report a balance (e.g. in mock mode or when the LND connection is down).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetRuntimeWalletBalanceResponse]
            Wallet balance snapshot.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/runtime/wallet/balance",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetRuntimeWalletBalanceResponse,
                    parse_obj_as(
                        type_=GetRuntimeWalletBalanceResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_runtime_deal_payment_intent(
        self, deal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetRuntimeDealPaymentIntentResponse]:
        """
        Returns the current `LightningWalletIntent` for an outbound deal. Call this to obtain invoice details, check payment state, and determine whether the preimage can be released. Poll this endpoint as invoices are paid to observe state transitions.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetRuntimeDealPaymentIntentResponse]
            Payment intent.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/runtime/deals/{encode_path_param(deal_id)}/payment-intent",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetRuntimeDealPaymentIntentResponse,
                    parse_obj_as(
                        type_=GetRuntimeDealPaymentIntentResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_mock_pay_deal(
        self,
        deal_id: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RuntimeMockPayDealResponse]:
        """
        Simulates Lightning payment for an outbound deal on the runtime side. Only functional in `mock_hold_invoice` mode. Triggers the provider's mock-pay endpoint and returns the updated deal and payment intent.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RuntimeMockPayDealResponse]
            Updated deal record and payment intent.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/runtime/deals/{encode_path_param(deal_id)}/mock-pay",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RuntimeMockPayDealResponse,
                    parse_obj_as(
                        type_=RuntimeMockPayDealResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def runtime_accept_deal(
        self,
        deal_id: str,
        *,
        expected_result_hash: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RuntimeAcceptDealResponse]:
        """
        Releases the success preimage to the provider, finalizing the Lightning success-fee settlement. Call this after verifying the deal result to your satisfaction. Optionally supply `expected_result_hash` as an additional safety check.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        expected_result_hash : typing.Optional[str]
            Optional SHA-256 hash of the expected result. If supplied, the runtime verifies the actual result hash matches before releasing the preimage.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RuntimeAcceptDealResponse]
            Deal accepted; preimage released.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/runtime/deals/{encode_path_param(deal_id)}/accept",
            method="POST",
            json={
                "expected_result_hash": expected_result_hash,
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
                    RuntimeAcceptDealResponse,
                    parse_obj_as(
                        type_=RuntimeAcceptDealResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
