

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.gone_error import GoneError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.bad_request_error_body import BadRequestErrorBody
from ..types.conflict_error_body import ConflictErrorBody
from ..types.continent_code import ContinentCode
from ..types.country_code import CountryCode
from ..types.forbidden_error_body import ForbiddenErrorBody
from ..types.gone_error_body import GoneErrorBody
from ..types.internal_server_error_body import InternalServerErrorBody
from ..types.not_found_error_body import NotFoundErrorBody
from ..types.region_code import RegionCode
from ..types.too_many_requests_error_body import TooManyRequestsErrorBody
from ..types.unauthorized_error_body import UnauthorizedErrorBody
from ..types.unprocessable_entity_error_body import UnprocessableEntityErrorBody
from .types.list_events_request_event import ListEventsRequestEvent
from .types.list_events_request_interval import ListEventsRequestInterval
from .types.list_events_request_order import ListEventsRequestOrder
from .types.list_events_request_sort_by import ListEventsRequestSortBy
from .types.list_events_request_trigger import ListEventsRequestTrigger
from .types.list_events_response import ListEventsResponse
from pydantic import ValidationError


class RawEventsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_events(
        self,
        *,
        event: typing.Optional[ListEventsRequestEvent] = None,
        domain: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        link_id: typing.Optional[str] = None,
        external_id: typing.Optional[str] = None,
        interval: typing.Optional[ListEventsRequestInterval] = None,
        start: typing.Optional[str] = None,
        end: typing.Optional[str] = None,
        timezone: typing.Optional[str] = None,
        country: typing.Optional[CountryCode] = None,
        city: typing.Optional[str] = None,
        region: typing.Optional[RegionCode] = None,
        continent: typing.Optional[ContinentCode] = None,
        device: typing.Optional[str] = None,
        browser: typing.Optional[str] = None,
        os: typing.Optional[str] = None,
        trigger: typing.Optional[ListEventsRequestTrigger] = None,
        referer: typing.Optional[str] = None,
        referer_url: typing.Optional[str] = None,
        url: typing.Optional[str] = None,
        tag_id: typing.Optional[str] = None,
        tag_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        qr: typing.Optional[bool] = None,
        root: typing.Optional[bool] = None,
        page: typing.Optional[float] = None,
        limit: typing.Optional[float] = None,
        order: typing.Optional[ListEventsRequestOrder] = None,
        sort_by: typing.Optional[ListEventsRequestSortBy] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListEventsResponse]:
        """
        Retrieve a paginated list of events for the authenticated workspace.

        Parameters
        ----------
        event : typing.Optional[ListEventsRequestEvent]
            The type of event to retrieve analytics for. Defaults to 'clicks'.

        domain : typing.Optional[str]
            The domain to filter analytics for.

        key : typing.Optional[str]
            The short link slug.

        link_id : typing.Optional[str]
            The unique ID of the short link on Dub.

        external_id : typing.Optional[str]
            This is the ID of the link in the your database. Must be prefixed with 'ext_' when passed as a query parameter.

        interval : typing.Optional[ListEventsRequestInterval]
            The interval to retrieve events for. Takes precedence over start and end. If undefined, defaults to 24h.

        start : typing.Optional[str]
            The start date and time when to retrieve analytics from. Takes precedence over `interval`.

        end : typing.Optional[str]
            The end date and time when to retrieve analytics from. If not provided, defaults to the current date. Takes precedence over `interval`.

        timezone : typing.Optional[str]
            The IANA time zone code for aligning timeseries granularity (e.g. America/New_York). Defaults to UTC.

        country : typing.Optional[CountryCode]
            The country to retrieve analytics for.

        city : typing.Optional[str]
            The city to retrieve analytics for.

        region : typing.Optional[RegionCode]
            The ISO 3166-2 region code to retrieve analytics for.

        continent : typing.Optional[ContinentCode]
            The continent to retrieve analytics for.

        device : typing.Optional[str]
            The device to retrieve analytics for.

        browser : typing.Optional[str]
            The browser to retrieve analytics for.

        os : typing.Optional[str]
            The OS to retrieve analytics for.

        trigger : typing.Optional[ListEventsRequestTrigger]
            The trigger to retrieve analytics for. If undefined, return both QR and link clicks.

        referer : typing.Optional[str]
            The referer to retrieve analytics for.

        referer_url : typing.Optional[str]
            The full referer URL to retrieve analytics for.

        url : typing.Optional[str]
            The URL to retrieve analytics for.

        tag_id : typing.Optional[str]
            Deprecated. Use `tagIds` instead. The tag ID to retrieve analytics for.

        tag_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The tag IDs to retrieve analytics for.

        qr : typing.Optional[bool]
            Deprecated. Use the `trigger` field instead. Filter for QR code scans. If true, filter for QR codes only. If false, filter for links only. If undefined, return both.

        root : typing.Optional[bool]
            Filter for root domains. If true, filter for domains only. If false, filter for links only. If undefined, return both.

        page : typing.Optional[float]

        limit : typing.Optional[float]

        order : typing.Optional[ListEventsRequestOrder]

        sort_by : typing.Optional[ListEventsRequestSortBy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListEventsResponse]
            A list of events
        """
        _response = self._client_wrapper.httpx_client.request(
            "events",
            method="GET",
            params={
                "event": event,
                "domain": domain,
                "key": key,
                "linkId": link_id,
                "externalId": external_id,
                "interval": interval,
                "start": start,
                "end": end,
                "timezone": timezone,
                "country": country,
                "city": city,
                "region": region,
                "continent": continent,
                "device": device,
                "browser": browser,
                "os": os,
                "trigger": trigger,
                "referer": referer,
                "refererUrl": referer_url,
                "url": url,
                "tagId": tag_id,
                "tagIds": tag_ids,
                "qr": qr,
                "root": root,
                "page": page,
                "limit": limit,
                "order": order,
                "sortBy": sort_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListEventsResponse,
                    parse_obj_as(
                        type_=ListEventsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConflictErrorBody,
                        parse_obj_as(
                            type_=ConflictErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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


class AsyncRawEventsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_events(
        self,
        *,
        event: typing.Optional[ListEventsRequestEvent] = None,
        domain: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        link_id: typing.Optional[str] = None,
        external_id: typing.Optional[str] = None,
        interval: typing.Optional[ListEventsRequestInterval] = None,
        start: typing.Optional[str] = None,
        end: typing.Optional[str] = None,
        timezone: typing.Optional[str] = None,
        country: typing.Optional[CountryCode] = None,
        city: typing.Optional[str] = None,
        region: typing.Optional[RegionCode] = None,
        continent: typing.Optional[ContinentCode] = None,
        device: typing.Optional[str] = None,
        browser: typing.Optional[str] = None,
        os: typing.Optional[str] = None,
        trigger: typing.Optional[ListEventsRequestTrigger] = None,
        referer: typing.Optional[str] = None,
        referer_url: typing.Optional[str] = None,
        url: typing.Optional[str] = None,
        tag_id: typing.Optional[str] = None,
        tag_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        qr: typing.Optional[bool] = None,
        root: typing.Optional[bool] = None,
        page: typing.Optional[float] = None,
        limit: typing.Optional[float] = None,
        order: typing.Optional[ListEventsRequestOrder] = None,
        sort_by: typing.Optional[ListEventsRequestSortBy] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListEventsResponse]:
        """
        Retrieve a paginated list of events for the authenticated workspace.

        Parameters
        ----------
        event : typing.Optional[ListEventsRequestEvent]
            The type of event to retrieve analytics for. Defaults to 'clicks'.

        domain : typing.Optional[str]
            The domain to filter analytics for.

        key : typing.Optional[str]
            The short link slug.

        link_id : typing.Optional[str]
            The unique ID of the short link on Dub.

        external_id : typing.Optional[str]
            This is the ID of the link in the your database. Must be prefixed with 'ext_' when passed as a query parameter.

        interval : typing.Optional[ListEventsRequestInterval]
            The interval to retrieve events for. Takes precedence over start and end. If undefined, defaults to 24h.

        start : typing.Optional[str]
            The start date and time when to retrieve analytics from. Takes precedence over `interval`.

        end : typing.Optional[str]
            The end date and time when to retrieve analytics from. If not provided, defaults to the current date. Takes precedence over `interval`.

        timezone : typing.Optional[str]
            The IANA time zone code for aligning timeseries granularity (e.g. America/New_York). Defaults to UTC.

        country : typing.Optional[CountryCode]
            The country to retrieve analytics for.

        city : typing.Optional[str]
            The city to retrieve analytics for.

        region : typing.Optional[RegionCode]
            The ISO 3166-2 region code to retrieve analytics for.

        continent : typing.Optional[ContinentCode]
            The continent to retrieve analytics for.

        device : typing.Optional[str]
            The device to retrieve analytics for.

        browser : typing.Optional[str]
            The browser to retrieve analytics for.

        os : typing.Optional[str]
            The OS to retrieve analytics for.

        trigger : typing.Optional[ListEventsRequestTrigger]
            The trigger to retrieve analytics for. If undefined, return both QR and link clicks.

        referer : typing.Optional[str]
            The referer to retrieve analytics for.

        referer_url : typing.Optional[str]
            The full referer URL to retrieve analytics for.

        url : typing.Optional[str]
            The URL to retrieve analytics for.

        tag_id : typing.Optional[str]
            Deprecated. Use `tagIds` instead. The tag ID to retrieve analytics for.

        tag_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The tag IDs to retrieve analytics for.

        qr : typing.Optional[bool]
            Deprecated. Use the `trigger` field instead. Filter for QR code scans. If true, filter for QR codes only. If false, filter for links only. If undefined, return both.

        root : typing.Optional[bool]
            Filter for root domains. If true, filter for domains only. If false, filter for links only. If undefined, return both.

        page : typing.Optional[float]

        limit : typing.Optional[float]

        order : typing.Optional[ListEventsRequestOrder]

        sort_by : typing.Optional[ListEventsRequestSortBy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListEventsResponse]
            A list of events
        """
        _response = await self._client_wrapper.httpx_client.request(
            "events",
            method="GET",
            params={
                "event": event,
                "domain": domain,
                "key": key,
                "linkId": link_id,
                "externalId": external_id,
                "interval": interval,
                "start": start,
                "end": end,
                "timezone": timezone,
                "country": country,
                "city": city,
                "region": region,
                "continent": continent,
                "device": device,
                "browser": browser,
                "os": os,
                "trigger": trigger,
                "referer": referer,
                "refererUrl": referer_url,
                "url": url,
                "tagId": tag_id,
                "tagIds": tag_ids,
                "qr": qr,
                "root": root,
                "page": page,
                "limit": limit,
                "order": order,
                "sortBy": sort_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListEventsResponse,
                    parse_obj_as(
                        type_=ListEventsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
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
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFoundErrorBody,
                        parse_obj_as(
                            type_=NotFoundErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConflictErrorBody,
                        parse_obj_as(
                            type_=ConflictErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 410:
                raise GoneError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        GoneErrorBody,
                        parse_obj_as(
                            type_=GoneErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        TooManyRequestsErrorBody,
                        parse_obj_as(
                            type_=TooManyRequestsErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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
