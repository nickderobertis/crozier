

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.notification_prefs import NotificationPrefs
from .raw_client import AsyncRawNotificationsClient, RawNotificationsClient
from .types.get_api_notifications_response import GetApiNotificationsResponse
from .types.post_api_notifications_request_action import PostApiNotificationsRequestAction
from .types.post_api_notifications_response import PostApiNotificationsResponse


OMIT = typing.cast(typing.Any, ...)


class NotificationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNotificationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNotificationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNotificationsClient
        """
        return self._raw_client

    def poll_the_bell_feed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiNotificationsResponse:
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
        GetApiNotificationsResponse
            Notifications newest first, with the unread count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.notifications.poll_the_bell_feed()
        """
        _response = self._raw_client.poll_the_bell_feed(request_options=request_options)
        return _response.data

    def mark_notifications_read_or_unread(
        self,
        *,
        action: PostApiNotificationsRequestAction,
        ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiNotificationsResponse:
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
        PostApiNotificationsResponse
            `{ "success": true }`, plus `flipped` for `mark_unread`.

        Examples
        --------
        from fern.notifications import PostApiNotificationsRequestAction

        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.notifications.mark_notifications_read_or_unread(
            action=PostApiNotificationsRequestAction.MARK_READ,
        )
        """
        _response = self._raw_client.mark_notifications_read_or_unread(
            action=action, ids=ids, request_options=request_options
        )
        return _response.data

    def read_notification_preferences(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NotificationPrefs:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationPrefs
            Resolved per-type switches, with the Settings view's defaults.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.notifications.read_notification_preferences()
        """
        _response = self._raw_client.read_notification_preferences(request_options=request_options)
        return _response.data

    def update_notification_preferences(
        self,
        *,
        prefs: typing.Optional[typing.Dict[str, typing.Optional[bool]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NotificationPrefs:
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
        NotificationPrefs
            The resolved preferences after the write.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.notifications.update_notification_preferences(
            prefs={
                "labelChanges": True,
                "profileMismatch": True,
                "policyUpdates": True,
                "versionUpdates": True,
                "importCompleted": True,
                "manualAppsPrompt": True,
                "aiTimeout": True,
                "jobResumed": True,
                "parserFallthrough": True,
            },
        )
        """
        _response = self._raw_client.update_notification_preferences(prefs=prefs, request_options=request_options)
        return _response.data


class AsyncNotificationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNotificationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNotificationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNotificationsClient
        """
        return self._raw_client

    async def poll_the_bell_feed(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiNotificationsResponse:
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
        GetApiNotificationsResponse
            Notifications newest first, with the unread count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.notifications.poll_the_bell_feed()


        asyncio.run(main())
        """
        _response = await self._raw_client.poll_the_bell_feed(request_options=request_options)
        return _response.data

    async def mark_notifications_read_or_unread(
        self,
        *,
        action: PostApiNotificationsRequestAction,
        ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiNotificationsResponse:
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
        PostApiNotificationsResponse
            `{ "success": true }`, plus `flipped` for `mark_unread`.

        Examples
        --------
        import asyncio

        from fern.notifications import PostApiNotificationsRequestAction

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.notifications.mark_notifications_read_or_unread(
                action=PostApiNotificationsRequestAction.MARK_READ,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.mark_notifications_read_or_unread(
            action=action, ids=ids, request_options=request_options
        )
        return _response.data

    async def read_notification_preferences(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NotificationPrefs:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationPrefs
            Resolved per-type switches, with the Settings view's defaults.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.notifications.read_notification_preferences()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_notification_preferences(request_options=request_options)
        return _response.data

    async def update_notification_preferences(
        self,
        *,
        prefs: typing.Optional[typing.Dict[str, typing.Optional[bool]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NotificationPrefs:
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
        NotificationPrefs
            The resolved preferences after the write.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.notifications.update_notification_preferences(
                prefs={
                    "labelChanges": True,
                    "profileMismatch": True,
                    "policyUpdates": True,
                    "versionUpdates": True,
                    "importCompleted": True,
                    "manualAppsPrompt": True,
                    "aiTimeout": True,
                    "jobResumed": True,
                    "parserFallthrough": True,
                },
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_notification_preferences(prefs=prefs, request_options=request_options)
        return _response.data
