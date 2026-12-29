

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
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error400 import Error400
from ..types.error403 import Error403
from ..types.error500 import Error500
from ..types.transaction_filter_date_time import TransactionFilterDateTime
from ..types.transactions_response import TransactionsResponse
from ..types.unauthorized_error_body import UnauthorizedErrorBody
from pydantic import ValidationError


class RawTransactionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def find_transactions_by_account_id(
        self,
        account_id: str,
        *,
        page: int,
        page_size: int,
        from_booking_date_time: typing.Optional[TransactionFilterDateTime] = None,
        to_booking_date_time: typing.Optional[TransactionFilterDateTime] = None,
        o3fx_transactions: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TransactionsResponse]:
        """
        Return all transactions for the account, filtered on date range parameters as required.

        Parameters
        ----------
        account_id : str
            Id of the account to be queried

        page : int
            Page of results to request (standard pagination)

        page_size : int
            Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.

        from_booking_date_time : typing.Optional[TransactionFilterDateTime]
            If specified, the API should only return transactions which have a `bookingDateTime` that occurs on or after the specified date-time.

        to_booking_date_time : typing.Optional[TransactionFilterDateTime]
            If specified, the API should only return transactions which have a `bookingDateTime` that occurs on or before the specified date-time.

        o3fx_transactions : typing.Optional[bool]
            Indicates that only FX-related transactions should be returned, based on permissions set in the related consent

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TransactionsResponse]
            successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"accounts/{encode_path_param(account_id)}/transactions",
            method="GET",
            params={
                "fromBookingDateTime": convert_and_respect_annotation_metadata(
                    object_=from_booking_date_time, annotation=TransactionFilterDateTime, direction="write"
                ),
                "toBookingDateTime": convert_and_respect_annotation_metadata(
                    object_=to_booking_date_time, annotation=TransactionFilterDateTime, direction="write"
                ),
                "page": page,
                "page-size": page_size,
            },
            headers={
                "o3-fx-transactions": str(o3fx_transactions) if o3fx_transactions is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TransactionsResponse,
                    parse_obj_as(
                        type_=TransactionsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error400,
                        parse_obj_as(
                            type_=Error400,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error403,
                        parse_obj_as(
                            type_=Error403,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error500,
                        parse_obj_as(
                            type_=Error500,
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


class AsyncRawTransactionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def find_transactions_by_account_id(
        self,
        account_id: str,
        *,
        page: int,
        page_size: int,
        from_booking_date_time: typing.Optional[TransactionFilterDateTime] = None,
        to_booking_date_time: typing.Optional[TransactionFilterDateTime] = None,
        o3fx_transactions: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TransactionsResponse]:
        """
        Return all transactions for the account, filtered on date range parameters as required.

        Parameters
        ----------
        account_id : str
            Id of the account to be queried

        page : int
            Page of results to request (standard pagination)

        page_size : int
            Page size to request. Default is 100 to comply with the Operating Guidelines for the Open Finance Framework.

        from_booking_date_time : typing.Optional[TransactionFilterDateTime]
            If specified, the API should only return transactions which have a `bookingDateTime` that occurs on or after the specified date-time.

        to_booking_date_time : typing.Optional[TransactionFilterDateTime]
            If specified, the API should only return transactions which have a `bookingDateTime` that occurs on or before the specified date-time.

        o3fx_transactions : typing.Optional[bool]
            Indicates that only FX-related transactions should be returned, based on permissions set in the related consent

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TransactionsResponse]
            successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"accounts/{encode_path_param(account_id)}/transactions",
            method="GET",
            params={
                "fromBookingDateTime": convert_and_respect_annotation_metadata(
                    object_=from_booking_date_time, annotation=TransactionFilterDateTime, direction="write"
                ),
                "toBookingDateTime": convert_and_respect_annotation_metadata(
                    object_=to_booking_date_time, annotation=TransactionFilterDateTime, direction="write"
                ),
                "page": page,
                "page-size": page_size,
            },
            headers={
                "o3-fx-transactions": str(o3fx_transactions) if o3fx_transactions is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TransactionsResponse,
                    parse_obj_as(
                        type_=TransactionsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error400,
                        parse_obj_as(
                            type_=Error400,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error403,
                        parse_obj_as(
                            type_=Error403,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error500,
                        parse_obj_as(
                            type_=Error500,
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
