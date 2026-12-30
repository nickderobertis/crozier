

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
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.automation_out import AutomationOut
from ..types.condition_spec import ConditionSpec
from ..types.report_out import ReportOut
from ..types.report_summary import ReportSummary
from ..types.unread_count import UnreadCount
from .types.automation_describe_in_email_format import AutomationDescribeInEmailFormat
from .types.automation_in_email_format import AutomationInEmailFormat
from .types.automation_in_kind import AutomationInKind
from .types.automation_patch_email_format import AutomationPatchEmailFormat
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAutomationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_automations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[AutomationOut]]:
        """
        Every automation this user has, oldest first.

        Oldest first, not newest: this is a list someone maintains rather than a feed
        they read, and a list whose rows move when you add one is hard to keep track
        of. The newly created row appearing at the bottom is also where the composer
        that made it is.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AutomationOut]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/me/automations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AutomationOut],
                    parse_obj_as(
                        type_=typing.List[AutomationOut],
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

    def create_automation(
        self,
        *,
        title: str,
        prompt: str,
        hour: int,
        minute: typing.Optional[int] = OMIT,
        weekdays: typing.Optional[typing.Sequence[int]] = OMIT,
        web_search: typing.Optional[bool] = OMIT,
        email_enabled: typing.Optional[bool] = OMIT,
        email_format: typing.Optional[AutomationInEmailFormat] = OMIT,
        kind: typing.Optional[AutomationInKind] = OMIT,
        condition: typing.Optional[ConditionSpec] = OMIT,
        interval_minutes: typing.Optional[int] = OMIT,
        window_start_minute: typing.Optional[int] = OMIT,
        window_end_minute: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AutomationOut]:
        """
        Create one from an explicit schedule.

        Parameters
        ----------
        title : str

        prompt : str

        hour : int

        minute : typing.Optional[int]

        weekdays : typing.Optional[typing.Sequence[int]]

        web_search : typing.Optional[bool]

        email_enabled : typing.Optional[bool]

        email_format : typing.Optional[AutomationInEmailFormat]

        kind : typing.Optional[AutomationInKind]

        condition : typing.Optional[ConditionSpec]

        interval_minutes : typing.Optional[int]

        window_start_minute : typing.Optional[int]

        window_end_minute : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AutomationOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/me/automations",
            method="POST",
            json={
                "title": title,
                "prompt": prompt,
                "hour": hour,
                "minute": minute,
                "weekdays": weekdays,
                "web_search": web_search,
                "email_enabled": email_enabled,
                "email_format": email_format,
                "kind": kind,
                "condition": convert_and_respect_annotation_metadata(
                    object_=condition, annotation=typing.Optional[ConditionSpec], direction="write"
                ),
                "interval_minutes": interval_minutes,
                "window_start_minute": window_start_minute,
                "window_end_minute": window_end_minute,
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
                    AutomationOut,
                    parse_obj_as(
                        type_=AutomationOut,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def describe_automation(
        self,
        *,
        text: str,
        hour: typing.Optional[int] = OMIT,
        minute: typing.Optional[int] = OMIT,
        weekdays: typing.Optional[typing.Sequence[int]] = OMIT,
        web_search: typing.Optional[bool] = OMIT,
        email_enabled: typing.Optional[bool] = OMIT,
        email_format: typing.Optional[AutomationDescribeInEmailFormat] = OMIT,
        interval_minutes: typing.Optional[int] = OMIT,
        window_start_minute: typing.Optional[int] = OMIT,
        window_end_minute: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AutomationOut]:
        """
        Create one from a sentence, with any hand-set field overriding the agent.

        One round trip, not draft-then-confirm. The list is the confirmation: the row
        appears with the schedule the agent read, and every field on it is editable
        from the same page -- so a misread hour costs a click rather than a step
        everybody has to take every time.

        A field the user set by hand **wins**. They moved the picker after reading
        their own sentence; a model's reading of "akşam" does not outrank that.

        Parameters
        ----------
        text : str

        hour : typing.Optional[int]

        minute : typing.Optional[int]

        weekdays : typing.Optional[typing.Sequence[int]]

        web_search : typing.Optional[bool]

        email_enabled : typing.Optional[bool]

        email_format : typing.Optional[AutomationDescribeInEmailFormat]

        interval_minutes : typing.Optional[int]
            Optional user-selected frequency for any automation.

        window_start_minute : typing.Optional[int]

        window_end_minute : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AutomationOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/me/automations/describe",
            method="POST",
            json={
                "text": text,
                "hour": hour,
                "minute": minute,
                "weekdays": weekdays,
                "web_search": web_search,
                "email_enabled": email_enabled,
                "email_format": email_format,
                "interval_minutes": interval_minutes,
                "window_start_minute": window_start_minute,
                "window_end_minute": window_end_minute,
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
                    AutomationOut,
                    parse_obj_as(
                        type_=AutomationOut,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def delete_automation(
        self, automation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete an automation. **Its reports are kept.**

        `automation_id` on a report is ON DELETE SET NULL, and the report carries its
        own snapshot of the title -- cancelling tomorrow's report must not delete
        yesterday's.

        Parameters
        ----------
        automation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/me/automations/{encode_path_param(automation_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def update_automation(
        self,
        automation_id: str,
        *,
        title: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        hour: typing.Optional[int] = OMIT,
        minute: typing.Optional[int] = OMIT,
        weekdays: typing.Optional[typing.Sequence[int]] = OMIT,
        web_search: typing.Optional[bool] = OMIT,
        email_enabled: typing.Optional[bool] = OMIT,
        email_format: typing.Optional[AutomationPatchEmailFormat] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        interval_minutes: typing.Optional[int] = OMIT,
        window_start_minute: typing.Optional[int] = OMIT,
        window_end_minute: typing.Optional[int] = OMIT,
        condition: typing.Optional[ConditionSpec] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AutomationOut]:
        """
        Edit an automation. Only the fields present in the body are written.

        Any change to the schedule recomputes `next_run_at` from *now*. Keeping the
        old value would fire the automation once more at the time the user just
        changed away from, which is exactly the correction they were making.

        Parameters
        ----------
        automation_id : str

        title : typing.Optional[str]

        prompt : typing.Optional[str]

        hour : typing.Optional[int]

        minute : typing.Optional[int]

        weekdays : typing.Optional[typing.Sequence[int]]

        web_search : typing.Optional[bool]

        email_enabled : typing.Optional[bool]

        email_format : typing.Optional[AutomationPatchEmailFormat]

        enabled : typing.Optional[bool]

        interval_minutes : typing.Optional[int]

        window_start_minute : typing.Optional[int]

        window_end_minute : typing.Optional[int]

        condition : typing.Optional[ConditionSpec]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AutomationOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/me/automations/{encode_path_param(automation_id)}",
            method="PATCH",
            json={
                "title": title,
                "prompt": prompt,
                "hour": hour,
                "minute": minute,
                "weekdays": weekdays,
                "web_search": web_search,
                "email_enabled": email_enabled,
                "email_format": email_format,
                "enabled": enabled,
                "interval_minutes": interval_minutes,
                "window_start_minute": window_start_minute,
                "window_end_minute": window_end_minute,
                "condition": convert_and_respect_annotation_metadata(
                    object_=condition, annotation=typing.Optional[ConditionSpec], direction="write"
                ),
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
                    AutomationOut,
                    parse_obj_as(
                        type_=AutomationOut,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def run_now(
        self, automation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, typing.Any]]:
        """
        Run one automation immediately, without touching its schedule.

        Not a convenience: without it, checking that an automation does what the user
        meant means waiting for a wall clock.

        In a thread, and 202 rather than 200, because a run is a full supervisor pass
        over ten bank specialists -- minutes. The report appears when it appears; the
        notification bell is how the user learns it did, which is the same way a
        scheduled run tells them.

        `next_run_at` is deliberately untouched. This is an extra run, not a
        rescheduled one, so tomorrow's report still arrives at the usual time.

        Parameters
        ----------
        automation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, typing.Any]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/me/automations/{encode_path_param(automation_id)}/run",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def list_reports(
        self,
        *,
        unread_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ReportSummary]]:
        """
        This user's reports, newest first. Bodies excluded -- see `ReportSummary`.

        Parameters
        ----------
        unread_only : typing.Optional[bool]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ReportSummary]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/me/automations/reports",
            method="GET",
            params={
                "unread_only": unread_only,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ReportSummary],
                    parse_obj_as(
                        type_=typing.List[ReportSummary],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def unread_count(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[UnreadCount]:
        """
        What the notification badge shows.

        Its own route rather than `len(list_reports(unread_only=True))`: this is
        polled on a timer by every open tab, and it must stay one indexed count
        (`ix_automation_reports_unread`) rather than a row fetch.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UnreadCount]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/me/automations/reports/unread-count",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UnreadCount,
                    parse_obj_as(
                        type_=UnreadCount,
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

    def mark_all_reports_read(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UnreadCount]:
        """
        Clear this user's unread report notifications in one database update.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UnreadCount]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/me/automations/reports/read-all",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UnreadCount,
                    parse_obj_as(
                        type_=UnreadCount,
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

    def get_report(
        self, report_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ReportOut]:
        """
        One report, with its body and citations.

        Reading does not mark it read. Opening it does, through the route below --
        separate because the report page fetches this to render and a refetch
        (a retry, a cache revalidation) must not silently clear a notification the
        user never saw.

        Parameters
        ----------
        report_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReportOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/me/automations/reports/{encode_path_param(report_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReportOut,
                    parse_obj_as(
                        type_=ReportOut,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def mark_report_read(
        self, report_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ReportOut]:
        """
        Mark one report read, which is what removes it from the bell.

        Idempotent: an already-read report keeps its original `read_at`. Re-stamping
        would make "when did I first see this" unanswerable for no gain.

        Parameters
        ----------
        report_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReportOut]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/me/automations/reports/{encode_path_param(report_id)}/read",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReportOut,
                    parse_obj_as(
                        type_=ReportOut,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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


class AsyncRawAutomationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_automations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[AutomationOut]]:
        """
        Every automation this user has, oldest first.

        Oldest first, not newest: this is a list someone maintains rather than a feed
        they read, and a list whose rows move when you add one is hard to keep track
        of. The newly created row appearing at the bottom is also where the composer
        that made it is.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AutomationOut]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/me/automations",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AutomationOut],
                    parse_obj_as(
                        type_=typing.List[AutomationOut],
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

    async def create_automation(
        self,
        *,
        title: str,
        prompt: str,
        hour: int,
        minute: typing.Optional[int] = OMIT,
        weekdays: typing.Optional[typing.Sequence[int]] = OMIT,
        web_search: typing.Optional[bool] = OMIT,
        email_enabled: typing.Optional[bool] = OMIT,
        email_format: typing.Optional[AutomationInEmailFormat] = OMIT,
        kind: typing.Optional[AutomationInKind] = OMIT,
        condition: typing.Optional[ConditionSpec] = OMIT,
        interval_minutes: typing.Optional[int] = OMIT,
        window_start_minute: typing.Optional[int] = OMIT,
        window_end_minute: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AutomationOut]:
        """
        Create one from an explicit schedule.

        Parameters
        ----------
        title : str

        prompt : str

        hour : int

        minute : typing.Optional[int]

        weekdays : typing.Optional[typing.Sequence[int]]

        web_search : typing.Optional[bool]

        email_enabled : typing.Optional[bool]

        email_format : typing.Optional[AutomationInEmailFormat]

        kind : typing.Optional[AutomationInKind]

        condition : typing.Optional[ConditionSpec]

        interval_minutes : typing.Optional[int]

        window_start_minute : typing.Optional[int]

        window_end_minute : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AutomationOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/me/automations",
            method="POST",
            json={
                "title": title,
                "prompt": prompt,
                "hour": hour,
                "minute": minute,
                "weekdays": weekdays,
                "web_search": web_search,
                "email_enabled": email_enabled,
                "email_format": email_format,
                "kind": kind,
                "condition": convert_and_respect_annotation_metadata(
                    object_=condition, annotation=typing.Optional[ConditionSpec], direction="write"
                ),
                "interval_minutes": interval_minutes,
                "window_start_minute": window_start_minute,
                "window_end_minute": window_end_minute,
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
                    AutomationOut,
                    parse_obj_as(
                        type_=AutomationOut,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def describe_automation(
        self,
        *,
        text: str,
        hour: typing.Optional[int] = OMIT,
        minute: typing.Optional[int] = OMIT,
        weekdays: typing.Optional[typing.Sequence[int]] = OMIT,
        web_search: typing.Optional[bool] = OMIT,
        email_enabled: typing.Optional[bool] = OMIT,
        email_format: typing.Optional[AutomationDescribeInEmailFormat] = OMIT,
        interval_minutes: typing.Optional[int] = OMIT,
        window_start_minute: typing.Optional[int] = OMIT,
        window_end_minute: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AutomationOut]:
        """
        Create one from a sentence, with any hand-set field overriding the agent.

        One round trip, not draft-then-confirm. The list is the confirmation: the row
        appears with the schedule the agent read, and every field on it is editable
        from the same page -- so a misread hour costs a click rather than a step
        everybody has to take every time.

        A field the user set by hand **wins**. They moved the picker after reading
        their own sentence; a model's reading of "akşam" does not outrank that.

        Parameters
        ----------
        text : str

        hour : typing.Optional[int]

        minute : typing.Optional[int]

        weekdays : typing.Optional[typing.Sequence[int]]

        web_search : typing.Optional[bool]

        email_enabled : typing.Optional[bool]

        email_format : typing.Optional[AutomationDescribeInEmailFormat]

        interval_minutes : typing.Optional[int]
            Optional user-selected frequency for any automation.

        window_start_minute : typing.Optional[int]

        window_end_minute : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AutomationOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/me/automations/describe",
            method="POST",
            json={
                "text": text,
                "hour": hour,
                "minute": minute,
                "weekdays": weekdays,
                "web_search": web_search,
                "email_enabled": email_enabled,
                "email_format": email_format,
                "interval_minutes": interval_minutes,
                "window_start_minute": window_start_minute,
                "window_end_minute": window_end_minute,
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
                    AutomationOut,
                    parse_obj_as(
                        type_=AutomationOut,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def delete_automation(
        self, automation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete an automation. **Its reports are kept.**

        `automation_id` on a report is ON DELETE SET NULL, and the report carries its
        own snapshot of the title -- cancelling tomorrow's report must not delete
        yesterday's.

        Parameters
        ----------
        automation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/me/automations/{encode_path_param(automation_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def update_automation(
        self,
        automation_id: str,
        *,
        title: typing.Optional[str] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        hour: typing.Optional[int] = OMIT,
        minute: typing.Optional[int] = OMIT,
        weekdays: typing.Optional[typing.Sequence[int]] = OMIT,
        web_search: typing.Optional[bool] = OMIT,
        email_enabled: typing.Optional[bool] = OMIT,
        email_format: typing.Optional[AutomationPatchEmailFormat] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        interval_minutes: typing.Optional[int] = OMIT,
        window_start_minute: typing.Optional[int] = OMIT,
        window_end_minute: typing.Optional[int] = OMIT,
        condition: typing.Optional[ConditionSpec] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AutomationOut]:
        """
        Edit an automation. Only the fields present in the body are written.

        Any change to the schedule recomputes `next_run_at` from *now*. Keeping the
        old value would fire the automation once more at the time the user just
        changed away from, which is exactly the correction they were making.

        Parameters
        ----------
        automation_id : str

        title : typing.Optional[str]

        prompt : typing.Optional[str]

        hour : typing.Optional[int]

        minute : typing.Optional[int]

        weekdays : typing.Optional[typing.Sequence[int]]

        web_search : typing.Optional[bool]

        email_enabled : typing.Optional[bool]

        email_format : typing.Optional[AutomationPatchEmailFormat]

        enabled : typing.Optional[bool]

        interval_minutes : typing.Optional[int]

        window_start_minute : typing.Optional[int]

        window_end_minute : typing.Optional[int]

        condition : typing.Optional[ConditionSpec]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AutomationOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/me/automations/{encode_path_param(automation_id)}",
            method="PATCH",
            json={
                "title": title,
                "prompt": prompt,
                "hour": hour,
                "minute": minute,
                "weekdays": weekdays,
                "web_search": web_search,
                "email_enabled": email_enabled,
                "email_format": email_format,
                "enabled": enabled,
                "interval_minutes": interval_minutes,
                "window_start_minute": window_start_minute,
                "window_end_minute": window_end_minute,
                "condition": convert_and_respect_annotation_metadata(
                    object_=condition, annotation=typing.Optional[ConditionSpec], direction="write"
                ),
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
                    AutomationOut,
                    parse_obj_as(
                        type_=AutomationOut,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def run_now(
        self, automation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, typing.Any]]:
        """
        Run one automation immediately, without touching its schedule.

        Not a convenience: without it, checking that an automation does what the user
        meant means waiting for a wall clock.

        In a thread, and 202 rather than 200, because a run is a full supervisor pass
        over ten bank specialists -- minutes. The report appears when it appears; the
        notification bell is how the user learns it did, which is the same way a
        scheduled run tells them.

        `next_run_at` is deliberately untouched. This is an extra run, not a
        rescheduled one, so tomorrow's report still arrives at the usual time.

        Parameters
        ----------
        automation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, typing.Any]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/me/automations/{encode_path_param(automation_id)}/run",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def list_reports(
        self,
        *,
        unread_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ReportSummary]]:
        """
        This user's reports, newest first. Bodies excluded -- see `ReportSummary`.

        Parameters
        ----------
        unread_only : typing.Optional[bool]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ReportSummary]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/me/automations/reports",
            method="GET",
            params={
                "unread_only": unread_only,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ReportSummary],
                    parse_obj_as(
                        type_=typing.List[ReportSummary],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def unread_count(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UnreadCount]:
        """
        What the notification badge shows.

        Its own route rather than `len(list_reports(unread_only=True))`: this is
        polled on a timer by every open tab, and it must stay one indexed count
        (`ix_automation_reports_unread`) rather than a row fetch.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UnreadCount]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/me/automations/reports/unread-count",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UnreadCount,
                    parse_obj_as(
                        type_=UnreadCount,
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

    async def mark_all_reports_read(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UnreadCount]:
        """
        Clear this user's unread report notifications in one database update.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UnreadCount]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/me/automations/reports/read-all",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UnreadCount,
                    parse_obj_as(
                        type_=UnreadCount,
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

    async def get_report(
        self, report_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ReportOut]:
        """
        One report, with its body and citations.

        Reading does not mark it read. Opening it does, through the route below --
        separate because the report page fetches this to render and a refetch
        (a retry, a cache revalidation) must not silently clear a notification the
        user never saw.

        Parameters
        ----------
        report_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReportOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/me/automations/reports/{encode_path_param(report_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReportOut,
                    parse_obj_as(
                        type_=ReportOut,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def mark_report_read(
        self, report_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ReportOut]:
        """
        Mark one report read, which is what removes it from the bell.

        Idempotent: an already-read report keeps its original `read_at`. Re-stamping
        would make "when did I first see this" unanswerable for no gain.

        Parameters
        ----------
        report_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReportOut]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/me/automations/reports/{encode_path_param(report_id)}/read",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReportOut,
                    parse_obj_as(
                        type_=ReportOut,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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
