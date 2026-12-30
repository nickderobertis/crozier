

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.category import Category
from ..types.listings_vm import ListingsVm
from ..types.public_status import PublicStatus
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawListingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def postlistings(
        self,
        *,
        search: typing.Optional[str] = OMIT,
        category: typing.Optional[Category] = OMIT,
        public_status: typing.Optional[PublicStatus] = OMIT,
        delivery_method: typing.Optional[str] = OMIT,
        min_price: typing.Optional[float] = OMIT,
        max_price: typing.Optional[float] = OMIT,
        min_date: typing.Optional[dt.datetime] = OMIT,
        max_date: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListingsVm]:
        """
        Parameters
        ----------
        search : typing.Optional[str]

        category : typing.Optional[Category]

        public_status : typing.Optional[PublicStatus]

        delivery_method : typing.Optional[str]

        min_price : typing.Optional[float]

        max_price : typing.Optional[float]

        min_date : typing.Optional[dt.datetime]

        max_date : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListingsVm]

        """
        _response = self._client_wrapper.httpx_client.request(
            "api/Listings",
            method="POST",
            json={
                "search": search,
                "category": category,
                "publicStatus": public_status,
                "deliveryMethod": delivery_method,
                "minPrice": min_price,
                "maxPrice": max_price,
                "minDate": min_date,
                "maxDate": max_date,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListingsVm,
                    parse_obj_as(
                        type_=ListingsVm,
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


class AsyncRawListingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def postlistings(
        self,
        *,
        search: typing.Optional[str] = OMIT,
        category: typing.Optional[Category] = OMIT,
        public_status: typing.Optional[PublicStatus] = OMIT,
        delivery_method: typing.Optional[str] = OMIT,
        min_price: typing.Optional[float] = OMIT,
        max_price: typing.Optional[float] = OMIT,
        min_date: typing.Optional[dt.datetime] = OMIT,
        max_date: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListingsVm]:
        """
        Parameters
        ----------
        search : typing.Optional[str]

        category : typing.Optional[Category]

        public_status : typing.Optional[PublicStatus]

        delivery_method : typing.Optional[str]

        min_price : typing.Optional[float]

        max_price : typing.Optional[float]

        min_date : typing.Optional[dt.datetime]

        max_date : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListingsVm]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/Listings",
            method="POST",
            json={
                "search": search,
                "category": category,
                "publicStatus": public_status,
                "deliveryMethod": delivery_method,
                "minPrice": min_price,
                "maxPrice": max_price,
                "minDate": min_date,
                "maxDate": max_date,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListingsVm,
                    parse_obj_as(
                        type_=ListingsVm,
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
