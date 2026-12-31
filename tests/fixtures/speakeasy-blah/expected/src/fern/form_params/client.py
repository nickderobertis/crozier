

import datetime as dt
import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.days import Days
from ..types.employee import Employee
from ..types.server_response import ServerResponse
from ..types.suite_code import SuiteCode
from .raw_client import AsyncRawFormParamsClient, RawFormParamsClient


OMIT = typing.cast(typing.Any, ...)


class FormParamsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFormParamsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFormParamsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFormParamsClient
        """
        return self._raw_client

    def send_file(self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.form_params.send_file()
        """
        _response = self._raw_client.send_file(file=file, request_options=request_options)
        return _response.data

    def send_model(self, *, model: Employee, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
        """
        Parameters
        ----------
        model : Employee

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import Days, Employee, FernApi

        client = FernApi()
        client.form_params.send_model(
            model=Employee(
                department="department",
                dependents=[],
                hired_at="hiredAt",
                joining_day=Days.SUNDAY,
                salary=1,
                working_days=[Days.SUNDAY],
            ),
        )
        """
        _response = self._raw_client.send_model(model=model, request_options=request_options)
        return _response.data

    def send_date(self, *, date: dt.date, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
        client.form_params.send_date(
            date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
        )
        """
        _response = self._raw_client.send_date(date=date, request_options=request_options)
        return _response.data

    def senddelete_form(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
        client.form_params.senddelete_form()
        """
        _response = self._raw_client.senddelete_form(request_options=request_options)
        return _response.data

    def send_delete_multipart(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
        client.form_params.send_delete_multipart()
        """
        _response = self._raw_client.send_delete_multipart(request_options=request_options)
        return _response.data

    def send_unix_date_time(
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
        client.form_params.send_unix_date_time(
            datetime=1.1,
        )
        """
        _response = self._raw_client.send_unix_date_time(datetime=datetime, request_options=request_options)
        return _response.data

    def send_rfc1123date_time(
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
        client.form_params.send_rfc1123date_time(
            datetime="datetime",
        )
        """
        _response = self._raw_client.send_rfc1123date_time(datetime=datetime, request_options=request_options)
        return _response.data

    def send_rfc3339date_time(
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
        client.form_params.send_rfc3339date_time(
            datetime=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.send_rfc3339date_time(datetime=datetime, request_options=request_options)
        return _response.data

    def send_long(self, *, value: int, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
        """
        Parameters
        ----------
        value : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.form_params.send_long(
            value=1000000,
        )
        """
        _response = self._raw_client.send_long(value=value, request_options=request_options)
        return _response.data

    def send_string_array(
        self, *, array: bool, strings: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        array : bool


        strings : typing.Sequence[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.form_params.send_string_array(
            array=True,
            strings=["strings"],
        )
        """
        _response = self._raw_client.send_string_array(array=array, strings=strings, request_options=request_options)
        return _response.data

    def send_mixed_array(
        self,
        *,
        file: core.File,
        integers: typing.List[int],
        models: typing.List[Employee],
        strings: typing.List[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Send a variety for form params. Returns file count and body params

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        integers : typing.List[int]


        models : typing.List[Employee]


        strings : typing.List[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import Days, Employee, FernApi

        client = FernApi()
        client.form_params.send_mixed_array(
            integers=[1],
            models=[
                Employee(
                    department="department",
                    dependents=[],
                    hired_at="hiredAt",
                    joining_day=Days.SUNDAY,
                    salary=1,
                    working_days=[Days.SUNDAY],
                )
            ],
            strings=["strings"],
        )
        """
        _response = self._raw_client.send_mixed_array(
            file=file, integers=integers, models=models, strings=strings, request_options=request_options
        )
        return _response.data

    def update_modelwith_form(
        self, *, model: Employee, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        model : Employee

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import Days, Employee, FernApi

        client = FernApi()
        client.form_params.update_modelwith_form(
            model=Employee(
                department="department",
                dependents=[],
                hired_at="hiredAt",
                joining_day=Days.SUNDAY,
                salary=1,
                working_days=[Days.SUNDAY],
            ),
        )
        """
        _response = self._raw_client.update_modelwith_form(model=model, request_options=request_options)
        return _response.data

    def senddelete_form1(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
        client.form_params.senddelete_form1()
        """
        _response = self._raw_client.senddelete_form1(request_options=request_options)
        return _response.data

    def update_stringwith_form(
        self, *, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        value : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.form_params.update_stringwith_form(
            value="value",
        )
        """
        _response = self._raw_client.update_stringwith_form(value=value, request_options=request_options)
        return _response.data

    def send_integer_enum_array(
        self,
        *,
        array: bool,
        suites: typing.Sequence[SuiteCode],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        array : bool


        suites : typing.Sequence[SuiteCode]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.form_params.send_integer_enum_array(
            array=True,
            suites=[1],
        )
        """
        _response = self._raw_client.send_integer_enum_array(
            array=array, suites=suites, request_options=request_options
        )
        return _response.data

    def send_string_enum_array(
        self, *, array: bool, days: typing.Sequence[Days], request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        array : bool


        days : typing.Sequence[Days]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import Days, FernApi

        client = FernApi()
        client.form_params.send_string_enum_array(
            array=True,
            days=[Days.SUNDAY],
        )
        """
        _response = self._raw_client.send_string_enum_array(array=array, days=days, request_options=request_options)
        return _response.data


class AsyncFormParamsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFormParamsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFormParamsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFormParamsClient
        """
        return self._raw_client

    async def send_file(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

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
            await client.form_params.send_file()


        asyncio.run(main())
        """
        _response = await self._raw_client.send_file(file=file, request_options=request_options)
        return _response.data

    async def send_model(
        self, *, model: Employee, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        model : Employee

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Days, Employee

        client = AsyncFernApi()


        async def main() -> None:
            await client.form_params.send_model(
                model=Employee(
                    department="department",
                    dependents=[],
                    hired_at="hiredAt",
                    joining_day=Days.SUNDAY,
                    salary=1,
                    working_days=[Days.SUNDAY],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_model(model=model, request_options=request_options)
        return _response.data

    async def send_date(
        self, *, date: dt.date, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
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
            await client.form_params.send_date(
                date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_date(date=date, request_options=request_options)
        return _response.data

    async def senddelete_form(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
            await client.form_params.senddelete_form()


        asyncio.run(main())
        """
        _response = await self._raw_client.senddelete_form(request_options=request_options)
        return _response.data

    async def send_delete_multipart(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
            await client.form_params.send_delete_multipart()


        asyncio.run(main())
        """
        _response = await self._raw_client.send_delete_multipart(request_options=request_options)
        return _response.data

    async def send_unix_date_time(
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
            await client.form_params.send_unix_date_time(
                datetime=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_unix_date_time(datetime=datetime, request_options=request_options)
        return _response.data

    async def send_rfc1123date_time(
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
            await client.form_params.send_rfc1123date_time(
                datetime="datetime",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_rfc1123date_time(datetime=datetime, request_options=request_options)
        return _response.data

    async def send_rfc3339date_time(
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
            await client.form_params.send_rfc3339date_time(
                datetime=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_rfc3339date_time(datetime=datetime, request_options=request_options)
        return _response.data

    async def send_long(self, *, value: int, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
        """
        Parameters
        ----------
        value : int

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
            await client.form_params.send_long(
                value=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_long(value=value, request_options=request_options)
        return _response.data

    async def send_string_array(
        self, *, array: bool, strings: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        array : bool


        strings : typing.Sequence[str]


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
            await client.form_params.send_string_array(
                array=True,
                strings=["strings"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_string_array(
            array=array, strings=strings, request_options=request_options
        )
        return _response.data

    async def send_mixed_array(
        self,
        *,
        file: core.File,
        integers: typing.List[int],
        models: typing.List[Employee],
        strings: typing.List[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Send a variety for form params. Returns file count and body params

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        integers : typing.List[int]


        models : typing.List[Employee]


        strings : typing.List[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Days, Employee

        client = AsyncFernApi()


        async def main() -> None:
            await client.form_params.send_mixed_array(
                integers=[1],
                models=[
                    Employee(
                        department="department",
                        dependents=[],
                        hired_at="hiredAt",
                        joining_day=Days.SUNDAY,
                        salary=1,
                        working_days=[Days.SUNDAY],
                    )
                ],
                strings=["strings"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_mixed_array(
            file=file, integers=integers, models=models, strings=strings, request_options=request_options
        )
        return _response.data

    async def update_modelwith_form(
        self, *, model: Employee, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        model : Employee

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Days, Employee

        client = AsyncFernApi()


        async def main() -> None:
            await client.form_params.update_modelwith_form(
                model=Employee(
                    department="department",
                    dependents=[],
                    hired_at="hiredAt",
                    joining_day=Days.SUNDAY,
                    salary=1,
                    working_days=[Days.SUNDAY],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_modelwith_form(model=model, request_options=request_options)
        return _response.data

    async def senddelete_form1(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerResponse:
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
            await client.form_params.senddelete_form1()


        asyncio.run(main())
        """
        _response = await self._raw_client.senddelete_form1(request_options=request_options)
        return _response.data

    async def update_stringwith_form(
        self, *, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        value : str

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
            await client.form_params.update_stringwith_form(
                value="value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_stringwith_form(value=value, request_options=request_options)
        return _response.data

    async def send_integer_enum_array(
        self,
        *,
        array: bool,
        suites: typing.Sequence[SuiteCode],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ServerResponse:
        """
        Parameters
        ----------
        array : bool


        suites : typing.Sequence[SuiteCode]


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
            await client.form_params.send_integer_enum_array(
                array=True,
                suites=[1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_integer_enum_array(
            array=array, suites=suites, request_options=request_options
        )
        return _response.data

    async def send_string_enum_array(
        self, *, array: bool, days: typing.Sequence[Days], request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Parameters
        ----------
        array : bool


        days : typing.Sequence[Days]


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
            await client.form_params.send_string_enum_array(
                array=True,
                days=[Days.SUNDAY],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_string_enum_array(
            array=array, days=days, request_options=request_options
        )
        return _response.data
