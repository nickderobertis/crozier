

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.conversion_result import ConversionResult
from ..types.lift_max import LiftMax
from ..types.lift_max_with_warnings import LiftMaxWithWarnings
from ..types.paginated_lift_maxes import PaginatedLiftMaxes
from .raw_client import AsyncRawLiftMaxesClient, RawLiftMaxesClient
from .types.create_lift_max_request_type import CreateLiftMaxRequestType
from .types.get_lift_maxes_id_convert_request_to_type import GetLiftMaxesIdConvertRequestToType
from .types.get_users_user_id_lift_maxes_current_request_type import GetUsersUserIdLiftMaxesCurrentRequestType
from .types.get_users_user_id_lift_maxes_request_sort_order import GetUsersUserIdLiftMaxesRequestSortOrder
from .types.get_users_user_id_lift_maxes_request_type import GetUsersUserIdLiftMaxesRequestType


OMIT = typing.cast(typing.Any, ...)


class LiftMaxesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLiftMaxesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLiftMaxesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLiftMaxesClient
        """
        return self._raw_client

    def list_lift_maxes_for_a_user(
        self,
        user_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        sort_order: typing.Optional[GetUsersUserIdLiftMaxesRequestSortOrder] = None,
        lift_id: typing.Optional[str] = None,
        type: typing.Optional[GetUsersUserIdLiftMaxesRequestType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedLiftMaxes:
        """
        List all lift maxes for a user (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        sort_order : typing.Optional[GetUsersUserIdLiftMaxesRequestSortOrder]
            Sort order (default desc by effective_date)

        lift_id : typing.Optional[str]
            Filter by lift ID

        type : typing.Optional[GetUsersUserIdLiftMaxesRequestType]
            Filter by max type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedLiftMaxes
            Paginated list of lift maxes

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.lift_maxes.list_lift_maxes_for_a_user(
            user_id="userId",
        )
        """
        _response = self._raw_client.list_lift_maxes_for_a_user(
            user_id,
            page=page,
            page_size=page_size,
            sort_order=sort_order,
            lift_id=lift_id,
            type=type,
            request_options=request_options,
        )
        return _response.data

    def create_a_lift_max(
        self,
        user_id: str,
        *,
        lift_id: str,
        value: float,
        type: typing.Optional[CreateLiftMaxRequestType] = OMIT,
        effective_date: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LiftMaxWithWarnings:
        """
        Create a new lift max for a user (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        lift_id : str

        value : float
            Weight value (must be positive). Training Max will be set to 90% of this value.

        type : typing.Optional[CreateLiftMaxRequestType]
            Ignored - always creates ONE_RM. Training Max is auto-calculated at 90%.

        effective_date : typing.Optional[dt.datetime]
            Date when this max became effective

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LiftMaxWithWarnings
            Lift max created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.lift_maxes.create_a_lift_max(
            user_id="userId",
            lift_id="liftId",
            value=1.1,
        )
        """
        _response = self._raw_client.create_a_lift_max(
            user_id,
            lift_id=lift_id,
            value=value,
            type=type,
            effective_date=effective_date,
            request_options=request_options,
        )
        return _response.data

    def get_current_lift_max(
        self,
        user_id: str,
        *,
        lift: str,
        type: GetUsersUserIdLiftMaxesCurrentRequestType,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LiftMax:
        """
        Get the most recent lift max for a user, lift, and type (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        lift : str
            Lift ID

        type : GetUsersUserIdLiftMaxesCurrentRequestType
            Max type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LiftMax
            Current lift max

        Examples
        --------
        from fern.lift_maxes import GetUsersUserIdLiftMaxesCurrentRequestType

        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.lift_maxes.get_current_lift_max(
            user_id="userId",
            lift="lift",
            type=GetUsersUserIdLiftMaxesCurrentRequestType.ONE_RM,
        )
        """
        _response = self._raw_client.get_current_lift_max(
            user_id, lift=lift, type=type, request_options=request_options
        )
        return _response.data

    def get_a_lift_max_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> LiftMax:
        """
        Parameters
        ----------
        id : str
            Lift max ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LiftMax
            Lift max found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.lift_maxes.get_a_lift_max_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_a_lift_max_by_id(id, request_options=request_options)
        return _response.data

    def update_a_lift_max(
        self,
        id: str,
        *,
        value: typing.Optional[float] = OMIT,
        effective_date: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LiftMaxWithWarnings:
        """
        Parameters
        ----------
        id : str
            Lift max ID

        value : typing.Optional[float]

        effective_date : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LiftMaxWithWarnings
            Lift max updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.lift_maxes.update_a_lift_max(
            id="id",
        )
        """
        _response = self._raw_client.update_a_lift_max(
            id, value=value, effective_date=effective_date, request_options=request_options
        )
        return _response.data

    def delete_a_lift_max(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str
            Lift max ID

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
        client.lift_maxes.delete_a_lift_max(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_lift_max(id, request_options=request_options)
        return _response.data

    def convert_a_lift_max(
        self,
        id: str,
        *,
        to_type: GetLiftMaxesIdConvertRequestToType,
        percentage: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConversionResult:
        """
        Convert a lift max between 1RM and Training Max

        Parameters
        ----------
        id : str
            Lift max ID

        to_type : GetLiftMaxesIdConvertRequestToType
            Target type

        percentage : typing.Optional[float]
            Conversion percentage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConversionResult
            Conversion result

        Examples
        --------
        from fern.lift_maxes import GetLiftMaxesIdConvertRequestToType

        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.lift_maxes.convert_a_lift_max(
            id="id",
            to_type=GetLiftMaxesIdConvertRequestToType.ONE_RM,
        )
        """
        _response = self._raw_client.convert_a_lift_max(
            id, to_type=to_type, percentage=percentage, request_options=request_options
        )
        return _response.data


class AsyncLiftMaxesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLiftMaxesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLiftMaxesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLiftMaxesClient
        """
        return self._raw_client

    async def list_lift_maxes_for_a_user(
        self,
        user_id: str,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        sort_order: typing.Optional[GetUsersUserIdLiftMaxesRequestSortOrder] = None,
        lift_id: typing.Optional[str] = None,
        type: typing.Optional[GetUsersUserIdLiftMaxesRequestType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedLiftMaxes:
        """
        List all lift maxes for a user (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        sort_order : typing.Optional[GetUsersUserIdLiftMaxesRequestSortOrder]
            Sort order (default desc by effective_date)

        lift_id : typing.Optional[str]
            Filter by lift ID

        type : typing.Optional[GetUsersUserIdLiftMaxesRequestType]
            Filter by max type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedLiftMaxes
            Paginated list of lift maxes

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lift_maxes.list_lift_maxes_for_a_user(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_lift_maxes_for_a_user(
            user_id,
            page=page,
            page_size=page_size,
            sort_order=sort_order,
            lift_id=lift_id,
            type=type,
            request_options=request_options,
        )
        return _response.data

    async def create_a_lift_max(
        self,
        user_id: str,
        *,
        lift_id: str,
        value: float,
        type: typing.Optional[CreateLiftMaxRequestType] = OMIT,
        effective_date: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LiftMaxWithWarnings:
        """
        Create a new lift max for a user (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        lift_id : str

        value : float
            Weight value (must be positive). Training Max will be set to 90% of this value.

        type : typing.Optional[CreateLiftMaxRequestType]
            Ignored - always creates ONE_RM. Training Max is auto-calculated at 90%.

        effective_date : typing.Optional[dt.datetime]
            Date when this max became effective

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LiftMaxWithWarnings
            Lift max created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lift_maxes.create_a_lift_max(
                user_id="userId",
                lift_id="liftId",
                value=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_lift_max(
            user_id,
            lift_id=lift_id,
            value=value,
            type=type,
            effective_date=effective_date,
            request_options=request_options,
        )
        return _response.data

    async def get_current_lift_max(
        self,
        user_id: str,
        *,
        lift: str,
        type: GetUsersUserIdLiftMaxesCurrentRequestType,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LiftMax:
        """
        Get the most recent lift max for a user, lift, and type (owner/admin only)

        Parameters
        ----------
        user_id : str
            User ID

        lift : str
            Lift ID

        type : GetUsersUserIdLiftMaxesCurrentRequestType
            Max type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LiftMax
            Current lift max

        Examples
        --------
        import asyncio

        from fern.lift_maxes import GetUsersUserIdLiftMaxesCurrentRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lift_maxes.get_current_lift_max(
                user_id="userId",
                lift="lift",
                type=GetUsersUserIdLiftMaxesCurrentRequestType.ONE_RM,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_current_lift_max(
            user_id, lift=lift, type=type, request_options=request_options
        )
        return _response.data

    async def get_a_lift_max_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LiftMax:
        """
        Parameters
        ----------
        id : str
            Lift max ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LiftMax
            Lift max found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lift_maxes.get_a_lift_max_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_lift_max_by_id(id, request_options=request_options)
        return _response.data

    async def update_a_lift_max(
        self,
        id: str,
        *,
        value: typing.Optional[float] = OMIT,
        effective_date: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LiftMaxWithWarnings:
        """
        Parameters
        ----------
        id : str
            Lift max ID

        value : typing.Optional[float]

        effective_date : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LiftMaxWithWarnings
            Lift max updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lift_maxes.update_a_lift_max(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_lift_max(
            id, value=value, effective_date=effective_date, request_options=request_options
        )
        return _response.data

    async def delete_a_lift_max(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str
            Lift max ID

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
            await client.lift_maxes.delete_a_lift_max(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_lift_max(id, request_options=request_options)
        return _response.data

    async def convert_a_lift_max(
        self,
        id: str,
        *,
        to_type: GetLiftMaxesIdConvertRequestToType,
        percentage: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ConversionResult:
        """
        Convert a lift max between 1RM and Training Max

        Parameters
        ----------
        id : str
            Lift max ID

        to_type : GetLiftMaxesIdConvertRequestToType
            Target type

        percentage : typing.Optional[float]
            Conversion percentage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConversionResult
            Conversion result

        Examples
        --------
        import asyncio

        from fern.lift_maxes import GetLiftMaxesIdConvertRequestToType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lift_maxes.convert_a_lift_max(
                id="id",
                to_type=GetLiftMaxesIdConvertRequestToType.ONE_RM,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.convert_a_lift_max(
            id, to_type=to_type, percentage=percentage, request_options=request_options
        )
        return _response.data
