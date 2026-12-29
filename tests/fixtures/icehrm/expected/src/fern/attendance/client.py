

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.attendance import Attendance
from .raw_client import AsyncRawAttendanceClient, RawAttendanceClient


OMIT = typing.cast(typing.Any, ...)


class AttendanceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAttendanceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAttendanceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAttendanceClient
        """
        return self._raw_client

    def get_all_attendance_records(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Attendance]:
        """
        Returns attendance records including work_from_home status

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Attendance]
            List of attendance records

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.attendance.get_all_attendance_records()
        """
        _response = self._raw_client.get_all_attendance_records(request_options=request_options)
        return _response.data

    def create_attendance_entry(
        self,
        *,
        employee: typing.Optional[int] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        employee : typing.Optional[int]

        note : typing.Optional[str]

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
        client.attendance.create_attendance_entry()
        """
        _response = self._raw_client.create_attendance_entry(
            employee=employee, note=note, request_options=request_options
        )
        return _response.data

    def get_attendance_entry(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.attendance.get_attendance_entry(
            id=1,
        )
        """
        _response = self._raw_client.get_attendance_entry(id, request_options=request_options)
        return _response.data

    def delete_attendance_entry(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.attendance.delete_attendance_entry(
            id=1,
        )
        """
        _response = self._raw_client.delete_attendance_entry(id, request_options=request_options)
        return _response.data

    def employee_punch_in(
        self,
        *,
        employee: int,
        note: typing.Optional[str] = OMIT,
        in_time: typing.Optional[dt.datetime] = OMIT,
        latitude: typing.Optional[float] = OMIT,
        longitude: typing.Optional[float] = OMIT,
        work_from_home: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attendance:
        """
        Record employee punch-in with optional work from home flag

        Parameters
        ----------
        employee : int
            Employee ID

        note : typing.Optional[str]
            Optional note for the punch-in

        in_time : typing.Optional[dt.datetime]
            Punch-in time (defaults to current server time if not provided)

        latitude : typing.Optional[float]
            GPS latitude coordinate

        longitude : typing.Optional[float]
            GPS longitude coordinate

        work_from_home : typing.Optional[bool]
            Set to true if working from home, false for office (default false)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Attendance
            Punch in recorded successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.attendance.employee_punch_in(
            employee=1,
        )
        """
        _response = self._raw_client.employee_punch_in(
            employee=employee,
            note=note,
            in_time=in_time,
            latitude=latitude,
            longitude=longitude,
            work_from_home=work_from_home,
            request_options=request_options,
        )
        return _response.data

    def employee_punch_out(
        self,
        *,
        employee: typing.Optional[int] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        employee : typing.Optional[int]

        note : typing.Optional[str]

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
        client.attendance.employee_punch_out()
        """
        _response = self._raw_client.employee_punch_out(employee=employee, note=note, request_options=request_options)
        return _response.data

    def get_attendance_for_specific_employee(
        self, employee_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Attendance]:
        """
        Returns attendance records for a specific employee including work_from_home status

        Parameters
        ----------
        employee_id : int
            Employee ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Attendance]
            Employee attendance records

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.attendance.get_attendance_for_specific_employee(
            employee_id=1,
        )
        """
        _response = self._raw_client.get_attendance_for_specific_employee(employee_id, request_options=request_options)
        return _response.data

    def get_open_punch_in_for_employee(
        self, employee_id: int, date: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        employee_id : int
            Employee ID

        date : str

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
        client.attendance.get_open_punch_in_for_employee(
            employee_id=1,
            date="today",
        )
        """
        _response = self._raw_client.get_open_punch_in_for_employee(employee_id, date, request_options=request_options)
        return _response.data


class AsyncAttendanceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAttendanceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAttendanceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAttendanceClient
        """
        return self._raw_client

    async def get_all_attendance_records(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Attendance]:
        """
        Returns attendance records including work_from_home status

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Attendance]
            List of attendance records

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.attendance.get_all_attendance_records()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_attendance_records(request_options=request_options)
        return _response.data

    async def create_attendance_entry(
        self,
        *,
        employee: typing.Optional[int] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        employee : typing.Optional[int]

        note : typing.Optional[str]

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
            await client.attendance.create_attendance_entry()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_attendance_entry(
            employee=employee, note=note, request_options=request_options
        )
        return _response.data

    async def get_attendance_entry(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.attendance.get_attendance_entry(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_attendance_entry(id, request_options=request_options)
        return _response.data

    async def delete_attendance_entry(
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
            await client.attendance.delete_attendance_entry(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_attendance_entry(id, request_options=request_options)
        return _response.data

    async def employee_punch_in(
        self,
        *,
        employee: int,
        note: typing.Optional[str] = OMIT,
        in_time: typing.Optional[dt.datetime] = OMIT,
        latitude: typing.Optional[float] = OMIT,
        longitude: typing.Optional[float] = OMIT,
        work_from_home: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attendance:
        """
        Record employee punch-in with optional work from home flag

        Parameters
        ----------
        employee : int
            Employee ID

        note : typing.Optional[str]
            Optional note for the punch-in

        in_time : typing.Optional[dt.datetime]
            Punch-in time (defaults to current server time if not provided)

        latitude : typing.Optional[float]
            GPS latitude coordinate

        longitude : typing.Optional[float]
            GPS longitude coordinate

        work_from_home : typing.Optional[bool]
            Set to true if working from home, false for office (default false)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Attendance
            Punch in recorded successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.attendance.employee_punch_in(
                employee=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.employee_punch_in(
            employee=employee,
            note=note,
            in_time=in_time,
            latitude=latitude,
            longitude=longitude,
            work_from_home=work_from_home,
            request_options=request_options,
        )
        return _response.data

    async def employee_punch_out(
        self,
        *,
        employee: typing.Optional[int] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        employee : typing.Optional[int]

        note : typing.Optional[str]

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
            await client.attendance.employee_punch_out()


        asyncio.run(main())
        """
        _response = await self._raw_client.employee_punch_out(
            employee=employee, note=note, request_options=request_options
        )
        return _response.data

    async def get_attendance_for_specific_employee(
        self, employee_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Attendance]:
        """
        Returns attendance records for a specific employee including work_from_home status

        Parameters
        ----------
        employee_id : int
            Employee ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Attendance]
            Employee attendance records

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.attendance.get_attendance_for_specific_employee(
                employee_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_attendance_for_specific_employee(
            employee_id, request_options=request_options
        )
        return _response.data

    async def get_open_punch_in_for_employee(
        self, employee_id: int, date: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        employee_id : int
            Employee ID

        date : str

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
            await client.attendance.get_open_punch_in_for_employee(
                employee_id=1,
                date="today",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_open_punch_in_for_employee(
            employee_id, date, request_options=request_options
        )
        return _response.data
