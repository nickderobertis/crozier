

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.holiday_response import HolidayResponse
from ..types.schedule_preview_response import SchedulePreviewResponse
from ..types.schedule_request import ScheduleRequest
from .raw_client import AsyncRawSchedulesClient, RawSchedulesClient


OMIT = typing.cast(typing.Any, ...)


class SchedulesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSchedulesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSchedulesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSchedulesClient
        """
        return self._raw_client

    def get_holiday_calendars(self, *, request_options: typing.Optional[RequestOptions] = None) -> HolidayResponse:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HolidayResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.schedules.get_holiday_calendars()
        """
        _response = self._raw_client.get_holiday_calendars(request_options=request_options)
        return _response.data

    def get_holiday_calendar(
        self,
        key: str,
        *,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HolidayResponse:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        key : str

        from_ : typing.Optional[dt.date]
            From date in ISO format

        to : typing.Optional[dt.date]
            To date in ISO format

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HolidayResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.schedules.get_holiday_calendar(
            key="key",
        )
        """
        _response = self._raw_client.get_holiday_calendar(key, from_=from_, to=to, request_options=request_options)
        return _response.data

    def preview_schedule(
        self, *, schedule: ScheduleRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> SchedulePreviewResponse:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        schedule : ScheduleRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SchedulePreviewResponse


        Examples
        --------
        from fern import FernApi, ScheduleRequest, ScheduleTrigger_Cron

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.schedules.preview_schedule(
            schedule=ScheduleRequest(
                trigger=ScheduleTrigger_Cron(
                    cron="0 0 * * *",
                ),
            ),
        )
        """
        _response = self._raw_client.preview_schedule(schedule=schedule, request_options=request_options)
        return _response.data

    def get_timezones(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.schedules.get_timezones()
        """
        _response = self._raw_client.get_timezones(request_options=request_options)
        return _response.data


class AsyncSchedulesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSchedulesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSchedulesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSchedulesClient
        """
        return self._raw_client

    async def get_holiday_calendars(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HolidayResponse:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HolidayResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.schedules.get_holiday_calendars()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_holiday_calendars(request_options=request_options)
        return _response.data

    async def get_holiday_calendar(
        self,
        key: str,
        *,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HolidayResponse:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        key : str

        from_ : typing.Optional[dt.date]
            From date in ISO format

        to : typing.Optional[dt.date]
            To date in ISO format

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HolidayResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.schedules.get_holiday_calendar(
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_holiday_calendar(
            key, from_=from_, to=to, request_options=request_options
        )
        return _response.data

    async def preview_schedule(
        self, *, schedule: ScheduleRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> SchedulePreviewResponse:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        schedule : ScheduleRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SchedulePreviewResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ScheduleRequest, ScheduleTrigger_Cron

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.schedules.preview_schedule(
                schedule=ScheduleRequest(
                    trigger=ScheduleTrigger_Cron(
                        cron="0 0 * * *",
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preview_schedule(schedule=schedule, request_options=request_options)
        return _response.data

    async def get_timezones(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        **Required scope:** automation:workflows:read

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.schedules.get_timezones()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_timezones(request_options=request_options)
        return _response.data
