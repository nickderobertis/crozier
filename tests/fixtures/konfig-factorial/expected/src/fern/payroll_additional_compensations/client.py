

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.compensation import Compensation
from .raw_client import AsyncRawPayrollAdditionalCompensationsClient, RawPayrollAdditionalCompensationsClient
from .types.post_v1payroll_compensations_request_calculation import PostV1PayrollCompensationsRequestCalculation
from .types.post_v1payroll_compensations_request_compensation_type import (
    PostV1PayrollCompensationsRequestCompensationType,
)
from .types.post_v1payroll_compensations_request_recurrence import PostV1PayrollCompensationsRequestRecurrence
from .types.post_v1payroll_compensations_request_unit import PostV1PayrollCompensationsRequestUnit
from .types.put_v1payroll_compensations_id_request_calculation import PutV1PayrollCompensationsIdRequestCalculation
from .types.put_v1payroll_compensations_id_request_compensation_type import (
    PutV1PayrollCompensationsIdRequestCompensationType,
)
from .types.put_v1payroll_compensations_id_request_recurrence import PutV1PayrollCompensationsIdRequestRecurrence
from .types.put_v1payroll_compensations_id_request_unit import PutV1PayrollCompensationsIdRequestUnit


OMIT = typing.cast(typing.Any, ...)


class PayrollAdditionalCompensationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPayrollAdditionalCompensationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPayrollAdditionalCompensationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPayrollAdditionalCompensationsClient
        """
        return self._raw_client

    def get_compensations(
        self,
        *,
        ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        contract_version_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Compensation]:
        """
        This endpoint allows you to retrieve compensations for a company

        Parameters
        ----------
        ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Compensations id array

        contract_version_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Contract versions id array

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Compensation]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_additional_compensations.get_compensations()
        """
        _response = self._raw_client.get_compensations(
            ids=ids, contract_version_ids=contract_version_ids, request_options=request_options
        )
        return _response.data

    def create_a_compensation(
        self,
        *,
        contract_version_id: int,
        contracts_taxonomy_id: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        compensation_type: typing.Optional[PostV1PayrollCompensationsRequestCompensationType] = OMIT,
        amount: typing.Optional[int] = OMIT,
        unit: typing.Optional[PostV1PayrollCompensationsRequestUnit] = OMIT,
        sync_with_supplements: typing.Optional[bool] = OMIT,
        payroll_policy_id: typing.Optional[int] = OMIT,
        recurrence_count: typing.Optional[int] = OMIT,
        starts_on: typing.Optional[str] = OMIT,
        recurrence: typing.Optional[PostV1PayrollCompensationsRequestRecurrence] = OMIT,
        first_payment_on: typing.Optional[str] = OMIT,
        calculation: typing.Optional[PostV1PayrollCompensationsRequestCalculation] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Compensation:
        """
        Creates a compensation for a contract.

        Parameters
        ----------
        contract_version_id : int

        contracts_taxonomy_id : typing.Optional[int]

        description : typing.Optional[str]

        compensation_type : typing.Optional[PostV1PayrollCompensationsRequestCompensationType]

        amount : typing.Optional[int]

        unit : typing.Optional[PostV1PayrollCompensationsRequestUnit]

        sync_with_supplements : typing.Optional[bool]

        payroll_policy_id : typing.Optional[int]

        recurrence_count : typing.Optional[int]

        starts_on : typing.Optional[str]

        recurrence : typing.Optional[PostV1PayrollCompensationsRequestRecurrence]

        first_payment_on : typing.Optional[str]

        calculation : typing.Optional[PostV1PayrollCompensationsRequestCalculation]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Compensation
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_additional_compensations.create_a_compensation(
            contract_version_id=2,
        )
        """
        _response = self._raw_client.create_a_compensation(
            contract_version_id=contract_version_id,
            contracts_taxonomy_id=contracts_taxonomy_id,
            description=description,
            compensation_type=compensation_type,
            amount=amount,
            unit=unit,
            sync_with_supplements=sync_with_supplements,
            payroll_policy_id=payroll_policy_id,
            recurrence_count=recurrence_count,
            starts_on=starts_on,
            recurrence=recurrence,
            first_payment_on=first_payment_on,
            calculation=calculation,
            request_options=request_options,
        )
        return _response.data

    def get_a_compensation(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Compensation:
        """
        This endpoint allows you to retrieve a compensation by id

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Compensation
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_additional_compensations.get_a_compensation(
            id=1,
        )
        """
        _response = self._raw_client.get_a_compensation(id, request_options=request_options)
        return _response.data

    def updates_a_compensation(
        self,
        id: int,
        *,
        contracts_taxonomy_id: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        compensation_type: typing.Optional[PutV1PayrollCompensationsIdRequestCompensationType] = OMIT,
        amount: typing.Optional[int] = OMIT,
        unit: typing.Optional[PutV1PayrollCompensationsIdRequestUnit] = OMIT,
        sync_with_supplements: typing.Optional[bool] = OMIT,
        payroll_policy_id: typing.Optional[int] = OMIT,
        recurrence_count: typing.Optional[int] = OMIT,
        starts_on: typing.Optional[str] = OMIT,
        recurrence: typing.Optional[PutV1PayrollCompensationsIdRequestRecurrence] = OMIT,
        first_payment_on: typing.Optional[str] = OMIT,
        calculation: typing.Optional[PutV1PayrollCompensationsIdRequestCalculation] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Compensation:
        """
        Updates a compensation for a contract.

        Parameters
        ----------
        id : int

        contracts_taxonomy_id : typing.Optional[int]

        description : typing.Optional[str]

        compensation_type : typing.Optional[PutV1PayrollCompensationsIdRequestCompensationType]

        amount : typing.Optional[int]

        unit : typing.Optional[PutV1PayrollCompensationsIdRequestUnit]

        sync_with_supplements : typing.Optional[bool]

        payroll_policy_id : typing.Optional[int]

        recurrence_count : typing.Optional[int]

        starts_on : typing.Optional[str]

        recurrence : typing.Optional[PutV1PayrollCompensationsIdRequestRecurrence]

        first_payment_on : typing.Optional[str]

        calculation : typing.Optional[PutV1PayrollCompensationsIdRequestCalculation]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Compensation
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_additional_compensations.updates_a_compensation(
            id=1,
        )
        """
        _response = self._raw_client.updates_a_compensation(
            id,
            contracts_taxonomy_id=contracts_taxonomy_id,
            description=description,
            compensation_type=compensation_type,
            amount=amount,
            unit=unit,
            sync_with_supplements=sync_with_supplements,
            payroll_policy_id=payroll_policy_id,
            recurrence_count=recurrence_count,
            starts_on=starts_on,
            recurrence=recurrence,
            first_payment_on=first_payment_on,
            calculation=calculation,
            request_options=request_options,
        )
        return _response.data

    def delete_a_compensation(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Compensation]:
        """
        Delete a compensation

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Compensation]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_additional_compensations.delete_a_compensation(
            id=1,
        )
        """
        _response = self._raw_client.delete_a_compensation(id, request_options=request_options)
        return _response.data


class AsyncPayrollAdditionalCompensationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPayrollAdditionalCompensationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPayrollAdditionalCompensationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPayrollAdditionalCompensationsClient
        """
        return self._raw_client

    async def get_compensations(
        self,
        *,
        ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        contract_version_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Compensation]:
        """
        This endpoint allows you to retrieve compensations for a company

        Parameters
        ----------
        ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Compensations id array

        contract_version_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Contract versions id array

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Compensation]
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
            await client.payroll_additional_compensations.get_compensations()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_compensations(
            ids=ids, contract_version_ids=contract_version_ids, request_options=request_options
        )
        return _response.data

    async def create_a_compensation(
        self,
        *,
        contract_version_id: int,
        contracts_taxonomy_id: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        compensation_type: typing.Optional[PostV1PayrollCompensationsRequestCompensationType] = OMIT,
        amount: typing.Optional[int] = OMIT,
        unit: typing.Optional[PostV1PayrollCompensationsRequestUnit] = OMIT,
        sync_with_supplements: typing.Optional[bool] = OMIT,
        payroll_policy_id: typing.Optional[int] = OMIT,
        recurrence_count: typing.Optional[int] = OMIT,
        starts_on: typing.Optional[str] = OMIT,
        recurrence: typing.Optional[PostV1PayrollCompensationsRequestRecurrence] = OMIT,
        first_payment_on: typing.Optional[str] = OMIT,
        calculation: typing.Optional[PostV1PayrollCompensationsRequestCalculation] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Compensation:
        """
        Creates a compensation for a contract.

        Parameters
        ----------
        contract_version_id : int

        contracts_taxonomy_id : typing.Optional[int]

        description : typing.Optional[str]

        compensation_type : typing.Optional[PostV1PayrollCompensationsRequestCompensationType]

        amount : typing.Optional[int]

        unit : typing.Optional[PostV1PayrollCompensationsRequestUnit]

        sync_with_supplements : typing.Optional[bool]

        payroll_policy_id : typing.Optional[int]

        recurrence_count : typing.Optional[int]

        starts_on : typing.Optional[str]

        recurrence : typing.Optional[PostV1PayrollCompensationsRequestRecurrence]

        first_payment_on : typing.Optional[str]

        calculation : typing.Optional[PostV1PayrollCompensationsRequestCalculation]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Compensation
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
            await client.payroll_additional_compensations.create_a_compensation(
                contract_version_id=2,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_compensation(
            contract_version_id=contract_version_id,
            contracts_taxonomy_id=contracts_taxonomy_id,
            description=description,
            compensation_type=compensation_type,
            amount=amount,
            unit=unit,
            sync_with_supplements=sync_with_supplements,
            payroll_policy_id=payroll_policy_id,
            recurrence_count=recurrence_count,
            starts_on=starts_on,
            recurrence=recurrence,
            first_payment_on=first_payment_on,
            calculation=calculation,
            request_options=request_options,
        )
        return _response.data

    async def get_a_compensation(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Compensation:
        """
        This endpoint allows you to retrieve a compensation by id

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Compensation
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
            await client.payroll_additional_compensations.get_a_compensation(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_compensation(id, request_options=request_options)
        return _response.data

    async def updates_a_compensation(
        self,
        id: int,
        *,
        contracts_taxonomy_id: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        compensation_type: typing.Optional[PutV1PayrollCompensationsIdRequestCompensationType] = OMIT,
        amount: typing.Optional[int] = OMIT,
        unit: typing.Optional[PutV1PayrollCompensationsIdRequestUnit] = OMIT,
        sync_with_supplements: typing.Optional[bool] = OMIT,
        payroll_policy_id: typing.Optional[int] = OMIT,
        recurrence_count: typing.Optional[int] = OMIT,
        starts_on: typing.Optional[str] = OMIT,
        recurrence: typing.Optional[PutV1PayrollCompensationsIdRequestRecurrence] = OMIT,
        first_payment_on: typing.Optional[str] = OMIT,
        calculation: typing.Optional[PutV1PayrollCompensationsIdRequestCalculation] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Compensation:
        """
        Updates a compensation for a contract.

        Parameters
        ----------
        id : int

        contracts_taxonomy_id : typing.Optional[int]

        description : typing.Optional[str]

        compensation_type : typing.Optional[PutV1PayrollCompensationsIdRequestCompensationType]

        amount : typing.Optional[int]

        unit : typing.Optional[PutV1PayrollCompensationsIdRequestUnit]

        sync_with_supplements : typing.Optional[bool]

        payroll_policy_id : typing.Optional[int]

        recurrence_count : typing.Optional[int]

        starts_on : typing.Optional[str]

        recurrence : typing.Optional[PutV1PayrollCompensationsIdRequestRecurrence]

        first_payment_on : typing.Optional[str]

        calculation : typing.Optional[PutV1PayrollCompensationsIdRequestCalculation]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Compensation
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
            await client.payroll_additional_compensations.updates_a_compensation(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.updates_a_compensation(
            id,
            contracts_taxonomy_id=contracts_taxonomy_id,
            description=description,
            compensation_type=compensation_type,
            amount=amount,
            unit=unit,
            sync_with_supplements=sync_with_supplements,
            payroll_policy_id=payroll_policy_id,
            recurrence_count=recurrence_count,
            starts_on=starts_on,
            recurrence=recurrence,
            first_payment_on=first_payment_on,
            calculation=calculation,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_compensation(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Compensation]:
        """
        Delete a compensation

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Compensation]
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
            await client.payroll_additional_compensations.delete_a_compensation(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_compensation(id, request_options=request_options)
        return _response.data
