

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.company_holiday import CompanyHoliday
from .raw_client import AsyncRawCoreHolidaysClient, RawCoreHolidaysClient


class CoreHolidaysClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoreHolidaysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoreHolidaysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoreHolidaysClient
        """
        return self._raw_client

    def get_all_company_holidays(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CompanyHoliday]:
        """
        Get all company holidays

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CompanyHoliday]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_holidays.get_all_company_holidays()
        """
        _response = self._raw_client.get_all_company_holidays(request_options=request_options)
        return _response.data

    def get_a_company_holiday_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CompanyHoliday:
        """
        Get a company holiday by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CompanyHoliday
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_holidays.get_a_company_holiday_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_a_company_holiday_by_id(id, request_options=request_options)
        return _response.data


class AsyncCoreHolidaysClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoreHolidaysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoreHolidaysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoreHolidaysClient
        """
        return self._raw_client

    async def get_all_company_holidays(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CompanyHoliday]:
        """
        Get all company holidays

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CompanyHoliday]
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
            await client.core_holidays.get_all_company_holidays()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_company_holidays(request_options=request_options)
        return _response.data

    async def get_a_company_holiday_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CompanyHoliday:
        """
        Get a company holiday by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CompanyHoliday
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
            await client.core_holidays.get_a_company_holiday_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_company_holiday_by_id(id, request_options=request_options)
        return _response.data
