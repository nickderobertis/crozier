

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawProjectsClient, RawProjectsClient
from .types.get_projects_id_time_stats_response import GetProjectsIdTimeStatsResponse


OMIT = typing.cast(typing.Any, ...)


class ProjectsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProjectsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProjectsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProjectsClient
        """
        return self._raw_client

    def get_project_time_statistics(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetProjectsIdTimeStatsResponse:
        """
        Get approved vs pending hours, employee breakdown, monthly breakdown

        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetProjectsIdTimeStatsResponse
            Project time statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.get_project_time_statistics(
            id=1,
        )
        """
        _response = self._raw_client.get_project_time_statistics(id, request_options=request_options)
        return _response.data

    def add_employee_to_project(
        self,
        id: int,
        *,
        employee_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        employee_id : typing.Optional[int]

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
        client.projects.add_employee_to_project(
            id=1,
        )
        """
        _response = self._raw_client.add_employee_to_project(
            id, employee_id=employee_id, request_options=request_options
        )
        return _response.data

    def remove_employee_from_project(
        self, id: int, employee_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        employee_id : int
            Employee ID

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
        client.projects.remove_employee_from_project(
            id=1,
            employee_id=1,
        )
        """
        _response = self._raw_client.remove_employee_from_project(id, employee_id, request_options=request_options)
        return _response.data

    def get_available_employees_for_project(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Get list of employees not yet assigned to the project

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
        client.projects.get_available_employees_for_project(
            id=1,
        )
        """
        _response = self._raw_client.get_available_employees_for_project(id, request_options=request_options)
        return _response.data


class AsyncProjectsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProjectsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProjectsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProjectsClient
        """
        return self._raw_client

    async def get_project_time_statistics(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetProjectsIdTimeStatsResponse:
        """
        Get approved vs pending hours, employee breakdown, monthly breakdown

        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetProjectsIdTimeStatsResponse
            Project time statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.get_project_time_statistics(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_project_time_statistics(id, request_options=request_options)
        return _response.data

    async def add_employee_to_project(
        self,
        id: int,
        *,
        employee_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        employee_id : typing.Optional[int]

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
            await client.projects.add_employee_to_project(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_employee_to_project(
            id, employee_id=employee_id, request_options=request_options
        )
        return _response.data

    async def remove_employee_from_project(
        self, id: int, employee_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        employee_id : int
            Employee ID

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
            await client.projects.remove_employee_from_project(
                id=1,
                employee_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_employee_from_project(
            id, employee_id, request_options=request_options
        )
        return _response.data

    async def get_available_employees_for_project(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Get list of employees not yet assigned to the project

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
            await client.projects.get_available_employees_for_project(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_available_employees_for_project(id, request_options=request_options)
        return _response.data
