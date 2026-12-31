

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.attendance import Attendance
from ..types.contract_version import ContractVersion
from ..types.employee_v2 import EmployeeV2
from .raw_client import AsyncRawCoreBulkClient, RawCoreBulkClient


class CoreBulkClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoreBulkClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoreBulkClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoreBulkClient
        """
        return self._raw_client

    def get_bulk_employees(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[EmployeeV2]:
        """
        This endpoint allows you retrieve bulk employees V2

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EmployeeV2]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_bulk.get_bulk_employees()
        """
        _response = self._raw_client.get_bulk_employees(request_options=request_options)
        return _response.data

    def get_bulk_attendance(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Attendance]:
        """
        This endpoint allows you retrieve bulk attendance V2

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Attendance]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_bulk.get_bulk_attendance()
        """
        _response = self._raw_client.get_bulk_attendance(request_options=request_options)
        return _response.data

    def get_bulk_contract_versions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ContractVersion]:
        """
        This endpoint allows you retrieve bulk contract versions

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ContractVersion]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_bulk.get_bulk_contract_versions()
        """
        _response = self._raw_client.get_bulk_contract_versions(request_options=request_options)
        return _response.data


class AsyncCoreBulkClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoreBulkClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoreBulkClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoreBulkClient
        """
        return self._raw_client

    async def get_bulk_employees(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EmployeeV2]:
        """
        This endpoint allows you retrieve bulk employees V2

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EmployeeV2]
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
            await client.core_bulk.get_bulk_employees()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_bulk_employees(request_options=request_options)
        return _response.data

    async def get_bulk_attendance(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Attendance]:
        """
        This endpoint allows you retrieve bulk attendance V2

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Attendance]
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
            await client.core_bulk.get_bulk_attendance()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_bulk_attendance(request_options=request_options)
        return _response.data

    async def get_bulk_contract_versions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ContractVersion]:
        """
        This endpoint allows you retrieve bulk contract versions

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ContractVersion]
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
            await client.core_bulk.get_bulk_contract_versions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_bulk_contract_versions(request_options=request_options)
        return _response.data
