

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.shift_management import ShiftManagement
from .raw_client import AsyncRawTimeShiftManagementClient, RawTimeShiftManagementClient


OMIT = typing.cast(typing.Any, ...)


class TimeShiftManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTimeShiftManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTimeShiftManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTimeShiftManagementClient
        """
        return self._raw_client

    def get_all_shifts_from_a_company(
        self,
        *,
        employee_id: typing.Optional[int] = None,
        employee_ids5b5d: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        start_at: typing.Optional[str] = None,
        end_at: typing.Optional[str] = None,
        only_published: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ShiftManagement]:
        """
        By default, it returns all the shifts for the current week

        Parameters
        ----------
        employee_id : typing.Optional[int]
            Employee ID to find shifts from

        employee_ids5b5d : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employee IDs to find shifts from

        start_at : typing.Optional[str]
            Start date to find shifts from

        end_at : typing.Optional[str]
            End date to find shifts to

        only_published : typing.Optional[bool]
            To return only published shifts

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ShiftManagement]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_shift_management.get_all_shifts_from_a_company(
            start_at="2023-07-24",
            end_at="2023-07-30",
        )
        """
        _response = self._raw_client.get_all_shifts_from_a_company(
            employee_id=employee_id,
            employee_ids5b5d=employee_ids5b5d,
            start_at=start_at,
            end_at=end_at,
            only_published=only_published,
            request_options=request_options,
        )
        return _response.data

    def create_a_shift(
        self,
        *,
        start_at: str,
        end_at: str,
        employee_id: int,
        notes: typing.Optional[str] = OMIT,
        location_id: typing.Optional[int] = OMIT,
        work_area_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ShiftManagement:
        """
        Create a shift

        Parameters
        ----------
        start_at : str

        end_at : str

        employee_id : int

        notes : typing.Optional[str]

        location_id : typing.Optional[int]

        work_area_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShiftManagement
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_shift_management.create_a_shift(
            start_at="2022-06-23T11:00:00.000+00:00",
            end_at="2022-06-23T17:00:00.000+00:00",
            employee_id=3,
        )
        """
        _response = self._raw_client.create_a_shift(
            start_at=start_at,
            end_at=end_at,
            employee_id=employee_id,
            notes=notes,
            location_id=location_id,
            work_area_id=work_area_id,
            request_options=request_options,
        )
        return _response.data

    def publish_shifts_inside_time_range(
        self,
        *,
        start_at: typing.Optional[str] = OMIT,
        end_at: typing.Optional[str] = OMIT,
        employee_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        send_notification: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Publish shifts inside time range

        Parameters
        ----------
        start_at : typing.Optional[str]

        end_at : typing.Optional[str]

        employee_ids : typing.Optional[typing.Sequence[int]]

        send_notification : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_shift_management.publish_shifts_inside_time_range()
        """
        _response = self._raw_client.publish_shifts_inside_time_range(
            start_at=start_at,
            end_at=end_at,
            employee_ids=employee_ids,
            send_notification=send_notification,
            request_options=request_options,
        )
        return _response.data

    def update_shift_location(
        self,
        id: str,
        *,
        location_id: typing.Optional[int] = OMIT,
        work_area_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ShiftManagement:
        """
        Update shift location

        Parameters
        ----------
        id : str
            (Required)

        location_id : typing.Optional[int]

        work_area_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShiftManagement
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_shift_management.update_shift_location(
            id="id",
        )
        """
        _response = self._raw_client.update_shift_location(
            id, location_id=location_id, work_area_id=work_area_id, request_options=request_options
        )
        return _response.data

    def update_shift_notes(
        self, id: str, *, notes: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> ShiftManagement:
        """
        Update shift notes

        Parameters
        ----------
        id : str
            (Required)

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShiftManagement
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_shift_management.update_shift_notes(
            id="id",
        )
        """
        _response = self._raw_client.update_shift_notes(id, notes=notes, request_options=request_options)
        return _response.data

    def get_shift(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ShiftManagement:
        """
        Get Shift

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShiftManagement
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_shift_management.get_shift(
            id="id",
        )
        """
        _response = self._raw_client.get_shift(id, request_options=request_options)
        return _response.data

    def delete_shift(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ShiftManagement:
        """
        Delete Shift

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShiftManagement
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_shift_management.delete_shift(
            id="id",
        )
        """
        _response = self._raw_client.delete_shift(id, request_options=request_options)
        return _response.data


class AsyncTimeShiftManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTimeShiftManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTimeShiftManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTimeShiftManagementClient
        """
        return self._raw_client

    async def get_all_shifts_from_a_company(
        self,
        *,
        employee_id: typing.Optional[int] = None,
        employee_ids5b5d: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        start_at: typing.Optional[str] = None,
        end_at: typing.Optional[str] = None,
        only_published: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ShiftManagement]:
        """
        By default, it returns all the shifts for the current week

        Parameters
        ----------
        employee_id : typing.Optional[int]
            Employee ID to find shifts from

        employee_ids5b5d : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employee IDs to find shifts from

        start_at : typing.Optional[str]
            Start date to find shifts from

        end_at : typing.Optional[str]
            End date to find shifts to

        only_published : typing.Optional[bool]
            To return only published shifts

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ShiftManagement]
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
            await client.time_shift_management.get_all_shifts_from_a_company(
                start_at="2023-07-24",
                end_at="2023-07-30",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_shifts_from_a_company(
            employee_id=employee_id,
            employee_ids5b5d=employee_ids5b5d,
            start_at=start_at,
            end_at=end_at,
            only_published=only_published,
            request_options=request_options,
        )
        return _response.data

    async def create_a_shift(
        self,
        *,
        start_at: str,
        end_at: str,
        employee_id: int,
        notes: typing.Optional[str] = OMIT,
        location_id: typing.Optional[int] = OMIT,
        work_area_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ShiftManagement:
        """
        Create a shift

        Parameters
        ----------
        start_at : str

        end_at : str

        employee_id : int

        notes : typing.Optional[str]

        location_id : typing.Optional[int]

        work_area_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShiftManagement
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
            await client.time_shift_management.create_a_shift(
                start_at="2022-06-23T11:00:00.000+00:00",
                end_at="2022-06-23T17:00:00.000+00:00",
                employee_id=3,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_shift(
            start_at=start_at,
            end_at=end_at,
            employee_id=employee_id,
            notes=notes,
            location_id=location_id,
            work_area_id=work_area_id,
            request_options=request_options,
        )
        return _response.data

    async def publish_shifts_inside_time_range(
        self,
        *,
        start_at: typing.Optional[str] = OMIT,
        end_at: typing.Optional[str] = OMIT,
        employee_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        send_notification: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Publish shifts inside time range

        Parameters
        ----------
        start_at : typing.Optional[str]

        end_at : typing.Optional[str]

        employee_ids : typing.Optional[typing.Sequence[int]]

        send_notification : typing.Optional[bool]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.time_shift_management.publish_shifts_inside_time_range()


        asyncio.run(main())
        """
        _response = await self._raw_client.publish_shifts_inside_time_range(
            start_at=start_at,
            end_at=end_at,
            employee_ids=employee_ids,
            send_notification=send_notification,
            request_options=request_options,
        )
        return _response.data

    async def update_shift_location(
        self,
        id: str,
        *,
        location_id: typing.Optional[int] = OMIT,
        work_area_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ShiftManagement:
        """
        Update shift location

        Parameters
        ----------
        id : str
            (Required)

        location_id : typing.Optional[int]

        work_area_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShiftManagement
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
            await client.time_shift_management.update_shift_location(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_shift_location(
            id, location_id=location_id, work_area_id=work_area_id, request_options=request_options
        )
        return _response.data

    async def update_shift_notes(
        self, id: str, *, notes: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> ShiftManagement:
        """
        Update shift notes

        Parameters
        ----------
        id : str
            (Required)

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShiftManagement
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
            await client.time_shift_management.update_shift_notes(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_shift_notes(id, notes=notes, request_options=request_options)
        return _response.data

    async def get_shift(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ShiftManagement:
        """
        Get Shift

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShiftManagement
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
            await client.time_shift_management.get_shift(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_shift(id, request_options=request_options)
        return _response.data

    async def delete_shift(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ShiftManagement:
        """
        Delete Shift

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShiftManagement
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
            await client.time_shift_management.delete_shift(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_shift(id, request_options=request_options)
        return _response.data
