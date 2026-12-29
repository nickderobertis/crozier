

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawReportsClient, RawReportsClient
from .types.get_advance_reports_source_model_request_model import GetAdvanceReportsSourceModelRequestModel


OMIT = typing.cast(typing.Any, ...)


class ReportsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawReportsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawReportsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawReportsClient
        """
        return self._raw_client

    def get_all_reports(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Get all reports grouped by category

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
        client.reports.get_all_reports()
        """
        _response = self._raw_client.get_all_reports(request_options=request_options)
        return _response.data

    def get_report_definition(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.reports.get_report_definition(
            id=1,
        )
        """
        _response = self._raw_client.get_report_definition(id, request_options=request_options)
        return _response.data

    def generate_report(
        self, id: int, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request : typing.Dict[str, typing.Any]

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
        client.reports.generate_report(
            id=1,
            request={"key": "value"},
        )
        """
        _response = self._raw_client.generate_report(id, request=request, request_options=request_options)
        return _response.data

    def get_report_source_data(
        self,
        model: GetAdvanceReportsSourceModelRequestModel,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        model : GetAdvanceReportsSourceModelRequestModel

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.reports import GetAdvanceReportsSourceModelRequestModel

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.reports.get_report_source_data(
            model=GetAdvanceReportsSourceModelRequestModel.EMPLOYEE,
        )
        """
        _response = self._raw_client.get_report_source_data(model, request_options=request_options)
        return _response.data

    def get_user_reports(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.reports.get_user_reports()
        """
        _response = self._raw_client.get_user_reports(request_options=request_options)
        return _response.data

    def get_user_report_definition(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.reports.get_user_report_definition(
            id=1,
        )
        """
        _response = self._raw_client.get_user_report_definition(id, request_options=request_options)
        return _response.data

    def generate_user_report(
        self, id: int, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request : typing.Dict[str, typing.Any]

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
        client.reports.generate_user_report(
            id=1,
            request={"key": "value"},
        )
        """
        _response = self._raw_client.generate_user_report(id, request=request, request_options=request_options)
        return _response.data


class AsyncReportsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawReportsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawReportsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawReportsClient
        """
        return self._raw_client

    async def get_all_reports(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Get all reports grouped by category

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
            await client.reports.get_all_reports()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_reports(request_options=request_options)
        return _response.data

    async def get_report_definition(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.reports.get_report_definition(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_report_definition(id, request_options=request_options)
        return _response.data

    async def generate_report(
        self, id: int, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request : typing.Dict[str, typing.Any]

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
            await client.reports.generate_report(
                id=1,
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_report(id, request=request, request_options=request_options)
        return _response.data

    async def get_report_source_data(
        self,
        model: GetAdvanceReportsSourceModelRequestModel,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        model : GetAdvanceReportsSourceModelRequestModel

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.reports import GetAdvanceReportsSourceModelRequestModel

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.reports.get_report_source_data(
                model=GetAdvanceReportsSourceModelRequestModel.EMPLOYEE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_report_source_data(model, request_options=request_options)
        return _response.data

    async def get_user_reports(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.reports.get_user_reports()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_reports(request_options=request_options)
        return _response.data

    async def get_user_report_definition(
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
            await client.reports.get_user_report_definition(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_report_definition(id, request_options=request_options)
        return _response.data

    async def generate_user_report(
        self, id: int, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request : typing.Dict[str, typing.Any]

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
            await client.reports.generate_user_report(
                id=1,
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_user_report(id, request=request, request_options=request_options)
        return _response.data
