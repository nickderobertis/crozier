

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.leave_type import LeaveType
from .raw_client import AsyncRawTimeLeaveTypesClient, RawTimeLeaveTypesClient


OMIT = typing.cast(typing.Any, ...)


class TimeLeaveTypesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTimeLeaveTypesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTimeLeaveTypesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTimeLeaveTypesClient
        """
        return self._raw_client

    def get_leave_types(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[LeaveType]:
        """
        Get Leave types from a company

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LeaveType]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_leave_types.get_leave_types()
        """
        _response = self._raw_client.get_leave_types(request_options=request_options)
        return _response.data

    def create_a_leave_type(
        self,
        *,
        name: str,
        color: str,
        accrues: typing.Optional[bool] = OMIT,
        active: typing.Optional[bool] = OMIT,
        approval_required: typing.Optional[bool] = OMIT,
        attachment: typing.Optional[bool] = OMIT,
        visibility: typing.Optional[bool] = OMIT,
        workable: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LeaveType:
        """
        Create a Leave Type

        Parameters
        ----------
        name : str

        color : str

        accrues : typing.Optional[bool]

        active : typing.Optional[bool]

        approval_required : typing.Optional[bool]

        attachment : typing.Optional[bool]

        visibility : typing.Optional[bool]

        workable : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeaveType
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_leave_types.create_a_leave_type(
            name="holiday",
            color="07A2AD",
        )
        """
        _response = self._raw_client.create_a_leave_type(
            name=name,
            color=color,
            accrues=accrues,
            active=active,
            approval_required=approval_required,
            attachment=attachment,
            visibility=visibility,
            workable=workable,
            request_options=request_options,
        )
        return _response.data

    def update_a_leave_type(
        self,
        id: str,
        *,
        name: str,
        color: str,
        accrues: typing.Optional[bool] = OMIT,
        active: typing.Optional[bool] = OMIT,
        approval_required: typing.Optional[bool] = OMIT,
        attachment: typing.Optional[bool] = OMIT,
        visibility: typing.Optional[bool] = OMIT,
        workable: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LeaveType:
        """
        Update a Leave Type

        Parameters
        ----------
        id : str
            (Required)

        name : str

        color : str

        accrues : typing.Optional[bool]

        active : typing.Optional[bool]

        approval_required : typing.Optional[bool]

        attachment : typing.Optional[bool]

        visibility : typing.Optional[bool]

        workable : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeaveType
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_leave_types.update_a_leave_type(
            id="id",
            name="Special appointment",
            color="FFFFFF",
        )
        """
        _response = self._raw_client.update_a_leave_type(
            id,
            name=name,
            color=color,
            accrues=accrues,
            active=active,
            approval_required=approval_required,
            attachment=attachment,
            visibility=visibility,
            workable=workable,
            request_options=request_options,
        )
        return _response.data


class AsyncTimeLeaveTypesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTimeLeaveTypesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTimeLeaveTypesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTimeLeaveTypesClient
        """
        return self._raw_client

    async def get_leave_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[LeaveType]:
        """
        Get Leave types from a company

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LeaveType]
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
            await client.time_leave_types.get_leave_types()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_leave_types(request_options=request_options)
        return _response.data

    async def create_a_leave_type(
        self,
        *,
        name: str,
        color: str,
        accrues: typing.Optional[bool] = OMIT,
        active: typing.Optional[bool] = OMIT,
        approval_required: typing.Optional[bool] = OMIT,
        attachment: typing.Optional[bool] = OMIT,
        visibility: typing.Optional[bool] = OMIT,
        workable: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LeaveType:
        """
        Create a Leave Type

        Parameters
        ----------
        name : str

        color : str

        accrues : typing.Optional[bool]

        active : typing.Optional[bool]

        approval_required : typing.Optional[bool]

        attachment : typing.Optional[bool]

        visibility : typing.Optional[bool]

        workable : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeaveType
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
            await client.time_leave_types.create_a_leave_type(
                name="holiday",
                color="07A2AD",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_leave_type(
            name=name,
            color=color,
            accrues=accrues,
            active=active,
            approval_required=approval_required,
            attachment=attachment,
            visibility=visibility,
            workable=workable,
            request_options=request_options,
        )
        return _response.data

    async def update_a_leave_type(
        self,
        id: str,
        *,
        name: str,
        color: str,
        accrues: typing.Optional[bool] = OMIT,
        active: typing.Optional[bool] = OMIT,
        approval_required: typing.Optional[bool] = OMIT,
        attachment: typing.Optional[bool] = OMIT,
        visibility: typing.Optional[bool] = OMIT,
        workable: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LeaveType:
        """
        Update a Leave Type

        Parameters
        ----------
        id : str
            (Required)

        name : str

        color : str

        accrues : typing.Optional[bool]

        active : typing.Optional[bool]

        approval_required : typing.Optional[bool]

        attachment : typing.Optional[bool]

        visibility : typing.Optional[bool]

        workable : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LeaveType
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
            await client.time_leave_types.update_a_leave_type(
                id="id",
                name="Special appointment",
                color="FFFFFF",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_leave_type(
            id,
            name=name,
            color=color,
            accrues=accrues,
            active=active,
            approval_required=approval_required,
            attachment=attachment,
            visibility=visibility,
            workable=workable,
            request_options=request_options,
        )
        return _response.data
