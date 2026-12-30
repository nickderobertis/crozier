

import datetime as dt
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
from ..types.error import Error
from ..types.transaction import Transaction
from ..types.transaction_transaction_type import TransactionTransactionType
from .types.get_items_id_transactions_request_status import GetItemsIdTransactionsRequestStatus
from .types.get_items_id_transactions_response import GetItemsIdTransactionsResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTransactionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_transactions_for_an_item(
        self,
        id: str,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        status: typing.Optional[GetItemsIdTransactionsRequestStatus] = None,
        start_date: typing.Optional[dt.date] = None,
        end_date: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetItemsIdTransactionsResponse]:
        """
        Get all transactions for the specified item

        Parameters
        ----------
        id : str
            Item ID

        page : typing.Optional[int]
            Page number

        limit : typing.Optional[int]
            Number of transactions per page

        status : typing.Optional[GetItemsIdTransactionsRequestStatus]
            Filter by status

        start_date : typing.Optional[dt.date]
            Filter by start date

        end_date : typing.Optional[dt.date]
            Filter by end date

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetItemsIdTransactionsResponse]
            Successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"items/{encode_path_param(id)}/transactions",
            method="GET",
            params={
                "page": page,
                "limit": limit,
                "status": status,
                "start_date": str(start_date) if start_date is not None else None,
                "end_date": str(end_date) if end_date is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetItemsIdTransactionsResponse,
                    parse_obj_as(
                        type_=GetItemsIdTransactionsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def create_a_new_transaction_for_an_item(
        self,
        id_: str,
        *,
        id: str,
        account_id: str,
        transaction_date: dt.date,
        transaction_type: TransactionTransactionType,
        amount: float,
        currency: str,
        created_at: dt.datetime,
        updated_at: dt.datetime,
        security_id: typing.Optional[str] = OMIT,
        settlement_date: typing.Optional[dt.date] = OMIT,
        quantity: typing.Optional[float] = OMIT,
        price: typing.Optional[float] = OMIT,
        fees: typing.Optional[float] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Transaction]:
        """
        Create a new transaction for the specified item

        Parameters
        ----------
        id_ : str
            Item ID

        id : str
            Unique identifier for the transaction

        account_id : str
            Account ID this transaction belongs to

        transaction_date : dt.date
            Transaction date

        transaction_type : TransactionTransactionType
            Transaction type

        amount : float
            Transaction amount

        currency : str
            Transaction currency

        created_at : dt.datetime
            Transaction creation timestamp

        updated_at : dt.datetime
            Transaction last updated timestamp

        security_id : typing.Optional[str]
            Security ID this transaction involves

        settlement_date : typing.Optional[dt.date]
            Settlement date

        quantity : typing.Optional[float]
            Transaction quantity

        price : typing.Optional[float]
            Transaction price

        fees : typing.Optional[float]
            Transaction fees

        metadata : typing.Optional[typing.Dict[str, str]]
            Additional transaction metadata

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Transaction]
            Transaction created successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"items/{encode_path_param(id_)}/transactions",
            method="POST",
            json={
                "id": id,
                "account_id": account_id,
                "security_id": security_id,
                "transaction_date": transaction_date,
                "settlement_date": settlement_date,
                "transaction_type": transaction_type,
                "amount": amount,
                "quantity": quantity,
                "price": price,
                "fees": fees,
                "currency": currency,
                "created_at": created_at,
                "updated_at": updated_at,
                "metadata": metadata,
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
                    Transaction,
                    parse_obj_as(
                        type_=Transaction,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_a_transaction_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Transaction]:
        """
        Get a transaction by its unique identifier

        Parameters
        ----------
        id : str
            Transaction ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Transaction]
            Successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"transactions/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Transaction,
                    parse_obj_as(
                        type_=Transaction,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def update_a_transaction(
        self,
        id_: str,
        *,
        id: str,
        account_id: str,
        transaction_date: dt.date,
        transaction_type: TransactionTransactionType,
        amount: float,
        currency: str,
        created_at: dt.datetime,
        updated_at: dt.datetime,
        security_id: typing.Optional[str] = OMIT,
        settlement_date: typing.Optional[dt.date] = OMIT,
        quantity: typing.Optional[float] = OMIT,
        price: typing.Optional[float] = OMIT,
        fees: typing.Optional[float] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Transaction]:
        """
        Update a transaction with the provided data

        Parameters
        ----------
        id_ : str
            Transaction ID

        id : str
            Unique identifier for the transaction

        account_id : str
            Account ID this transaction belongs to

        transaction_date : dt.date
            Transaction date

        transaction_type : TransactionTransactionType
            Transaction type

        amount : float
            Transaction amount

        currency : str
            Transaction currency

        created_at : dt.datetime
            Transaction creation timestamp

        updated_at : dt.datetime
            Transaction last updated timestamp

        security_id : typing.Optional[str]
            Security ID this transaction involves

        settlement_date : typing.Optional[dt.date]
            Settlement date

        quantity : typing.Optional[float]
            Transaction quantity

        price : typing.Optional[float]
            Transaction price

        fees : typing.Optional[float]
            Transaction fees

        metadata : typing.Optional[typing.Dict[str, str]]
            Additional transaction metadata

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Transaction]
            Transaction updated successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"transactions/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "account_id": account_id,
                "security_id": security_id,
                "transaction_date": transaction_date,
                "settlement_date": settlement_date,
                "transaction_type": transaction_type,
                "amount": amount,
                "quantity": quantity,
                "price": price,
                "fees": fees,
                "currency": currency,
                "created_at": created_at,
                "updated_at": updated_at,
                "metadata": metadata,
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
                    Transaction,
                    parse_obj_as(
                        type_=Transaction,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def delete_a_transaction(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete a transaction by its unique identifier

        Parameters
        ----------
        id : str
            Transaction ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"transactions/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_all_transactions_for_an_item(
        self,
        id: str,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        status: typing.Optional[GetItemsIdTransactionsRequestStatus] = None,
        start_date: typing.Optional[dt.date] = None,
        end_date: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetItemsIdTransactionsResponse]:
        """
        Get all transactions for the specified item

        Parameters
        ----------
        id : str
            Item ID

        page : typing.Optional[int]
            Page number

        limit : typing.Optional[int]
            Number of transactions per page

        status : typing.Optional[GetItemsIdTransactionsRequestStatus]
            Filter by status

        start_date : typing.Optional[dt.date]
            Filter by start date

        end_date : typing.Optional[dt.date]
            Filter by end date

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetItemsIdTransactionsResponse]
            Successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"items/{encode_path_param(id)}/transactions",
            method="GET",
            params={
                "page": page,
                "limit": limit,
                "status": status,
                "start_date": str(start_date) if start_date is not None else None,
                "end_date": str(end_date) if end_date is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetItemsIdTransactionsResponse,
                    parse_obj_as(
                        type_=GetItemsIdTransactionsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def create_a_new_transaction_for_an_item(
        self,
        id_: str,
        *,
        id: str,
        account_id: str,
        transaction_date: dt.date,
        transaction_type: TransactionTransactionType,
        amount: float,
        currency: str,
        created_at: dt.datetime,
        updated_at: dt.datetime,
        security_id: typing.Optional[str] = OMIT,
        settlement_date: typing.Optional[dt.date] = OMIT,
        quantity: typing.Optional[float] = OMIT,
        price: typing.Optional[float] = OMIT,
        fees: typing.Optional[float] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Transaction]:
        """
        Create a new transaction for the specified item

        Parameters
        ----------
        id_ : str
            Item ID

        id : str
            Unique identifier for the transaction

        account_id : str
            Account ID this transaction belongs to

        transaction_date : dt.date
            Transaction date

        transaction_type : TransactionTransactionType
            Transaction type

        amount : float
            Transaction amount

        currency : str
            Transaction currency

        created_at : dt.datetime
            Transaction creation timestamp

        updated_at : dt.datetime
            Transaction last updated timestamp

        security_id : typing.Optional[str]
            Security ID this transaction involves

        settlement_date : typing.Optional[dt.date]
            Settlement date

        quantity : typing.Optional[float]
            Transaction quantity

        price : typing.Optional[float]
            Transaction price

        fees : typing.Optional[float]
            Transaction fees

        metadata : typing.Optional[typing.Dict[str, str]]
            Additional transaction metadata

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Transaction]
            Transaction created successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"items/{encode_path_param(id_)}/transactions",
            method="POST",
            json={
                "id": id,
                "account_id": account_id,
                "security_id": security_id,
                "transaction_date": transaction_date,
                "settlement_date": settlement_date,
                "transaction_type": transaction_type,
                "amount": amount,
                "quantity": quantity,
                "price": price,
                "fees": fees,
                "currency": currency,
                "created_at": created_at,
                "updated_at": updated_at,
                "metadata": metadata,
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
                    Transaction,
                    parse_obj_as(
                        type_=Transaction,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_a_transaction_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Transaction]:
        """
        Get a transaction by its unique identifier

        Parameters
        ----------
        id : str
            Transaction ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Transaction]
            Successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"transactions/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Transaction,
                    parse_obj_as(
                        type_=Transaction,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def update_a_transaction(
        self,
        id_: str,
        *,
        id: str,
        account_id: str,
        transaction_date: dt.date,
        transaction_type: TransactionTransactionType,
        amount: float,
        currency: str,
        created_at: dt.datetime,
        updated_at: dt.datetime,
        security_id: typing.Optional[str] = OMIT,
        settlement_date: typing.Optional[dt.date] = OMIT,
        quantity: typing.Optional[float] = OMIT,
        price: typing.Optional[float] = OMIT,
        fees: typing.Optional[float] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Transaction]:
        """
        Update a transaction with the provided data

        Parameters
        ----------
        id_ : str
            Transaction ID

        id : str
            Unique identifier for the transaction

        account_id : str
            Account ID this transaction belongs to

        transaction_date : dt.date
            Transaction date

        transaction_type : TransactionTransactionType
            Transaction type

        amount : float
            Transaction amount

        currency : str
            Transaction currency

        created_at : dt.datetime
            Transaction creation timestamp

        updated_at : dt.datetime
            Transaction last updated timestamp

        security_id : typing.Optional[str]
            Security ID this transaction involves

        settlement_date : typing.Optional[dt.date]
            Settlement date

        quantity : typing.Optional[float]
            Transaction quantity

        price : typing.Optional[float]
            Transaction price

        fees : typing.Optional[float]
            Transaction fees

        metadata : typing.Optional[typing.Dict[str, str]]
            Additional transaction metadata

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Transaction]
            Transaction updated successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"transactions/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "account_id": account_id,
                "security_id": security_id,
                "transaction_date": transaction_date,
                "settlement_date": settlement_date,
                "transaction_type": transaction_type,
                "amount": amount,
                "quantity": quantity,
                "price": price,
                "fees": fees,
                "currency": currency,
                "created_at": created_at,
                "updated_at": updated_at,
                "metadata": metadata,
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
                    Transaction,
                    parse_obj_as(
                        type_=Transaction,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def delete_a_transaction(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete a transaction by its unique identifier

        Parameters
        ----------
        id : str
            Transaction ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"transactions/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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
