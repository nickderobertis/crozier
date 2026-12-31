

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.leave import Leave
from ..types.leave_v2 import LeaveV2
from .raw_client import AsyncRawTimeLeavesV2Client, RawTimeLeavesV2Client
from .types.post_v2time_leaves_request_half_day import PostV2TimeLeavesRequestHalfDay


OMIT = typing.cast(typing.Any, ...)


class TimeLeavesV2Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTimeLeavesV2Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTimeLeavesV2Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTimeLeavesV2Client
        """
        return self._raw_client

    def get_leaves(
        self,
        *,
        employee_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        leave_type_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        from_: typing.Optional[str] = None,
        to: typing.Optional[str] = None,
        include_leave_type: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LeaveV2]:
        """
        Get Leaves from a company

        Parameters
        ----------
        employee_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employees id array

        leave_type_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Leave type id array

        from_ : typing.Optional[str]
            It should be a valid date following the format YYYY-MM-DD

        to : typing.Optional[str]
            It should be a valid date following the format YYYY-MM-DD

        include_leave_type : typing.Optional[bool]
            Include leave type name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LeaveV2]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_leaves_v2.get_leaves(
            from_="2023-01-03",
            to="2023-01-04",
        )
        """
        _response = self._raw_client.get_leaves(
            employee_ids=employee_ids,
            leave_type_ids=leave_type_ids,
            from_=from_,
            to=to,
            include_leave_type=include_leave_type,
            request_options=request_options,
        )
        return _response.data

    def create_a_leave(
        self,
        *,
        start_on: str,
        finish_on: str,
        employee_id: int,
        leave_type_id: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        half_day: typing.Optional[PostV2TimeLeavesRequestHalfDay] = OMIT,
        start_time: typing.Optional[str] = OMIT,
        hours_amount_in_cents: typing.Optional[int] = OMIT,
        medical_leave_type: typing.Optional[int] = OMIT,
        effective_on: typing.Optional[str] = OMIT,
        medical_discharge_reason: typing.Optional[str] = OMIT,
        colegiate_number: typing.Optional[int] = OMIT,
        has_previous_relapse: typing.Optional[bool] = OMIT,
        relapse_leave_id: typing.Optional[int] = OMIT,
        relapse_on: typing.Optional[str] = OMIT,
        accident_on: typing.Optional[str] = OMIT,
        paternity_birth_on: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Leave:
        """
        Creates a Leave

        Parameters
        ----------
        start_on : str

        finish_on : str

        employee_id : int

        leave_type_id : typing.Optional[int]

        description : typing.Optional[str]

        half_day : typing.Optional[PostV2TimeLeavesRequestHalfDay]

        start_time : typing.Optional[str]

        hours_amount_in_cents : typing.Optional[int]

        medical_leave_type : typing.Optional[int]

        effective_on : typing.Optional[str]

        medical_discharge_reason : typing.Optional[str]

        colegiate_number : typing.Optional[int]

        has_previous_relapse : typing.Optional[bool]

        relapse_leave_id : typing.Optional[int]

        relapse_on : typing.Optional[str]

        accident_on : typing.Optional[str]

        paternity_birth_on : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Leave
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_leaves_v2.create_a_leave(
            start_on="2022-03-03",
            finish_on="2022-03-03",
            employee_id=5,
        )
        """
        _response = self._raw_client.create_a_leave(
            start_on=start_on,
            finish_on=finish_on,
            employee_id=employee_id,
            leave_type_id=leave_type_id,
            description=description,
            half_day=half_day,
            start_time=start_time,
            hours_amount_in_cents=hours_amount_in_cents,
            medical_leave_type=medical_leave_type,
            effective_on=effective_on,
            medical_discharge_reason=medical_discharge_reason,
            colegiate_number=colegiate_number,
            has_previous_relapse=has_previous_relapse,
            relapse_leave_id=relapse_leave_id,
            relapse_on=relapse_on,
            accident_on=accident_on,
            paternity_birth_on=paternity_birth_on,
            request_options=request_options,
        )
        return _response.data

    def get_a_leave_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> LeaveV2:
        """
        Get a Leave by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeaveV2
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_leaves_v2.get_a_leave_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_a_leave_by_id(id, request_options=request_options)
        return _response.data

    def update_a_leave(
        self,
        id: str,
        *,
        description: typing.Optional[str] = OMIT,
        employee_id: typing.Optional[int] = OMIT,
        finish_on: typing.Optional[str] = OMIT,
        start_on: typing.Optional[str] = OMIT,
        start_time: typing.Optional[str] = OMIT,
        hour_amount_in_cents: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LeaveV2:
        """
        Update a Leave

        Parameters
        ----------
        id : str
            (Required)

        description : typing.Optional[str]

        employee_id : typing.Optional[int]

        finish_on : typing.Optional[str]

        start_on : typing.Optional[str]

        start_time : typing.Optional[str]

        hour_amount_in_cents : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeaveV2
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_leaves_v2.update_a_leave(
            id="id",
        )
        """
        _response = self._raw_client.update_a_leave(
            id,
            description=description,
            employee_id=employee_id,
            finish_on=finish_on,
            start_on=start_on,
            start_time=start_time,
            hour_amount_in_cents=hour_amount_in_cents,
            request_options=request_options,
        )
        return _response.data

    def delete_a_leave_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> LeaveV2:
        """
        Delete a Leave by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeaveV2
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_leaves_v2.delete_a_leave_by_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_leave_by_id(id, request_options=request_options)
        return _response.data


class AsyncTimeLeavesV2Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTimeLeavesV2Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTimeLeavesV2Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTimeLeavesV2Client
        """
        return self._raw_client

    async def get_leaves(
        self,
        *,
        employee_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        leave_type_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        from_: typing.Optional[str] = None,
        to: typing.Optional[str] = None,
        include_leave_type: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LeaveV2]:
        """
        Get Leaves from a company

        Parameters
        ----------
        employee_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employees id array

        leave_type_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Leave type id array

        from_ : typing.Optional[str]
            It should be a valid date following the format YYYY-MM-DD

        to : typing.Optional[str]
            It should be a valid date following the format YYYY-MM-DD

        include_leave_type : typing.Optional[bool]
            Include leave type name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LeaveV2]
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
            await client.time_leaves_v2.get_leaves(
                from_="2023-01-03",
                to="2023-01-04",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_leaves(
            employee_ids=employee_ids,
            leave_type_ids=leave_type_ids,
            from_=from_,
            to=to,
            include_leave_type=include_leave_type,
            request_options=request_options,
        )
        return _response.data

    async def create_a_leave(
        self,
        *,
        start_on: str,
        finish_on: str,
        employee_id: int,
        leave_type_id: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        half_day: typing.Optional[PostV2TimeLeavesRequestHalfDay] = OMIT,
        start_time: typing.Optional[str] = OMIT,
        hours_amount_in_cents: typing.Optional[int] = OMIT,
        medical_leave_type: typing.Optional[int] = OMIT,
        effective_on: typing.Optional[str] = OMIT,
        medical_discharge_reason: typing.Optional[str] = OMIT,
        colegiate_number: typing.Optional[int] = OMIT,
        has_previous_relapse: typing.Optional[bool] = OMIT,
        relapse_leave_id: typing.Optional[int] = OMIT,
        relapse_on: typing.Optional[str] = OMIT,
        accident_on: typing.Optional[str] = OMIT,
        paternity_birth_on: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Leave:
        """
        Creates a Leave

        Parameters
        ----------
        start_on : str

        finish_on : str

        employee_id : int

        leave_type_id : typing.Optional[int]

        description : typing.Optional[str]

        half_day : typing.Optional[PostV2TimeLeavesRequestHalfDay]

        start_time : typing.Optional[str]

        hours_amount_in_cents : typing.Optional[int]

        medical_leave_type : typing.Optional[int]

        effective_on : typing.Optional[str]

        medical_discharge_reason : typing.Optional[str]

        colegiate_number : typing.Optional[int]

        has_previous_relapse : typing.Optional[bool]

        relapse_leave_id : typing.Optional[int]

        relapse_on : typing.Optional[str]

        accident_on : typing.Optional[str]

        paternity_birth_on : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Leave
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
            await client.time_leaves_v2.create_a_leave(
                start_on="2022-03-03",
                finish_on="2022-03-03",
                employee_id=5,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_leave(
            start_on=start_on,
            finish_on=finish_on,
            employee_id=employee_id,
            leave_type_id=leave_type_id,
            description=description,
            half_day=half_day,
            start_time=start_time,
            hours_amount_in_cents=hours_amount_in_cents,
            medical_leave_type=medical_leave_type,
            effective_on=effective_on,
            medical_discharge_reason=medical_discharge_reason,
            colegiate_number=colegiate_number,
            has_previous_relapse=has_previous_relapse,
            relapse_leave_id=relapse_leave_id,
            relapse_on=relapse_on,
            accident_on=accident_on,
            paternity_birth_on=paternity_birth_on,
            request_options=request_options,
        )
        return _response.data

    async def get_a_leave_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> LeaveV2:
        """
        Get a Leave by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeaveV2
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
            await client.time_leaves_v2.get_a_leave_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_leave_by_id(id, request_options=request_options)
        return _response.data

    async def update_a_leave(
        self,
        id: str,
        *,
        description: typing.Optional[str] = OMIT,
        employee_id: typing.Optional[int] = OMIT,
        finish_on: typing.Optional[str] = OMIT,
        start_on: typing.Optional[str] = OMIT,
        start_time: typing.Optional[str] = OMIT,
        hour_amount_in_cents: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LeaveV2:
        """
        Update a Leave

        Parameters
        ----------
        id : str
            (Required)

        description : typing.Optional[str]

        employee_id : typing.Optional[int]

        finish_on : typing.Optional[str]

        start_on : typing.Optional[str]

        start_time : typing.Optional[str]

        hour_amount_in_cents : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeaveV2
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
            await client.time_leaves_v2.update_a_leave(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_leave(
            id,
            description=description,
            employee_id=employee_id,
            finish_on=finish_on,
            start_on=start_on,
            start_time=start_time,
            hour_amount_in_cents=hour_amount_in_cents,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_leave_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LeaveV2:
        """
        Delete a Leave by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeaveV2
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
            await client.time_leaves_v2.delete_a_leave_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_leave_by_id(id, request_options=request_options)
        return _response.data
