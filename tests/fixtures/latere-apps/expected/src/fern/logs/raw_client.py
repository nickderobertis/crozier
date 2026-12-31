

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.log_line import LogLine
from .types.get_app_deploy_logs_request_follow import GetAppDeployLogsRequestFollow
from .types.get_deploy_logs_request_follow import GetDeployLogsRequestFollow
from pydantic import ValidationError


class RawLogsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_app_deploy_logs(
        self,
        slug: str,
        id: str,
        *,
        component: typing.Optional[str] = None,
        since: typing.Optional[int] = None,
        follow: typing.Optional[GetAppDeployLogsRequestFollow] = None,
        last_event_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LogLine]:
        """
        Answers the build log of one deploy of the app, in one of two forms chosen
        by `Accept`.

        Without `text/event-stream` in `Accept`, the answer is the stored log as
        `application/x-ndjson`: one JSON object per line, the lines of every
        component merged in the order of their time. It is what has been stored so
        far and it ends there, whether or not the deploy is still building.

        With `text/event-stream` in `Accept`, the answer is a stream of server-sent
        events: one event per line, a `: heartbeat` comment every 15 seconds of
        silence, and a last event named `end`.

        With `follow=1` the stream stays open while the deploy waits or builds and
        ends when it leaves building. Without it, the stream sends the stored lines
        and ends with the deploy's status as it is at that moment.

        Refusals:

        - `id_too_short` (400): the id is a prefix of fewer than 8 hexadecimal digits. `details.deploy_id` names it and `details.min` is the least number of digits.
        - `not_found` (404): the id or prefix names no one deploy of the app, or is not hexadecimal. `details.deploy_id` names it.
        - `not_found` (404): `component` names a component the deploy does not have. `details.component` names it.
        - `invalid_request` (400): `since` is not an integer of at least 0. `details.field` is `since`.
        - `app_not_found` (404): the slug or id names no app, an app of another account, or an app the caller may not read. `details.slug` names the slug or the id the path gave.

        Parameters
        ----------
        slug : str
            The app's slug or its id, among the apps of the account or organization the token acts in.

        id : str
            The deploy's id, or a prefix of it of at least 8 hexadecimal digits, hyphens ignored, that names one deploy of the app. A shorter prefix of hexadecimal digits answers `id_too_short`; a prefix two deploys share answers `not_found`.

        component : typing.Optional[str]
            The name of one component of the deploy. Without it the log of every component is answered.

        since : typing.Optional[int]
            A line's `seq`. Only the lines after it are answered, in every component the answer covers.

        follow : typing.Optional[GetAppDeployLogsRequestFollow]
            `1` keeps an event stream open until the deploy leaves building. It has no effect on the stored log.

        last_event_id : typing.Optional[str]
            Where to resume, as the `id` of the last event received: `<component>:<seq>` pairs separated by commas. Each pair resumes its component after that line and takes precedence over `since`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LogLine]
            The build log, as newline-delimited JSON or, when `Accept` names `text/event-stream`, as a stream of server-sent events. Both are answered with `Cache-Control: no-store`.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/deploys/{encode_path_param(id)}/logs",
            method="GET",
            params={
                "component": component,
                "since": since,
                "follow": follow,
            },
            headers={
                "Last-Event-ID": str(last_event_id) if last_event_id is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LogLine,
                    parse_obj_as(
                        type_=LogLine,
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

    def get_deploy_logs(
        self,
        id: str,
        *,
        component: typing.Optional[str] = None,
        since: typing.Optional[int] = None,
        follow: typing.Optional[GetDeployLogsRequestFollow] = None,
        last_event_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LogLine]:
        """
        Answers the build log of one deploy by its full id, without the slug of its
        app, when the app is the caller's to read. Each deploy names this route in
        its `logs_url`.

        The two forms, the parameters and the refusals are those of the route under
        the app. The one difference is that this route takes the full id and no
        prefix.

        Without `text/event-stream` in `Accept`, the answer is the stored log as
        `application/x-ndjson`: one JSON object per line, the lines of every
        component merged in the order of their time. It is what has been stored so
        far and it ends there, whether or not the deploy is still building.

        With `text/event-stream` in `Accept`, the answer is a stream of server-sent
        events: one event per line, a `: heartbeat` comment every 15 seconds of
        silence, and a last event named `end`.

        With `follow=1` the stream stays open while the deploy waits or builds and
        ends when it leaves building. Without it, the stream sends the stored lines
        and ends with the deploy's status as it is at that moment.

        Refusals:

        - `not_found` (404): the id is not a UUID, names no deploy, names a deploy of another account, or names a deploy of an app the caller may not read. `details.deploy_id` names the id. The answers are the same, so the route tells a caller nothing of an app it may not read.
        - `not_found` (404): `component` names a component the deploy does not have. `details.component` names it.
        - `invalid_request` (400): `since` is not an integer of at least 0. `details.field` is `since`.

        Parameters
        ----------
        id : str
            The deploy's id, a UUID in full.

        component : typing.Optional[str]
            The name of one component of the deploy. Without it the log of every component is answered.

        since : typing.Optional[int]
            A line's `seq`. Only the lines after it are answered, in every component the answer covers.

        follow : typing.Optional[GetDeployLogsRequestFollow]
            `1` keeps an event stream open until the deploy leaves building. It has no effect on the stored log.

        last_event_id : typing.Optional[str]
            Where to resume, as the `id` of the last event received: `<component>:<seq>` pairs separated by commas. Each pair resumes its component after that line and takes precedence over `since`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LogLine]
            The build log, as newline-delimited JSON or, when `Accept` names `text/event-stream`, as a stream of server-sent events. Both are answered with `Cache-Control: no-store`.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/deploys/{encode_path_param(id)}/logs",
            method="GET",
            params={
                "component": component,
                "since": since,
                "follow": follow,
            },
            headers={
                "Last-Event-ID": str(last_event_id) if last_event_id is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LogLine,
                    parse_obj_as(
                        type_=LogLine,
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


class AsyncRawLogsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_app_deploy_logs(
        self,
        slug: str,
        id: str,
        *,
        component: typing.Optional[str] = None,
        since: typing.Optional[int] = None,
        follow: typing.Optional[GetAppDeployLogsRequestFollow] = None,
        last_event_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LogLine]:
        """
        Answers the build log of one deploy of the app, in one of two forms chosen
        by `Accept`.

        Without `text/event-stream` in `Accept`, the answer is the stored log as
        `application/x-ndjson`: one JSON object per line, the lines of every
        component merged in the order of their time. It is what has been stored so
        far and it ends there, whether or not the deploy is still building.

        With `text/event-stream` in `Accept`, the answer is a stream of server-sent
        events: one event per line, a `: heartbeat` comment every 15 seconds of
        silence, and a last event named `end`.

        With `follow=1` the stream stays open while the deploy waits or builds and
        ends when it leaves building. Without it, the stream sends the stored lines
        and ends with the deploy's status as it is at that moment.

        Refusals:

        - `id_too_short` (400): the id is a prefix of fewer than 8 hexadecimal digits. `details.deploy_id` names it and `details.min` is the least number of digits.
        - `not_found` (404): the id or prefix names no one deploy of the app, or is not hexadecimal. `details.deploy_id` names it.
        - `not_found` (404): `component` names a component the deploy does not have. `details.component` names it.
        - `invalid_request` (400): `since` is not an integer of at least 0. `details.field` is `since`.
        - `app_not_found` (404): the slug or id names no app, an app of another account, or an app the caller may not read. `details.slug` names the slug or the id the path gave.

        Parameters
        ----------
        slug : str
            The app's slug or its id, among the apps of the account or organization the token acts in.

        id : str
            The deploy's id, or a prefix of it of at least 8 hexadecimal digits, hyphens ignored, that names one deploy of the app. A shorter prefix of hexadecimal digits answers `id_too_short`; a prefix two deploys share answers `not_found`.

        component : typing.Optional[str]
            The name of one component of the deploy. Without it the log of every component is answered.

        since : typing.Optional[int]
            A line's `seq`. Only the lines after it are answered, in every component the answer covers.

        follow : typing.Optional[GetAppDeployLogsRequestFollow]
            `1` keeps an event stream open until the deploy leaves building. It has no effect on the stored log.

        last_event_id : typing.Optional[str]
            Where to resume, as the `id` of the last event received: `<component>:<seq>` pairs separated by commas. Each pair resumes its component after that line and takes precedence over `since`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LogLine]
            The build log, as newline-delimited JSON or, when `Accept` names `text/event-stream`, as a stream of server-sent events. Both are answered with `Cache-Control: no-store`.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/apps/{encode_path_param(slug)}/deploys/{encode_path_param(id)}/logs",
            method="GET",
            params={
                "component": component,
                "since": since,
                "follow": follow,
            },
            headers={
                "Last-Event-ID": str(last_event_id) if last_event_id is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LogLine,
                    parse_obj_as(
                        type_=LogLine,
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

    async def get_deploy_logs(
        self,
        id: str,
        *,
        component: typing.Optional[str] = None,
        since: typing.Optional[int] = None,
        follow: typing.Optional[GetDeployLogsRequestFollow] = None,
        last_event_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LogLine]:
        """
        Answers the build log of one deploy by its full id, without the slug of its
        app, when the app is the caller's to read. Each deploy names this route in
        its `logs_url`.

        The two forms, the parameters and the refusals are those of the route under
        the app. The one difference is that this route takes the full id and no
        prefix.

        Without `text/event-stream` in `Accept`, the answer is the stored log as
        `application/x-ndjson`: one JSON object per line, the lines of every
        component merged in the order of their time. It is what has been stored so
        far and it ends there, whether or not the deploy is still building.

        With `text/event-stream` in `Accept`, the answer is a stream of server-sent
        events: one event per line, a `: heartbeat` comment every 15 seconds of
        silence, and a last event named `end`.

        With `follow=1` the stream stays open while the deploy waits or builds and
        ends when it leaves building. Without it, the stream sends the stored lines
        and ends with the deploy's status as it is at that moment.

        Refusals:

        - `not_found` (404): the id is not a UUID, names no deploy, names a deploy of another account, or names a deploy of an app the caller may not read. `details.deploy_id` names the id. The answers are the same, so the route tells a caller nothing of an app it may not read.
        - `not_found` (404): `component` names a component the deploy does not have. `details.component` names it.
        - `invalid_request` (400): `since` is not an integer of at least 0. `details.field` is `since`.

        Parameters
        ----------
        id : str
            The deploy's id, a UUID in full.

        component : typing.Optional[str]
            The name of one component of the deploy. Without it the log of every component is answered.

        since : typing.Optional[int]
            A line's `seq`. Only the lines after it are answered, in every component the answer covers.

        follow : typing.Optional[GetDeployLogsRequestFollow]
            `1` keeps an event stream open until the deploy leaves building. It has no effect on the stored log.

        last_event_id : typing.Optional[str]
            Where to resume, as the `id` of the last event received: `<component>:<seq>` pairs separated by commas. Each pair resumes its component after that line and takes precedence over `since`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LogLine]
            The build log, as newline-delimited JSON or, when `Accept` names `text/event-stream`, as a stream of server-sent events. Both are answered with `Cache-Control: no-store`.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/deploys/{encode_path_param(id)}/logs",
            method="GET",
            params={
                "component": component,
                "since": since,
                "follow": follow,
            },
            headers={
                "Last-Event-ID": str(last_event_id) if last_event_id is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LogLine,
                    parse_obj_as(
                        type_=LogLine,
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
