

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.automation_out import AutomationOut
from ..types.condition_spec import ConditionSpec
from ..types.report_out import ReportOut
from ..types.report_summary import ReportSummary
from ..types.unread_count import UnreadCount
from .raw_client import AsyncRawAutomationsClient, RawAutomationsClient
from .types.automation_describe_in_email_format import AutomationDescribeInEmailFormat
from .types.automation_in_email_format import AutomationInEmailFormat
from .types.automation_in_kind import AutomationInKind
from .types.automation_patch_email_format import AutomationPatchEmailFormat


OMIT = typing.cast(typing.Any, ...)


class AutomationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAutomationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAutomationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAutomationsClient
        """
        return self._raw_client

    def list_automations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AutomationOut]:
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
        typing.List[AutomationOut]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.automations.list_automations()
        """
        _response = self._raw_client.list_automations(request_options=request_options)
        return _response.data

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
    ) -> AutomationOut:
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
        AutomationOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.automations.create_automation(
            title="title",
            prompt="prompt",
            hour=1,
        )
        """
        _response = self._raw_client.create_automation(
            title=title,
            prompt=prompt,
            hour=hour,
            minute=minute,
            weekdays=weekdays,
            web_search=web_search,
            email_enabled=email_enabled,
            email_format=email_format,
            kind=kind,
            condition=condition,
            interval_minutes=interval_minutes,
            window_start_minute=window_start_minute,
            window_end_minute=window_end_minute,
            request_options=request_options,
        )
        return _response.data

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
    ) -> AutomationOut:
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
        AutomationOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.automations.describe_automation(
            text="text",
        )
        """
        _response = self._raw_client.describe_automation(
            text=text,
            hour=hour,
            minute=minute,
            weekdays=weekdays,
            web_search=web_search,
            email_enabled=email_enabled,
            email_format=email_format,
            interval_minutes=interval_minutes,
            window_start_minute=window_start_minute,
            window_end_minute=window_end_minute,
            request_options=request_options,
        )
        return _response.data

    def delete_automation(self, automation_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.automations.delete_automation(
            automation_id="automation_id",
        )
        """
        _response = self._raw_client.delete_automation(automation_id, request_options=request_options)
        return _response.data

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
    ) -> AutomationOut:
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
        AutomationOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.automations.update_automation(
            automation_id="automation_id",
        )
        """
        _response = self._raw_client.update_automation(
            automation_id,
            title=title,
            prompt=prompt,
            hour=hour,
            minute=minute,
            weekdays=weekdays,
            web_search=web_search,
            email_enabled=email_enabled,
            email_format=email_format,
            enabled=enabled,
            interval_minutes=interval_minutes,
            window_start_minute=window_start_minute,
            window_end_minute=window_end_minute,
            condition=condition,
            request_options=request_options,
        )
        return _response.data

    def run_now(
        self, automation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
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
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.automations.run_now(
            automation_id="automation_id",
        )
        """
        _response = self._raw_client.run_now(automation_id, request_options=request_options)
        return _response.data

    def list_reports(
        self,
        *,
        unread_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ReportSummary]:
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
        typing.List[ReportSummary]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.automations.list_reports()
        """
        _response = self._raw_client.list_reports(unread_only=unread_only, limit=limit, request_options=request_options)
        return _response.data

    def unread_count(self, *, request_options: typing.Optional[RequestOptions] = None) -> UnreadCount:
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
        UnreadCount
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.automations.unread_count()
        """
        _response = self._raw_client.unread_count(request_options=request_options)
        return _response.data

    def mark_all_reports_read(self, *, request_options: typing.Optional[RequestOptions] = None) -> UnreadCount:
        """
        Clear this user's unread report notifications in one database update.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnreadCount
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.automations.mark_all_reports_read()
        """
        _response = self._raw_client.mark_all_reports_read(request_options=request_options)
        return _response.data

    def get_report(self, report_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ReportOut:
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
        ReportOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.automations.get_report(
            report_id="report_id",
        )
        """
        _response = self._raw_client.get_report(report_id, request_options=request_options)
        return _response.data

    def mark_report_read(self, report_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ReportOut:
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
        ReportOut
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.automations.mark_report_read(
            report_id="report_id",
        )
        """
        _response = self._raw_client.mark_report_read(report_id, request_options=request_options)
        return _response.data


class AsyncAutomationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAutomationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAutomationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAutomationsClient
        """
        return self._raw_client

    async def list_automations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AutomationOut]:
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
        typing.List[AutomationOut]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.automations.list_automations()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_automations(request_options=request_options)
        return _response.data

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
    ) -> AutomationOut:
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
        AutomationOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.automations.create_automation(
                title="title",
                prompt="prompt",
                hour=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_automation(
            title=title,
            prompt=prompt,
            hour=hour,
            minute=minute,
            weekdays=weekdays,
            web_search=web_search,
            email_enabled=email_enabled,
            email_format=email_format,
            kind=kind,
            condition=condition,
            interval_minutes=interval_minutes,
            window_start_minute=window_start_minute,
            window_end_minute=window_end_minute,
            request_options=request_options,
        )
        return _response.data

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
    ) -> AutomationOut:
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
        AutomationOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.automations.describe_automation(
                text="text",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.describe_automation(
            text=text,
            hour=hour,
            minute=minute,
            weekdays=weekdays,
            web_search=web_search,
            email_enabled=email_enabled,
            email_format=email_format,
            interval_minutes=interval_minutes,
            window_start_minute=window_start_minute,
            window_end_minute=window_end_minute,
            request_options=request_options,
        )
        return _response.data

    async def delete_automation(
        self, automation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.automations.delete_automation(
                automation_id="automation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_automation(automation_id, request_options=request_options)
        return _response.data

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
    ) -> AutomationOut:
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
        AutomationOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.automations.update_automation(
                automation_id="automation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_automation(
            automation_id,
            title=title,
            prompt=prompt,
            hour=hour,
            minute=minute,
            weekdays=weekdays,
            web_search=web_search,
            email_enabled=email_enabled,
            email_format=email_format,
            enabled=enabled,
            interval_minutes=interval_minutes,
            window_start_minute=window_start_minute,
            window_end_minute=window_end_minute,
            condition=condition,
            request_options=request_options,
        )
        return _response.data

    async def run_now(
        self, automation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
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
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.automations.run_now(
                automation_id="automation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_now(automation_id, request_options=request_options)
        return _response.data

    async def list_reports(
        self,
        *,
        unread_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ReportSummary]:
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
        typing.List[ReportSummary]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.automations.list_reports()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_reports(
            unread_only=unread_only, limit=limit, request_options=request_options
        )
        return _response.data

    async def unread_count(self, *, request_options: typing.Optional[RequestOptions] = None) -> UnreadCount:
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
        UnreadCount
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.automations.unread_count()


        asyncio.run(main())
        """
        _response = await self._raw_client.unread_count(request_options=request_options)
        return _response.data

    async def mark_all_reports_read(self, *, request_options: typing.Optional[RequestOptions] = None) -> UnreadCount:
        """
        Clear this user's unread report notifications in one database update.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnreadCount
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.automations.mark_all_reports_read()


        asyncio.run(main())
        """
        _response = await self._raw_client.mark_all_reports_read(request_options=request_options)
        return _response.data

    async def get_report(self, report_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ReportOut:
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
        ReportOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.automations.get_report(
                report_id="report_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_report(report_id, request_options=request_options)
        return _response.data

    async def mark_report_read(
        self, report_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReportOut:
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
        ReportOut
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.automations.mark_report_read(
                report_id="report_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.mark_report_read(report_id, request_options=request_options)
        return _response.data
