

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.break_configurations_for_date import BreakConfigurationsForDate
from .raw_client import AsyncRawTimeBreaksConfigurationsForDatesClient, RawTimeBreaksConfigurationsForDatesClient


class TimeBreaksConfigurationsForDatesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTimeBreaksConfigurationsForDatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTimeBreaksConfigurationsForDatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTimeBreaksConfigurationsForDatesClient
        """
        return self._raw_client

    def get_break_configurations_from_a_employee_in_a_date_range(
        self,
        *,
        start_at: typing.Optional[str] = None,
        end_at: typing.Optional[str] = None,
        employee_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[BreakConfigurationsForDate]:
        """
        List all the posible break configurations to be used optionally in the break start

        Parameters
        ----------
        start_at : typing.Optional[str]

        end_at : typing.Optional[str]

        employee_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BreakConfigurationsForDate]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.time_breaks_configurations_for_dates.get_break_configurations_from_a_employee_in_a_date_range(
            start_at="2023-09-30",
            end_at="2023-09-30",
        )
        """
        _response = self._raw_client.get_break_configurations_from_a_employee_in_a_date_range(
            start_at=start_at, end_at=end_at, employee_id=employee_id, request_options=request_options
        )
        return _response.data


class AsyncTimeBreaksConfigurationsForDatesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTimeBreaksConfigurationsForDatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTimeBreaksConfigurationsForDatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTimeBreaksConfigurationsForDatesClient
        """
        return self._raw_client

    async def get_break_configurations_from_a_employee_in_a_date_range(
        self,
        *,
        start_at: typing.Optional[str] = None,
        end_at: typing.Optional[str] = None,
        employee_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[BreakConfigurationsForDate]:
        """
        List all the posible break configurations to be used optionally in the break start

        Parameters
        ----------
        start_at : typing.Optional[str]

        end_at : typing.Optional[str]

        employee_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BreakConfigurationsForDate]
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
            await client.time_breaks_configurations_for_dates.get_break_configurations_from_a_employee_in_a_date_range(
                start_at="2023-09-30",
                end_at="2023-09-30",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_break_configurations_from_a_employee_in_a_date_range(
            start_at=start_at, end_at=end_at, employee_id=employee_id, request_options=request_options
        )
        return _response.data
