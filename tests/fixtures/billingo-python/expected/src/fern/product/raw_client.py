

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
from ..types.client_error_response import ClientErrorResponse
from ..types.currency import Currency
from ..types.entitlement import Entitlement
from ..types.product import Product
from ..types.product_list import ProductList
from ..types.server_error_response import ServerErrorResponse
from ..types.subscription_error_response import SubscriptionErrorResponse
from ..types.too_many_requests_response import TooManyRequestsResponse
from ..types.validation_error_response import ValidationErrorResponse
from ..types.vat import Vat
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawProductClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_product(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        query: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ProductList]:
        """
        Returns a list of your products. The partners are returned sorted by creation date, with the most recent partners appearing first.

        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        query : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProductList]
            Success response
        """
        _response = self._client_wrapper.httpx_client.request(
            "products",
            method="GET",
            params={
                "page": page,
                "per_page": per_page,
                "query": query,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProductList,
                    parse_obj_as(
                        type_=ProductList,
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

    def create_product(
        self,
        *,
        name: str,
        currency: Currency,
        vat: Vat,
        unit: str,
        id: typing.Optional[int] = OMIT,
        comment: typing.Optional[str] = OMIT,
        net_unit_price: typing.Optional[float] = OMIT,
        general_ledger_number: typing.Optional[str] = OMIT,
        general_ledger_taxcode: typing.Optional[str] = OMIT,
        entitlement: typing.Optional[Entitlement] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Product]:
        """
        Create a new product. Returns a product object if the create is succeded.

        Parameters
        ----------
        name : str

        currency : Currency

        vat : Vat

        unit : str

        id : typing.Optional[int]

        comment : typing.Optional[str]

        net_unit_price : typing.Optional[float]

        general_ledger_number : typing.Optional[str]

        general_ledger_taxcode : typing.Optional[str]

        entitlement : typing.Optional[Entitlement]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Product]
            Product created successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "products",
            method="POST",
            json={
                "id": id,
                "name": name,
                "comment": comment,
                "currency": currency,
                "vat": vat,
                "net_unit_price": net_unit_price,
                "unit": unit,
                "general_ledger_number": general_ledger_number,
                "general_ledger_taxcode": general_ledger_taxcode,
                "entitlement": entitlement,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Product,
                    parse_obj_as(
                        type_=Product,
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

    def get_product(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[Product]:
        """
        Retrieves the details of an existing product.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Product]
            Success response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"products/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Product,
                    parse_obj_as(
                        type_=Product,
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

    def update_product(
        self,
        id_: int,
        *,
        name: str,
        currency: Currency,
        vat: Vat,
        unit: str,
        id: typing.Optional[int] = OMIT,
        comment: typing.Optional[str] = OMIT,
        net_unit_price: typing.Optional[float] = OMIT,
        general_ledger_number: typing.Optional[str] = OMIT,
        general_ledger_taxcode: typing.Optional[str] = OMIT,
        entitlement: typing.Optional[Entitlement] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Product]:
        """
        Update an existing product. Returns a product object if the update is succeded.

        Parameters
        ----------
        id_ : int

        name : str

        currency : Currency

        vat : Vat

        unit : str

        id : typing.Optional[int]

        comment : typing.Optional[str]

        net_unit_price : typing.Optional[float]

        general_ledger_number : typing.Optional[str]

        general_ledger_taxcode : typing.Optional[str]

        entitlement : typing.Optional[Entitlement]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Product]
            Product updated successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"products/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "comment": comment,
                "currency": currency,
                "vat": vat,
                "net_unit_price": net_unit_price,
                "unit": unit,
                "general_ledger_number": general_ledger_number,
                "general_ledger_taxcode": general_ledger_taxcode,
                "entitlement": entitlement,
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
                    Product,
                    parse_obj_as(
                        type_=Product,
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

    def delete_product(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Delete an existing product.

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
            f"products/{encode_path_param(id)}",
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


class AsyncRawProductClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_product(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        query: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ProductList]:
        """
        Returns a list of your products. The partners are returned sorted by creation date, with the most recent partners appearing first.

        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        query : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProductList]
            Success response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "products",
            method="GET",
            params={
                "page": page,
                "per_page": per_page,
                "query": query,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProductList,
                    parse_obj_as(
                        type_=ProductList,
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

    async def create_product(
        self,
        *,
        name: str,
        currency: Currency,
        vat: Vat,
        unit: str,
        id: typing.Optional[int] = OMIT,
        comment: typing.Optional[str] = OMIT,
        net_unit_price: typing.Optional[float] = OMIT,
        general_ledger_number: typing.Optional[str] = OMIT,
        general_ledger_taxcode: typing.Optional[str] = OMIT,
        entitlement: typing.Optional[Entitlement] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Product]:
        """
        Create a new product. Returns a product object if the create is succeded.

        Parameters
        ----------
        name : str

        currency : Currency

        vat : Vat

        unit : str

        id : typing.Optional[int]

        comment : typing.Optional[str]

        net_unit_price : typing.Optional[float]

        general_ledger_number : typing.Optional[str]

        general_ledger_taxcode : typing.Optional[str]

        entitlement : typing.Optional[Entitlement]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Product]
            Product created successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "products",
            method="POST",
            json={
                "id": id,
                "name": name,
                "comment": comment,
                "currency": currency,
                "vat": vat,
                "net_unit_price": net_unit_price,
                "unit": unit,
                "general_ledger_number": general_ledger_number,
                "general_ledger_taxcode": general_ledger_taxcode,
                "entitlement": entitlement,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Product,
                    parse_obj_as(
                        type_=Product,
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

    async def get_product(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Product]:
        """
        Retrieves the details of an existing product.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Product]
            Success response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"products/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Product,
                    parse_obj_as(
                        type_=Product,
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

    async def update_product(
        self,
        id_: int,
        *,
        name: str,
        currency: Currency,
        vat: Vat,
        unit: str,
        id: typing.Optional[int] = OMIT,
        comment: typing.Optional[str] = OMIT,
        net_unit_price: typing.Optional[float] = OMIT,
        general_ledger_number: typing.Optional[str] = OMIT,
        general_ledger_taxcode: typing.Optional[str] = OMIT,
        entitlement: typing.Optional[Entitlement] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Product]:
        """
        Update an existing product. Returns a product object if the update is succeded.

        Parameters
        ----------
        id_ : int

        name : str

        currency : Currency

        vat : Vat

        unit : str

        id : typing.Optional[int]

        comment : typing.Optional[str]

        net_unit_price : typing.Optional[float]

        general_ledger_number : typing.Optional[str]

        general_ledger_taxcode : typing.Optional[str]

        entitlement : typing.Optional[Entitlement]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Product]
            Product updated successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"products/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "comment": comment,
                "currency": currency,
                "vat": vat,
                "net_unit_price": net_unit_price,
                "unit": unit,
                "general_ledger_number": general_ledger_number,
                "general_ledger_taxcode": general_ledger_taxcode,
                "entitlement": entitlement,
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
                    Product,
                    parse_obj_as(
                        type_=Product,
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

    async def delete_product(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete an existing product.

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
            f"products/{encode_path_param(id)}",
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
