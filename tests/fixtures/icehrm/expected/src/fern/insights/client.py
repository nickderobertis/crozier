

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawInsightsClient, RawInsightsClient
from .types.get_insights_attendance_monthly_pattern_period_request_period import (
    GetInsightsAttendanceMonthlyPatternPeriodRequestPeriod,
)
from .types.get_insights_attendance_summary_period_request_period import GetInsightsAttendanceSummaryPeriodRequestPeriod
from .types.get_insights_attendance_weekly_pattern_period_request_period import (
    GetInsightsAttendanceWeeklyPatternPeriodRequestPeriod,
)
from .types.get_insights_leave_by_department_period_request_period import (
    GetInsightsLeaveByDepartmentPeriodRequestPeriod,
)
from .types.get_insights_leave_monthly_pattern_period_request_period import (
    GetInsightsLeaveMonthlyPatternPeriodRequestPeriod,
)
from .types.get_insights_leave_summary_period_request_period import GetInsightsLeaveSummaryPeriodRequestPeriod
from .types.get_insights_leave_type_distribution_period_request_period import (
    GetInsightsLeaveTypeDistributionPeriodRequestPeriod,
)
from .types.get_insights_leave_weekly_pattern_period_request_period import (
    GetInsightsLeaveWeeklyPatternPeriodRequestPeriod,
)
from .types.get_insights_timesheet_monthly_pattern_period_request_period import (
    GetInsightsTimesheetMonthlyPatternPeriodRequestPeriod,
)
from .types.get_insights_timesheet_summary_period_request_period import GetInsightsTimesheetSummaryPeriodRequestPeriod
from .types.get_insights_timesheet_weekly_pattern_period_request_period import (
    GetInsightsTimesheetWeeklyPatternPeriodRequestPeriod,
)


class InsightsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawInsightsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawInsightsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawInsightsClient
        """
        return self._raw_client

    def get_leave_request_summary(
        self,
        period: GetInsightsLeaveSummaryPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsLeaveSummaryPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.insights import GetInsightsLeaveSummaryPeriodRequestPeriod

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.insights.get_leave_request_summary(
            period=GetInsightsLeaveSummaryPeriodRequestPeriod.ONE_YEAR,
        )
        """
        _response = self._raw_client.get_leave_request_summary(period, request_options=request_options)
        return _response.data

    def get_leave_monthly_pattern(
        self,
        period: GetInsightsLeaveMonthlyPatternPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsLeaveMonthlyPatternPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.insights import GetInsightsLeaveMonthlyPatternPeriodRequestPeriod

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.insights.get_leave_monthly_pattern(
            period=GetInsightsLeaveMonthlyPatternPeriodRequestPeriod.ONE_YEAR,
        )
        """
        _response = self._raw_client.get_leave_monthly_pattern(period, request_options=request_options)
        return _response.data

    def get_leave_weekly_pattern(
        self,
        period: GetInsightsLeaveWeeklyPatternPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsLeaveWeeklyPatternPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.insights import GetInsightsLeaveWeeklyPatternPeriodRequestPeriod

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.insights.get_leave_weekly_pattern(
            period=GetInsightsLeaveWeeklyPatternPeriodRequestPeriod.ONE_YEAR,
        )
        """
        _response = self._raw_client.get_leave_weekly_pattern(period, request_options=request_options)
        return _response.data

    def get_leave_type_distribution(
        self,
        period: GetInsightsLeaveTypeDistributionPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsLeaveTypeDistributionPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.insights import GetInsightsLeaveTypeDistributionPeriodRequestPeriod

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.insights.get_leave_type_distribution(
            period=GetInsightsLeaveTypeDistributionPeriodRequestPeriod.ONE_YEAR,
        )
        """
        _response = self._raw_client.get_leave_type_distribution(period, request_options=request_options)
        return _response.data

    def get_leave_by_department(
        self,
        period: GetInsightsLeaveByDepartmentPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsLeaveByDepartmentPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.insights import GetInsightsLeaveByDepartmentPeriodRequestPeriod

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.insights.get_leave_by_department(
            period=GetInsightsLeaveByDepartmentPeriodRequestPeriod.ONE_YEAR,
        )
        """
        _response = self._raw_client.get_leave_by_department(period, request_options=request_options)
        return _response.data

    def get_attendance_summary(
        self,
        period: GetInsightsAttendanceSummaryPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsAttendanceSummaryPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.insights import GetInsightsAttendanceSummaryPeriodRequestPeriod

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.insights.get_attendance_summary(
            period=GetInsightsAttendanceSummaryPeriodRequestPeriod.ONE_YEAR,
        )
        """
        _response = self._raw_client.get_attendance_summary(period, request_options=request_options)
        return _response.data

    def get_attendance_monthly_pattern(
        self,
        period: GetInsightsAttendanceMonthlyPatternPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsAttendanceMonthlyPatternPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.insights import GetInsightsAttendanceMonthlyPatternPeriodRequestPeriod

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.insights.get_attendance_monthly_pattern(
            period=GetInsightsAttendanceMonthlyPatternPeriodRequestPeriod.ONE_YEAR,
        )
        """
        _response = self._raw_client.get_attendance_monthly_pattern(period, request_options=request_options)
        return _response.data

    def get_attendance_weekly_pattern(
        self,
        period: GetInsightsAttendanceWeeklyPatternPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsAttendanceWeeklyPatternPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.insights import GetInsightsAttendanceWeeklyPatternPeriodRequestPeriod

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.insights.get_attendance_weekly_pattern(
            period=GetInsightsAttendanceWeeklyPatternPeriodRequestPeriod.ONE_YEAR,
        )
        """
        _response = self._raw_client.get_attendance_weekly_pattern(period, request_options=request_options)
        return _response.data

    def get_timesheet_summary(
        self,
        period: GetInsightsTimesheetSummaryPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsTimesheetSummaryPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.insights import GetInsightsTimesheetSummaryPeriodRequestPeriod

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.insights.get_timesheet_summary(
            period=GetInsightsTimesheetSummaryPeriodRequestPeriod.ONE_YEAR,
        )
        """
        _response = self._raw_client.get_timesheet_summary(period, request_options=request_options)
        return _response.data

    def get_timesheet_monthly_pattern(
        self,
        period: GetInsightsTimesheetMonthlyPatternPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsTimesheetMonthlyPatternPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.insights import GetInsightsTimesheetMonthlyPatternPeriodRequestPeriod

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.insights.get_timesheet_monthly_pattern(
            period=GetInsightsTimesheetMonthlyPatternPeriodRequestPeriod.ONE_YEAR,
        )
        """
        _response = self._raw_client.get_timesheet_monthly_pattern(period, request_options=request_options)
        return _response.data

    def get_timesheet_weekly_pattern(
        self,
        period: GetInsightsTimesheetWeeklyPatternPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsTimesheetWeeklyPatternPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.insights import GetInsightsTimesheetWeeklyPatternPeriodRequestPeriod

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.insights.get_timesheet_weekly_pattern(
            period=GetInsightsTimesheetWeeklyPatternPeriodRequestPeriod.ONE_YEAR,
        )
        """
        _response = self._raw_client.get_timesheet_weekly_pattern(period, request_options=request_options)
        return _response.data


class AsyncInsightsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawInsightsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawInsightsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawInsightsClient
        """
        return self._raw_client

    async def get_leave_request_summary(
        self,
        period: GetInsightsLeaveSummaryPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsLeaveSummaryPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.insights import GetInsightsLeaveSummaryPeriodRequestPeriod

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.insights.get_leave_request_summary(
                period=GetInsightsLeaveSummaryPeriodRequestPeriod.ONE_YEAR,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_leave_request_summary(period, request_options=request_options)
        return _response.data

    async def get_leave_monthly_pattern(
        self,
        period: GetInsightsLeaveMonthlyPatternPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsLeaveMonthlyPatternPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.insights import GetInsightsLeaveMonthlyPatternPeriodRequestPeriod

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.insights.get_leave_monthly_pattern(
                period=GetInsightsLeaveMonthlyPatternPeriodRequestPeriod.ONE_YEAR,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_leave_monthly_pattern(period, request_options=request_options)
        return _response.data

    async def get_leave_weekly_pattern(
        self,
        period: GetInsightsLeaveWeeklyPatternPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsLeaveWeeklyPatternPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.insights import GetInsightsLeaveWeeklyPatternPeriodRequestPeriod

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.insights.get_leave_weekly_pattern(
                period=GetInsightsLeaveWeeklyPatternPeriodRequestPeriod.ONE_YEAR,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_leave_weekly_pattern(period, request_options=request_options)
        return _response.data

    async def get_leave_type_distribution(
        self,
        period: GetInsightsLeaveTypeDistributionPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsLeaveTypeDistributionPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.insights import GetInsightsLeaveTypeDistributionPeriodRequestPeriod

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.insights.get_leave_type_distribution(
                period=GetInsightsLeaveTypeDistributionPeriodRequestPeriod.ONE_YEAR,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_leave_type_distribution(period, request_options=request_options)
        return _response.data

    async def get_leave_by_department(
        self,
        period: GetInsightsLeaveByDepartmentPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsLeaveByDepartmentPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.insights import GetInsightsLeaveByDepartmentPeriodRequestPeriod

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.insights.get_leave_by_department(
                period=GetInsightsLeaveByDepartmentPeriodRequestPeriod.ONE_YEAR,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_leave_by_department(period, request_options=request_options)
        return _response.data

    async def get_attendance_summary(
        self,
        period: GetInsightsAttendanceSummaryPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsAttendanceSummaryPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.insights import GetInsightsAttendanceSummaryPeriodRequestPeriod

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.insights.get_attendance_summary(
                period=GetInsightsAttendanceSummaryPeriodRequestPeriod.ONE_YEAR,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_attendance_summary(period, request_options=request_options)
        return _response.data

    async def get_attendance_monthly_pattern(
        self,
        period: GetInsightsAttendanceMonthlyPatternPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsAttendanceMonthlyPatternPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.insights import GetInsightsAttendanceMonthlyPatternPeriodRequestPeriod

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.insights.get_attendance_monthly_pattern(
                period=GetInsightsAttendanceMonthlyPatternPeriodRequestPeriod.ONE_YEAR,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_attendance_monthly_pattern(period, request_options=request_options)
        return _response.data

    async def get_attendance_weekly_pattern(
        self,
        period: GetInsightsAttendanceWeeklyPatternPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsAttendanceWeeklyPatternPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.insights import GetInsightsAttendanceWeeklyPatternPeriodRequestPeriod

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.insights.get_attendance_weekly_pattern(
                period=GetInsightsAttendanceWeeklyPatternPeriodRequestPeriod.ONE_YEAR,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_attendance_weekly_pattern(period, request_options=request_options)
        return _response.data

    async def get_timesheet_summary(
        self,
        period: GetInsightsTimesheetSummaryPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsTimesheetSummaryPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.insights import GetInsightsTimesheetSummaryPeriodRequestPeriod

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.insights.get_timesheet_summary(
                period=GetInsightsTimesheetSummaryPeriodRequestPeriod.ONE_YEAR,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_timesheet_summary(period, request_options=request_options)
        return _response.data

    async def get_timesheet_monthly_pattern(
        self,
        period: GetInsightsTimesheetMonthlyPatternPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsTimesheetMonthlyPatternPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.insights import GetInsightsTimesheetMonthlyPatternPeriodRequestPeriod

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.insights.get_timesheet_monthly_pattern(
                period=GetInsightsTimesheetMonthlyPatternPeriodRequestPeriod.ONE_YEAR,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_timesheet_monthly_pattern(period, request_options=request_options)
        return _response.data

    async def get_timesheet_weekly_pattern(
        self,
        period: GetInsightsTimesheetWeeklyPatternPeriodRequestPeriod,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        period : GetInsightsTimesheetWeeklyPatternPeriodRequestPeriod
            Time period for analytics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.insights import GetInsightsTimesheetWeeklyPatternPeriodRequestPeriod

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.insights.get_timesheet_weekly_pattern(
                period=GetInsightsTimesheetWeeklyPatternPeriodRequestPeriod.ONE_YEAR,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_timesheet_weekly_pattern(period, request_options=request_options)
        return _response.data
