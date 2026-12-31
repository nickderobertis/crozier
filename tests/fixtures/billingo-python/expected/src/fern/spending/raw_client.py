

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
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.payment_required_error import PaymentRequiredError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.category import Category
from ..types.client_error_response import ClientErrorResponse
from ..types.currency import Currency
from ..types.date_type import DateType
from ..types.payment_method import PaymentMethod
from ..types.payment_status_spending import PaymentStatusSpending
from ..types.server_error_response import ServerErrorResponse
from ..types.source import Source
from ..types.spending import Spending
from ..types.spending_list import SpendingList
from ..types.spending_payment_method import SpendingPaymentMethod
from ..types.subscription_error_response import SubscriptionErrorResponse
from ..types.too_many_requests_response import TooManyRequestsResponse
from ..types.validation_error_response import ValidationErrorResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSpendingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def spending_list(
        self,
        *,
        q: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        spending_date: typing.Optional[DateType] = None,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        payment_status: typing.Optional[PaymentStatusSpending] = None,
        spending_type: typing.Optional[Source] = None,
        categories: typing.Optional[Category] = None,
        currencies: typing.Optional[Currency] = None,
        payment_methods: typing.Optional[PaymentMethod] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SpendingList]:
        """
        Returns a list of your spending items, ordered by the due date.

        Parameters
        ----------
        q : typing.Optional[str]

        page : typing.Optional[int]

        per_page : typing.Optional[int]

        spending_date : typing.Optional[DateType]

        start_date : typing.Optional[str]

        end_date : typing.Optional[str]

        payment_status : typing.Optional[PaymentStatusSpending]

        spending_type : typing.Optional[Source]

        categories : typing.Optional[Category]

        currencies : typing.Optional[Currency]

        payment_methods : typing.Optional[PaymentMethod]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SpendingList]
            Success response
        """
        _response = self._client_wrapper.httpx_client.request(
            "spendings",
            method="GET",
            params={
                "q": q,
                "page": page,
                "per_page": per_page,
                "spending_date": spending_date,
                "start_date": start_date,
                "end_date": end_date,
                "payment_status": payment_status,
                "spending_type": spending_type,
                "categories": categories,
                "currencies": currencies,
                "payment_methods": payment_methods,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SpendingList,
                    parse_obj_as(
                        type_=SpendingList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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

    def spending_save(
        self,
        *,
        currency: Currency,
        total_gross: float,
        total_gross_huf: float,
        total_vat_amount: float,
        total_vat_amount_huf: float,
        fulfillment_date: dt.date,
        category: Category,
        payment_method: SpendingPaymentMethod,
        conversion_rate: typing.Optional[float] = OMIT,
        paid_at: typing.Optional[dt.date] = OMIT,
        comment: typing.Optional[str] = OMIT,
        invoice_number: typing.Optional[str] = OMIT,
        invoice_date: typing.Optional[dt.date] = OMIT,
        due_date: typing.Optional[dt.date] = OMIT,
        partner_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Spending]:
        """
        Parameters
        ----------
        currency : Currency

        total_gross : float

        total_gross_huf : float

        total_vat_amount : float

        total_vat_amount_huf : float

        fulfillment_date : dt.date

        category : Category

        payment_method : SpendingPaymentMethod

        conversion_rate : typing.Optional[float]

        paid_at : typing.Optional[dt.date]

        comment : typing.Optional[str]

        invoice_number : typing.Optional[str]

        invoice_date : typing.Optional[dt.date]

        due_date : typing.Optional[dt.date]

        partner_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Spending]
            Success response.
        """
        _response = self._client_wrapper.httpx_client.request(
            "spendings",
            method="POST",
            json={
                "currency": currency,
                "conversion_rate": conversion_rate,
                "total_gross": total_gross,
                "total_gross_huf": total_gross_huf,
                "total_vat_amount": total_vat_amount,
                "total_vat_amount_huf": total_vat_amount_huf,
                "fulfillment_date": fulfillment_date,
                "paid_at": paid_at,
                "category": category,
                "comment": comment,
                "invoice_number": invoice_number,
                "invoice_date": invoice_date,
                "due_date": due_date,
                "payment_method": payment_method,
                "partner_id": partner_id,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Spending,
                    parse_obj_as(
                        type_=Spending,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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

    def spending_show(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Spending]:
        """
        Retrives the spending identified by the given ID in path.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Spending]
            Success response.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spendings/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Spending,
                    parse_obj_as(
                        type_=Spending,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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

    def spending_update(
        self,
        id: int,
        *,
        currency: Currency,
        total_gross: float,
        total_gross_huf: float,
        total_vat_amount: float,
        total_vat_amount_huf: float,
        fulfillment_date: dt.date,
        category: Category,
        payment_method: SpendingPaymentMethod,
        conversion_rate: typing.Optional[float] = OMIT,
        paid_at: typing.Optional[dt.date] = OMIT,
        comment: typing.Optional[str] = OMIT,
        invoice_number: typing.Optional[str] = OMIT,
        invoice_date: typing.Optional[dt.date] = OMIT,
        due_date: typing.Optional[dt.date] = OMIT,
        partner_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Spending]:
        """
        Updates the spending item identified by the ID given in path.

        Parameters
        ----------
        id : int

        currency : Currency

        total_gross : float

        total_gross_huf : float

        total_vat_amount : float

        total_vat_amount_huf : float

        fulfillment_date : dt.date

        category : Category

        payment_method : SpendingPaymentMethod

        conversion_rate : typing.Optional[float]

        paid_at : typing.Optional[dt.date]

        comment : typing.Optional[str]

        invoice_number : typing.Optional[str]

        invoice_date : typing.Optional[dt.date]

        due_date : typing.Optional[dt.date]

        partner_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Spending]
            Success response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spendings/{encode_path_param(id)}",
            method="PUT",
            json={
                "currency": currency,
                "conversion_rate": conversion_rate,
                "total_gross": total_gross,
                "total_gross_huf": total_gross_huf,
                "total_vat_amount": total_vat_amount,
                "total_vat_amount_huf": total_vat_amount_huf,
                "fulfillment_date": fulfillment_date,
                "paid_at": paid_at,
                "category": category,
                "comment": comment,
                "invoice_number": invoice_number,
                "invoice_date": invoice_date,
                "due_date": due_date,
                "payment_method": payment_method,
                "partner_id": partner_id,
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
                    Spending,
                    parse_obj_as(
                        type_=Spending,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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

    def spending_delete(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Deletes the spending identified by the ID given in path.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"spendings/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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


class AsyncRawSpendingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def spending_list(
        self,
        *,
        q: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        spending_date: typing.Optional[DateType] = None,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        payment_status: typing.Optional[PaymentStatusSpending] = None,
        spending_type: typing.Optional[Source] = None,
        categories: typing.Optional[Category] = None,
        currencies: typing.Optional[Currency] = None,
        payment_methods: typing.Optional[PaymentMethod] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SpendingList]:
        """
        Returns a list of your spending items, ordered by the due date.

        Parameters
        ----------
        q : typing.Optional[str]

        page : typing.Optional[int]

        per_page : typing.Optional[int]

        spending_date : typing.Optional[DateType]

        start_date : typing.Optional[str]

        end_date : typing.Optional[str]

        payment_status : typing.Optional[PaymentStatusSpending]

        spending_type : typing.Optional[Source]

        categories : typing.Optional[Category]

        currencies : typing.Optional[Currency]

        payment_methods : typing.Optional[PaymentMethod]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SpendingList]
            Success response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "spendings",
            method="GET",
            params={
                "q": q,
                "page": page,
                "per_page": per_page,
                "spending_date": spending_date,
                "start_date": start_date,
                "end_date": end_date,
                "payment_status": payment_status,
                "spending_type": spending_type,
                "categories": categories,
                "currencies": currencies,
                "payment_methods": payment_methods,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SpendingList,
                    parse_obj_as(
                        type_=SpendingList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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

    async def spending_save(
        self,
        *,
        currency: Currency,
        total_gross: float,
        total_gross_huf: float,
        total_vat_amount: float,
        total_vat_amount_huf: float,
        fulfillment_date: dt.date,
        category: Category,
        payment_method: SpendingPaymentMethod,
        conversion_rate: typing.Optional[float] = OMIT,
        paid_at: typing.Optional[dt.date] = OMIT,
        comment: typing.Optional[str] = OMIT,
        invoice_number: typing.Optional[str] = OMIT,
        invoice_date: typing.Optional[dt.date] = OMIT,
        due_date: typing.Optional[dt.date] = OMIT,
        partner_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Spending]:
        """
        Parameters
        ----------
        currency : Currency

        total_gross : float

        total_gross_huf : float

        total_vat_amount : float

        total_vat_amount_huf : float

        fulfillment_date : dt.date

        category : Category

        payment_method : SpendingPaymentMethod

        conversion_rate : typing.Optional[float]

        paid_at : typing.Optional[dt.date]

        comment : typing.Optional[str]

        invoice_number : typing.Optional[str]

        invoice_date : typing.Optional[dt.date]

        due_date : typing.Optional[dt.date]

        partner_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Spending]
            Success response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "spendings",
            method="POST",
            json={
                "currency": currency,
                "conversion_rate": conversion_rate,
                "total_gross": total_gross,
                "total_gross_huf": total_gross_huf,
                "total_vat_amount": total_vat_amount,
                "total_vat_amount_huf": total_vat_amount_huf,
                "fulfillment_date": fulfillment_date,
                "paid_at": paid_at,
                "category": category,
                "comment": comment,
                "invoice_number": invoice_number,
                "invoice_date": invoice_date,
                "due_date": due_date,
                "payment_method": payment_method,
                "partner_id": partner_id,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Spending,
                    parse_obj_as(
                        type_=Spending,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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

    async def spending_show(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Spending]:
        """
        Retrives the spending identified by the given ID in path.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Spending]
            Success response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spendings/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Spending,
                    parse_obj_as(
                        type_=Spending,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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

    async def spending_update(
        self,
        id: int,
        *,
        currency: Currency,
        total_gross: float,
        total_gross_huf: float,
        total_vat_amount: float,
        total_vat_amount_huf: float,
        fulfillment_date: dt.date,
        category: Category,
        payment_method: SpendingPaymentMethod,
        conversion_rate: typing.Optional[float] = OMIT,
        paid_at: typing.Optional[dt.date] = OMIT,
        comment: typing.Optional[str] = OMIT,
        invoice_number: typing.Optional[str] = OMIT,
        invoice_date: typing.Optional[dt.date] = OMIT,
        due_date: typing.Optional[dt.date] = OMIT,
        partner_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Spending]:
        """
        Updates the spending item identified by the ID given in path.

        Parameters
        ----------
        id : int

        currency : Currency

        total_gross : float

        total_gross_huf : float

        total_vat_amount : float

        total_vat_amount_huf : float

        fulfillment_date : dt.date

        category : Category

        payment_method : SpendingPaymentMethod

        conversion_rate : typing.Optional[float]

        paid_at : typing.Optional[dt.date]

        comment : typing.Optional[str]

        invoice_number : typing.Optional[str]

        invoice_date : typing.Optional[dt.date]

        due_date : typing.Optional[dt.date]

        partner_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Spending]
            Success response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spendings/{encode_path_param(id)}",
            method="PUT",
            json={
                "currency": currency,
                "conversion_rate": conversion_rate,
                "total_gross": total_gross,
                "total_gross_huf": total_gross_huf,
                "total_vat_amount": total_vat_amount,
                "total_vat_amount_huf": total_vat_amount_huf,
                "fulfillment_date": fulfillment_date,
                "paid_at": paid_at,
                "category": category,
                "comment": comment,
                "invoice_number": invoice_number,
                "invoice_date": invoice_date,
                "due_date": due_date,
                "payment_method": payment_method,
                "partner_id": partner_id,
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
                    Spending,
                    parse_obj_as(
                        type_=Spending,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ValidationErrorResponse,
                        parse_obj_as(
                            type_=ValidationErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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

    async def spending_delete(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Deletes the spending identified by the ID given in path.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"spendings/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 402:
                raise PaymentRequiredError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        SubscriptionErrorResponse,
                        parse_obj_as(
                            type_=SubscriptionErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ClientErrorResponse,
                        parse_obj_as(
                            type_=ClientErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsResponse,
                        parse_obj_as(
                            type_=TooManyRequestsResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ServerErrorResponse,
                        parse_obj_as(
                            type_=ServerErrorResponse,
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
