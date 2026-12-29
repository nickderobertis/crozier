

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.paginated_weeks import PaginatedWeeks
from ..types.week import Week
from ..types.week_with_days import WeekWithDays
from .raw_client import AsyncRawWeeksClient, RawWeeksClient
from .types.delete_weeks_id_days_day_id_request_x_admin import DeleteWeeksIdDaysDayIdRequestXAdmin
from .types.delete_weeks_id_request_x_admin import DeleteWeeksIdRequestXAdmin
from .types.get_weeks_request_sort_by import GetWeeksRequestSortBy
from .types.get_weeks_request_sort_order import GetWeeksRequestSortOrder
from .types.post_weeks_id_days_request_x_admin import PostWeeksIdDaysRequestXAdmin
from .types.post_weeks_request_x_admin import PostWeeksRequestXAdmin
from .types.put_weeks_id_request_x_admin import PutWeeksIdRequestXAdmin


OMIT = typing.cast(typing.Any, ...)


class WeeksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWeeksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWeeksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWeeksClient
        """
        return self._raw_client

    def list_all_weeks(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        sort_by: typing.Optional[GetWeeksRequestSortBy] = None,
        sort_order: typing.Optional[GetWeeksRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedWeeks:
        """
        Parameters
        ----------
        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        sort_by : typing.Optional[GetWeeksRequestSortBy]

        sort_order : typing.Optional[GetWeeksRequestSortOrder]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedWeeks
            Paginated list of weeks

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.weeks.list_all_weeks()
        """
        _response = self._raw_client.list_all_weeks(
            page=page, page_size=page_size, sort_by=sort_by, sort_order=sort_order, request_options=request_options
        )
        return _response.data

    def create_a_week(
        self,
        *,
        cycle_id: str,
        week_number: int,
        admin: typing.Optional[PostWeeksRequestXAdmin] = None,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Week:
        """
        Create a new week (admin only)

        Parameters
        ----------
        cycle_id : str

        week_number : int

        admin : typing.Optional[PostWeeksRequestXAdmin]
            Set to "true" for admin privileges

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Week
            Week created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.weeks.create_a_week(
            cycle_id="cycleId",
            week_number=1,
        )
        """
        _response = self._raw_client.create_a_week(
            cycle_id=cycle_id, week_number=week_number, admin=admin, name=name, request_options=request_options
        )
        return _response.data

    def get_a_week_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> WeekWithDays:
        """
        Parameters
        ----------
        id : str
            Week ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WeekWithDays
            Week found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.weeks.get_a_week_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_a_week_by_id(id, request_options=request_options)
        return _response.data

    def update_a_week(
        self,
        id: str,
        *,
        admin: typing.Optional[PutWeeksIdRequestXAdmin] = None,
        week_number: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Week:
        """
        Update a week (admin only)

        Parameters
        ----------
        id : str
            Week ID

        admin : typing.Optional[PutWeeksIdRequestXAdmin]
            Set to "true" for admin privileges

        week_number : typing.Optional[int]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Week
            Week updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.weeks.update_a_week(
            id="id",
        )
        """
        _response = self._raw_client.update_a_week(
            id, admin=admin, week_number=week_number, name=name, request_options=request_options
        )
        return _response.data

    def delete_a_week(
        self,
        id: str,
        *,
        admin: typing.Optional[DeleteWeeksIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a week (admin only)

        Parameters
        ----------
        id : str
            Week ID

        admin : typing.Optional[DeleteWeeksIdRequestXAdmin]
            Set to "true" for admin privileges

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.weeks.delete_a_week(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_week(id, admin=admin, request_options=request_options)
        return _response.data

    def add_day_to_week(
        self,
        id: str,
        *,
        day_id: str,
        admin: typing.Optional[PostWeeksIdDaysRequestXAdmin] = None,
        position: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WeekWithDays:
        """
        Add a day to a week (admin only)

        Parameters
        ----------
        id : str
            Week ID

        day_id : str

        admin : typing.Optional[PostWeeksIdDaysRequestXAdmin]
            Set to "true" for admin privileges

        position : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WeekWithDays
            Day added to week

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.weeks.add_day_to_week(
            id="id",
            day_id="dayId",
        )
        """
        _response = self._raw_client.add_day_to_week(
            id, day_id=day_id, admin=admin, position=position, request_options=request_options
        )
        return _response.data

    def remove_day_from_week(
        self,
        id: str,
        day_id: str,
        *,
        admin: typing.Optional[DeleteWeeksIdDaysDayIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Remove a day from a week (admin only)

        Parameters
        ----------
        id : str
            Week ID

        day_id : str
            Day ID

        admin : typing.Optional[DeleteWeeksIdDaysDayIdRequestXAdmin]
            Set to "true" for admin privileges

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.weeks.remove_day_from_week(
            id="id",
            day_id="dayId",
        )
        """
        _response = self._raw_client.remove_day_from_week(id, day_id, admin=admin, request_options=request_options)
        return _response.data


class AsyncWeeksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWeeksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWeeksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWeeksClient
        """
        return self._raw_client

    async def list_all_weeks(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        sort_by: typing.Optional[GetWeeksRequestSortBy] = None,
        sort_order: typing.Optional[GetWeeksRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedWeeks:
        """
        Parameters
        ----------
        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        sort_by : typing.Optional[GetWeeksRequestSortBy]

        sort_order : typing.Optional[GetWeeksRequestSortOrder]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedWeeks
            Paginated list of weeks

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.weeks.list_all_weeks()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_weeks(
            page=page, page_size=page_size, sort_by=sort_by, sort_order=sort_order, request_options=request_options
        )
        return _response.data

    async def create_a_week(
        self,
        *,
        cycle_id: str,
        week_number: int,
        admin: typing.Optional[PostWeeksRequestXAdmin] = None,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Week:
        """
        Create a new week (admin only)

        Parameters
        ----------
        cycle_id : str

        week_number : int

        admin : typing.Optional[PostWeeksRequestXAdmin]
            Set to "true" for admin privileges

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Week
            Week created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.weeks.create_a_week(
                cycle_id="cycleId",
                week_number=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_week(
            cycle_id=cycle_id, week_number=week_number, admin=admin, name=name, request_options=request_options
        )
        return _response.data

    async def get_a_week_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WeekWithDays:
        """
        Parameters
        ----------
        id : str
            Week ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WeekWithDays
            Week found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.weeks.get_a_week_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_week_by_id(id, request_options=request_options)
        return _response.data

    async def update_a_week(
        self,
        id: str,
        *,
        admin: typing.Optional[PutWeeksIdRequestXAdmin] = None,
        week_number: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Week:
        """
        Update a week (admin only)

        Parameters
        ----------
        id : str
            Week ID

        admin : typing.Optional[PutWeeksIdRequestXAdmin]
            Set to "true" for admin privileges

        week_number : typing.Optional[int]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Week
            Week updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.weeks.update_a_week(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_week(
            id, admin=admin, week_number=week_number, name=name, request_options=request_options
        )
        return _response.data

    async def delete_a_week(
        self,
        id: str,
        *,
        admin: typing.Optional[DeleteWeeksIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a week (admin only)

        Parameters
        ----------
        id : str
            Week ID

        admin : typing.Optional[DeleteWeeksIdRequestXAdmin]
            Set to "true" for admin privileges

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
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.weeks.delete_a_week(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_week(id, admin=admin, request_options=request_options)
        return _response.data

    async def add_day_to_week(
        self,
        id: str,
        *,
        day_id: str,
        admin: typing.Optional[PostWeeksIdDaysRequestXAdmin] = None,
        position: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WeekWithDays:
        """
        Add a day to a week (admin only)

        Parameters
        ----------
        id : str
            Week ID

        day_id : str

        admin : typing.Optional[PostWeeksIdDaysRequestXAdmin]
            Set to "true" for admin privileges

        position : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WeekWithDays
            Day added to week

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.weeks.add_day_to_week(
                id="id",
                day_id="dayId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_day_to_week(
            id, day_id=day_id, admin=admin, position=position, request_options=request_options
        )
        return _response.data

    async def remove_day_from_week(
        self,
        id: str,
        day_id: str,
        *,
        admin: typing.Optional[DeleteWeeksIdDaysDayIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Remove a day from a week (admin only)

        Parameters
        ----------
        id : str
            Week ID

        day_id : str
            Day ID

        admin : typing.Optional[DeleteWeeksIdDaysDayIdRequestXAdmin]
            Set to "true" for admin privileges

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
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.weeks.remove_day_from_week(
                id="id",
                day_id="dayId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_day_from_week(
            id, day_id, admin=admin, request_options=request_options
        )
        return _response.data
