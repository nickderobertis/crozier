

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.scb_kpi_response import ScbKpiResponse
from .raw_client import AsyncRawScbKpiClient, RawScbKpiClient
from .types.get_kpi_request_base_year import GetKpiRequestBaseYear


class ScbKpiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawScbKpiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawScbKpiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawScbKpiClient
        """
        return self._raw_client

    def get_kpi(
        self,
        municipality_id: str,
        *,
        base_year: GetKpiRequestBaseYear,
        period: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScbKpiResponse:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        base_year : GetKpiRequestBaseYear
            KPI base year

        period : str
            Period (year-month) to look up

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScbKpiResponse
            Successful

        Examples
        --------
        from fern.scb_kpi import GetKpiRequestBaseYear

        from fern import FernApi

        client = FernApi()
        client.scb_kpi.get_kpi(
            municipality_id="municipalityId",
            base_year=GetKpiRequestBaseYear.KPI80,
            period="2024-10",
        )
        """
        _response = self._raw_client.get_kpi(
            municipality_id, base_year=base_year, period=period, request_options=request_options
        )
        return _response.data


class AsyncScbKpiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawScbKpiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawScbKpiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawScbKpiClient
        """
        return self._raw_client

    async def get_kpi(
        self,
        municipality_id: str,
        *,
        base_year: GetKpiRequestBaseYear,
        period: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ScbKpiResponse:
        """
        Parameters
        ----------
        municipality_id : str
            Municipality id

        base_year : GetKpiRequestBaseYear
            KPI base year

        period : str
            Period (year-month) to look up

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ScbKpiResponse
            Successful

        Examples
        --------
        import asyncio

        from fern.scb_kpi import GetKpiRequestBaseYear

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.scb_kpi.get_kpi(
                municipality_id="municipalityId",
                base_year=GetKpiRequestBaseYear.KPI80,
                period="2024-10",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_kpi(
            municipality_id, base_year=base_year, period=period, request_options=request_options
        )
        return _response.data
