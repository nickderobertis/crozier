

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.not_found_error import NotFoundError
from ..types.customer_detail import CustomerDetail
from ..types.general_error import GeneralError
from ..types.tag_id import TagId
from .types.get_customers_find_response import GetCustomersFindResponse
from .types.get_customers_id_tags_response import GetCustomersIdTagsResponse
from .types.get_customers_response import GetCustomersResponse
from .types.post_customers_id_tags_response import PostCustomersIdTagsResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCustomersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_of_customers(
        self,
        *,
        max: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetCustomersResponse]:
        """
        Generation of a list of company users.

        Parameters
        ----------
        max : typing.Optional[int]
            Limit number of results in response.

        offset : typing.Optional[int]
            Rows count to skip.

        cursor : typing.Optional[str]
            Paginate results by cursor.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetCustomersResponse]
            Customers.
        """
        _response = self._client_wrapper.httpx_client.request(
            "customers",
            method="GET",
            params={
                "max": max,
                "offset": offset,
                "cursor": cursor,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomersResponse,
                    parse_obj_as(
                        type_=GetCustomersResponse,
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

    def find_customer(
        self,
        *,
        code: typing.Optional[str] = None,
        phone: typing.Optional[str] = None,
        uid: typing.Optional[str] = None,
        exchange_code: typing.Optional[bool] = None,
        total: typing.Optional[float] = None,
        skip_loyalty_total: typing.Optional[float] = None,
        unredeemable_total: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetCustomersFindResponse]:
        """
        Search of the customer either by payment code, phone number or UID. Only one of the parameters needs to be sent: code, phone number or UID.

        Parameters
        ----------
        code : typing.Optional[str]
            Payment code.

        phone : typing.Optional[str]
            Phone number in E164 format in url encoded, for example, +79123456789 need to send as %2b79123456789.

        uid : typing.Optional[str]
            Customer UID in the UDS.

        exchange_code : typing.Optional[bool]
            Exchange existing payment promo code (if present in query) to a new long-term one.

        total : typing.Optional[float]
            Total bill amount (in currency units).

        skip_loyalty_total : typing.Optional[float]
            A part of the bill amount for which cashback is not credited and to which the discount does not apply (in currency units).

        unredeemable_total : typing.Optional[float]
            A part of total that cannot be redeemed with points.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetCustomersFindResponse]
            Customer.
        """
        _response = self._client_wrapper.httpx_client.request(
            "customers/find",
            method="GET",
            params={
                "code": code,
                "phone": phone,
                "uid": uid,
                "exchangeCode": exchange_code,
                "total": total,
                "skipLoyaltyTotal": skip_loyalty_total,
                "unredeemableTotal": unredeemable_total,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomersFindResponse,
                    parse_obj_as(
                        type_=GetCustomersFindResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GeneralError,
                        parse_obj_as(
                            type_=GeneralError,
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

    def get_customer_information(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CustomerDetail]:
        """
        Get customer information.

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomerDetail]
            Customer.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"customers/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CustomerDetail,
                    parse_obj_as(
                        type_=CustomerDetail,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GeneralError,
                        parse_obj_as(
                            type_=GeneralError,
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

    def customer_tags(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetCustomersIdTagsResponse]:
        """
        Request list of customer tags by customer ID.

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetCustomersIdTagsResponse]
            List of customer tags.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"customers/{encode_path_param(id)}/tags",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomersIdTagsResponse,
                    parse_obj_as(
                        type_=GetCustomersIdTagsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GeneralError,
                        parse_obj_as(
                            type_=GeneralError,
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

    def set_customer_tags(
        self, id: int, *, ids: typing.Sequence[TagId], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PostCustomersIdTagsResponse]:
        """
        Set customer tags with the list of company tags ids.

        Parameters
        ----------
        id : int
            Object ID.

        ids : typing.Sequence[TagId]
            List of company tags ids to be set to customer.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostCustomersIdTagsResponse]
            List of customer tags.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"customers/{encode_path_param(id)}/tags",
            method="POST",
            json={
                "ids": ids,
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
                    PostCustomersIdTagsResponse,
                    parse_obj_as(
                        type_=PostCustomersIdTagsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GeneralError,
                        parse_obj_as(
                            type_=GeneralError,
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


class AsyncRawCustomersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_of_customers(
        self,
        *,
        max: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetCustomersResponse]:
        """
        Generation of a list of company users.

        Parameters
        ----------
        max : typing.Optional[int]
            Limit number of results in response.

        offset : typing.Optional[int]
            Rows count to skip.

        cursor : typing.Optional[str]
            Paginate results by cursor.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetCustomersResponse]
            Customers.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "customers",
            method="GET",
            params={
                "max": max,
                "offset": offset,
                "cursor": cursor,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomersResponse,
                    parse_obj_as(
                        type_=GetCustomersResponse,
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

    async def find_customer(
        self,
        *,
        code: typing.Optional[str] = None,
        phone: typing.Optional[str] = None,
        uid: typing.Optional[str] = None,
        exchange_code: typing.Optional[bool] = None,
        total: typing.Optional[float] = None,
        skip_loyalty_total: typing.Optional[float] = None,
        unredeemable_total: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetCustomersFindResponse]:
        """
        Search of the customer either by payment code, phone number or UID. Only one of the parameters needs to be sent: code, phone number or UID.

        Parameters
        ----------
        code : typing.Optional[str]
            Payment code.

        phone : typing.Optional[str]
            Phone number in E164 format in url encoded, for example, +79123456789 need to send as %2b79123456789.

        uid : typing.Optional[str]
            Customer UID in the UDS.

        exchange_code : typing.Optional[bool]
            Exchange existing payment promo code (if present in query) to a new long-term one.

        total : typing.Optional[float]
            Total bill amount (in currency units).

        skip_loyalty_total : typing.Optional[float]
            A part of the bill amount for which cashback is not credited and to which the discount does not apply (in currency units).

        unredeemable_total : typing.Optional[float]
            A part of total that cannot be redeemed with points.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetCustomersFindResponse]
            Customer.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "customers/find",
            method="GET",
            params={
                "code": code,
                "phone": phone,
                "uid": uid,
                "exchangeCode": exchange_code,
                "total": total,
                "skipLoyaltyTotal": skip_loyalty_total,
                "unredeemableTotal": unredeemable_total,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomersFindResponse,
                    parse_obj_as(
                        type_=GetCustomersFindResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GeneralError,
                        parse_obj_as(
                            type_=GeneralError,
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

    async def get_customer_information(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CustomerDetail]:
        """
        Get customer information.

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomerDetail]
            Customer.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"customers/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CustomerDetail,
                    parse_obj_as(
                        type_=CustomerDetail,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GeneralError,
                        parse_obj_as(
                            type_=GeneralError,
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

    async def customer_tags(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetCustomersIdTagsResponse]:
        """
        Request list of customer tags by customer ID.

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetCustomersIdTagsResponse]
            List of customer tags.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"customers/{encode_path_param(id)}/tags",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomersIdTagsResponse,
                    parse_obj_as(
                        type_=GetCustomersIdTagsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GeneralError,
                        parse_obj_as(
                            type_=GeneralError,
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

    async def set_customer_tags(
        self, id: int, *, ids: typing.Sequence[TagId], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PostCustomersIdTagsResponse]:
        """
        Set customer tags with the list of company tags ids.

        Parameters
        ----------
        id : int
            Object ID.

        ids : typing.Sequence[TagId]
            List of company tags ids to be set to customer.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostCustomersIdTagsResponse]
            List of customer tags.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"customers/{encode_path_param(id)}/tags",
            method="POST",
            json={
                "ids": ids,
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
                    PostCustomersIdTagsResponse,
                    parse_obj_as(
                        type_=PostCustomersIdTagsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GeneralError,
                        parse_obj_as(
                            type_=GeneralError,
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
