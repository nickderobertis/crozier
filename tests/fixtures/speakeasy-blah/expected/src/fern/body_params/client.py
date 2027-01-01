

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.days import Days
from ..types.person import Person
from ..types.server_response import ServerResponse
from ..types.suite_code import SuiteCode
from .raw_client import AsyncRawBodyParamsClient, RawBodyParamsClient


OMIT = typing.cast(typing.Any, ...)


class BodyParamsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBodyParamsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBodyParamsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBodyParamsClient
        """
        return self._raw_client

    def post_send_model(
        self,
        *,
        department: str,
        dependents: typing.Sequence[Person],
        hired_at: str,
        joining_day: Days,
        salary: int,
        working_days: typing.Sequence[Days],
        boss: typing.Optional[Person] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        department : str

        dependents : typing.Sequence[Person]


        hired_at : str

        joining_day : Days

        salary : int

        working_days : typing.Sequence[Days]


        boss : typing.Optional[Person]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import Days, FernApi

        client = FernApi()
        client.body_params.post_send_model(
            department="department",
            dependents=[],
            hired_at="hiredAt",
            joining_day=Days.SUNDAY,
            salary=1,
            working_days=[Days.SUNDAY],
        )
        """
        _response = self._raw_client.post_send_model(
            department=department,
            dependents=dependents,
            hired_at=hired_at,
            joining_day=joining_day,
            salary=salary,
            working_days=working_days,
            boss=boss,
            request_options=request_options,
        )
        return _response.data

    def post_send_date(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
        client.body_params.post_send_date()
        """
        _response = self._raw_client.post_send_date(request_options=request_options)
        return _response.data

    def update_model(
        self,
        *,
        department: str,
        dependents: typing.Sequence[Person],
        hired_at: str,
        joining_day: Days,
        salary: int,
        working_days: typing.Sequence[Days],
        boss: typing.Optional[Person] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        department : str

        dependents : typing.Sequence[Person]


        hired_at : str

        joining_day : Days

        salary : int

        working_days : typing.Sequence[Days]


        boss : typing.Optional[Person]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import Days, FernApi

        client = FernApi()
        client.body_params.update_model(
            department="department",
            dependents=[],
            hired_at="hiredAt",
            joining_day=Days.SUNDAY,
            salary=1,
            working_days=[Days.SUNDAY],
        )
        """
        _response = self._raw_client.update_model(
            department=department,
            dependents=dependents,
            hired_at=hired_at,
            joining_day=joining_day,
            salary=salary,
            working_days=working_days,
            boss=boss,
            request_options=request_options,
        )
        return _response.data

    def send_delete_plain_text(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
        client.body_params.send_delete_plain_text()
        """
        _response = self._raw_client.send_delete_plain_text(request_options=request_options)
        return _response.data

    def send_delete_body(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
        client.body_params.send_delete_body()
        """
        _response = self._raw_client.send_delete_body(request_options=request_options)
        return _response.data

    def post_send_unix_date_time(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
        client.body_params.post_send_unix_date_time()
        """
        _response = self._raw_client.post_send_unix_date_time(request_options=request_options)
        return _response.data

    def post_send_rfc1123date_time(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
        client.body_params.post_send_rfc1123date_time()
        """
        _response = self._raw_client.post_send_rfc1123date_time(request_options=request_options)
        return _response.data

    def post_send_rfc3339date_time(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
        client.body_params.post_send_rfc3339date_time()
        """
        _response = self._raw_client.post_send_rfc3339date_time(request_options=request_options)
        return _response.data

    def post_send_string_array(
        self, *, array: bool, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        sends a string body param

        Parameters
        ----------
        array : bool


        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.body_params.post_send_string_array(
            array=True,
            request=["string"],
        )
        """
        _response = self._raw_client.post_send_string_array(
            array=array, request=request, request_options=request_options
        )
        return _response.data

    def update_string(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
        client.body_params.update_string()
        """
        _response = self._raw_client.update_string(request_options=request_options)
        return _response.data

    def post_send_integer_array(
        self, *, array: bool, request: typing.Sequence[int], request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        array : bool


        request : typing.Sequence[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.body_params.post_send_integer_array(
            array=True,
            request=[1],
        )
        """
        _response = self._raw_client.post_send_integer_array(
            array=array, request=request, request_options=request_options
        )
        return _response.data

    def send_dynamic(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
        client.body_params.send_dynamic()
        """
        _response = self._raw_client.send_dynamic(request_options=request_options)
        return _response.data

    def post_send_string_enum_array(
        self, *, array: bool, request: typing.Sequence[Days], request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        array : bool


        request : typing.Sequence[Days]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import Days, FernApi

        client = FernApi()
        client.body_params.post_send_string_enum_array(
            array=True,
            request=[Days.SUNDAY],
        )
        """
        _response = self._raw_client.post_send_string_enum_array(
            array=array, request=request, request_options=request_options
        )
        return _response.data

    def post_send_integer_enum_array(
        self,
        *,
        array: bool,
        request: typing.Sequence[SuiteCode],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        array : bool


        request : typing.Sequence[SuiteCode]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.body_params.post_send_integer_enum_array(
            array=True,
            request=[1],
        )
        """
        _response = self._raw_client.post_send_integer_enum_array(
            array=array, request=request, request_options=request_options
        )
        return _response.data

    def send_delete_bodywith_model(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
        client.body_params.send_delete_bodywith_model()
        """
        _response = self._raw_client.send_delete_bodywith_model(request_options=request_options)
        return _response.data


class AsyncBodyParamsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBodyParamsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBodyParamsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBodyParamsClient
        """
        return self._raw_client

    async def post_send_model(
        self,
        *,
        department: str,
        dependents: typing.Sequence[Person],
        hired_at: str,
        joining_day: Days,
        salary: int,
        working_days: typing.Sequence[Days],
        boss: typing.Optional[Person] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        department : str

        dependents : typing.Sequence[Person]


        hired_at : str

        joining_day : Days

        salary : int

        working_days : typing.Sequence[Days]


        boss : typing.Optional[Person]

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
            await client.body_params.post_send_model(
                department="department",
                dependents=[],
                hired_at="hiredAt",
                joining_day=Days.SUNDAY,
                salary=1,
                working_days=[Days.SUNDAY],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_send_model(
            department=department,
            dependents=dependents,
            hired_at=hired_at,
            joining_day=joining_day,
            salary=salary,
            working_days=working_days,
            boss=boss,
            request_options=request_options,
        )
        return _response.data

    async def post_send_date(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
            await client.body_params.post_send_date()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_send_date(request_options=request_options)
        return _response.data

    async def update_model(
        self,
        *,
        department: str,
        dependents: typing.Sequence[Person],
        hired_at: str,
        joining_day: Days,
        salary: int,
        working_days: typing.Sequence[Days],
        boss: typing.Optional[Person] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        department : str

        dependents : typing.Sequence[Person]


        hired_at : str

        joining_day : Days

        salary : int

        working_days : typing.Sequence[Days]


        boss : typing.Optional[Person]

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
            await client.body_params.update_model(
                department="department",
                dependents=[],
                hired_at="hiredAt",
                joining_day=Days.SUNDAY,
                salary=1,
                working_days=[Days.SUNDAY],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_model(
            department=department,
            dependents=dependents,
            hired_at=hired_at,
            joining_day=joining_day,
            salary=salary,
            working_days=working_days,
            boss=boss,
            request_options=request_options,
        )
        return _response.data

    async def send_delete_plain_text(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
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
            await client.body_params.send_delete_plain_text()


        asyncio.run(main())
        """
        _response = await self._raw_client.send_delete_plain_text(request_options=request_options)
        return _response.data

    async def send_delete_body(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
            await client.body_params.send_delete_body()


        asyncio.run(main())
        """
        _response = await self._raw_client.send_delete_body(request_options=request_options)
        return _response.data

    async def post_send_unix_date_time(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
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
            await client.body_params.post_send_unix_date_time()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_send_unix_date_time(request_options=request_options)
        return _response.data

    async def post_send_rfc1123date_time(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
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
            await client.body_params.post_send_rfc1123date_time()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_send_rfc1123date_time(request_options=request_options)
        return _response.data

    async def post_send_rfc3339date_time(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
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
            await client.body_params.post_send_rfc3339date_time()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_send_rfc3339date_time(request_options=request_options)
        return _response.data

    async def post_send_string_array(
        self, *, array: bool, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        sends a string body param

        Parameters
        ----------
        array : bool


        request : typing.Sequence[str]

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
            await client.body_params.post_send_string_array(
                array=True,
                request=["string"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_send_string_array(
            array=array, request=request, request_options=request_options
        )
        return _response.data

    async def update_string(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
            await client.body_params.update_string()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_string(request_options=request_options)
        return _response.data

    async def post_send_integer_array(
        self, *, array: bool, request: typing.Sequence[int], request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        array : bool


        request : typing.Sequence[int]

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
            await client.body_params.post_send_integer_array(
                array=True,
                request=[1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_send_integer_array(
            array=array, request=request, request_options=request_options
        )
        return _response.data

    async def send_dynamic(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
            await client.body_params.send_dynamic()


        asyncio.run(main())
        """
        _response = await self._raw_client.send_dynamic(request_options=request_options)
        return _response.data

    async def post_send_string_enum_array(
        self, *, array: bool, request: typing.Sequence[Days], request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        array : bool


        request : typing.Sequence[Days]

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
            await client.body_params.post_send_string_enum_array(
                array=True,
                request=[Days.SUNDAY],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_send_string_enum_array(
            array=array, request=request, request_options=request_options
        )
        return _response.data

    async def post_send_integer_enum_array(
        self,
        *,
        array: bool,
        request: typing.Sequence[SuiteCode],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        array : bool


        request : typing.Sequence[SuiteCode]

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
            await client.body_params.post_send_integer_enum_array(
                array=True,
                request=[1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_send_integer_enum_array(
            array=array, request=request, request_options=request_options
        )
        return _response.data

    async def send_delete_bodywith_model(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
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
            await client.body_params.send_delete_bodywith_model()


        asyncio.run(main())
        """
        _response = await self._raw_client.send_delete_bodywith_model(request_options=request_options)
        return _response.data
