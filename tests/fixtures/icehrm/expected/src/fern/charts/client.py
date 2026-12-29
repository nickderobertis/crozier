

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawChartsClient, RawChartsClient


OMIT = typing.cast(typing.Any, ...)


class ChartsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawChartsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawChartsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawChartsClient
        """
        return self._raw_client

    def get_employee_check_in_statistics(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.charts.get_employee_check_in_statistics()
        """
        _response = self._raw_client.get_employee_check_in_statistics(request_options=request_options)
        return _response.data

    def get_employee_distribution(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.charts.get_employee_distribution()
        """
        _response = self._raw_client.get_employee_distribution(request_options=request_options)
        return _response.data

    def get_company_leave_entitlement(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.charts.get_company_leave_entitlement()
        """
        _response = self._raw_client.get_company_leave_entitlement(request_options=request_options)
        return _response.data

    def check_if_news_should_show(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.charts.check_if_news_should_show(
            id=1,
        )
        """
        _response = self._raw_client.check_if_news_should_show(id, request_options=request_options)
        return _response.data

    def dismiss_news(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        period: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        period : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.charts.dismiss_news()
        """
        _response = self._raw_client.dismiss_news(id=id, period=period, request_options=request_options)
        return _response.data


class AsyncChartsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawChartsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawChartsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawChartsClient
        """
        return self._raw_client

    async def get_employee_check_in_statistics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.charts.get_employee_check_in_statistics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_employee_check_in_statistics(request_options=request_options)
        return _response.data

    async def get_employee_distribution(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.charts.get_employee_distribution()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_employee_distribution(request_options=request_options)
        return _response.data

    async def get_company_leave_entitlement(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.charts.get_company_leave_entitlement()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_company_leave_entitlement(request_options=request_options)
        return _response.data

    async def check_if_news_should_show(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.charts.check_if_news_should_show(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_if_news_should_show(id, request_options=request_options)
        return _response.data

    async def dismiss_news(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        period: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        period : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.charts.dismiss_news()


        asyncio.run(main())
        """
        _response = await self._raw_client.dismiss_news(id=id, period=period, request_options=request_options)
        return _response.data
