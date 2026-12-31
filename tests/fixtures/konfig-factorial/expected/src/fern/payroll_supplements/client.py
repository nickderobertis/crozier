

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.supplement import Supplement
from .raw_client import AsyncRawPayrollSupplementsClient, RawPayrollSupplementsClient


OMIT = typing.cast(typing.Any, ...)


class PayrollSupplementsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPayrollSupplementsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPayrollSupplementsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPayrollSupplementsClient
        """
        return self._raw_client

    def get_all_supplements(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Supplement]:
        """
        Get all supplements

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Supplement]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_supplements.get_all_supplements()
        """
        _response = self._raw_client.get_all_supplements(request_options=request_options)
        return _response.data

    def create_supplements(
        self,
        *,
        employee_id: typing.Optional[int] = OMIT,
        amount_in_cents: typing.Optional[int] = OMIT,
        effective_on: typing.Optional[str] = OMIT,
        contracts_taxonomy_id: typing.Optional[int] = OMIT,
        payroll_policy_period_id: typing.Optional[int] = OMIT,
        unit: typing.Optional[str] = OMIT,
        contracts_compensation_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Supplement:
        """
        Create supplements

        Parameters
        ----------
        employee_id : typing.Optional[int]

        amount_in_cents : typing.Optional[int]

        effective_on : typing.Optional[str]

        contracts_taxonomy_id : typing.Optional[int]

        payroll_policy_period_id : typing.Optional[int]

        unit : typing.Optional[str]

        contracts_compensation_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Supplement
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_supplements.create_supplements()
        """
        _response = self._raw_client.create_supplements(
            employee_id=employee_id,
            amount_in_cents=amount_in_cents,
            effective_on=effective_on,
            contracts_taxonomy_id=contracts_taxonomy_id,
            payroll_policy_period_id=payroll_policy_period_id,
            unit=unit,
            contracts_compensation_id=contracts_compensation_id,
            request_options=request_options,
        )
        return _response.data

    def update_supplements(
        self,
        id: str,
        *,
        employee_id: typing.Optional[int] = OMIT,
        amount_in_cents: typing.Optional[int] = OMIT,
        effective_on: typing.Optional[str] = OMIT,
        contracts_taxonomy_id: typing.Optional[int] = OMIT,
        payroll_policy_period_id: typing.Optional[int] = OMIT,
        unit: typing.Optional[str] = OMIT,
        contracts_compensation_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Supplement:
        """
        Update supplements

        Parameters
        ----------
        id : str
            (Required)

        employee_id : typing.Optional[int]

        amount_in_cents : typing.Optional[int]

        effective_on : typing.Optional[str]

        contracts_taxonomy_id : typing.Optional[int]

        payroll_policy_period_id : typing.Optional[int]

        unit : typing.Optional[str]

        contracts_compensation_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Supplement
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_supplements.update_supplements(
            id="id",
        )
        """
        _response = self._raw_client.update_supplements(
            id,
            employee_id=employee_id,
            amount_in_cents=amount_in_cents,
            effective_on=effective_on,
            contracts_taxonomy_id=contracts_taxonomy_id,
            payroll_policy_period_id=payroll_policy_period_id,
            unit=unit,
            contracts_compensation_id=contracts_compensation_id,
            request_options=request_options,
        )
        return _response.data

    def delete_supplements(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Supplement:
        """
        Delete supplements

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Supplement
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_supplements.delete_supplements(
            id="id",
        )
        """
        _response = self._raw_client.delete_supplements(id, request_options=request_options)
        return _response.data


class AsyncPayrollSupplementsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPayrollSupplementsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPayrollSupplementsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPayrollSupplementsClient
        """
        return self._raw_client

    async def get_all_supplements(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Supplement]:
        """
        Get all supplements

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Supplement]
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
            await client.payroll_supplements.get_all_supplements()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_supplements(request_options=request_options)
        return _response.data

    async def create_supplements(
        self,
        *,
        employee_id: typing.Optional[int] = OMIT,
        amount_in_cents: typing.Optional[int] = OMIT,
        effective_on: typing.Optional[str] = OMIT,
        contracts_taxonomy_id: typing.Optional[int] = OMIT,
        payroll_policy_period_id: typing.Optional[int] = OMIT,
        unit: typing.Optional[str] = OMIT,
        contracts_compensation_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Supplement:
        """
        Create supplements

        Parameters
        ----------
        employee_id : typing.Optional[int]

        amount_in_cents : typing.Optional[int]

        effective_on : typing.Optional[str]

        contracts_taxonomy_id : typing.Optional[int]

        payroll_policy_period_id : typing.Optional[int]

        unit : typing.Optional[str]

        contracts_compensation_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Supplement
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
            await client.payroll_supplements.create_supplements()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_supplements(
            employee_id=employee_id,
            amount_in_cents=amount_in_cents,
            effective_on=effective_on,
            contracts_taxonomy_id=contracts_taxonomy_id,
            payroll_policy_period_id=payroll_policy_period_id,
            unit=unit,
            contracts_compensation_id=contracts_compensation_id,
            request_options=request_options,
        )
        return _response.data

    async def update_supplements(
        self,
        id: str,
        *,
        employee_id: typing.Optional[int] = OMIT,
        amount_in_cents: typing.Optional[int] = OMIT,
        effective_on: typing.Optional[str] = OMIT,
        contracts_taxonomy_id: typing.Optional[int] = OMIT,
        payroll_policy_period_id: typing.Optional[int] = OMIT,
        unit: typing.Optional[str] = OMIT,
        contracts_compensation_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Supplement:
        """
        Update supplements

        Parameters
        ----------
        id : str
            (Required)

        employee_id : typing.Optional[int]

        amount_in_cents : typing.Optional[int]

        effective_on : typing.Optional[str]

        contracts_taxonomy_id : typing.Optional[int]

        payroll_policy_period_id : typing.Optional[int]

        unit : typing.Optional[str]

        contracts_compensation_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Supplement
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
            await client.payroll_supplements.update_supplements(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_supplements(
            id,
            employee_id=employee_id,
            amount_in_cents=amount_in_cents,
            effective_on=effective_on,
            contracts_taxonomy_id=contracts_taxonomy_id,
            payroll_policy_period_id=payroll_policy_period_id,
            unit=unit,
            contracts_compensation_id=contracts_compensation_id,
            request_options=request_options,
        )
        return _response.data

    async def delete_supplements(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Supplement:
        """
        Delete supplements

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Supplement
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
            await client.payroll_supplements.delete_supplements(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_supplements(id, request_options=request_options)
        return _response.data
