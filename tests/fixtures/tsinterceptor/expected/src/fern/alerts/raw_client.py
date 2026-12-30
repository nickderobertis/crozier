

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from .types.get_alerts_alert_id_response import GetAlertsAlertIdResponse
from .types.get_alerts_request_sort import GetAlertsRequestSort
from .types.get_alerts_response import GetAlertsResponse
from .types.patch_alerts_alert_id_response import PatchAlertsAlertIdResponse
from .types.post_alerts_mark_all_response import PostAlertsMarkAllResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAlertsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_alerts(
        self,
        *,
        sort: typing.Optional[GetAlertsRequestSort] = None,
        cursor: typing.Optional[int] = None,
        message_id: typing.Optional[int] = None,
        policy_id: typing.Optional[int] = None,
        condition_name: typing.Optional[str] = None,
        seen: typing.Optional[bool] = None,
        severity: typing.Optional[int] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        payload_source: typing.Optional[str] = None,
        payload_tool_name: typing.Optional[str] = None,
        interceptor_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetAlertsResponse]:
        """
        Parameters
        ----------
        sort : typing.Optional[GetAlertsRequestSort]

        cursor : typing.Optional[int]

        message_id : typing.Optional[int]

        policy_id : typing.Optional[int]

        condition_name : typing.Optional[str]

        seen : typing.Optional[bool]

        severity : typing.Optional[int]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        payload_source : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        interceptor_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetAlertsResponse]
        """
        _response = self._client_wrapper.httpx_client.request(
            "alerts",
            method="GET",
            params={
                "sort": sort,
                "cursor": cursor,
                "messageId": message_id,
                "policyId": policy_id,
                "conditionName": condition_name,
                "seen": seen,
                "severity": severity,
                "startTime": serialize_datetime(start_time) if start_time is not None else None,
                "endTime": serialize_datetime(end_time) if end_time is not None else None,
                "payloadSource": payload_source,
                "payloadToolName": payload_tool_name,
                "interceptorId": interceptor_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetAlertsResponse,
                    parse_obj_as(
                        type_=GetAlertsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def get_alert(
        self, alert_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetAlertsAlertIdResponse]:
        """
        Parameters
        ----------
        alert_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetAlertsAlertIdResponse]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alerts/{encode_path_param(alert_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetAlertsAlertIdResponse,
                    parse_obj_as(
                        type_=GetAlertsAlertIdResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def mark_alert_seen_unseen(
        self, alert_id: int, *, seen: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PatchAlertsAlertIdResponse]:
        """
        Parameters
        ----------
        alert_id : int

        seen : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PatchAlertsAlertIdResponse]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"alerts/{encode_path_param(alert_id)}",
            method="PATCH",
            json={
                "seen": seen,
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
                    PatchAlertsAlertIdResponse,
                    parse_obj_as(
                        type_=PatchAlertsAlertIdResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def mark_all_alerts_matching_optional_filters(
        self,
        *,
        seen: bool,
        message_id: typing.Optional[int] = OMIT,
        policy_id: typing.Optional[int] = OMIT,
        condition_name: typing.Optional[str] = OMIT,
        severity: typing.Optional[int] = OMIT,
        start_time: typing.Optional[dt.datetime] = OMIT,
        end_time: typing.Optional[dt.datetime] = OMIT,
        payload_source: typing.Optional[str] = OMIT,
        payload_tool_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostAlertsMarkAllResponse]:
        """
        Parameters
        ----------
        seen : bool

        message_id : typing.Optional[int]

        policy_id : typing.Optional[int]

        condition_name : typing.Optional[str]

        severity : typing.Optional[int]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        payload_source : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostAlertsMarkAllResponse]
        """
        _response = self._client_wrapper.httpx_client.request(
            "alerts/mark-all",
            method="POST",
            json={
                "seen": seen,
                "messageId": message_id,
                "policyId": policy_id,
                "conditionName": condition_name,
                "severity": severity,
                "startTime": start_time,
                "endTime": end_time,
                "payloadSource": payload_source,
                "payloadToolName": payload_tool_name,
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
                    PostAlertsMarkAllResponse,
                    parse_obj_as(
                        type_=PostAlertsMarkAllResponse,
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


class AsyncRawAlertsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_alerts(
        self,
        *,
        sort: typing.Optional[GetAlertsRequestSort] = None,
        cursor: typing.Optional[int] = None,
        message_id: typing.Optional[int] = None,
        policy_id: typing.Optional[int] = None,
        condition_name: typing.Optional[str] = None,
        seen: typing.Optional[bool] = None,
        severity: typing.Optional[int] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        payload_source: typing.Optional[str] = None,
        payload_tool_name: typing.Optional[str] = None,
        interceptor_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetAlertsResponse]:
        """
        Parameters
        ----------
        sort : typing.Optional[GetAlertsRequestSort]

        cursor : typing.Optional[int]

        message_id : typing.Optional[int]

        policy_id : typing.Optional[int]

        condition_name : typing.Optional[str]

        seen : typing.Optional[bool]

        severity : typing.Optional[int]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        payload_source : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        interceptor_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetAlertsResponse]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "alerts",
            method="GET",
            params={
                "sort": sort,
                "cursor": cursor,
                "messageId": message_id,
                "policyId": policy_id,
                "conditionName": condition_name,
                "seen": seen,
                "severity": severity,
                "startTime": serialize_datetime(start_time) if start_time is not None else None,
                "endTime": serialize_datetime(end_time) if end_time is not None else None,
                "payloadSource": payload_source,
                "payloadToolName": payload_tool_name,
                "interceptorId": interceptor_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetAlertsResponse,
                    parse_obj_as(
                        type_=GetAlertsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def get_alert(
        self, alert_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetAlertsAlertIdResponse]:
        """
        Parameters
        ----------
        alert_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetAlertsAlertIdResponse]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alerts/{encode_path_param(alert_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetAlertsAlertIdResponse,
                    parse_obj_as(
                        type_=GetAlertsAlertIdResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def mark_alert_seen_unseen(
        self, alert_id: int, *, seen: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PatchAlertsAlertIdResponse]:
        """
        Parameters
        ----------
        alert_id : int

        seen : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PatchAlertsAlertIdResponse]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"alerts/{encode_path_param(alert_id)}",
            method="PATCH",
            json={
                "seen": seen,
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
                    PatchAlertsAlertIdResponse,
                    parse_obj_as(
                        type_=PatchAlertsAlertIdResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def mark_all_alerts_matching_optional_filters(
        self,
        *,
        seen: bool,
        message_id: typing.Optional[int] = OMIT,
        policy_id: typing.Optional[int] = OMIT,
        condition_name: typing.Optional[str] = OMIT,
        severity: typing.Optional[int] = OMIT,
        start_time: typing.Optional[dt.datetime] = OMIT,
        end_time: typing.Optional[dt.datetime] = OMIT,
        payload_source: typing.Optional[str] = OMIT,
        payload_tool_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostAlertsMarkAllResponse]:
        """
        Parameters
        ----------
        seen : bool

        message_id : typing.Optional[int]

        policy_id : typing.Optional[int]

        condition_name : typing.Optional[str]

        severity : typing.Optional[int]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        payload_source : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostAlertsMarkAllResponse]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "alerts/mark-all",
            method="POST",
            json={
                "seen": seen,
                "messageId": message_id,
                "policyId": policy_id,
                "conditionName": condition_name,
                "severity": severity,
                "startTime": start_time,
                "endTime": end_time,
                "payloadSource": payload_source,
                "payloadToolName": payload_tool_name,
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
                    PostAlertsMarkAllResponse,
                    parse_obj_as(
                        type_=PostAlertsMarkAllResponse,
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
