

import datetime as dt
import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawLeaveClient, RawLeaveClient
from .types.get_leave_details_id_response import GetLeaveDetailsIdResponse
from .types.get_leave_direct_reports_pending_response import GetLeaveDirectReportsPendingResponse
from .types.get_leave_direct_reports_response import GetLeaveDirectReportsResponse
from .types.leave_request_days_value import LeaveRequestDaysValue
from .types.post_leave_id_approve_response import PostLeaveIdApproveResponse
from .types.post_leave_id_reject_response import PostLeaveIdRejectResponse


OMIT = typing.cast(typing.Any, ...)


class LeaveClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLeaveClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLeaveClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLeaveClient
        """
        return self._raw_client

    def get_all_leave_requests(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        )
        client.leave.get_all_leave_requests()
        """
        _response = self._raw_client.get_all_leave_requests(request_options=request_options)
        return _response.data

    def get_leave_request_details(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
        )
        client.leave.get_leave_request_details(
            id=1,
        )
        """
        _response = self._raw_client.get_leave_request_details(id, request_options=request_options)
        return _response.data

    def get_leave_entitlement(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Get current user's leave entitlement and balances

        Parameters
        ----------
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
        )
        client.leave.get_leave_entitlement()
        """
        _response = self._raw_client.get_leave_entitlement(request_options=request_options)
        return _response.data

    def check_leave_availability(
        self,
        leave_type: int,
        start_date: dt.date,
        end_date: dt.date,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        leave_type : int

        start_date : dt.date

        end_date : dt.date

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.leave.check_leave_availability(
            leave_type=1,
            start_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            end_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
        )
        """
        _response = self._raw_client.check_leave_availability(
            leave_type, start_date, end_date, request_options=request_options
        )
        return _response.data

    def apply_for_leave(
        self,
        *,
        leave_type: typing.Optional[int] = OMIT,
        start: typing.Optional[dt.date] = OMIT,
        end: typing.Optional[dt.date] = OMIT,
        details: typing.Optional[str] = OMIT,
        attachment: typing.Optional[str] = OMIT,
        days: typing.Optional[typing.Dict[str, LeaveRequestDaysValue]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        leave_type : typing.Optional[int]

        start : typing.Optional[dt.date]

        end : typing.Optional[dt.date]

        details : typing.Optional[str]

        attachment : typing.Optional[str]

        days : typing.Optional[typing.Dict[str, LeaveRequestDaysValue]]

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
        )
        client.leave.apply_for_leave()
        """
        _response = self._raw_client.apply_for_leave(
            leave_type=leave_type,
            start=start,
            end=end,
            details=details,
            attachment=attachment,
            days=days,
            request_options=request_options,
        )
        return _response.data

    def apply_for_leave_on_behalf_of_an_employee_admin(
        self,
        *,
        employee_id: int,
        leave_type: int,
        start: dt.date,
        end: dt.date,
        days: typing.Dict[str, str],
        details: typing.Optional[str] = OMIT,
        attachment: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Admin-only. Creates a leave request for the specified `employeeId` (not the caller). Same body as `/leave/apply` plus `employeeId`. Runs the normal balance/overlap logic, but the admin level bypasses balance and lock/notice-period checks. The `days` field is an object keyed by date (YYYYMMDD or YYYY-MM-DD) whose value is a leave-time-type string (`Full Day`, `Half Day - Morning`, `Half Day - Afternoon`, `1/2/3 Hours - Morning/Afternoon`).

        Parameters
        ----------
        employee_id : int

        leave_type : int
            LeaveType id (must be allowed for the employee).

        start : dt.date

        end : dt.date

        days : typing.Dict[str, str]

        details : typing.Optional[str]

        attachment : typing.Optional[str]
            Optional uploaded filename (from /leave/file-upload).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.leave.apply_for_leave_on_behalf_of_an_employee_admin(
            employee_id=1,
            leave_type=1,
            start=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            end=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            days={"20261215": "Full Day"},
        )
        """
        _response = self._raw_client.apply_for_leave_on_behalf_of_an_employee_admin(
            employee_id=employee_id,
            leave_type=leave_type,
            start=start,
            end=end,
            days=days,
            details=details,
            attachment=attachment,
            request_options=request_options,
        )
        return _response.data

    def upload_leave_attachment(
        self, *, file: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        file : typing.Optional[core.File]
            See core.File for more documentation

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
        )
        client.leave.upload_leave_attachment()
        """
        _response = self._raw_client.upload_leave_attachment(file=file, request_options=request_options)
        return _response.data

    def get_direct_reports_leave_requests(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetLeaveDirectReportsResponse:
        """
        Get all leave requests from employees who have the current user as their supervisor

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetLeaveDirectReportsResponse
            List of leave requests from direct reports

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.leave.get_direct_reports_leave_requests()
        """
        _response = self._raw_client.get_direct_reports_leave_requests(request_options=request_options)
        return _response.data

    def get_pending_direct_reports_leave_requests(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetLeaveDirectReportsPendingResponse:
        """
        Get only pending leave requests from employees who have the current user as their supervisor

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetLeaveDirectReportsPendingResponse
            List of pending leave requests from direct reports

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.leave.get_pending_direct_reports_leave_requests()
        """
        _response = self._raw_client.get_pending_direct_reports_leave_requests(request_options=request_options)
        return _response.data

    def get_leave_details(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetLeaveDetailsIdResponse:
        """
        Get detailed information about a specific leave request including leave type, leave period, leave days, current balance, and logs

        Parameters
        ----------
        id : int
            Leave request ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetLeaveDetailsIdResponse
            Leave details retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.leave.get_leave_details(
            id=1,
        )
        """
        _response = self._raw_client.get_leave_details(id, request_options=request_options)
        return _response.data

    def approve_leave_request(
        self,
        id: int,
        *,
        reason: typing.Optional[str] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostLeaveIdApproveResponse:
        """
        Approve a pending leave request. Only supervisors or authorized approvers can approve leave requests. The note is stored in the leave log (same as web interface).

        Parameters
        ----------
        id : int
            Leave request ID

        reason : typing.Optional[str]
            Approval note (stored in leave log)

        note : typing.Optional[str]
            Alias for reason - approval note (stored in leave log)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostLeaveIdApproveResponse
            Leave request approved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.leave.approve_leave_request(
            id=1,
        )
        """
        _response = self._raw_client.approve_leave_request(
            id, reason=reason, note=note, request_options=request_options
        )
        return _response.data

    def reject_leave_request(
        self,
        id: int,
        *,
        reason: typing.Optional[str] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostLeaveIdRejectResponse:
        """
        Reject a pending leave request. Only supervisors or authorized approvers can reject leave requests. The note is stored in the leave log (same as web interface).

        Parameters
        ----------
        id : int
            Leave request ID

        reason : typing.Optional[str]
            Rejection reason (stored in leave log)

        note : typing.Optional[str]
            Alias for reason - rejection reason (stored in leave log)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostLeaveIdRejectResponse
            Leave request rejected successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.leave.reject_leave_request(
            id=1,
        )
        """
        _response = self._raw_client.reject_leave_request(id, reason=reason, note=note, request_options=request_options)
        return _response.data


class AsyncLeaveClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLeaveClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLeaveClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLeaveClient
        """
        return self._raw_client

    async def get_all_leave_requests(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        )


        async def main() -> None:
            await client.leave.get_all_leave_requests()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_leave_requests(request_options=request_options)
        return _response.data

    async def get_leave_request_details(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
        )


        async def main() -> None:
            await client.leave.get_leave_request_details(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_leave_request_details(id, request_options=request_options)
        return _response.data

    async def get_leave_entitlement(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Get current user's leave entitlement and balances

        Parameters
        ----------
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
        )


        async def main() -> None:
            await client.leave.get_leave_entitlement()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_leave_entitlement(request_options=request_options)
        return _response.data

    async def check_leave_availability(
        self,
        leave_type: int,
        start_date: dt.date,
        end_date: dt.date,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        leave_type : int

        start_date : dt.date

        end_date : dt.date

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.leave.check_leave_availability(
                leave_type=1,
                start_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                end_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_leave_availability(
            leave_type, start_date, end_date, request_options=request_options
        )
        return _response.data

    async def apply_for_leave(
        self,
        *,
        leave_type: typing.Optional[int] = OMIT,
        start: typing.Optional[dt.date] = OMIT,
        end: typing.Optional[dt.date] = OMIT,
        details: typing.Optional[str] = OMIT,
        attachment: typing.Optional[str] = OMIT,
        days: typing.Optional[typing.Dict[str, LeaveRequestDaysValue]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        leave_type : typing.Optional[int]

        start : typing.Optional[dt.date]

        end : typing.Optional[dt.date]

        details : typing.Optional[str]

        attachment : typing.Optional[str]

        days : typing.Optional[typing.Dict[str, LeaveRequestDaysValue]]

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
        )


        async def main() -> None:
            await client.leave.apply_for_leave()


        asyncio.run(main())
        """
        _response = await self._raw_client.apply_for_leave(
            leave_type=leave_type,
            start=start,
            end=end,
            details=details,
            attachment=attachment,
            days=days,
            request_options=request_options,
        )
        return _response.data

    async def apply_for_leave_on_behalf_of_an_employee_admin(
        self,
        *,
        employee_id: int,
        leave_type: int,
        start: dt.date,
        end: dt.date,
        days: typing.Dict[str, str],
        details: typing.Optional[str] = OMIT,
        attachment: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Admin-only. Creates a leave request for the specified `employeeId` (not the caller). Same body as `/leave/apply` plus `employeeId`. Runs the normal balance/overlap logic, but the admin level bypasses balance and lock/notice-period checks. The `days` field is an object keyed by date (YYYYMMDD or YYYY-MM-DD) whose value is a leave-time-type string (`Full Day`, `Half Day - Morning`, `Half Day - Afternoon`, `1/2/3 Hours - Morning/Afternoon`).

        Parameters
        ----------
        employee_id : int

        leave_type : int
            LeaveType id (must be allowed for the employee).

        start : dt.date

        end : dt.date

        days : typing.Dict[str, str]

        details : typing.Optional[str]

        attachment : typing.Optional[str]
            Optional uploaded filename (from /leave/file-upload).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.leave.apply_for_leave_on_behalf_of_an_employee_admin(
                employee_id=1,
                leave_type=1,
                start=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                end=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                days={"20261215": "Full Day"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.apply_for_leave_on_behalf_of_an_employee_admin(
            employee_id=employee_id,
            leave_type=leave_type,
            start=start,
            end=end,
            days=days,
            details=details,
            attachment=attachment,
            request_options=request_options,
        )
        return _response.data

    async def upload_leave_attachment(
        self, *, file: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        file : typing.Optional[core.File]
            See core.File for more documentation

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
        )


        async def main() -> None:
            await client.leave.upload_leave_attachment()


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_leave_attachment(file=file, request_options=request_options)
        return _response.data

    async def get_direct_reports_leave_requests(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetLeaveDirectReportsResponse:
        """
        Get all leave requests from employees who have the current user as their supervisor

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetLeaveDirectReportsResponse
            List of leave requests from direct reports

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.leave.get_direct_reports_leave_requests()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_direct_reports_leave_requests(request_options=request_options)
        return _response.data

    async def get_pending_direct_reports_leave_requests(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetLeaveDirectReportsPendingResponse:
        """
        Get only pending leave requests from employees who have the current user as their supervisor

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetLeaveDirectReportsPendingResponse
            List of pending leave requests from direct reports

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.leave.get_pending_direct_reports_leave_requests()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_pending_direct_reports_leave_requests(request_options=request_options)
        return _response.data

    async def get_leave_details(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetLeaveDetailsIdResponse:
        """
        Get detailed information about a specific leave request including leave type, leave period, leave days, current balance, and logs

        Parameters
        ----------
        id : int
            Leave request ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetLeaveDetailsIdResponse
            Leave details retrieved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.leave.get_leave_details(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_leave_details(id, request_options=request_options)
        return _response.data

    async def approve_leave_request(
        self,
        id: int,
        *,
        reason: typing.Optional[str] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostLeaveIdApproveResponse:
        """
        Approve a pending leave request. Only supervisors or authorized approvers can approve leave requests. The note is stored in the leave log (same as web interface).

        Parameters
        ----------
        id : int
            Leave request ID

        reason : typing.Optional[str]
            Approval note (stored in leave log)

        note : typing.Optional[str]
            Alias for reason - approval note (stored in leave log)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostLeaveIdApproveResponse
            Leave request approved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.leave.approve_leave_request(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.approve_leave_request(
            id, reason=reason, note=note, request_options=request_options
        )
        return _response.data

    async def reject_leave_request(
        self,
        id: int,
        *,
        reason: typing.Optional[str] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostLeaveIdRejectResponse:
        """
        Reject a pending leave request. Only supervisors or authorized approvers can reject leave requests. The note is stored in the leave log (same as web interface).

        Parameters
        ----------
        id : int
            Leave request ID

        reason : typing.Optional[str]
            Rejection reason (stored in leave log)

        note : typing.Optional[str]
            Alias for reason - rejection reason (stored in leave log)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostLeaveIdRejectResponse
            Leave request rejected successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.leave.reject_leave_request(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reject_leave_request(
            id, reason=reason, note=note, request_options=request_options
        )
        return _response.data
