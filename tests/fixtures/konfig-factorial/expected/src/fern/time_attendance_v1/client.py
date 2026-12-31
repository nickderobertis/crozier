

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.shift import Shift
from .raw_client import AsyncRawTimeAttendanceV1Client, RawTimeAttendanceV1Client
from .types.post_v1time_shifts_clock_in_request_location_type import PostV1TimeShiftsClockInRequestLocationType


OMIT = typing.cast(typing.Any, ...)


class TimeAttendanceV1Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTimeAttendanceV1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTimeAttendanceV1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTimeAttendanceV1Client
        """
        return self._raw_client

    def get_shifts_time_registries_from_a_company(
        self,
        *,
        year: typing.Optional[str] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Shift]:
        """
        Get shifts (time registries) from a company

        Parameters
        ----------
        year : typing.Optional[str]
            It should be valid year in the format `YYYY`

        month : typing.Optional[str]
            It should be valid month in the calendar ranging rom `01 to 12`. The month format is `MM`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Shift]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_attendance_v1.get_shifts_time_registries_from_a_company(
            year="2022",
            month="11",
        )
        """
        _response = self._raw_client.get_shifts_time_registries_from_a_company(
            year=year, month=month, request_options=request_options
        )
        return _response.data

    def clock_in(
        self,
        *,
        employee_id: int,
        now: str,
        observations: typing.Optional[str] = OMIT,
        location_type: typing.Optional[PostV1TimeShiftsClockInRequestLocationType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Shift:
        """
        Creates a shift (time registry) for the current user with the clock_in time of the request and nil clock_out

        Parameters
        ----------
        employee_id : int

        now : str

        observations : typing.Optional[str]

        location_type : typing.Optional[PostV1TimeShiftsClockInRequestLocationType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Shift
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_attendance_v1.clock_in(
            employee_id=5,
            now="2019-01-01T12:12:01-02:00",
        )
        """
        _response = self._raw_client.clock_in(
            employee_id=employee_id,
            now=now,
            observations=observations,
            location_type=location_type,
            request_options=request_options,
        )
        return _response.data

    def clock_out(
        self,
        *,
        employee_id: int,
        now: str,
        observations: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Shift:
        """
        Updates a shift (time registry) for the current user with the clock_out time of the request. It will fail if the user wasn't previously clocked in.

        Parameters
        ----------
        employee_id : int

        now : str

        observations : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Shift
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_attendance_v1.clock_out(
            employee_id=5,
            now="2019-01-01T12:12:01-02:00",
        )
        """
        _response = self._raw_client.clock_out(
            employee_id=employee_id, now=now, observations=observations, request_options=request_options
        )
        return _response.data

    def toggle(self, *, employee_id: int, now: str, request_options: typing.Optional[RequestOptions] = None) -> Shift:
        """
        Updates a shift (time registry) for the current user with the time of the request. It will clock out if the user wasn't previously clocked in. Else it will clock in.

        Parameters
        ----------
        employee_id : int

        now : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Shift
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_attendance_v1.toggle(
            employee_id=5,
            now="2019-01-01T12:12:01-02:00",
        )
        """
        _response = self._raw_client.toggle(employee_id=employee_id, now=now, request_options=request_options)
        return _response.data

    def update_shift_time_registry(
        self,
        id: str,
        *,
        clock_in: typing.Optional[str] = OMIT,
        clock_out: typing.Optional[str] = OMIT,
        observations: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Shift:
        """
        Updates a shift (time registry).

        Parameters
        ----------
        id : str
            (Required)

        clock_in : typing.Optional[str]

        clock_out : typing.Optional[str]

        observations : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Shift
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_attendance_v1.update_shift_time_registry(
            id="id",
        )
        """
        _response = self._raw_client.update_shift_time_registry(
            id, clock_in=clock_in, clock_out=clock_out, observations=observations, request_options=request_options
        )
        return _response.data

    def delete_shift_time_registry(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Shift:
        """
        Delete Shift (time registry)

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Shift
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_attendance_v1.delete_shift_time_registry(
            id="id",
        )
        """
        _response = self._raw_client.delete_shift_time_registry(id, request_options=request_options)
        return _response.data


class AsyncTimeAttendanceV1Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTimeAttendanceV1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTimeAttendanceV1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTimeAttendanceV1Client
        """
        return self._raw_client

    async def get_shifts_time_registries_from_a_company(
        self,
        *,
        year: typing.Optional[str] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Shift]:
        """
        Get shifts (time registries) from a company

        Parameters
        ----------
        year : typing.Optional[str]
            It should be valid year in the format `YYYY`

        month : typing.Optional[str]
            It should be valid month in the calendar ranging rom `01 to 12`. The month format is `MM`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Shift]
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
            await client.time_attendance_v1.get_shifts_time_registries_from_a_company(
                year="2022",
                month="11",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_shifts_time_registries_from_a_company(
            year=year, month=month, request_options=request_options
        )
        return _response.data

    async def clock_in(
        self,
        *,
        employee_id: int,
        now: str,
        observations: typing.Optional[str] = OMIT,
        location_type: typing.Optional[PostV1TimeShiftsClockInRequestLocationType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Shift:
        """
        Creates a shift (time registry) for the current user with the clock_in time of the request and nil clock_out

        Parameters
        ----------
        employee_id : int

        now : str

        observations : typing.Optional[str]

        location_type : typing.Optional[PostV1TimeShiftsClockInRequestLocationType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Shift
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
            await client.time_attendance_v1.clock_in(
                employee_id=5,
                now="2019-01-01T12:12:01-02:00",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clock_in(
            employee_id=employee_id,
            now=now,
            observations=observations,
            location_type=location_type,
            request_options=request_options,
        )
        return _response.data

    async def clock_out(
        self,
        *,
        employee_id: int,
        now: str,
        observations: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Shift:
        """
        Updates a shift (time registry) for the current user with the clock_out time of the request. It will fail if the user wasn't previously clocked in.

        Parameters
        ----------
        employee_id : int

        now : str

        observations : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Shift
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
            await client.time_attendance_v1.clock_out(
                employee_id=5,
                now="2019-01-01T12:12:01-02:00",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clock_out(
            employee_id=employee_id, now=now, observations=observations, request_options=request_options
        )
        return _response.data

    async def toggle(
        self, *, employee_id: int, now: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Shift:
        """
        Updates a shift (time registry) for the current user with the time of the request. It will clock out if the user wasn't previously clocked in. Else it will clock in.

        Parameters
        ----------
        employee_id : int

        now : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Shift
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
            await client.time_attendance_v1.toggle(
                employee_id=5,
                now="2019-01-01T12:12:01-02:00",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.toggle(employee_id=employee_id, now=now, request_options=request_options)
        return _response.data

    async def update_shift_time_registry(
        self,
        id: str,
        *,
        clock_in: typing.Optional[str] = OMIT,
        clock_out: typing.Optional[str] = OMIT,
        observations: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Shift:
        """
        Updates a shift (time registry).

        Parameters
        ----------
        id : str
            (Required)

        clock_in : typing.Optional[str]

        clock_out : typing.Optional[str]

        observations : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Shift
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
            await client.time_attendance_v1.update_shift_time_registry(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_shift_time_registry(
            id, clock_in=clock_in, clock_out=clock_out, observations=observations, request_options=request_options
        )
        return _response.data

    async def delete_shift_time_registry(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Shift:
        """
        Delete Shift (time registry)

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Shift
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
            await client.time_attendance_v1.delete_shift_time_registry(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_shift_time_registry(id, request_options=request_options)
        return _response.data
