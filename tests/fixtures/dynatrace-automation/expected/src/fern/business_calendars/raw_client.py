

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
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.client_request_error import ClientRequestError
from ..types.business_calendar import BusinessCalendar
from ..types.error_envelope import ErrorEnvelope
from ..types.holidays import Holidays
from ..types.paginated_business_calendar_list import PaginatedBusinessCalendarList
from ..types.paginated_change_history import PaginatedChangeHistory
from ..types.weekdays import Weekdays
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawBusinessCalendarsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_business_calendars(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        ordering: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PaginatedBusinessCalendarList]:
        """
        **Required scope:** automation:calendars:read

        Parameters
        ----------
        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[str]
            Which field to use when ordering the results.

        search : typing.Optional[str]
            A search term.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedBusinessCalendarList]

        """
        _response = self._client_wrapper.httpx_client.request(
            "business-calendars",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
                "ordering": ordering,
                "search": search,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedBusinessCalendarList,
                    parse_obj_as(
                        type_=PaginatedBusinessCalendarList,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_business_calendar(
        self,
        *,
        title: str,
        id: typing.Optional[str] = OMIT,
        weekstart: typing.Optional[int] = OMIT,
        weekdays: typing.Optional[Weekdays] = OMIT,
        holidays: typing.Optional[Holidays] = OMIT,
        valid_from: typing.Optional[dt.date] = OMIT,
        valid_to: typing.Optional[dt.date] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BusinessCalendar]:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        title : str

        id : typing.Optional[str]

        weekstart : typing.Optional[int]

        weekdays : typing.Optional[Weekdays]

        holidays : typing.Optional[Holidays]

        valid_from : typing.Optional[dt.date]

        valid_to : typing.Optional[dt.date]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BusinessCalendar]

        """
        _response = self._client_wrapper.httpx_client.request(
            "business-calendars",
            method="POST",
            json={
                "id": id,
                "title": title,
                "weekstart": weekstart,
                "weekdays": weekdays,
                "holidays": convert_and_respect_annotation_metadata(
                    object_=holidays, annotation=Holidays, direction="write"
                ),
                "validFrom": valid_from,
                "validTo": valid_to,
                "description": description,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BusinessCalendar,
                    parse_obj_as(
                        type_=BusinessCalendar,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_business_calendar(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BusinessCalendar]:
        """
        **Required scope:** automation:calendars:read

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BusinessCalendar]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"business-calendars/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BusinessCalendar,
                    parse_obj_as(
                        type_=BusinessCalendar,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_business_calendar(
        self,
        id_: str,
        *,
        title: str,
        id: typing.Optional[str] = OMIT,
        weekstart: typing.Optional[int] = OMIT,
        weekdays: typing.Optional[Weekdays] = OMIT,
        holidays: typing.Optional[Holidays] = OMIT,
        valid_from: typing.Optional[dt.date] = OMIT,
        valid_to: typing.Optional[dt.date] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BusinessCalendar]:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id_ : str
            A UUID string identifying this business calendar.

        title : str

        id : typing.Optional[str]

        weekstart : typing.Optional[int]

        weekdays : typing.Optional[Weekdays]

        holidays : typing.Optional[Holidays]

        valid_from : typing.Optional[dt.date]

        valid_to : typing.Optional[dt.date]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BusinessCalendar]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"business-calendars/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "title": title,
                "weekstart": weekstart,
                "weekdays": weekdays,
                "holidays": convert_and_respect_annotation_metadata(
                    object_=holidays, annotation=Holidays, direction="write"
                ),
                "validFrom": valid_from,
                "validTo": valid_to,
                "description": description,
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
                    BusinessCalendar,
                    parse_obj_as(
                        type_=BusinessCalendar,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_business_calendar(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"business-calendars/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def patch_business_calendar(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        weekstart: typing.Optional[int] = OMIT,
        weekdays: typing.Optional[Weekdays] = OMIT,
        holidays: typing.Optional[Holidays] = OMIT,
        valid_from: typing.Optional[dt.date] = OMIT,
        valid_to: typing.Optional[dt.date] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BusinessCalendar]:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id_path_param : str
            A UUID string identifying this business calendar.

        id : typing.Optional[str]

        title : typing.Optional[str]

        weekstart : typing.Optional[int]

        weekdays : typing.Optional[Weekdays]

        holidays : typing.Optional[Holidays]

        valid_from : typing.Optional[dt.date]

        valid_to : typing.Optional[dt.date]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BusinessCalendar]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"business-calendars/{encode_path_param(id_path_param)}",
            method="PATCH",
            json={
                "id": id,
                "title": title,
                "weekstart": weekstart,
                "weekdays": weekdays,
                "holidays": convert_and_respect_annotation_metadata(
                    object_=holidays, annotation=Holidays, direction="write"
                ),
                "validFrom": valid_from,
                "validTo": valid_to,
                "description": description,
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
                    BusinessCalendar,
                    parse_obj_as(
                        type_=BusinessCalendar,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def duplicate_business_calendar(
        self, id: str, *, title: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BusinessCalendar]:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BusinessCalendar]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"business-calendars/{encode_path_param(id)}/duplicate",
            method="POST",
            json={
                "title": title,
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
                    BusinessCalendar,
                    parse_obj_as(
                        type_=BusinessCalendar,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_business_calendar_history_records(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PaginatedChangeHistory]:
        """
        **Required scope:** automation:calendars:read

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PaginatedChangeHistory]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"business-calendars/{encode_path_param(id)}/history",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedChangeHistory,
                    parse_obj_as(
                        type_=PaginatedChangeHistory,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_business_calendar_history_record(
        self, id: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BusinessCalendar]:
        """
        **Required scope:** automation:calendars:read

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BusinessCalendar]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"business-calendars/{encode_path_param(id)}/history/{encode_path_param(version)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BusinessCalendar,
                    parse_obj_as(
                        type_=BusinessCalendar,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def restore_business_calendar_history_record(
        self, id: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[BusinessCalendar]:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BusinessCalendar]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"business-calendars/{encode_path_param(id)}/history/{encode_path_param(version)}/restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BusinessCalendar,
                    parse_obj_as(
                        type_=BusinessCalendar,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawBusinessCalendarsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_business_calendars(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        ordering: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PaginatedBusinessCalendarList]:
        """
        **Required scope:** automation:calendars:read

        Parameters
        ----------
        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[str]
            Which field to use when ordering the results.

        search : typing.Optional[str]
            A search term.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedBusinessCalendarList]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "business-calendars",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
                "ordering": ordering,
                "search": search,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedBusinessCalendarList,
                    parse_obj_as(
                        type_=PaginatedBusinessCalendarList,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_business_calendar(
        self,
        *,
        title: str,
        id: typing.Optional[str] = OMIT,
        weekstart: typing.Optional[int] = OMIT,
        weekdays: typing.Optional[Weekdays] = OMIT,
        holidays: typing.Optional[Holidays] = OMIT,
        valid_from: typing.Optional[dt.date] = OMIT,
        valid_to: typing.Optional[dt.date] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BusinessCalendar]:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        title : str

        id : typing.Optional[str]

        weekstart : typing.Optional[int]

        weekdays : typing.Optional[Weekdays]

        holidays : typing.Optional[Holidays]

        valid_from : typing.Optional[dt.date]

        valid_to : typing.Optional[dt.date]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BusinessCalendar]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "business-calendars",
            method="POST",
            json={
                "id": id,
                "title": title,
                "weekstart": weekstart,
                "weekdays": weekdays,
                "holidays": convert_and_respect_annotation_metadata(
                    object_=holidays, annotation=Holidays, direction="write"
                ),
                "validFrom": valid_from,
                "validTo": valid_to,
                "description": description,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BusinessCalendar,
                    parse_obj_as(
                        type_=BusinessCalendar,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_business_calendar(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BusinessCalendar]:
        """
        **Required scope:** automation:calendars:read

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BusinessCalendar]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"business-calendars/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BusinessCalendar,
                    parse_obj_as(
                        type_=BusinessCalendar,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_business_calendar(
        self,
        id_: str,
        *,
        title: str,
        id: typing.Optional[str] = OMIT,
        weekstart: typing.Optional[int] = OMIT,
        weekdays: typing.Optional[Weekdays] = OMIT,
        holidays: typing.Optional[Holidays] = OMIT,
        valid_from: typing.Optional[dt.date] = OMIT,
        valid_to: typing.Optional[dt.date] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BusinessCalendar]:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id_ : str
            A UUID string identifying this business calendar.

        title : str

        id : typing.Optional[str]

        weekstart : typing.Optional[int]

        weekdays : typing.Optional[Weekdays]

        holidays : typing.Optional[Holidays]

        valid_from : typing.Optional[dt.date]

        valid_to : typing.Optional[dt.date]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BusinessCalendar]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"business-calendars/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "title": title,
                "weekstart": weekstart,
                "weekdays": weekdays,
                "holidays": convert_and_respect_annotation_metadata(
                    object_=holidays, annotation=Holidays, direction="write"
                ),
                "validFrom": valid_from,
                "validTo": valid_to,
                "description": description,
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
                    BusinessCalendar,
                    parse_obj_as(
                        type_=BusinessCalendar,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_business_calendar(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"business-calendars/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def patch_business_calendar(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        weekstart: typing.Optional[int] = OMIT,
        weekdays: typing.Optional[Weekdays] = OMIT,
        holidays: typing.Optional[Holidays] = OMIT,
        valid_from: typing.Optional[dt.date] = OMIT,
        valid_to: typing.Optional[dt.date] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BusinessCalendar]:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id_path_param : str
            A UUID string identifying this business calendar.

        id : typing.Optional[str]

        title : typing.Optional[str]

        weekstart : typing.Optional[int]

        weekdays : typing.Optional[Weekdays]

        holidays : typing.Optional[Holidays]

        valid_from : typing.Optional[dt.date]

        valid_to : typing.Optional[dt.date]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BusinessCalendar]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"business-calendars/{encode_path_param(id_path_param)}",
            method="PATCH",
            json={
                "id": id,
                "title": title,
                "weekstart": weekstart,
                "weekdays": weekdays,
                "holidays": convert_and_respect_annotation_metadata(
                    object_=holidays, annotation=Holidays, direction="write"
                ),
                "validFrom": valid_from,
                "validTo": valid_to,
                "description": description,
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
                    BusinessCalendar,
                    parse_obj_as(
                        type_=BusinessCalendar,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def duplicate_business_calendar(
        self, id: str, *, title: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BusinessCalendar]:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BusinessCalendar]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"business-calendars/{encode_path_param(id)}/duplicate",
            method="POST",
            json={
                "title": title,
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
                    BusinessCalendar,
                    parse_obj_as(
                        type_=BusinessCalendar,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_business_calendar_history_records(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PaginatedChangeHistory]:
        """
        **Required scope:** automation:calendars:read

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PaginatedChangeHistory]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"business-calendars/{encode_path_param(id)}/history",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PaginatedChangeHistory,
                    parse_obj_as(
                        type_=PaginatedChangeHistory,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_business_calendar_history_record(
        self, id: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BusinessCalendar]:
        """
        **Required scope:** automation:calendars:read

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BusinessCalendar]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"business-calendars/{encode_path_param(id)}/history/{encode_path_param(version)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BusinessCalendar,
                    parse_obj_as(
                        type_=BusinessCalendar,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def restore_business_calendar_history_record(
        self, id: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[BusinessCalendar]:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BusinessCalendar]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"business-calendars/{encode_path_param(id)}/history/{encode_path_param(version)}/restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BusinessCalendar,
                    parse_obj_as(
                        type_=BusinessCalendar,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if 400 <= _response.status_code < 500:
                raise ClientRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorEnvelope,
                        parse_obj_as(
                            type_=ErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                    status_code=_response.status_code,
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
