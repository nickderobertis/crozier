

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.business_calendar import BusinessCalendar
from ..types.holidays import Holidays
from ..types.paginated_business_calendar_list import PaginatedBusinessCalendarList
from ..types.paginated_change_history import PaginatedChangeHistory
from ..types.weekdays import Weekdays
from .raw_client import AsyncRawBusinessCalendarsClient, RawBusinessCalendarsClient


OMIT = typing.cast(typing.Any, ...)


class BusinessCalendarsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBusinessCalendarsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBusinessCalendarsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBusinessCalendarsClient
        """
        return self._raw_client

    def get_business_calendars(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        ordering: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedBusinessCalendarList:
        """
        **Required scope:** automation:calendars:read

        Parameters
        ----------
        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[str]
            Which field to use when ordering the results.

        search : typing.Optional[str]
            A search term.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedBusinessCalendarList


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.business_calendars.get_business_calendars()
        """
        _response = self._raw_client.get_business_calendars(
            limit=limit, offset=offset, ordering=ordering, search=search, request_options=request_options
        )
        return _response.data

    def create_business_calendar(
        self,
        *,
        title: str,
        id: typing.Optional[str] = OMIT,
        weekstart: typing.Optional[int] = OMIT,
        weekdays: typing.Optional[Weekdays] = OMIT,
        holidays: typing.Optional[Holidays] = OMIT,
        valid_from: typing.Optional[dt.date] = OMIT,
        valid_to: typing.Optional[dt.date] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BusinessCalendar:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        title : str

        id : typing.Optional[str]

        weekstart : typing.Optional[int]

        weekdays : typing.Optional[Weekdays]

        holidays : typing.Optional[Holidays]

        valid_from : typing.Optional[dt.date]

        valid_to : typing.Optional[dt.date]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BusinessCalendar


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.business_calendars.create_business_calendar(
            title="title",
        )
        """
        _response = self._raw_client.create_business_calendar(
            title=title,
            id=id,
            weekstart=weekstart,
            weekdays=weekdays,
            holidays=holidays,
            valid_from=valid_from,
            valid_to=valid_to,
            description=description,
            request_options=request_options,
        )
        return _response.data

    def get_business_calendar(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BusinessCalendar:
        """
        **Required scope:** automation:calendars:read

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BusinessCalendar


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.business_calendars.get_business_calendar(
            id="id",
        )
        """
        _response = self._raw_client.get_business_calendar(id, request_options=request_options)
        return _response.data

    def update_business_calendar(
        self,
        id_: str,
        *,
        title: str,
        id: typing.Optional[str] = OMIT,
        weekstart: typing.Optional[int] = OMIT,
        weekdays: typing.Optional[Weekdays] = OMIT,
        holidays: typing.Optional[Holidays] = OMIT,
        valid_from: typing.Optional[dt.date] = OMIT,
        valid_to: typing.Optional[dt.date] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BusinessCalendar:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id_ : str
            A UUID string identifying this business calendar.

        title : str

        id : typing.Optional[str]

        weekstart : typing.Optional[int]

        weekdays : typing.Optional[Weekdays]

        holidays : typing.Optional[Holidays]

        valid_from : typing.Optional[dt.date]

        valid_to : typing.Optional[dt.date]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BusinessCalendar


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.business_calendars.update_business_calendar(
            id_="id",
            title="title",
        )
        """
        _response = self._raw_client.update_business_calendar(
            id_,
            title=title,
            id=id,
            weekstart=weekstart,
            weekdays=weekdays,
            holidays=holidays,
            valid_from=valid_from,
            valid_to=valid_to,
            description=description,
            request_options=request_options,
        )
        return _response.data

    def delete_business_calendar(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.business_calendars.delete_business_calendar(
            id="id",
        )
        """
        _response = self._raw_client.delete_business_calendar(id, request_options=request_options)
        return _response.data

    def patch_business_calendar(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        weekstart: typing.Optional[int] = OMIT,
        weekdays: typing.Optional[Weekdays] = OMIT,
        holidays: typing.Optional[Holidays] = OMIT,
        valid_from: typing.Optional[dt.date] = OMIT,
        valid_to: typing.Optional[dt.date] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BusinessCalendar:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id_path_param : str
            A UUID string identifying this business calendar.

        id : typing.Optional[str]

        title : typing.Optional[str]

        weekstart : typing.Optional[int]

        weekdays : typing.Optional[Weekdays]

        holidays : typing.Optional[Holidays]

        valid_from : typing.Optional[dt.date]

        valid_to : typing.Optional[dt.date]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BusinessCalendar


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.business_calendars.patch_business_calendar(
            id_path_param="id",
        )
        """
        _response = self._raw_client.patch_business_calendar(
            id_path_param,
            id=id,
            title=title,
            weekstart=weekstart,
            weekdays=weekdays,
            holidays=holidays,
            valid_from=valid_from,
            valid_to=valid_to,
            description=description,
            request_options=request_options,
        )
        return _response.data

    def duplicate_business_calendar(
        self, id: str, *, title: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> BusinessCalendar:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BusinessCalendar


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.business_calendars.duplicate_business_calendar(
            id="id",
        )
        """
        _response = self._raw_client.duplicate_business_calendar(id, title=title, request_options=request_options)
        return _response.data

    def get_business_calendar_history_records(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PaginatedChangeHistory:
        """
        **Required scope:** automation:calendars:read

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedChangeHistory


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.business_calendars.get_business_calendar_history_records(
            id="id",
        )
        """
        _response = self._raw_client.get_business_calendar_history_records(id, request_options=request_options)
        return _response.data

    def get_business_calendar_history_record(
        self, id: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BusinessCalendar:
        """
        **Required scope:** automation:calendars:read

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BusinessCalendar


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.business_calendars.get_business_calendar_history_record(
            id="id",
            version="version",
        )
        """
        _response = self._raw_client.get_business_calendar_history_record(id, version, request_options=request_options)
        return _response.data

    def restore_business_calendar_history_record(
        self, id: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BusinessCalendar:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BusinessCalendar


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.business_calendars.restore_business_calendar_history_record(
            id="id",
            version="version",
        )
        """
        _response = self._raw_client.restore_business_calendar_history_record(
            id, version, request_options=request_options
        )
        return _response.data


class AsyncBusinessCalendarsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBusinessCalendarsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBusinessCalendarsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBusinessCalendarsClient
        """
        return self._raw_client

    async def get_business_calendars(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        ordering: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedBusinessCalendarList:
        """
        **Required scope:** automation:calendars:read

        Parameters
        ----------
        limit : typing.Optional[int]
            Number of results to return per page.

        offset : typing.Optional[int]
            The initial index from which to return the results.

        ordering : typing.Optional[str]
            Which field to use when ordering the results.

        search : typing.Optional[str]
            A search term.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedBusinessCalendarList


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.business_calendars.get_business_calendars()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_business_calendars(
            limit=limit, offset=offset, ordering=ordering, search=search, request_options=request_options
        )
        return _response.data

    async def create_business_calendar(
        self,
        *,
        title: str,
        id: typing.Optional[str] = OMIT,
        weekstart: typing.Optional[int] = OMIT,
        weekdays: typing.Optional[Weekdays] = OMIT,
        holidays: typing.Optional[Holidays] = OMIT,
        valid_from: typing.Optional[dt.date] = OMIT,
        valid_to: typing.Optional[dt.date] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BusinessCalendar:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        title : str

        id : typing.Optional[str]

        weekstart : typing.Optional[int]

        weekdays : typing.Optional[Weekdays]

        holidays : typing.Optional[Holidays]

        valid_from : typing.Optional[dt.date]

        valid_to : typing.Optional[dt.date]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BusinessCalendar


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.business_calendars.create_business_calendar(
                title="title",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_business_calendar(
            title=title,
            id=id,
            weekstart=weekstart,
            weekdays=weekdays,
            holidays=holidays,
            valid_from=valid_from,
            valid_to=valid_to,
            description=description,
            request_options=request_options,
        )
        return _response.data

    async def get_business_calendar(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BusinessCalendar:
        """
        **Required scope:** automation:calendars:read

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BusinessCalendar


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.business_calendars.get_business_calendar(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_business_calendar(id, request_options=request_options)
        return _response.data

    async def update_business_calendar(
        self,
        id_: str,
        *,
        title: str,
        id: typing.Optional[str] = OMIT,
        weekstart: typing.Optional[int] = OMIT,
        weekdays: typing.Optional[Weekdays] = OMIT,
        holidays: typing.Optional[Holidays] = OMIT,
        valid_from: typing.Optional[dt.date] = OMIT,
        valid_to: typing.Optional[dt.date] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BusinessCalendar:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id_ : str
            A UUID string identifying this business calendar.

        title : str

        id : typing.Optional[str]

        weekstart : typing.Optional[int]

        weekdays : typing.Optional[Weekdays]

        holidays : typing.Optional[Holidays]

        valid_from : typing.Optional[dt.date]

        valid_to : typing.Optional[dt.date]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BusinessCalendar


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.business_calendars.update_business_calendar(
                id_="id",
                title="title",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_business_calendar(
            id_,
            title=title,
            id=id,
            weekstart=weekstart,
            weekdays=weekdays,
            holidays=holidays,
            valid_from=valid_from,
            valid_to=valid_to,
            description=description,
            request_options=request_options,
        )
        return _response.data

    async def delete_business_calendar(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.business_calendars.delete_business_calendar(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_business_calendar(id, request_options=request_options)
        return _response.data

    async def patch_business_calendar(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        weekstart: typing.Optional[int] = OMIT,
        weekdays: typing.Optional[Weekdays] = OMIT,
        holidays: typing.Optional[Holidays] = OMIT,
        valid_from: typing.Optional[dt.date] = OMIT,
        valid_to: typing.Optional[dt.date] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BusinessCalendar:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id_path_param : str
            A UUID string identifying this business calendar.

        id : typing.Optional[str]

        title : typing.Optional[str]

        weekstart : typing.Optional[int]

        weekdays : typing.Optional[Weekdays]

        holidays : typing.Optional[Holidays]

        valid_from : typing.Optional[dt.date]

        valid_to : typing.Optional[dt.date]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BusinessCalendar


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.business_calendars.patch_business_calendar(
                id_path_param="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_business_calendar(
            id_path_param,
            id=id,
            title=title,
            weekstart=weekstart,
            weekdays=weekdays,
            holidays=holidays,
            valid_from=valid_from,
            valid_to=valid_to,
            description=description,
            request_options=request_options,
        )
        return _response.data

    async def duplicate_business_calendar(
        self, id: str, *, title: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> BusinessCalendar:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BusinessCalendar


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.business_calendars.duplicate_business_calendar(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.duplicate_business_calendar(id, title=title, request_options=request_options)
        return _response.data

    async def get_business_calendar_history_records(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PaginatedChangeHistory:
        """
        **Required scope:** automation:calendars:read

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedChangeHistory


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.business_calendars.get_business_calendar_history_records(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_business_calendar_history_records(id, request_options=request_options)
        return _response.data

    async def get_business_calendar_history_record(
        self, id: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BusinessCalendar:
        """
        **Required scope:** automation:calendars:read

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BusinessCalendar


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.business_calendars.get_business_calendar_history_record(
                id="id",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_business_calendar_history_record(
            id, version, request_options=request_options
        )
        return _response.data

    async def restore_business_calendar_history_record(
        self, id: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BusinessCalendar:
        """
        **Required scope:** automation:calendars:write

        Parameters
        ----------
        id : str
            A UUID string identifying this business calendar.

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BusinessCalendar


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.business_calendars.restore_business_calendar_history_record(
                id="id",
                version="version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_business_calendar_history_record(
            id, version, request_options=request_options
        )
        return _response.data
