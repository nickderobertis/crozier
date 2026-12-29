

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.workout import Workout
from .raw_client import AsyncRawWorkoutsClient, RawWorkoutsClient


class WorkoutsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWorkoutsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWorkoutsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWorkoutsClient
        """
        return self._raw_client

    def generate_current_workout(
        self,
        user_id: str,
        *,
        date: typing.Optional[dt.date] = None,
        week_number: typing.Optional[int] = None,
        day_slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workout:
        """
        Generate the current workout for a user (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        date : typing.Optional[dt.date]
            Override workout date (YYYY-MM-DD)

        week_number : typing.Optional[int]
            Override week number

        day_slug : typing.Optional[str]
            Override day slug

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workout
            Generated workout

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.workouts.generate_current_workout(
            user_id="userId",
        )
        """
        _response = self._raw_client.generate_current_workout(
            user_id, date=date, week_number=week_number, day_slug=day_slug, request_options=request_options
        )
        return _response.data

    def preview_a_workout(
        self, user_id: str, *, week: int, day: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Workout:
        """
        Preview a workout for a specific week/day without state advancement (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        week : int
            Week number to preview

        day : str
            Day slug to preview

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workout
            Preview workout

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.workouts.preview_a_workout(
            user_id="userId",
            week=1,
            day="day",
        )
        """
        _response = self._raw_client.preview_a_workout(user_id, week=week, day=day, request_options=request_options)
        return _response.data


class AsyncWorkoutsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWorkoutsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWorkoutsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWorkoutsClient
        """
        return self._raw_client

    async def generate_current_workout(
        self,
        user_id: str,
        *,
        date: typing.Optional[dt.date] = None,
        week_number: typing.Optional[int] = None,
        day_slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workout:
        """
        Generate the current workout for a user (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        date : typing.Optional[dt.date]
            Override workout date (YYYY-MM-DD)

        week_number : typing.Optional[int]
            Override week number

        day_slug : typing.Optional[str]
            Override day slug

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workout
            Generated workout

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workouts.generate_current_workout(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_current_workout(
            user_id, date=date, week_number=week_number, day_slug=day_slug, request_options=request_options
        )
        return _response.data

    async def preview_a_workout(
        self, user_id: str, *, week: int, day: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Workout:
        """
        Preview a workout for a specific week/day without state advancement (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        week : int
            Week number to preview

        day : str
            Day slug to preview

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workout
            Preview workout

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workouts.preview_a_workout(
                user_id="userId",
                week=1,
                day="day",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preview_a_workout(
            user_id, week=week, day=day, request_options=request_options
        )
        return _response.data
