

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.contract_version import ContractVersion
from .raw_client import AsyncRawPayrollContractsClient, RawPayrollContractsClient
from .types.post_v1payroll_contract_versions_request_salary_frequency import (
    PostV1PayrollContractVersionsRequestSalaryFrequency,
)
from .types.post_v1payroll_contract_versions_request_working_hours_frequency import (
    PostV1PayrollContractVersionsRequestWorkingHoursFrequency,
)
from .types.put_v1payroll_contract_versions_id_request_salary_frequency import (
    PutV1PayrollContractVersionsIdRequestSalaryFrequency,
)
from .types.put_v1payroll_contract_versions_id_request_working_hours_frequency import (
    PutV1PayrollContractVersionsIdRequestWorkingHoursFrequency,
)


OMIT = typing.cast(typing.Any, ...)


class PayrollContractsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPayrollContractsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPayrollContractsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPayrollContractsClient
        """
        return self._raw_client

    def get_all_contract_versions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ContractVersion]:
        """
        Get all contract Versions

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ContractVersion]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_contracts.get_all_contract_versions()
        """
        _response = self._raw_client.get_all_contract_versions(request_options=request_options)
        return _response.data

    def create_contract_versions(
        self,
        *,
        effective_on: typing.Optional[str] = OMIT,
        employee_id: typing.Optional[int] = OMIT,
        starts_on: typing.Optional[str] = OMIT,
        ends_on: typing.Optional[str] = OMIT,
        working_hours_frequency: typing.Optional[PostV1PayrollContractVersionsRequestWorkingHoursFrequency] = OMIT,
        working_week_days: typing.Optional[str] = OMIT,
        working_hours: typing.Optional[int] = OMIT,
        salary_frequency: typing.Optional[PostV1PayrollContractVersionsRequestSalaryFrequency] = OMIT,
        salary_amount: typing.Optional[int] = OMIT,
        job_title: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContractVersion:
        """
        Create contract Versions

        Parameters
        ----------
        effective_on : typing.Optional[str]

        employee_id : typing.Optional[int]

        starts_on : typing.Optional[str]

        ends_on : typing.Optional[str]

        working_hours_frequency : typing.Optional[PostV1PayrollContractVersionsRequestWorkingHoursFrequency]

        working_week_days : typing.Optional[str]

        working_hours : typing.Optional[int]

        salary_frequency : typing.Optional[PostV1PayrollContractVersionsRequestSalaryFrequency]

        salary_amount : typing.Optional[int]

        job_title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContractVersion
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_contracts.create_contract_versions()
        """
        _response = self._raw_client.create_contract_versions(
            effective_on=effective_on,
            employee_id=employee_id,
            starts_on=starts_on,
            ends_on=ends_on,
            working_hours_frequency=working_hours_frequency,
            working_week_days=working_week_days,
            working_hours=working_hours,
            salary_frequency=salary_frequency,
            salary_amount=salary_amount,
            job_title=job_title,
            request_options=request_options,
        )
        return _response.data

    def update_contract_version(
        self,
        id: str,
        *,
        effective_on: str,
        employee_id: typing.Optional[int] = OMIT,
        starts_on: typing.Optional[str] = OMIT,
        ends_on: typing.Optional[str] = OMIT,
        working_hours_frequency: typing.Optional[PutV1PayrollContractVersionsIdRequestWorkingHoursFrequency] = OMIT,
        working_week_days: typing.Optional[str] = OMIT,
        working_hours: typing.Optional[int] = OMIT,
        salary_frequency: typing.Optional[PutV1PayrollContractVersionsIdRequestSalaryFrequency] = OMIT,
        salary_amount: typing.Optional[int] = OMIT,
        job_title: typing.Optional[str] = OMIT,
        es_cotization_group: typing.Optional[int] = OMIT,
        es_professional_category_id: typing.Optional[int] = OMIT,
        es_education_level_id: typing.Optional[int] = OMIT,
        es_contract_type_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContractVersion:
        """
        Update contract Version

        Parameters
        ----------
        id : str
            (Required)

        effective_on : str

        employee_id : typing.Optional[int]

        starts_on : typing.Optional[str]

        ends_on : typing.Optional[str]

        working_hours_frequency : typing.Optional[PutV1PayrollContractVersionsIdRequestWorkingHoursFrequency]

        working_week_days : typing.Optional[str]

        working_hours : typing.Optional[int]

        salary_frequency : typing.Optional[PutV1PayrollContractVersionsIdRequestSalaryFrequency]

        salary_amount : typing.Optional[int]

        job_title : typing.Optional[str]

        es_cotization_group : typing.Optional[int]
            the cotization group id for Spain contracts

        es_professional_category_id : typing.Optional[int]
            the professional category id for Spain contracts

        es_education_level_id : typing.Optional[int]
            the education level id for Spain contracts

        es_contract_type_id : typing.Optional[int]
            the contract type id for Spain contracts

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContractVersion
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_contracts.update_contract_version(
            id="id",
            effective_on="2022-04-22",
        )
        """
        _response = self._raw_client.update_contract_version(
            id,
            effective_on=effective_on,
            employee_id=employee_id,
            starts_on=starts_on,
            ends_on=ends_on,
            working_hours_frequency=working_hours_frequency,
            working_week_days=working_week_days,
            working_hours=working_hours,
            salary_frequency=salary_frequency,
            salary_amount=salary_amount,
            job_title=job_title,
            es_cotization_group=es_cotization_group,
            es_professional_category_id=es_professional_category_id,
            es_education_level_id=es_education_level_id,
            es_contract_type_id=es_contract_type_id,
            request_options=request_options,
        )
        return _response.data

    def delete_contract_version(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContractVersion:
        """
        Delete contract Version

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContractVersion
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_contracts.delete_contract_version(
            id="id",
        )
        """
        _response = self._raw_client.delete_contract_version(id, request_options=request_options)
        return _response.data

    def get_all_reference_contracts(
        self,
        *,
        employee_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ContractVersion]:
        """
        The reference contract is the contract that applies today. If no contract applies today, we will return the nearest upcoming contract. If there are no upcoming contracts, we will provide the most recent past contract.

        Parameters
        ----------
        employee_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employees id array

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ContractVersion]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_contracts.get_all_reference_contracts()
        """
        _response = self._raw_client.get_all_reference_contracts(
            employee_ids=employee_ids, request_options=request_options
        )
        return _response.data


class AsyncPayrollContractsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPayrollContractsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPayrollContractsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPayrollContractsClient
        """
        return self._raw_client

    async def get_all_contract_versions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ContractVersion]:
        """
        Get all contract Versions

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ContractVersion]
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
            await client.payroll_contracts.get_all_contract_versions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_contract_versions(request_options=request_options)
        return _response.data

    async def create_contract_versions(
        self,
        *,
        effective_on: typing.Optional[str] = OMIT,
        employee_id: typing.Optional[int] = OMIT,
        starts_on: typing.Optional[str] = OMIT,
        ends_on: typing.Optional[str] = OMIT,
        working_hours_frequency: typing.Optional[PostV1PayrollContractVersionsRequestWorkingHoursFrequency] = OMIT,
        working_week_days: typing.Optional[str] = OMIT,
        working_hours: typing.Optional[int] = OMIT,
        salary_frequency: typing.Optional[PostV1PayrollContractVersionsRequestSalaryFrequency] = OMIT,
        salary_amount: typing.Optional[int] = OMIT,
        job_title: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContractVersion:
        """
        Create contract Versions

        Parameters
        ----------
        effective_on : typing.Optional[str]

        employee_id : typing.Optional[int]

        starts_on : typing.Optional[str]

        ends_on : typing.Optional[str]

        working_hours_frequency : typing.Optional[PostV1PayrollContractVersionsRequestWorkingHoursFrequency]

        working_week_days : typing.Optional[str]

        working_hours : typing.Optional[int]

        salary_frequency : typing.Optional[PostV1PayrollContractVersionsRequestSalaryFrequency]

        salary_amount : typing.Optional[int]

        job_title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContractVersion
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
            await client.payroll_contracts.create_contract_versions()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_contract_versions(
            effective_on=effective_on,
            employee_id=employee_id,
            starts_on=starts_on,
            ends_on=ends_on,
            working_hours_frequency=working_hours_frequency,
            working_week_days=working_week_days,
            working_hours=working_hours,
            salary_frequency=salary_frequency,
            salary_amount=salary_amount,
            job_title=job_title,
            request_options=request_options,
        )
        return _response.data

    async def update_contract_version(
        self,
        id: str,
        *,
        effective_on: str,
        employee_id: typing.Optional[int] = OMIT,
        starts_on: typing.Optional[str] = OMIT,
        ends_on: typing.Optional[str] = OMIT,
        working_hours_frequency: typing.Optional[PutV1PayrollContractVersionsIdRequestWorkingHoursFrequency] = OMIT,
        working_week_days: typing.Optional[str] = OMIT,
        working_hours: typing.Optional[int] = OMIT,
        salary_frequency: typing.Optional[PutV1PayrollContractVersionsIdRequestSalaryFrequency] = OMIT,
        salary_amount: typing.Optional[int] = OMIT,
        job_title: typing.Optional[str] = OMIT,
        es_cotization_group: typing.Optional[int] = OMIT,
        es_professional_category_id: typing.Optional[int] = OMIT,
        es_education_level_id: typing.Optional[int] = OMIT,
        es_contract_type_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ContractVersion:
        """
        Update contract Version

        Parameters
        ----------
        id : str
            (Required)

        effective_on : str

        employee_id : typing.Optional[int]

        starts_on : typing.Optional[str]

        ends_on : typing.Optional[str]

        working_hours_frequency : typing.Optional[PutV1PayrollContractVersionsIdRequestWorkingHoursFrequency]

        working_week_days : typing.Optional[str]

        working_hours : typing.Optional[int]

        salary_frequency : typing.Optional[PutV1PayrollContractVersionsIdRequestSalaryFrequency]

        salary_amount : typing.Optional[int]

        job_title : typing.Optional[str]

        es_cotization_group : typing.Optional[int]
            the cotization group id for Spain contracts

        es_professional_category_id : typing.Optional[int]
            the professional category id for Spain contracts

        es_education_level_id : typing.Optional[int]
            the education level id for Spain contracts

        es_contract_type_id : typing.Optional[int]
            the contract type id for Spain contracts

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContractVersion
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
            await client.payroll_contracts.update_contract_version(
                id="id",
                effective_on="2022-04-22",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_contract_version(
            id,
            effective_on=effective_on,
            employee_id=employee_id,
            starts_on=starts_on,
            ends_on=ends_on,
            working_hours_frequency=working_hours_frequency,
            working_week_days=working_week_days,
            working_hours=working_hours,
            salary_frequency=salary_frequency,
            salary_amount=salary_amount,
            job_title=job_title,
            es_cotization_group=es_cotization_group,
            es_professional_category_id=es_professional_category_id,
            es_education_level_id=es_education_level_id,
            es_contract_type_id=es_contract_type_id,
            request_options=request_options,
        )
        return _response.data

    async def delete_contract_version(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ContractVersion:
        """
        Delete contract Version

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ContractVersion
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
            await client.payroll_contracts.delete_contract_version(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_contract_version(id, request_options=request_options)
        return _response.data

    async def get_all_reference_contracts(
        self,
        *,
        employee_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ContractVersion]:
        """
        The reference contract is the contract that applies today. If no contract applies today, we will return the nearest upcoming contract. If there are no upcoming contracts, we will provide the most recent past contract.

        Parameters
        ----------
        employee_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employees id array

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ContractVersion]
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
            await client.payroll_contracts.get_all_reference_contracts()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_reference_contracts(
            employee_ids=employee_ids, request_options=request_options
        )
        return _response.data
