

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.leave import Leave
from .raw_client import AsyncRawTimeLeavesV1Client, RawTimeLeavesV1Client
from .types.post_v1time_leaves_request_half_day import PostV1TimeLeavesRequestHalfDay
from .types.put_v1time_leaves_id_request_half_day import PutV1TimeLeavesIdRequestHalfDay


OMIT = typing.cast(typing.Any, ...)


class TimeLeavesV1Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTimeLeavesV1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTimeLeavesV1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTimeLeavesV1Client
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
    ) -> typing.List[Leave]:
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
        typing.List[Leave]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_leaves_v1.get_leaves(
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
        half_day: typing.Optional[PostV1TimeLeavesRequestHalfDay] = OMIT,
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

        half_day : typing.Optional[PostV1TimeLeavesRequestHalfDay]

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
        client.time_leaves_v1.create_a_leave(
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
            request_options=request_options,
        )
        return _response.data

    def get_a_leave_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Leave:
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
        Leave
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_leaves_v1.get_a_leave_by_id(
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
        finish_on: typing.Optional[int] = OMIT,
        start_on: typing.Optional[str] = OMIT,
        half_day: typing.Optional[PutV1TimeLeavesIdRequestHalfDay] = OMIT,
        leave_type_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Leave:
        """
        Update a Leave

        Parameters
        ----------
        id : str
            (Required)

        description : typing.Optional[str]

        employee_id : typing.Optional[int]

        finish_on : typing.Optional[int]

        start_on : typing.Optional[str]

        half_day : typing.Optional[PutV1TimeLeavesIdRequestHalfDay]

        leave_type_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Leave
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_leaves_v1.update_a_leave(
            id="id",
        )
        """
        _response = self._raw_client.update_a_leave(
            id,
            description=description,
            employee_id=employee_id,
            finish_on=finish_on,
            start_on=start_on,
            half_day=half_day,
            leave_type_id=leave_type_id,
            request_options=request_options,
        )
        return _response.data

    def delete_a_leave_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Leave:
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
        Leave
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_leaves_v1.delete_a_leave_by_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_leave_by_id(id, request_options=request_options)
        return _response.data


class AsyncTimeLeavesV1Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTimeLeavesV1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTimeLeavesV1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTimeLeavesV1Client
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
    ) -> typing.List[Leave]:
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
        typing.List[Leave]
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
            await client.time_leaves_v1.get_leaves(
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
        half_day: typing.Optional[PostV1TimeLeavesRequestHalfDay] = OMIT,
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

        half_day : typing.Optional[PostV1TimeLeavesRequestHalfDay]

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
            await client.time_leaves_v1.create_a_leave(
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
            request_options=request_options,
        )
        return _response.data

    async def get_a_leave_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Leave:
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
        Leave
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
            await client.time_leaves_v1.get_a_leave_by_id(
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
        finish_on: typing.Optional[int] = OMIT,
        start_on: typing.Optional[str] = OMIT,
        half_day: typing.Optional[PutV1TimeLeavesIdRequestHalfDay] = OMIT,
        leave_type_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Leave:
        """
        Update a Leave

        Parameters
        ----------
        id : str
            (Required)

        description : typing.Optional[str]

        employee_id : typing.Optional[int]

        finish_on : typing.Optional[int]

        start_on : typing.Optional[str]

        half_day : typing.Optional[PutV1TimeLeavesIdRequestHalfDay]

        leave_type_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Leave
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
            await client.time_leaves_v1.update_a_leave(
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
            half_day=half_day,
            leave_type_id=leave_type_id,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_leave_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Leave:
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
        Leave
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
            await client.time_leaves_v1.delete_a_leave_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_leave_by_id(id, request_options=request_options)
        return _response.data
