

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.time_entry import TimeEntry
from .raw_client import AsyncRawTimesheetsClient, RawTimesheetsClient
from .types.get_timesheets_direct_reports_request_status import GetTimesheetsDirectReportsRequestStatus
from .types.get_timesheets_projects_response import GetTimesheetsProjectsResponse
from .types.get_timesheets_request_status import GetTimesheetsRequestStatus
from .types.get_timesheets_response import GetTimesheetsResponse


OMIT = typing.cast(typing.Any, ...)


class TimesheetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTimesheetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTimesheetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTimesheetsClient
        """
        return self._raw_client

    def get_my_timesheets(
        self,
        *,
        status: typing.Optional[GetTimesheetsRequestStatus] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetTimesheetsResponse:
        """
        Retrieves the current user's timesheets.
        Use the `status` query parameter to filter by status.

        Parameters
        ----------
        status : typing.Optional[GetTimesheetsRequestStatus]
            Filter by timesheet status

        limit : typing.Optional[int]
            Maximum number of results

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetTimesheetsResponse
            List of timesheets

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.timesheets.get_my_timesheets()
        """
        _response = self._raw_client.get_my_timesheets(status=status, limit=limit, request_options=request_options)
        return _response.data

    def create_current_week_timesheet(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Create a timesheet for the current week (Sunday to Saturday).
        If a timesheet already exists for the current week, returns the existing one.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Timesheet already exists

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.timesheets.create_current_week_timesheet()
        """
        _response = self._raw_client.create_current_week_timesheet(request_options=request_options)
        return _response.data

    def create_previous_week_timesheet(
        self, timesheet_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Create a timesheet for the week before the specified timesheet.
        Calculates dates based on the reference timesheet's start date.

        Parameters
        ----------
        timesheet_id : int
            Reference timesheet ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Timesheet already exists for previous week

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.timesheets.create_previous_week_timesheet(
            timesheet_id=1,
        )
        """
        _response = self._raw_client.create_previous_week_timesheet(timesheet_id, request_options=request_options)
        return _response.data

    def create_next_week_timesheet(
        self, timesheet_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Create a timesheet for the week after the specified timesheet.
        Calculates dates based on the reference timesheet's end date.

        Parameters
        ----------
        timesheet_id : int
            Reference timesheet ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Timesheet already exists for next week

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.timesheets.create_next_week_timesheet(
            timesheet_id=1,
        )
        """
        _response = self._raw_client.create_next_week_timesheet(timesheet_id, request_options=request_options)
        return _response.data

    def get_timesheet_details(
        self, timesheet_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get detailed information about a specific timesheet including all time entries.

        Parameters
        ----------
        timesheet_id : int
            Timesheet ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Timesheet details with entries

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.timesheets.get_timesheet_details(
            timesheet_id=1,
        )
        """
        _response = self._raw_client.get_timesheet_details(timesheet_id, request_options=request_options)
        return _response.data

    def submit_timesheet_for_approval(
        self, timesheet_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Submit a timesheet for approval by the supervisor.
        Only the timesheet owner can submit their own timesheet.
        If the user is an admin without a supervisor, the timesheet is auto-approved.

        Parameters
        ----------
        timesheet_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Timesheet submitted successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.timesheets.submit_timesheet_for_approval(
            timesheet_id=1,
        )
        """
        _response = self._raw_client.submit_timesheet_for_approval(timesheet_id, request_options=request_options)
        return _response.data

    def add_time_entry_to_timesheet(
        self,
        timesheet_id: int,
        *,
        date: dt.date,
        start_time: str,
        end_time: str,
        project: typing.Optional[int] = OMIT,
        details: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TimeEntry:
        """
        Add a new time entry to a timesheet.
        The date must be within the timesheet period.
        Cannot add entries to approved timesheets.

        Parameters
        ----------
        timesheet_id : int

        date : dt.date
            Date of the time entry

        start_time : str
            Start time (HH:MM:SS)

        end_time : str
            End time (HH:MM:SS)

        project : typing.Optional[int]
            Project ID (optional)

        details : typing.Optional[str]
            Work description

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TimeEntry
            Time entry created successfully

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.timesheets.add_time_entry_to_timesheet(
            timesheet_id=1,
            date=datetime.date.fromisoformat(
                "2026-04-07",
            ),
            start_time="09:00:00",
            end_time="17:30:00",
            project=3,
            details="Implemented new API endpoints for mobile app",
        )
        """
        _response = self._raw_client.add_time_entry_to_timesheet(
            timesheet_id,
            date=date,
            start_time=start_time,
            end_time=end_time,
            project=project,
            details=details,
            request_options=request_options,
        )
        return _response.data

    def update_time_entry(
        self,
        entry_id: int,
        *,
        date: typing.Optional[dt.date] = OMIT,
        start_time: typing.Optional[str] = OMIT,
        end_time: typing.Optional[str] = OMIT,
        project: typing.Optional[int] = OMIT,
        details: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TimeEntry:
        """
        Update an existing time entry.
        Cannot modify entries in approved timesheets.

        Parameters
        ----------
        entry_id : int

        date : typing.Optional[dt.date]

        start_time : typing.Optional[str]

        end_time : typing.Optional[str]

        project : typing.Optional[int]

        details : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TimeEntry
            Time entry updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.timesheets.update_time_entry(
            entry_id=1,
            start_time="08:30:00",
            end_time="18:00:00",
            details="Updated work description",
        )
        """
        _response = self._raw_client.update_time_entry(
            entry_id,
            date=date,
            start_time=start_time,
            end_time=end_time,
            project=project,
            details=details,
            request_options=request_options,
        )
        return _response.data

    def delete_time_entry(
        self, entry_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Delete a time entry.
        Cannot delete entries from approved timesheets.

        Parameters
        ----------
        entry_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Time entry deleted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.timesheets.delete_time_entry(
            entry_id=1,
        )
        """
        _response = self._raw_client.delete_time_entry(entry_id, request_options=request_options)
        return _response.data

    def get_direct_reports_timesheets(
        self,
        *,
        status: typing.Optional[GetTimesheetsDirectReportsRequestStatus] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Get timesheets from employees who report to the current user.
        Use for managers to view their team's timesheets.

        Parameters
        ----------
        status : typing.Optional[GetTimesheetsDirectReportsRequestStatus]
            Filter by status

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            List of subordinates' timesheets

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.timesheets.get_direct_reports_timesheets()
        """
        _response = self._raw_client.get_direct_reports_timesheets(
            status=status, limit=limit, request_options=request_options
        )
        return _response.data

    def get_pending_timesheets_for_approval(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get timesheets with "Submitted" status from direct reports.
        Convenience endpoint for the approval workflow.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            List of timesheets pending approval

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.timesheets.get_pending_timesheets_for_approval()
        """
        _response = self._raw_client.get_pending_timesheets_for_approval(request_options=request_options)
        return _response.data

    def approve_timesheet(
        self, timesheet_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Approve a subordinate's submitted timesheet.
        Only the supervisor or admin can approve.

        Parameters
        ----------
        timesheet_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Timesheet approved

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.timesheets.approve_timesheet(
            timesheet_id=1,
        )
        """
        _response = self._raw_client.approve_timesheet(timesheet_id, request_options=request_options)
        return _response.data

    def reject_timesheet(
        self, timesheet_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Reject a subordinate's submitted timesheet.
        The employee will be notified and can resubmit after corrections.

        Parameters
        ----------
        timesheet_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Timesheet rejected

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.timesheets.reject_timesheet(
            timesheet_id=1,
        )
        """
        _response = self._raw_client.reject_timesheet(timesheet_id, request_options=request_options)
        return _response.data

    def get_available_projects(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetTimesheetsProjectsResponse:
        """
        Get list of projects available for time entries.
        Returns only projects assigned to the employee unless
        "Make All Projects Available to Employees" setting is enabled.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetTimesheetsProjectsResponse
            List of available projects

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.timesheets.get_available_projects()
        """
        _response = self._raw_client.get_available_projects(request_options=request_options)
        return _response.data


class AsyncTimesheetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTimesheetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTimesheetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTimesheetsClient
        """
        return self._raw_client

    async def get_my_timesheets(
        self,
        *,
        status: typing.Optional[GetTimesheetsRequestStatus] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetTimesheetsResponse:
        """
        Retrieves the current user's timesheets.
        Use the `status` query parameter to filter by status.

        Parameters
        ----------
        status : typing.Optional[GetTimesheetsRequestStatus]
            Filter by timesheet status

        limit : typing.Optional[int]
            Maximum number of results

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetTimesheetsResponse
            List of timesheets

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.timesheets.get_my_timesheets()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_my_timesheets(
            status=status, limit=limit, request_options=request_options
        )
        return _response.data

    async def create_current_week_timesheet(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Create a timesheet for the current week (Sunday to Saturday).
        If a timesheet already exists for the current week, returns the existing one.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Timesheet already exists

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.timesheets.create_current_week_timesheet()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_current_week_timesheet(request_options=request_options)
        return _response.data

    async def create_previous_week_timesheet(
        self, timesheet_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Create a timesheet for the week before the specified timesheet.
        Calculates dates based on the reference timesheet's start date.

        Parameters
        ----------
        timesheet_id : int
            Reference timesheet ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Timesheet already exists for previous week

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.timesheets.create_previous_week_timesheet(
                timesheet_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_previous_week_timesheet(timesheet_id, request_options=request_options)
        return _response.data

    async def create_next_week_timesheet(
        self, timesheet_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Create a timesheet for the week after the specified timesheet.
        Calculates dates based on the reference timesheet's end date.

        Parameters
        ----------
        timesheet_id : int
            Reference timesheet ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Timesheet already exists for next week

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.timesheets.create_next_week_timesheet(
                timesheet_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_next_week_timesheet(timesheet_id, request_options=request_options)
        return _response.data

    async def get_timesheet_details(
        self, timesheet_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get detailed information about a specific timesheet including all time entries.

        Parameters
        ----------
        timesheet_id : int
            Timesheet ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Timesheet details with entries

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.timesheets.get_timesheet_details(
                timesheet_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_timesheet_details(timesheet_id, request_options=request_options)
        return _response.data

    async def submit_timesheet_for_approval(
        self, timesheet_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Submit a timesheet for approval by the supervisor.
        Only the timesheet owner can submit their own timesheet.
        If the user is an admin without a supervisor, the timesheet is auto-approved.

        Parameters
        ----------
        timesheet_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Timesheet submitted successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.timesheets.submit_timesheet_for_approval(
                timesheet_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_timesheet_for_approval(timesheet_id, request_options=request_options)
        return _response.data

    async def add_time_entry_to_timesheet(
        self,
        timesheet_id: int,
        *,
        date: dt.date,
        start_time: str,
        end_time: str,
        project: typing.Optional[int] = OMIT,
        details: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TimeEntry:
        """
        Add a new time entry to a timesheet.
        The date must be within the timesheet period.
        Cannot add entries to approved timesheets.

        Parameters
        ----------
        timesheet_id : int

        date : dt.date
            Date of the time entry

        start_time : str
            Start time (HH:MM:SS)

        end_time : str
            End time (HH:MM:SS)

        project : typing.Optional[int]
            Project ID (optional)

        details : typing.Optional[str]
            Work description

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TimeEntry
            Time entry created successfully

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.timesheets.add_time_entry_to_timesheet(
                timesheet_id=1,
                date=datetime.date.fromisoformat(
                    "2026-04-07",
                ),
                start_time="09:00:00",
                end_time="17:30:00",
                project=3,
                details="Implemented new API endpoints for mobile app",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_time_entry_to_timesheet(
            timesheet_id,
            date=date,
            start_time=start_time,
            end_time=end_time,
            project=project,
            details=details,
            request_options=request_options,
        )
        return _response.data

    async def update_time_entry(
        self,
        entry_id: int,
        *,
        date: typing.Optional[dt.date] = OMIT,
        start_time: typing.Optional[str] = OMIT,
        end_time: typing.Optional[str] = OMIT,
        project: typing.Optional[int] = OMIT,
        details: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TimeEntry:
        """
        Update an existing time entry.
        Cannot modify entries in approved timesheets.

        Parameters
        ----------
        entry_id : int

        date : typing.Optional[dt.date]

        start_time : typing.Optional[str]

        end_time : typing.Optional[str]

        project : typing.Optional[int]

        details : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TimeEntry
            Time entry updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.timesheets.update_time_entry(
                entry_id=1,
                start_time="08:30:00",
                end_time="18:00:00",
                details="Updated work description",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_time_entry(
            entry_id,
            date=date,
            start_time=start_time,
            end_time=end_time,
            project=project,
            details=details,
            request_options=request_options,
        )
        return _response.data

    async def delete_time_entry(
        self, entry_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Delete a time entry.
        Cannot delete entries from approved timesheets.

        Parameters
        ----------
        entry_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Time entry deleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.timesheets.delete_time_entry(
                entry_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_time_entry(entry_id, request_options=request_options)
        return _response.data

    async def get_direct_reports_timesheets(
        self,
        *,
        status: typing.Optional[GetTimesheetsDirectReportsRequestStatus] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Get timesheets from employees who report to the current user.
        Use for managers to view their team's timesheets.

        Parameters
        ----------
        status : typing.Optional[GetTimesheetsDirectReportsRequestStatus]
            Filter by status

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            List of subordinates' timesheets

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.timesheets.get_direct_reports_timesheets()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_direct_reports_timesheets(
            status=status, limit=limit, request_options=request_options
        )
        return _response.data

    async def get_pending_timesheets_for_approval(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Get timesheets with "Submitted" status from direct reports.
        Convenience endpoint for the approval workflow.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            List of timesheets pending approval

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.timesheets.get_pending_timesheets_for_approval()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_pending_timesheets_for_approval(request_options=request_options)
        return _response.data

    async def approve_timesheet(
        self, timesheet_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Approve a subordinate's submitted timesheet.
        Only the supervisor or admin can approve.

        Parameters
        ----------
        timesheet_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Timesheet approved

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.timesheets.approve_timesheet(
                timesheet_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.approve_timesheet(timesheet_id, request_options=request_options)
        return _response.data

    async def reject_timesheet(
        self, timesheet_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Reject a subordinate's submitted timesheet.
        The employee will be notified and can resubmit after corrections.

        Parameters
        ----------
        timesheet_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Timesheet rejected

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.timesheets.reject_timesheet(
                timesheet_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reject_timesheet(timesheet_id, request_options=request_options)
        return _response.data

    async def get_available_projects(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetTimesheetsProjectsResponse:
        """
        Get list of projects available for time entries.
        Returns only projects assigned to the employee unless
        "Make All Projects Available to Employees" setting is enabled.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetTimesheetsProjectsResponse
            List of available projects

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.timesheets.get_available_projects()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_available_projects(request_options=request_options)
        return _response.data
