

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.days import Days
from ..types.server_response import ServerResponse
from ..types.suite_code import SuiteCode
from .raw_client import AsyncRawQueryParamClient, RawQueryParamClient


class QueryParamClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawQueryParamClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawQueryParamClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawQueryParamClient
        """
        return self._raw_client

    def date(self, *, date: dt.date, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
        """
        Parameters
        ----------
        date : dt.date


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi()
        client.query_param.date(
            date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
        )
        """
        _response = self._raw_client.date(date=date, request_options=request_options)
        return _response.data

    def date_array(
        self,
        *,
        dates: typing.Optional[typing.Union[dt.date, typing.Sequence[dt.date]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        dates : typing.Optional[typing.Union[dt.date, typing.Sequence[dt.date]]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi()
        client.query_param.date_array(
            dates=[
                datetime.date.fromisoformat(
                    "2023-01-15",
                )
            ],
        )
        """
        _response = self._raw_client.date_array(dates=dates, request_options=request_options)
        return _response.data

    def no_params(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_param.no_params()
        """
        _response = self._raw_client.no_params(request_options=request_options)
        return _response.data

    def optional_dynamic_query_param(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        get optional dynamic query parameter

        Parameters
        ----------
        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_param.optional_dynamic_query_param(
            name="name",
        )
        """
        _response = self._raw_client.optional_dynamic_query_param(name=name, request_options=request_options)
        return _response.data

    def unix_date_time_array(
        self,
        *,
        datetimes: typing.Optional[typing.Union[float, typing.Sequence[float]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        datetimes : typing.Optional[typing.Union[float, typing.Sequence[float]]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_param.unix_date_time_array(
            datetimes=[1.1],
        )
        """
        _response = self._raw_client.unix_date_time_array(datetimes=datetimes, request_options=request_options)
        return _response.data

    def unix_date_time(
        self, *, datetime: float, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        datetime : float


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_param.unix_date_time(
            datetime=1.1,
        )
        """
        _response = self._raw_client.unix_date_time(datetime=datetime, request_options=request_options)
        return _response.data

    def rfc1123date_time(
        self, *, datetime: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        datetime : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_param.rfc1123date_time(
            datetime="datetime",
        )
        """
        _response = self._raw_client.rfc1123date_time(datetime=datetime, request_options=request_options)
        return _response.data

    def rfc1123date_time_array(
        self,
        *,
        datetimes: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        datetimes : typing.Optional[typing.Union[str, typing.Sequence[str]]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_param.rfc1123date_time_array(
            datetimes=["datetimes"],
        )
        """
        _response = self._raw_client.rfc1123date_time_array(datetimes=datetimes, request_options=request_options)
        return _response.data

    def rfc3339date_time_array(
        self,
        *,
        datetimes: typing.Optional[typing.Union[dt.datetime, typing.Sequence[dt.datetime]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        datetimes : typing.Optional[typing.Union[dt.datetime, typing.Sequence[dt.datetime]]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi()
        client.query_param.rfc3339date_time_array(
            datetimes=[
                datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                )
            ],
        )
        """
        _response = self._raw_client.rfc3339date_time_array(datetimes=datetimes, request_options=request_options)
        return _response.data

    def rfc3339date_time(
        self, *, datetime: dt.datetime, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """


        Parameters
        ----------
        datetime : dt.datetime


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi()
        client.query_param.rfc3339date_time(
            datetime=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.rfc3339date_time(datetime=datetime, request_options=request_options)
        return _response.data

    def string_param(self, *, string: str, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
        """
        Parameters
        ----------
        string : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_param.string_param(
            string="string",
        )
        """
        _response = self._raw_client.string_param(string=string, request_options=request_options)
        return _response.data

    def url_param(self, *, url: str, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
        """
        Parameters
        ----------
        url : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_param.url_param(
            url="url",
        )
        """
        _response = self._raw_client.url_param(url=url, request_options=request_options)
        return _response.data

    def number_array(
        self,
        *,
        integers: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        integers : typing.Optional[typing.Union[int, typing.Sequence[int]]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_param.number_array(
            integers=[1],
        )
        """
        _response = self._raw_client.number_array(integers=integers, request_options=request_options)
        return _response.data

    def string_array(
        self,
        *,
        strings: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        strings : typing.Optional[typing.Union[str, typing.Sequence[str]]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_param.string_array(
            strings=["strings"],
        )
        """
        _response = self._raw_client.string_array(strings=strings, request_options=request_options)
        return _response.data

    def simple_query(
        self, *, boolean: bool, number: int, string: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        boolean : bool


        number : int


        string : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_param.simple_query(
            boolean=True,
            number=1,
            string="string",
        )
        """
        _response = self._raw_client.simple_query(
            boolean=boolean, number=number, string=string, request_options=request_options
        )
        return _response.data

    def string_enum_array(
        self,
        *,
        days: typing.Optional[typing.Union[Days, typing.Sequence[Days]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        days : typing.Optional[typing.Union[Days, typing.Sequence[Days]]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import Days, FernApi

        client = FernApi()
        client.query_param.string_enum_array(
            days=[Days.SUNDAY],
        )
        """
        _response = self._raw_client.string_enum_array(days=days, request_options=request_options)
        return _response.data

    def multiple_params(
        self,
        *,
        number: int,
        precision: float,
        string: str,
        url: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        number : int


        precision : float


        string : str


        url : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_param.multiple_params(
            number=1,
            precision=1.1,
            string="string",
            url="url",
        )
        """
        _response = self._raw_client.multiple_params(
            number=number, precision=precision, string=string, url=url, request_options=request_options
        )
        return _response.data

    def integer_enum_array(
        self,
        *,
        suites: typing.Optional[typing.Union[SuiteCode, typing.Sequence[SuiteCode]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        suites : typing.Optional[typing.Union[SuiteCode, typing.Sequence[SuiteCode]]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.query_param.integer_enum_array(
            suites=[1],
        )
        """
        _response = self._raw_client.integer_enum_array(suites=suites, request_options=request_options)
        return _response.data


class AsyncQueryParamClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawQueryParamClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawQueryParamClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawQueryParamClient
        """
        return self._raw_client

    async def date(self, *, date: dt.date, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
        """
        Parameters
        ----------
        date : dt.date


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_param.date(
                date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.date(date=date, request_options=request_options)
        return _response.data

    async def date_array(
        self,
        *,
        dates: typing.Optional[typing.Union[dt.date, typing.Sequence[dt.date]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        dates : typing.Optional[typing.Union[dt.date, typing.Sequence[dt.date]]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_param.date_array(
                dates=[
                    datetime.date.fromisoformat(
                        "2023-01-15",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.date_array(dates=dates, request_options=request_options)
        return _response.data

    async def no_params(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_param.no_params()


        asyncio.run(main())
        """
        _response = await self._raw_client.no_params(request_options=request_options)
        return _response.data

    async def optional_dynamic_query_param(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        get optional dynamic query parameter

        Parameters
        ----------
        name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_param.optional_dynamic_query_param(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.optional_dynamic_query_param(name=name, request_options=request_options)
        return _response.data

    async def unix_date_time_array(
        self,
        *,
        datetimes: typing.Optional[typing.Union[float, typing.Sequence[float]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        datetimes : typing.Optional[typing.Union[float, typing.Sequence[float]]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_param.unix_date_time_array(
                datetimes=[1.1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unix_date_time_array(datetimes=datetimes, request_options=request_options)
        return _response.data

    async def unix_date_time(
        self, *, datetime: float, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        datetime : float


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_param.unix_date_time(
                datetime=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.unix_date_time(datetime=datetime, request_options=request_options)
        return _response.data

    async def rfc1123date_time(
        self, *, datetime: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        datetime : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_param.rfc1123date_time(
                datetime="datetime",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rfc1123date_time(datetime=datetime, request_options=request_options)
        return _response.data

    async def rfc1123date_time_array(
        self,
        *,
        datetimes: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        datetimes : typing.Optional[typing.Union[str, typing.Sequence[str]]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_param.rfc1123date_time_array(
                datetimes=["datetimes"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rfc1123date_time_array(datetimes=datetimes, request_options=request_options)
        return _response.data

    async def rfc3339date_time_array(
        self,
        *,
        datetimes: typing.Optional[typing.Union[dt.datetime, typing.Sequence[dt.datetime]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        datetimes : typing.Optional[typing.Union[dt.datetime, typing.Sequence[dt.datetime]]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_param.rfc3339date_time_array(
                datetimes=[
                    datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rfc3339date_time_array(datetimes=datetimes, request_options=request_options)
        return _response.data

    async def rfc3339date_time(
        self, *, datetime: dt.datetime, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """


        Parameters
        ----------
        datetime : dt.datetime


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_param.rfc3339date_time(
                datetime=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rfc3339date_time(datetime=datetime, request_options=request_options)
        return _response.data

    async def string_param(
        self, *, string: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        string : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_param.string_param(
                string="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.string_param(string=string, request_options=request_options)
        return _response.data

    async def url_param(self, *, url: str, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
        """
        Parameters
        ----------
        url : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_param.url_param(
                url="url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.url_param(url=url, request_options=request_options)
        return _response.data

    async def number_array(
        self,
        *,
        integers: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        integers : typing.Optional[typing.Union[int, typing.Sequence[int]]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_param.number_array(
                integers=[1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.number_array(integers=integers, request_options=request_options)
        return _response.data

    async def string_array(
        self,
        *,
        strings: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        strings : typing.Optional[typing.Union[str, typing.Sequence[str]]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_param.string_array(
                strings=["strings"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.string_array(strings=strings, request_options=request_options)
        return _response.data

    async def simple_query(
        self, *, boolean: bool, number: int, string: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        boolean : bool


        number : int


        string : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_param.simple_query(
                boolean=True,
                number=1,
                string="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.simple_query(
            boolean=boolean, number=number, string=string, request_options=request_options
        )
        return _response.data

    async def string_enum_array(
        self,
        *,
        days: typing.Optional[typing.Union[Days, typing.Sequence[Days]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        days : typing.Optional[typing.Union[Days, typing.Sequence[Days]]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Days

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_param.string_enum_array(
                days=[Days.SUNDAY],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.string_enum_array(days=days, request_options=request_options)
        return _response.data

    async def multiple_params(
        self,
        *,
        number: int,
        precision: float,
        string: str,
        url: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        number : int


        precision : float


        string : str


        url : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_param.multiple_params(
                number=1,
                precision=1.1,
                string="string",
                url="url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.multiple_params(
            number=number, precision=precision, string=string, url=url, request_options=request_options
        )
        return _response.data

    async def integer_enum_array(
        self,
        *,
        suites: typing.Optional[typing.Union[SuiteCode, typing.Sequence[SuiteCode]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        suites : typing.Optional[typing.Union[SuiteCode, typing.Sequence[SuiteCode]]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.query_param.integer_enum_array(
                suites=[1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.integer_enum_array(suites=suites, request_options=request_options)
        return _response.data
