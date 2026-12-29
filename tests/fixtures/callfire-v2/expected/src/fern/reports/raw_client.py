

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error_response import ErrorResponse
from ..types.page_delivery_report import PageDeliveryReport
from .types.get_delivery_reports_request_delivery_category import GetDeliveryReportsRequestDeliveryCategory
from .types.get_delivery_reports_request_delivery_state import GetDeliveryReportsRequestDeliveryState
from pydantic import ValidationError


class RawReportsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_delivery_reports(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        campaign_id: typing.Optional[int] = None,
        from_number: typing.Optional[str] = None,
        to_number: typing.Optional[str] = None,
        delivery_category: typing.Optional[GetDeliveryReportsRequestDeliveryCategory] = None,
        delivery_state: typing.Optional[GetDeliveryReportsRequestDeliveryState] = None,
        carrier: typing.Optional[str] = None,
        message_text: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PageDeliveryReport]:
        """
        Get delivery reports

        Parameters
        ----------
        start_date : typing.Optional[str]
            ~

        end_date : typing.Optional[str]
            ~

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        campaign_id : typing.Optional[int]
            ~

        from_number : typing.Optional[str]
            ~

        to_number : typing.Optional[str]
            ~

        delivery_category : typing.Optional[GetDeliveryReportsRequestDeliveryCategory]
            ~

        delivery_state : typing.Optional[GetDeliveryReportsRequestDeliveryState]
            ~

        carrier : typing.Optional[str]
            ~

        message_text : typing.Optional[str]
            ~

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PageDeliveryReport]
            successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            "reports/delivery",
            method="GET",
            params={
                "startDate": start_date,
                "endDate": end_date,
                "limit": limit,
                "offset": offset,
                "campaignId": campaign_id,
                "fromNumber": from_number,
                "toNumber": to_number,
                "deliveryCategory": delivery_category,
                "deliveryState": delivery_state,
                "carrier": carrier,
                "messageText": message_text,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PageDeliveryReport,
                    parse_obj_as(
                        type_=PageDeliveryReport,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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


class AsyncRawReportsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_delivery_reports(
        self,
        *,
        start_date: typing.Optional[str] = None,
        end_date: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        campaign_id: typing.Optional[int] = None,
        from_number: typing.Optional[str] = None,
        to_number: typing.Optional[str] = None,
        delivery_category: typing.Optional[GetDeliveryReportsRequestDeliveryCategory] = None,
        delivery_state: typing.Optional[GetDeliveryReportsRequestDeliveryState] = None,
        carrier: typing.Optional[str] = None,
        message_text: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PageDeliveryReport]:
        """
        Get delivery reports

        Parameters
        ----------
        start_date : typing.Optional[str]
            ~

        end_date : typing.Optional[str]
            ~

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        campaign_id : typing.Optional[int]
            ~

        from_number : typing.Optional[str]
            ~

        to_number : typing.Optional[str]
            ~

        delivery_category : typing.Optional[GetDeliveryReportsRequestDeliveryCategory]
            ~

        delivery_state : typing.Optional[GetDeliveryReportsRequestDeliveryState]
            ~

        carrier : typing.Optional[str]
            ~

        message_text : typing.Optional[str]
            ~

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PageDeliveryReport]
            successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            "reports/delivery",
            method="GET",
            params={
                "startDate": start_date,
                "endDate": end_date,
                "limit": limit,
                "offset": offset,
                "campaignId": campaign_id,
                "fromNumber": from_number,
                "toNumber": to_number,
                "deliveryCategory": delivery_category,
                "deliveryState": delivery_state,
                "carrier": carrier,
                "messageText": message_text,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PageDeliveryReport,
                    parse_obj_as(
                        type_=PageDeliveryReport,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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
