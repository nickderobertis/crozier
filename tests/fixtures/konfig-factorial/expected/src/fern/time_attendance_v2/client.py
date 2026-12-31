

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.attendance import Attendance
from .raw_client import AsyncRawTimeAttendanceV2Client, RawTimeAttendanceV2Client
from .types.post_v2time_attendance_request_location_type import PostV2TimeAttendanceRequestLocationType


OMIT = typing.cast(typing.Any, ...)


class TimeAttendanceV2Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTimeAttendanceV2Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTimeAttendanceV2Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTimeAttendanceV2Client
        """
        return self._raw_client

    def get_attendance_from_a_company(
        self,
        *,
        employee_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        date_from: typing.Optional[str] = None,
        date_to: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Attendance]:
        """
        Get attendance from a company

        Parameters
        ----------
        employee_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employees id array

        date_from : typing.Optional[str]
            It should be a valid date following the format YYYY-MM-DD

        date_to : typing.Optional[str]
            It should be a valid date following the format YYYY-MM-DD

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Attendance]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_attendance_v2.get_attendance_from_a_company(
            date_from="2023-01-03",
            date_to="2023-01-04",
        )
        """
        _response = self._raw_client.get_attendance_from_a_company(
            employee_ids=employee_ids, date_from=date_from, date_to=date_to, request_options=request_options
        )
        return _response.data

    def create_attendance(
        self,
        *,
        employee_id: int,
        clock_in: str,
        clock_out: str,
        observations: typing.Optional[str] = OMIT,
        location_type: typing.Optional[PostV2TimeAttendanceRequestLocationType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attendance:
        """
        Creates Attendance

        Parameters
        ----------
        employee_id : int

        clock_in : str

        clock_out : str

        observations : typing.Optional[str]

        location_type : typing.Optional[PostV2TimeAttendanceRequestLocationType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Attendance
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_attendance_v2.create_attendance(
            employee_id=5,
            clock_in="2019-01-01T12:12:01-02:00",
            clock_out="2019-01-01T14:12:01-02:00",
        )
        """
        _response = self._raw_client.create_attendance(
            employee_id=employee_id,
            clock_in=clock_in,
            clock_out=clock_out,
            observations=observations,
            location_type=location_type,
            request_options=request_options,
        )
        return _response.data


class AsyncTimeAttendanceV2Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTimeAttendanceV2Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTimeAttendanceV2Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTimeAttendanceV2Client
        """
        return self._raw_client

    async def get_attendance_from_a_company(
        self,
        *,
        employee_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        date_from: typing.Optional[str] = None,
        date_to: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Attendance]:
        """
        Get attendance from a company

        Parameters
        ----------
        employee_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employees id array

        date_from : typing.Optional[str]
            It should be a valid date following the format YYYY-MM-DD

        date_to : typing.Optional[str]
            It should be a valid date following the format YYYY-MM-DD

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Attendance]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.time_attendance_v2.get_attendance_from_a_company(
                date_from="2023-01-03",
                date_to="2023-01-04",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_attendance_from_a_company(
            employee_ids=employee_ids, date_from=date_from, date_to=date_to, request_options=request_options
        )
        return _response.data

    async def create_attendance(
        self,
        *,
        employee_id: int,
        clock_in: str,
        clock_out: str,
        observations: typing.Optional[str] = OMIT,
        location_type: typing.Optional[PostV2TimeAttendanceRequestLocationType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attendance:
        """
        Creates Attendance

        Parameters
        ----------
        employee_id : int

        clock_in : str

        clock_out : str

        observations : typing.Optional[str]

        location_type : typing.Optional[PostV2TimeAttendanceRequestLocationType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Attendance
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.time_attendance_v2.create_attendance(
                employee_id=5,
                clock_in="2019-01-01T12:12:01-02:00",
                clock_out="2019-01-01T14:12:01-02:00",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_attendance(
            employee_id=employee_id,
            clock_in=clock_in,
            clock_out=clock_out,
            observations=observations,
            location_type=location_type,
            request_options=request_options,
        )
        return _response.data
