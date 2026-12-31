

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.family_situation import FamilySituation
from .raw_client import AsyncRawPayrollFamilySituationsClient, RawPayrollFamilySituationsClient
from .types.post_v1payroll_family_situation_request_civil_status import PostV1PayrollFamilySituationRequestCivilStatus
from .types.put_v1payroll_family_situation_id_request_civil_status import (
    PutV1PayrollFamilySituationIdRequestCivilStatus,
)


OMIT = typing.cast(typing.Any, ...)


class PayrollFamilySituationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPayrollFamilySituationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPayrollFamilySituationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPayrollFamilySituationsClient
        """
        return self._raw_client

    def get_all_family_situations_only_fr_employees(
        self, *, employee_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FamilySituation]:
        """
        Get all family situations - only FR employees

        Parameters
        ----------
        employee_id : typing.Optional[str]
            Get all family situations given an employee

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FamilySituation]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_family_situations.get_all_family_situations_only_fr_employees()
        """
        _response = self._raw_client.get_all_family_situations_only_fr_employees(
            employee_id=employee_id, request_options=request_options
        )
        return _response.data

    def create_a_family_situation(
        self,
        *,
        employee_id: int,
        civil_status: PostV1PayrollFamilySituationRequestCivilStatus,
        number_of_dependants: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FamilySituation:
        """
        Create a Family Situation

        Parameters
        ----------
        employee_id : int

        civil_status : PostV1PayrollFamilySituationRequestCivilStatus

        number_of_dependants : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FamilySituation
            Created

        Examples
        --------
        from fern.payroll_family_situations import (
            PostV1PayrollFamilySituationRequestCivilStatus,
        )

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_family_situations.create_a_family_situation(
            employee_id=3,
            civil_status=PostV1PayrollFamilySituationRequestCivilStatus.SINGLE,
        )
        """
        _response = self._raw_client.create_a_family_situation(
            employee_id=employee_id,
            civil_status=civil_status,
            number_of_dependants=number_of_dependants,
            request_options=request_options,
        )
        return _response.data

    def update_a_family_situation(
        self,
        id: str,
        *,
        employee_id: typing.Optional[int] = OMIT,
        civil_status: typing.Optional[PutV1PayrollFamilySituationIdRequestCivilStatus] = OMIT,
        number_of_dependants: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FamilySituation:
        """
        Update a Family Situation

        Parameters
        ----------
        id : str
            (Required)

        employee_id : typing.Optional[int]

        civil_status : typing.Optional[PutV1PayrollFamilySituationIdRequestCivilStatus]

        number_of_dependants : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FamilySituation
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_family_situations.update_a_family_situation(
            id="id",
        )
        """
        _response = self._raw_client.update_a_family_situation(
            id,
            employee_id=employee_id,
            civil_status=civil_status,
            number_of_dependants=number_of_dependants,
            request_options=request_options,
        )
        return _response.data


class AsyncPayrollFamilySituationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPayrollFamilySituationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPayrollFamilySituationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPayrollFamilySituationsClient
        """
        return self._raw_client

    async def get_all_family_situations_only_fr_employees(
        self, *, employee_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FamilySituation]:
        """
        Get all family situations - only FR employees

        Parameters
        ----------
        employee_id : typing.Optional[str]
            Get all family situations given an employee

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FamilySituation]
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
            await client.payroll_family_situations.get_all_family_situations_only_fr_employees()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_family_situations_only_fr_employees(
            employee_id=employee_id, request_options=request_options
        )
        return _response.data

    async def create_a_family_situation(
        self,
        *,
        employee_id: int,
        civil_status: PostV1PayrollFamilySituationRequestCivilStatus,
        number_of_dependants: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FamilySituation:
        """
        Create a Family Situation

        Parameters
        ----------
        employee_id : int

        civil_status : PostV1PayrollFamilySituationRequestCivilStatus

        number_of_dependants : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FamilySituation
            Created

        Examples
        --------
        import asyncio

        from fern.payroll_family_situations import (
            PostV1PayrollFamilySituationRequestCivilStatus,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payroll_family_situations.create_a_family_situation(
                employee_id=3,
                civil_status=PostV1PayrollFamilySituationRequestCivilStatus.SINGLE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_family_situation(
            employee_id=employee_id,
            civil_status=civil_status,
            number_of_dependants=number_of_dependants,
            request_options=request_options,
        )
        return _response.data

    async def update_a_family_situation(
        self,
        id: str,
        *,
        employee_id: typing.Optional[int] = OMIT,
        civil_status: typing.Optional[PutV1PayrollFamilySituationIdRequestCivilStatus] = OMIT,
        number_of_dependants: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FamilySituation:
        """
        Update a Family Situation

        Parameters
        ----------
        id : str
            (Required)

        employee_id : typing.Optional[int]

        civil_status : typing.Optional[PutV1PayrollFamilySituationIdRequestCivilStatus]

        number_of_dependants : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FamilySituation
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
            await client.payroll_family_situations.update_a_family_situation(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_family_situation(
            id,
            employee_id=employee_id,
            civil_status=civil_status,
            number_of_dependants=number_of_dependants,
            request_options=request_options,
        )
        return _response.data
