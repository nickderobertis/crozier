

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.day import Day
from ..types.day_with_prescriptions import DayWithPrescriptions
from ..types.paginated_days import PaginatedDays
from .raw_client import AsyncRawDaysClient, RawDaysClient
from .types.delete_days_id_prescriptions_prescription_id_request_x_admin import (
    DeleteDaysIdPrescriptionsPrescriptionIdRequestXAdmin,
)
from .types.delete_days_id_request_x_admin import DeleteDaysIdRequestXAdmin
from .types.get_days_request_sort_by import GetDaysRequestSortBy
from .types.get_days_request_sort_order import GetDaysRequestSortOrder
from .types.post_days_id_prescriptions_request_x_admin import PostDaysIdPrescriptionsRequestXAdmin
from .types.post_days_request_x_admin import PostDaysRequestXAdmin
from .types.put_days_id_prescriptions_reorder_request_x_admin import PutDaysIdPrescriptionsReorderRequestXAdmin
from .types.put_days_id_request_x_admin import PutDaysIdRequestXAdmin


OMIT = typing.cast(typing.Any, ...)


class DaysClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDaysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDaysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDaysClient
        """
        return self._raw_client

    def list_all_days(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        sort_by: typing.Optional[GetDaysRequestSortBy] = None,
        sort_order: typing.Optional[GetDaysRequestSortOrder] = None,
        program_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedDays:
        """
        Parameters
        ----------
        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        sort_by : typing.Optional[GetDaysRequestSortBy]

        sort_order : typing.Optional[GetDaysRequestSortOrder]

        program_id : typing.Optional[str]
            Filter by program ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedDays
            Paginated list of days

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.days.list_all_days()
        """
        _response = self._raw_client.list_all_days(
            page=page,
            page_size=page_size,
            sort_by=sort_by,
            sort_order=sort_order,
            program_id=program_id,
            request_options=request_options,
        )
        return _response.data

    def create_a_day(
        self,
        *,
        name: str,
        admin: typing.Optional[PostDaysRequestXAdmin] = None,
        slug: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        program_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Day:
        """
        Create a new day (admin only)

        Parameters
        ----------
        name : str

        admin : typing.Optional[PostDaysRequestXAdmin]
            Set to "true" for admin privileges

        slug : typing.Optional[str]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        program_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Day
            Day created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.days.create_a_day(
            name="name",
        )
        """
        _response = self._raw_client.create_a_day(
            name=name, admin=admin, slug=slug, metadata=metadata, program_id=program_id, request_options=request_options
        )
        return _response.data

    def get_a_day_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DayWithPrescriptions:
        """
        Get a day by ID with its prescriptions

        Parameters
        ----------
        id : str
            Day ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DayWithPrescriptions
            Day found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.days.get_a_day_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_a_day_by_id(id, request_options=request_options)
        return _response.data

    def update_a_day(
        self,
        id: str,
        *,
        admin: typing.Optional[PutDaysIdRequestXAdmin] = None,
        name: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        clear_metadata: typing.Optional[bool] = OMIT,
        program_id: typing.Optional[str] = OMIT,
        clear_program_id: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Day:
        """
        Update a day (admin only)

        Parameters
        ----------
        id : str
            Day ID

        admin : typing.Optional[PutDaysIdRequestXAdmin]
            Set to "true" for admin privileges

        name : typing.Optional[str]

        slug : typing.Optional[str]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        clear_metadata : typing.Optional[bool]

        program_id : typing.Optional[str]

        clear_program_id : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Day
            Day updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.days.update_a_day(
            id="id",
        )
        """
        _response = self._raw_client.update_a_day(
            id,
            admin=admin,
            name=name,
            slug=slug,
            metadata=metadata,
            clear_metadata=clear_metadata,
            program_id=program_id,
            clear_program_id=clear_program_id,
            request_options=request_options,
        )
        return _response.data

    def delete_a_day(
        self,
        id: str,
        *,
        admin: typing.Optional[DeleteDaysIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a day (admin only)

        Parameters
        ----------
        id : str
            Day ID

        admin : typing.Optional[DeleteDaysIdRequestXAdmin]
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
        client.days.delete_a_day(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_day(id, admin=admin, request_options=request_options)
        return _response.data

    def get_a_day_by_slug(
        self,
        slug: str,
        *,
        program_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DayWithPrescriptions:
        """
        Parameters
        ----------
        slug : str
            Day slug

        program_id : typing.Optional[str]
            Optional program ID to scope the search

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DayWithPrescriptions
            Day found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.days.get_a_day_by_slug(
            slug="slug",
        )
        """
        _response = self._raw_client.get_a_day_by_slug(slug, program_id=program_id, request_options=request_options)
        return _response.data

    def add_prescription_to_day(
        self,
        id: str,
        *,
        prescription_id: str,
        admin: typing.Optional[PostDaysIdPrescriptionsRequestXAdmin] = None,
        order: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DayWithPrescriptions:
        """
        Add a prescription to a day (admin only)

        Parameters
        ----------
        id : str
            Day ID

        prescription_id : str

        admin : typing.Optional[PostDaysIdPrescriptionsRequestXAdmin]
            Set to "true" for admin privileges

        order : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DayWithPrescriptions
            Prescription added to day

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.days.add_prescription_to_day(
            id="id",
            prescription_id="prescriptionId",
        )
        """
        _response = self._raw_client.add_prescription_to_day(
            id, prescription_id=prescription_id, admin=admin, order=order, request_options=request_options
        )
        return _response.data

    def remove_prescription_from_day(
        self,
        id: str,
        prescription_id: str,
        *,
        admin: typing.Optional[DeleteDaysIdPrescriptionsPrescriptionIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Remove a prescription from a day (admin only)

        Parameters
        ----------
        id : str
            Day ID

        prescription_id : str
            Prescription ID

        admin : typing.Optional[DeleteDaysIdPrescriptionsPrescriptionIdRequestXAdmin]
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
        client.days.remove_prescription_from_day(
            id="id",
            prescription_id="prescriptionId",
        )
        """
        _response = self._raw_client.remove_prescription_from_day(
            id, prescription_id, admin=admin, request_options=request_options
        )
        return _response.data

    def reorder_prescriptions_in_day(
        self,
        id: str,
        *,
        prescription_ids: typing.Sequence[str],
        admin: typing.Optional[PutDaysIdPrescriptionsReorderRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DayWithPrescriptions:
        """
        Reorder prescriptions within a day (admin only)

        Parameters
        ----------
        id : str
            Day ID

        prescription_ids : typing.Sequence[str]

        admin : typing.Optional[PutDaysIdPrescriptionsReorderRequestXAdmin]
            Set to "true" for admin privileges

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DayWithPrescriptions
            Prescriptions reordered

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.days.reorder_prescriptions_in_day(
            id="id",
            prescription_ids=["prescriptionIds"],
        )
        """
        _response = self._raw_client.reorder_prescriptions_in_day(
            id, prescription_ids=prescription_ids, admin=admin, request_options=request_options
        )
        return _response.data


class AsyncDaysClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDaysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDaysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDaysClient
        """
        return self._raw_client

    async def list_all_days(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        sort_by: typing.Optional[GetDaysRequestSortBy] = None,
        sort_order: typing.Optional[GetDaysRequestSortOrder] = None,
        program_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedDays:
        """
        Parameters
        ----------
        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        sort_by : typing.Optional[GetDaysRequestSortBy]

        sort_order : typing.Optional[GetDaysRequestSortOrder]

        program_id : typing.Optional[str]
            Filter by program ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedDays
            Paginated list of days

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.days.list_all_days()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_days(
            page=page,
            page_size=page_size,
            sort_by=sort_by,
            sort_order=sort_order,
            program_id=program_id,
            request_options=request_options,
        )
        return _response.data

    async def create_a_day(
        self,
        *,
        name: str,
        admin: typing.Optional[PostDaysRequestXAdmin] = None,
        slug: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        program_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Day:
        """
        Create a new day (admin only)

        Parameters
        ----------
        name : str

        admin : typing.Optional[PostDaysRequestXAdmin]
            Set to "true" for admin privileges

        slug : typing.Optional[str]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        program_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Day
            Day created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.days.create_a_day(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_day(
            name=name, admin=admin, slug=slug, metadata=metadata, program_id=program_id, request_options=request_options
        )
        return _response.data

    async def get_a_day_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DayWithPrescriptions:
        """
        Get a day by ID with its prescriptions

        Parameters
        ----------
        id : str
            Day ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DayWithPrescriptions
            Day found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.days.get_a_day_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_day_by_id(id, request_options=request_options)
        return _response.data

    async def update_a_day(
        self,
        id: str,
        *,
        admin: typing.Optional[PutDaysIdRequestXAdmin] = None,
        name: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        clear_metadata: typing.Optional[bool] = OMIT,
        program_id: typing.Optional[str] = OMIT,
        clear_program_id: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Day:
        """
        Update a day (admin only)

        Parameters
        ----------
        id : str
            Day ID

        admin : typing.Optional[PutDaysIdRequestXAdmin]
            Set to "true" for admin privileges

        name : typing.Optional[str]

        slug : typing.Optional[str]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        clear_metadata : typing.Optional[bool]

        program_id : typing.Optional[str]

        clear_program_id : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Day
            Day updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.days.update_a_day(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_day(
            id,
            admin=admin,
            name=name,
            slug=slug,
            metadata=metadata,
            clear_metadata=clear_metadata,
            program_id=program_id,
            clear_program_id=clear_program_id,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_day(
        self,
        id: str,
        *,
        admin: typing.Optional[DeleteDaysIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a day (admin only)

        Parameters
        ----------
        id : str
            Day ID

        admin : typing.Optional[DeleteDaysIdRequestXAdmin]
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
            await client.days.delete_a_day(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_day(id, admin=admin, request_options=request_options)
        return _response.data

    async def get_a_day_by_slug(
        self,
        slug: str,
        *,
        program_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DayWithPrescriptions:
        """
        Parameters
        ----------
        slug : str
            Day slug

        program_id : typing.Optional[str]
            Optional program ID to scope the search

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DayWithPrescriptions
            Day found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.days.get_a_day_by_slug(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_day_by_slug(
            slug, program_id=program_id, request_options=request_options
        )
        return _response.data

    async def add_prescription_to_day(
        self,
        id: str,
        *,
        prescription_id: str,
        admin: typing.Optional[PostDaysIdPrescriptionsRequestXAdmin] = None,
        order: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DayWithPrescriptions:
        """
        Add a prescription to a day (admin only)

        Parameters
        ----------
        id : str
            Day ID

        prescription_id : str

        admin : typing.Optional[PostDaysIdPrescriptionsRequestXAdmin]
            Set to "true" for admin privileges

        order : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DayWithPrescriptions
            Prescription added to day

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.days.add_prescription_to_day(
                id="id",
                prescription_id="prescriptionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_prescription_to_day(
            id, prescription_id=prescription_id, admin=admin, order=order, request_options=request_options
        )
        return _response.data

    async def remove_prescription_from_day(
        self,
        id: str,
        prescription_id: str,
        *,
        admin: typing.Optional[DeleteDaysIdPrescriptionsPrescriptionIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Remove a prescription from a day (admin only)

        Parameters
        ----------
        id : str
            Day ID

        prescription_id : str
            Prescription ID

        admin : typing.Optional[DeleteDaysIdPrescriptionsPrescriptionIdRequestXAdmin]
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
            await client.days.remove_prescription_from_day(
                id="id",
                prescription_id="prescriptionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_prescription_from_day(
            id, prescription_id, admin=admin, request_options=request_options
        )
        return _response.data

    async def reorder_prescriptions_in_day(
        self,
        id: str,
        *,
        prescription_ids: typing.Sequence[str],
        admin: typing.Optional[PutDaysIdPrescriptionsReorderRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DayWithPrescriptions:
        """
        Reorder prescriptions within a day (admin only)

        Parameters
        ----------
        id : str
            Day ID

        prescription_ids : typing.Sequence[str]

        admin : typing.Optional[PutDaysIdPrescriptionsReorderRequestXAdmin]
            Set to "true" for admin privileges

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DayWithPrescriptions
            Prescriptions reordered

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.days.reorder_prescriptions_in_day(
                id="id",
                prescription_ids=["prescriptionIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reorder_prescriptions_in_day(
            id, prescription_ids=prescription_ids, admin=admin, request_options=request_options
        )
        return _response.data
