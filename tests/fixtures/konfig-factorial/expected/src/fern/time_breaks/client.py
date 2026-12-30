

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.attendance import Attendance
from .raw_client import AsyncRawTimeBreaksClient, RawTimeBreaksClient


OMIT = typing.cast(typing.Any, ...)


class TimeBreaksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTimeBreaksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTimeBreaksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTimeBreaksClient
        """
        return self._raw_client

    def start_a_break(
        self,
        *,
        now: str,
        employee_id: int,
        observations: typing.Optional[str] = OMIT,
        time_settings_break_configuration_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attendance:
        """
        Start a break

        Parameters
        ----------
        now : str

        employee_id : int

        observations : typing.Optional[str]

        time_settings_break_configuration_id : typing.Optional[int]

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
        client.time_breaks.start_a_break(
            now="2022-06-23T11:00:00.000+00:00",
            employee_id=3,
        )
        """
        _response = self._raw_client.start_a_break(
            now=now,
            employee_id=employee_id,
            observations=observations,
            time_settings_break_configuration_id=time_settings_break_configuration_id,
            request_options=request_options,
        )
        return _response.data

    def end_a_break(
        self,
        *,
        now: str,
        employee_id: int,
        observations: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attendance:
        """
        End a break

        Parameters
        ----------
        now : str

        employee_id : int

        observations : typing.Optional[str]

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
        client.time_breaks.end_a_break(
            now="2022-06-23T11:00:00.000+00:00",
            employee_id=3,
        )
        """
        _response = self._raw_client.end_a_break(
            now=now, employee_id=employee_id, observations=observations, request_options=request_options
        )
        return _response.data

    def create_a_break(
        self,
        *,
        employee_id: int,
        break_start: str,
        break_end: str,
        observations: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attendance:
        """
        Creates a break with the break_start and break_end time

        Parameters
        ----------
        employee_id : int

        break_start : str

        break_end : str

        observations : typing.Optional[str]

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
        client.time_breaks.create_a_break(
            employee_id=5,
            break_start="2022-06-23T12:12:01-02:00",
            break_end="2022-06-23T13:12:01-02:00",
        )
        """
        _response = self._raw_client.create_a_break(
            employee_id=employee_id,
            break_start=break_start,
            break_end=break_end,
            observations=observations,
            request_options=request_options,
        )
        return _response.data


class AsyncTimeBreaksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTimeBreaksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTimeBreaksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTimeBreaksClient
        """
        return self._raw_client

    async def start_a_break(
        self,
        *,
        now: str,
        employee_id: int,
        observations: typing.Optional[str] = OMIT,
        time_settings_break_configuration_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attendance:
        """
        Start a break

        Parameters
        ----------
        now : str

        employee_id : int

        observations : typing.Optional[str]

        time_settings_break_configuration_id : typing.Optional[int]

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
            await client.time_breaks.start_a_break(
                now="2022-06-23T11:00:00.000+00:00",
                employee_id=3,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_a_break(
            now=now,
            employee_id=employee_id,
            observations=observations,
            time_settings_break_configuration_id=time_settings_break_configuration_id,
            request_options=request_options,
        )
        return _response.data

    async def end_a_break(
        self,
        *,
        now: str,
        employee_id: int,
        observations: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attendance:
        """
        End a break

        Parameters
        ----------
        now : str

        employee_id : int

        observations : typing.Optional[str]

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
            await client.time_breaks.end_a_break(
                now="2022-06-23T11:00:00.000+00:00",
                employee_id=3,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.end_a_break(
            now=now, employee_id=employee_id, observations=observations, request_options=request_options
        )
        return _response.data

    async def create_a_break(
        self,
        *,
        employee_id: int,
        break_start: str,
        break_end: str,
        observations: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attendance:
        """
        Creates a break with the break_start and break_end time

        Parameters
        ----------
        employee_id : int

        break_start : str

        break_end : str

        observations : typing.Optional[str]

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
            await client.time_breaks.create_a_break(
                employee_id=5,
                break_start="2022-06-23T12:12:01-02:00",
                break_end="2022-06-23T13:12:01-02:00",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_break(
            employee_id=employee_id,
            break_start=break_start,
            break_end=break_end,
            observations=observations,
            request_options=request_options,
        )
        return _response.data
