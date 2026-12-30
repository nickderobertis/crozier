

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.plan import Plan
from .raw_client import AsyncRawPlanClient, RawPlanClient


class PlanClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPlanClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPlanClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPlanClient
        """
        return self._raw_client

    def get_plan(self, *, request_options: typing.Optional[RequestOptions] = None) -> Plan:
        """
        (BETA) Get Plan & Usage information for all products, only accessible for Administrators on the account

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Plan
            Return Plan & Usage information

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.plan.get_plan()
        """
        _response = self._raw_client.get_plan(request_options=request_options)
        return _response.data


class AsyncPlanClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPlanClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPlanClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPlanClient
        """
        return self._raw_client

    async def get_plan(self, *, request_options: typing.Optional[RequestOptions] = None) -> Plan:
        """
        (BETA) Get Plan & Usage information for all products, only accessible for Administrators on the account

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Plan
            Return Plan & Usage information

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.plan.get_plan()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_plan(request_options=request_options)
        return _response.data
