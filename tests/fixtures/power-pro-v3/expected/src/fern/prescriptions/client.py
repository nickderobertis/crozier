

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.load_strategy import LoadStrategy
from ..types.paginated_prescriptions import PaginatedPrescriptions
from ..types.prescription import Prescription
from ..types.resolve_batch_response import ResolveBatchResponse
from ..types.resolved_prescription import ResolvedPrescription
from ..types.set_scheme import SetScheme
from .raw_client import AsyncRawPrescriptionsClient, RawPrescriptionsClient
from .types.delete_prescriptions_id_request_x_admin import DeletePrescriptionsIdRequestXAdmin
from .types.get_prescriptions_request_sort_by import GetPrescriptionsRequestSortBy
from .types.get_prescriptions_request_sort_order import GetPrescriptionsRequestSortOrder
from .types.post_prescriptions_request_x_admin import PostPrescriptionsRequestXAdmin
from .types.put_prescriptions_id_request_x_admin import PutPrescriptionsIdRequestXAdmin


OMIT = typing.cast(typing.Any, ...)


class PrescriptionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPrescriptionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPrescriptionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPrescriptionsClient
        """
        return self._raw_client

    def list_all_prescriptions(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        sort_by: typing.Optional[GetPrescriptionsRequestSortBy] = None,
        sort_order: typing.Optional[GetPrescriptionsRequestSortOrder] = None,
        lift_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedPrescriptions:
        """
        Parameters
        ----------
        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        sort_by : typing.Optional[GetPrescriptionsRequestSortBy]

        sort_order : typing.Optional[GetPrescriptionsRequestSortOrder]

        lift_id : typing.Optional[str]
            Filter by lift ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPrescriptions
            Paginated list of prescriptions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.prescriptions.list_all_prescriptions()
        """
        _response = self._raw_client.list_all_prescriptions(
            page=page,
            page_size=page_size,
            sort_by=sort_by,
            sort_order=sort_order,
            lift_id=lift_id,
            request_options=request_options,
        )
        return _response.data

    def create_a_prescription(
        self,
        *,
        lift_id: str,
        load_strategy: LoadStrategy,
        set_scheme: SetScheme,
        admin: typing.Optional[PostPrescriptionsRequestXAdmin] = None,
        order: typing.Optional[int] = OMIT,
        notes: typing.Optional[str] = OMIT,
        rest_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Prescription:
        """
        Create a new prescription (admin only)

        Parameters
        ----------
        lift_id : str

        load_strategy : LoadStrategy

        set_scheme : SetScheme

        admin : typing.Optional[PostPrescriptionsRequestXAdmin]
            Set to "true" for admin privileges

        order : typing.Optional[int]

        notes : typing.Optional[str]

        rest_seconds : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Prescription
            Prescription created

        Examples
        --------
        from fern import FernApi, LoadStrategy, SetScheme_Fixed

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.prescriptions.create_a_prescription(
            lift_id="liftId",
            load_strategy=LoadStrategy(),
            set_scheme=SetScheme_Fixed(),
        )
        """
        _response = self._raw_client.create_a_prescription(
            lift_id=lift_id,
            load_strategy=load_strategy,
            set_scheme=set_scheme,
            admin=admin,
            order=order,
            notes=notes,
            rest_seconds=rest_seconds,
            request_options=request_options,
        )
        return _response.data

    def get_a_prescription_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Prescription:
        """
        Parameters
        ----------
        id : str
            Prescription ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Prescription
            Prescription found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.prescriptions.get_a_prescription_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_a_prescription_by_id(id, request_options=request_options)
        return _response.data

    def update_a_prescription(
        self,
        id: str,
        *,
        admin: typing.Optional[PutPrescriptionsIdRequestXAdmin] = None,
        lift_id: typing.Optional[str] = OMIT,
        load_strategy: typing.Optional[LoadStrategy] = OMIT,
        set_scheme: typing.Optional[SetScheme] = OMIT,
        order: typing.Optional[int] = OMIT,
        notes: typing.Optional[str] = OMIT,
        rest_seconds: typing.Optional[int] = OMIT,
        clear_rest_seconds: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Prescription:
        """
        Update a prescription (admin only)

        Parameters
        ----------
        id : str
            Prescription ID

        admin : typing.Optional[PutPrescriptionsIdRequestXAdmin]
            Set to "true" for admin privileges

        lift_id : typing.Optional[str]

        load_strategy : typing.Optional[LoadStrategy]

        set_scheme : typing.Optional[SetScheme]

        order : typing.Optional[int]

        notes : typing.Optional[str]

        rest_seconds : typing.Optional[int]

        clear_rest_seconds : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Prescription
            Prescription updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.prescriptions.update_a_prescription(
            id="id",
        )
        """
        _response = self._raw_client.update_a_prescription(
            id,
            admin=admin,
            lift_id=lift_id,
            load_strategy=load_strategy,
            set_scheme=set_scheme,
            order=order,
            notes=notes,
            rest_seconds=rest_seconds,
            clear_rest_seconds=clear_rest_seconds,
            request_options=request_options,
        )
        return _response.data

    def delete_a_prescription(
        self,
        id: str,
        *,
        admin: typing.Optional[DeletePrescriptionsIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a prescription (admin only)

        Parameters
        ----------
        id : str
            Prescription ID

        admin : typing.Optional[DeletePrescriptionsIdRequestXAdmin]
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
        client.prescriptions.delete_a_prescription(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_prescription(id, admin=admin, request_options=request_options)
        return _response.data

    def resolve_a_prescription(
        self, id: str, *, user_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ResolvedPrescription:
        """
        Resolve a prescription to concrete sets/reps/weights for a user

        Parameters
        ----------
        id : str
            Prescription ID

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResolvedPrescription
            Resolved prescription

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.prescriptions.resolve_a_prescription(
            id="id",
            user_id="userId",
        )
        """
        _response = self._raw_client.resolve_a_prescription(id, user_id=user_id, request_options=request_options)
        return _response.data

    def resolve_multiple_prescriptions(
        self,
        *,
        prescription_ids: typing.Sequence[str],
        user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResolveBatchResponse:
        """
        Resolve multiple prescriptions at once

        Parameters
        ----------
        prescription_ids : typing.Sequence[str]

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResolveBatchResponse
            Batch resolution results

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.prescriptions.resolve_multiple_prescriptions(
            prescription_ids=["prescriptionIds"],
            user_id="userId",
        )
        """
        _response = self._raw_client.resolve_multiple_prescriptions(
            prescription_ids=prescription_ids, user_id=user_id, request_options=request_options
        )
        return _response.data


class AsyncPrescriptionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPrescriptionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPrescriptionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPrescriptionsClient
        """
        return self._raw_client

    async def list_all_prescriptions(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        sort_by: typing.Optional[GetPrescriptionsRequestSortBy] = None,
        sort_order: typing.Optional[GetPrescriptionsRequestSortOrder] = None,
        lift_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedPrescriptions:
        """
        Parameters
        ----------
        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        sort_by : typing.Optional[GetPrescriptionsRequestSortBy]

        sort_order : typing.Optional[GetPrescriptionsRequestSortOrder]

        lift_id : typing.Optional[str]
            Filter by lift ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPrescriptions
            Paginated list of prescriptions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.prescriptions.list_all_prescriptions()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_prescriptions(
            page=page,
            page_size=page_size,
            sort_by=sort_by,
            sort_order=sort_order,
            lift_id=lift_id,
            request_options=request_options,
        )
        return _response.data

    async def create_a_prescription(
        self,
        *,
        lift_id: str,
        load_strategy: LoadStrategy,
        set_scheme: SetScheme,
        admin: typing.Optional[PostPrescriptionsRequestXAdmin] = None,
        order: typing.Optional[int] = OMIT,
        notes: typing.Optional[str] = OMIT,
        rest_seconds: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Prescription:
        """
        Create a new prescription (admin only)

        Parameters
        ----------
        lift_id : str

        load_strategy : LoadStrategy

        set_scheme : SetScheme

        admin : typing.Optional[PostPrescriptionsRequestXAdmin]
            Set to "true" for admin privileges

        order : typing.Optional[int]

        notes : typing.Optional[str]

        rest_seconds : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Prescription
            Prescription created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, LoadStrategy, SetScheme_Fixed

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.prescriptions.create_a_prescription(
                lift_id="liftId",
                load_strategy=LoadStrategy(),
                set_scheme=SetScheme_Fixed(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_prescription(
            lift_id=lift_id,
            load_strategy=load_strategy,
            set_scheme=set_scheme,
            admin=admin,
            order=order,
            notes=notes,
            rest_seconds=rest_seconds,
            request_options=request_options,
        )
        return _response.data

    async def get_a_prescription_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Prescription:
        """
        Parameters
        ----------
        id : str
            Prescription ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Prescription
            Prescription found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.prescriptions.get_a_prescription_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_prescription_by_id(id, request_options=request_options)
        return _response.data

    async def update_a_prescription(
        self,
        id: str,
        *,
        admin: typing.Optional[PutPrescriptionsIdRequestXAdmin] = None,
        lift_id: typing.Optional[str] = OMIT,
        load_strategy: typing.Optional[LoadStrategy] = OMIT,
        set_scheme: typing.Optional[SetScheme] = OMIT,
        order: typing.Optional[int] = OMIT,
        notes: typing.Optional[str] = OMIT,
        rest_seconds: typing.Optional[int] = OMIT,
        clear_rest_seconds: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Prescription:
        """
        Update a prescription (admin only)

        Parameters
        ----------
        id : str
            Prescription ID

        admin : typing.Optional[PutPrescriptionsIdRequestXAdmin]
            Set to "true" for admin privileges

        lift_id : typing.Optional[str]

        load_strategy : typing.Optional[LoadStrategy]

        set_scheme : typing.Optional[SetScheme]

        order : typing.Optional[int]

        notes : typing.Optional[str]

        rest_seconds : typing.Optional[int]

        clear_rest_seconds : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Prescription
            Prescription updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.prescriptions.update_a_prescription(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_prescription(
            id,
            admin=admin,
            lift_id=lift_id,
            load_strategy=load_strategy,
            set_scheme=set_scheme,
            order=order,
            notes=notes,
            rest_seconds=rest_seconds,
            clear_rest_seconds=clear_rest_seconds,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_prescription(
        self,
        id: str,
        *,
        admin: typing.Optional[DeletePrescriptionsIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a prescription (admin only)

        Parameters
        ----------
        id : str
            Prescription ID

        admin : typing.Optional[DeletePrescriptionsIdRequestXAdmin]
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
            await client.prescriptions.delete_a_prescription(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_prescription(id, admin=admin, request_options=request_options)
        return _response.data

    async def resolve_a_prescription(
        self, id: str, *, user_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ResolvedPrescription:
        """
        Resolve a prescription to concrete sets/reps/weights for a user

        Parameters
        ----------
        id : str
            Prescription ID

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResolvedPrescription
            Resolved prescription

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.prescriptions.resolve_a_prescription(
                id="id",
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resolve_a_prescription(id, user_id=user_id, request_options=request_options)
        return _response.data

    async def resolve_multiple_prescriptions(
        self,
        *,
        prescription_ids: typing.Sequence[str],
        user_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResolveBatchResponse:
        """
        Resolve multiple prescriptions at once

        Parameters
        ----------
        prescription_ids : typing.Sequence[str]

        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResolveBatchResponse
            Batch resolution results

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.prescriptions.resolve_multiple_prescriptions(
                prescription_ids=["prescriptionIds"],
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.resolve_multiple_prescriptions(
            prescription_ids=prescription_ids, user_id=user_id, request_options=request_options
        )
        return _response.data
