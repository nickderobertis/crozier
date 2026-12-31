

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.content_too_large_error import ContentTooLargeError
from ..types.error import Error
from ..types.notification_prefs import NotificationPrefs
from .types.get_api_notifications_response import GetApiNotificationsResponse
from .types.post_api_notifications_request_action import PostApiNotificationsRequestAction
from .types.post_api_notifications_response import PostApiNotificationsResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawNotificationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def poll_the_bell_feed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetApiNotificationsResponse]:
        """
        Returns up to 30 notifications, newest first, and the unread count.
        Takes no query parameters.

        The 30 newest rows are read before the per-type filters described
        under `Notification.change_summary` run, so fewer can come back.
        Label and policy change notifications written during quiet hours
        stay out of the list and the count until the window ends. The seven
        Settings types kept in `notification_prefs` (`profileMismatch`,
        `versionUpdates`, `importCompleted`, `manualAppsPrompt`, `aiTimeout`,
        `jobResumed`, `parserFallthrough`) aren't applied here: the bell
        hides those rows itself.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiNotificationsResponse]
            Notifications newest first, with the unread count.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/notifications",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiNotificationsResponse,
                    parse_obj_as(
                        type_=GetApiNotificationsResponse,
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

    def mark_notifications_read_or_unread(
        self,
        *,
        action: PostApiNotificationsRequestAction,
        ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostApiNotificationsResponse]:
        """
        `mark_read` marks every notification read, including rows that quiet
        hours or the per-type filters are hiding. `mark_unread` marks the
        listed notifications unread again. The bell sends it to undo opening
        the feed.

        Parameters
        ----------
        action : PostApiNotificationsRequestAction

        ids : typing.Optional[typing.Sequence[str]]
            Notification ids. Required with `mark_unread`, ignored with
            `mark_read`. Anything that isn't a non-empty string is
            skipped, and only the first 200 of the rest are used.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostApiNotificationsResponse]
            `{ "success": true }`, plus `flipped` for `mark_unread`.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/notifications",
            method="POST",
            json={
                "action": action,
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
                    PostApiNotificationsResponse,
                    parse_obj_as(
                        type_=PostApiNotificationsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def read_notification_preferences(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[NotificationPrefs]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NotificationPrefs]
            Resolved per-type switches, with the Settings view's defaults.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/notification-prefs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NotificationPrefs,
                    parse_obj_as(
                        type_=NotificationPrefs,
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

    def update_notification_preferences(
        self,
        *,
        prefs: typing.Optional[typing.Dict[str, typing.Optional[bool]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NotificationPrefs]:
        """
        Parameters
        ----------
        prefs : typing.Optional[typing.Dict[str, typing.Optional[bool]]]
            `null` clears the overrides on all four
            `flag.notifications.types.*` flags and empties
            `notification_prefs`. An object sets each flag's override
            from its snake_case key (`true` for on, `false` for off),
            or, if that key is missing, from its camelCase name:
            `labelChanges` for `label_changes`, `policyUpdates` for
            `policy_updates`. When both spellings are sent, the
            snake_case one wins. A flag with neither key has its
            override cleared, so it falls back to its default.
            `accessibility_changes` and `new_privacy_types` have no
            camelCase name, so a Settings save, which sends only the
            nine camelCase keys, clears their overrides. The
            camelCase keys with boolean values are also saved to
            `notification_prefs`, and anything else is dropped.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NotificationPrefs]
            The resolved preferences after the write.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/notification-prefs",
            method="PUT",
            json={
                "prefs": prefs,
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
                    NotificationPrefs,
                    parse_obj_as(
                        type_=NotificationPrefs,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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


class AsyncRawNotificationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def poll_the_bell_feed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetApiNotificationsResponse]:
        """
        Returns up to 30 notifications, newest first, and the unread count.
        Takes no query parameters.

        The 30 newest rows are read before the per-type filters described
        under `Notification.change_summary` run, so fewer can come back.
        Label and policy change notifications written during quiet hours
        stay out of the list and the count until the window ends. The seven
        Settings types kept in `notification_prefs` (`profileMismatch`,
        `versionUpdates`, `importCompleted`, `manualAppsPrompt`, `aiTimeout`,
        `jobResumed`, `parserFallthrough`) aren't applied here: the bell
        hides those rows itself.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiNotificationsResponse]
            Notifications newest first, with the unread count.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/notifications",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiNotificationsResponse,
                    parse_obj_as(
                        type_=GetApiNotificationsResponse,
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

    async def mark_notifications_read_or_unread(
        self,
        *,
        action: PostApiNotificationsRequestAction,
        ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostApiNotificationsResponse]:
        """
        `mark_read` marks every notification read, including rows that quiet
        hours or the per-type filters are hiding. `mark_unread` marks the
        listed notifications unread again. The bell sends it to undo opening
        the feed.

        Parameters
        ----------
        action : PostApiNotificationsRequestAction

        ids : typing.Optional[typing.Sequence[str]]
            Notification ids. Required with `mark_unread`, ignored with
            `mark_read`. Anything that isn't a non-empty string is
            skipped, and only the first 200 of the rest are used.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostApiNotificationsResponse]
            `{ "success": true }`, plus `flipped` for `mark_unread`.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/notifications",
            method="POST",
            json={
                "action": action,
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
                    PostApiNotificationsResponse,
                    parse_obj_as(
                        type_=PostApiNotificationsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def read_notification_preferences(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NotificationPrefs]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NotificationPrefs]
            Resolved per-type switches, with the Settings view's defaults.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/notification-prefs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NotificationPrefs,
                    parse_obj_as(
                        type_=NotificationPrefs,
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

    async def update_notification_preferences(
        self,
        *,
        prefs: typing.Optional[typing.Dict[str, typing.Optional[bool]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NotificationPrefs]:
        """
        Parameters
        ----------
        prefs : typing.Optional[typing.Dict[str, typing.Optional[bool]]]
            `null` clears the overrides on all four
            `flag.notifications.types.*` flags and empties
            `notification_prefs`. An object sets each flag's override
            from its snake_case key (`true` for on, `false` for off),
            or, if that key is missing, from its camelCase name:
            `labelChanges` for `label_changes`, `policyUpdates` for
            `policy_updates`. When both spellings are sent, the
            snake_case one wins. A flag with neither key has its
            override cleared, so it falls back to its default.
            `accessibility_changes` and `new_privacy_types` have no
            camelCase name, so a Settings save, which sends only the
            nine camelCase keys, clears their overrides. The
            camelCase keys with boolean values are also saved to
            `notification_prefs`, and anything else is dropped.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NotificationPrefs]
            The resolved preferences after the write.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/notification-prefs",
            method="PUT",
            json={
                "prefs": prefs,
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
                    NotificationPrefs,
                    parse_obj_as(
                        type_=NotificationPrefs,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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
