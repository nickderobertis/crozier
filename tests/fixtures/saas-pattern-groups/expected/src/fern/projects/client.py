

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawProjectsClient, RawProjectsClient
from .types.projects_find_by_id_response import ProjectsFindByIdResponse
from .types.projects_find_project_history_by_id_response import ProjectsFindProjectHistoryByIdResponse
from .types.projects_list_response import ProjectsListResponse
from .types.projects_update_response import ProjectsUpdateResponse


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

    def list(self, *, request_options: typing.Optional[RequestOptions] = None) -> ProjectsListResponse:
        """
        Requires **read** permission

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectsListResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.projects.list()
        """
        _response = self._raw_client.list(request_options=request_options)
        return _response.data

    def create(
        self,
        *,
        project_name: str,
        project_description: str,
        project_objective: str,
        project_stakeholders: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Requires **create** permission

        Parameters
        ----------
        project_name : str

        project_description : str

        project_objective : str

        project_stakeholders : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            a string

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.projects.create(
            project_name="project_name",
            project_description="project_description",
            project_objective="project_objective",
            project_stakeholders="project_stakeholders",
        )
        """
        _response = self._raw_client.create(
            project_name=project_name,
            project_description=project_description,
            project_objective=project_objective,
            project_stakeholders=project_stakeholders,
            request_options=request_options,
        )
        return _response.data

    def findbyid(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ProjectsFindByIdResponse:
        """
        Requires **read** permission

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectsFindByIdResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.projects.findbyid(
            id="id",
        )
        """
        _response = self._raw_client.findbyid(id, request_options=request_options)
        return _response.data

    def update(
        self,
        id_path_param: str,
        *,
        id: str,
        project_name: str,
        project_description: str,
        project_objective: str,
        project_stakeholders: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectsUpdateResponse:
        """
        Requires **update** permission

        Parameters
        ----------
        id_path_param : str

        id : str

        project_name : str

        project_description : str

        project_objective : str

        project_stakeholders : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectsUpdateResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.projects.update(
            id_path_param="id",
            id="id",
            project_name="project_name",
            project_description="project_description",
            project_objective="project_objective",
            project_stakeholders="project_stakeholders",
        )
        """
        _response = self._raw_client.update(
            id_path_param,
            id=id,
            project_name=project_name,
            project_description=project_description,
            project_objective=project_objective,
            project_stakeholders=project_stakeholders,
            request_options=request_options,
        )
        return _response.data

    def findprojecthistorybyid(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectsFindProjectHistoryByIdResponse:
        """
        Requires **read** permission

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectsFindProjectHistoryByIdResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.projects.findprojecthistorybyid(
            id="id",
        )
        """
        _response = self._raw_client.findprojecthistorybyid(id, request_options=request_options)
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

    async def list(self, *, request_options: typing.Optional[RequestOptions] = None) -> ProjectsListResponse:
        """
        Requires **read** permission

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectsListResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.projects.list()


        asyncio.run(main())
        """
        _response = await self._raw_client.list(request_options=request_options)
        return _response.data

    async def create(
        self,
        *,
        project_name: str,
        project_description: str,
        project_objective: str,
        project_stakeholders: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Requires **create** permission

        Parameters
        ----------
        project_name : str

        project_description : str

        project_objective : str

        project_stakeholders : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            a string

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.projects.create(
                project_name="project_name",
                project_description="project_description",
                project_objective="project_objective",
                project_stakeholders="project_stakeholders",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create(
            project_name=project_name,
            project_description=project_description,
            project_objective=project_objective,
            project_stakeholders=project_stakeholders,
            request_options=request_options,
        )
        return _response.data

    async def findbyid(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectsFindByIdResponse:
        """
        Requires **read** permission

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectsFindByIdResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.projects.findbyid(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.findbyid(id, request_options=request_options)
        return _response.data

    async def update(
        self,
        id_path_param: str,
        *,
        id: str,
        project_name: str,
        project_description: str,
        project_objective: str,
        project_stakeholders: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectsUpdateResponse:
        """
        Requires **update** permission

        Parameters
        ----------
        id_path_param : str

        id : str

        project_name : str

        project_description : str

        project_objective : str

        project_stakeholders : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectsUpdateResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.projects.update(
                id_path_param="id",
                id="id",
                project_name="project_name",
                project_description="project_description",
                project_objective="project_objective",
                project_stakeholders="project_stakeholders",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update(
            id_path_param,
            id=id,
            project_name=project_name,
            project_description=project_description,
            project_objective=project_objective,
            project_stakeholders=project_stakeholders,
            request_options=request_options,
        )
        return _response.data

    async def findprojecthistorybyid(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectsFindProjectHistoryByIdResponse:
        """
        Requires **read** permission

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectsFindProjectHistoryByIdResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.projects.findprojecthistorybyid(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.findprojecthistorybyid(id, request_options=request_options)
        return _response.data
