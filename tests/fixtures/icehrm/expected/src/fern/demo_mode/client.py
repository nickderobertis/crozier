

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawDemoModeClient, RawDemoModeClient
from .types.delete_demo_mode_data_type_request_type import DeleteDemoModeDataTypeRequestType


OMIT = typing.cast(typing.Any, ...)


class DemoModeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDemoModeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDemoModeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDemoModeClient
        """
        return self._raw_client

    def check_if_demo_prompt_should_show(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.demo_mode.check_if_demo_prompt_should_show()
        """
        _response = self._raw_client.check_if_demo_prompt_should_show(request_options=request_options)
        return _response.data

    def get_demo_mode_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.demo_mode.get_demo_mode_status()
        """
        _response = self._raw_client.get_demo_mode_status(request_options=request_options)
        return _response.data

    def enable_demo_mode(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.demo_mode.enable_demo_mode()
        """
        _response = self._raw_client.enable_demo_mode(request_options=request_options)
        return _response.data

    def disable_demo_mode(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.demo_mode.disable_demo_mode()
        """
        _response = self._raw_client.disable_demo_mode(request_options=request_options)
        return _response.data

    def generate_all_demo_data(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.demo_mode.generate_all_demo_data()
        """
        _response = self._raw_client.generate_all_demo_data(request_options=request_options)
        return _response.data

    def get_demo_data_statistics(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.demo_mode.get_demo_data_statistics()
        """
        _response = self._raw_client.get_demo_data_statistics(request_options=request_options)
        return _response.data

    def generate_demo_employees(
        self, *, count: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        count : typing.Optional[int]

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
        client.demo_mode.generate_demo_employees()
        """
        _response = self._raw_client.generate_demo_employees(count=count, request_options=request_options)
        return _response.data

    def generate_demo_attendance(
        self, *, days_back: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        days_back : typing.Optional[int]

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
        client.demo_mode.generate_demo_attendance()
        """
        _response = self._raw_client.generate_demo_attendance(days_back=days_back, request_options=request_options)
        return _response.data

    def generate_demo_timesheets(
        self, *, weeks_back: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        weeks_back : typing.Optional[int]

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
        client.demo_mode.generate_demo_timesheets()
        """
        _response = self._raw_client.generate_demo_timesheets(weeks_back=weeks_back, request_options=request_options)
        return _response.data

    def generate_demo_leave_requests(
        self, *, count: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        count : typing.Optional[int]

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
        client.demo_mode.generate_demo_leave_requests()
        """
        _response = self._raw_client.generate_demo_leave_requests(count=count, request_options=request_options)
        return _response.data

    def generate_demo_payroll(
        self,
        *,
        name: str,
        date_start: dt.date,
        date_end: dt.date,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name : str

        date_start : dt.date

        date_end : dt.date

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.demo_mode.generate_demo_payroll(
            name="name",
            date_start=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            date_end=datetime.date.fromisoformat(
                "2023-01-15",
            ),
        )
        """
        _response = self._raw_client.generate_demo_payroll(
            name=name, date_start=date_start, date_end=date_end, request_options=request_options
        )
        return _response.data

    def generate_demo_clients(
        self, *, count: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        count : typing.Optional[int]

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
        client.demo_mode.generate_demo_clients()
        """
        _response = self._raw_client.generate_demo_clients(count=count, request_options=request_options)
        return _response.data

    def generate_demo_projects(
        self, *, count: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        count : typing.Optional[int]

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
        client.demo_mode.generate_demo_projects()
        """
        _response = self._raw_client.generate_demo_projects(count=count, request_options=request_options)
        return _response.data

    def delete_all_demo_data(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.demo_mode.delete_all_demo_data()
        """
        _response = self._raw_client.delete_all_demo_data(request_options=request_options)
        return _response.data

    def delete_demo_data_by_type(
        self, type: DeleteDemoModeDataTypeRequestType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        type : DeleteDemoModeDataTypeRequestType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.demo_mode import DeleteDemoModeDataTypeRequestType

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.demo_mode.delete_demo_data_by_type(
            type=DeleteDemoModeDataTypeRequestType.EMPLOYEE,
        )
        """
        _response = self._raw_client.delete_demo_data_by_type(type, request_options=request_options)
        return _response.data


class AsyncDemoModeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDemoModeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDemoModeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDemoModeClient
        """
        return self._raw_client

    async def check_if_demo_prompt_should_show(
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
            await client.demo_mode.check_if_demo_prompt_should_show()


        asyncio.run(main())
        """
        _response = await self._raw_client.check_if_demo_prompt_should_show(request_options=request_options)
        return _response.data

    async def get_demo_mode_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.demo_mode.get_demo_mode_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_demo_mode_status(request_options=request_options)
        return _response.data

    async def enable_demo_mode(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.demo_mode.enable_demo_mode()


        asyncio.run(main())
        """
        _response = await self._raw_client.enable_demo_mode(request_options=request_options)
        return _response.data

    async def disable_demo_mode(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.demo_mode.disable_demo_mode()


        asyncio.run(main())
        """
        _response = await self._raw_client.disable_demo_mode(request_options=request_options)
        return _response.data

    async def generate_all_demo_data(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.demo_mode.generate_all_demo_data()


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_all_demo_data(request_options=request_options)
        return _response.data

    async def get_demo_data_statistics(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.demo_mode.get_demo_data_statistics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_demo_data_statistics(request_options=request_options)
        return _response.data

    async def generate_demo_employees(
        self, *, count: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        count : typing.Optional[int]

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
            await client.demo_mode.generate_demo_employees()


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_demo_employees(count=count, request_options=request_options)
        return _response.data

    async def generate_demo_attendance(
        self, *, days_back: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        days_back : typing.Optional[int]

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
            await client.demo_mode.generate_demo_attendance()


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_demo_attendance(
            days_back=days_back, request_options=request_options
        )
        return _response.data

    async def generate_demo_timesheets(
        self, *, weeks_back: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        weeks_back : typing.Optional[int]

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
            await client.demo_mode.generate_demo_timesheets()


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_demo_timesheets(
            weeks_back=weeks_back, request_options=request_options
        )
        return _response.data

    async def generate_demo_leave_requests(
        self, *, count: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        count : typing.Optional[int]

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
            await client.demo_mode.generate_demo_leave_requests()


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_demo_leave_requests(count=count, request_options=request_options)
        return _response.data

    async def generate_demo_payroll(
        self,
        *,
        name: str,
        date_start: dt.date,
        date_end: dt.date,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        name : str

        date_start : dt.date

        date_end : dt.date

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.demo_mode.generate_demo_payroll(
                name="name",
                date_start=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                date_end=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_demo_payroll(
            name=name, date_start=date_start, date_end=date_end, request_options=request_options
        )
        return _response.data

    async def generate_demo_clients(
        self, *, count: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        count : typing.Optional[int]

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
            await client.demo_mode.generate_demo_clients()


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_demo_clients(count=count, request_options=request_options)
        return _response.data

    async def generate_demo_projects(
        self, *, count: typing.Optional[int] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        count : typing.Optional[int]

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
            await client.demo_mode.generate_demo_projects()


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_demo_projects(count=count, request_options=request_options)
        return _response.data

    async def delete_all_demo_data(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.demo_mode.delete_all_demo_data()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_all_demo_data(request_options=request_options)
        return _response.data

    async def delete_demo_data_by_type(
        self, type: DeleteDemoModeDataTypeRequestType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        type : DeleteDemoModeDataTypeRequestType

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.demo_mode import DeleteDemoModeDataTypeRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.demo_mode.delete_demo_data_by_type(
                type=DeleteDemoModeDataTypeRequestType.EMPLOYEE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_demo_data_by_type(type, request_options=request_options)
        return _response.data
