

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.project_list_response import ProjectListResponse
from ..types.project_response import ProjectResponse
from .raw_client import AsyncRawProjectsClient, RawProjectsClient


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

    def list_projects(self, *, request_options: typing.Optional[RequestOptions] = None) -> ProjectListResponse:
        """
        Retrieve all projects for the authenticated user with metadata.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectListResponse
            Successfully retrieved projects

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.projects.list_projects()
        """
        _response = self._raw_client.list_projects(request_options=request_options)
        return _response.data

    def create_project(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectResponse:
        """
        Create a new project for organizing crawl jobs and datasets.

        Parameters
        ----------
        name : str
            Project name

        description : typing.Optional[str]
            Project description

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectResponse
            Project created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.projects.create_project(
            name="Animal Classification",
        )
        """
        _response = self._raw_client.create_project(name=name, description=description, request_options=request_options)
        return _response.data

    def get_project(
        self, project_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectResponse:
        """
        Retrieve detailed information about a specific project.

        Parameters
        ----------
        project_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectResponse
            Successfully retrieved project

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.projects.get_project(
            project_id=1,
        )
        """
        _response = self._raw_client.get_project(project_id, request_options=request_options)
        return _response.data

    def delete_project(
        self, project_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Permanently delete a project and all associated crawl jobs.

        Parameters
        ----------
        project_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Project deleted successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.projects.delete_project(
            project_id=1,
        )
        """
        _response = self._raw_client.delete_project(project_id, request_options=request_options)
        return _response.data

    def update_project(
        self,
        project_id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectResponse:
        """
        Update project information such as name or description.

        Parameters
        ----------
        project_id : int

        name : typing.Optional[str]
            Project name

        description : typing.Optional[str]
            Project description

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectResponse
            Project updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.projects.update_project(
            project_id=1,
        )
        """
        _response = self._raw_client.update_project(
            project_id, name=name, description=description, request_options=request_options
        )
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

    async def list_projects(self, *, request_options: typing.Optional[RequestOptions] = None) -> ProjectListResponse:
        """
        Retrieve all projects for the authenticated user with metadata.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectListResponse
            Successfully retrieved projects

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.projects.list_projects()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_projects(request_options=request_options)
        return _response.data

    async def create_project(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectResponse:
        """
        Create a new project for organizing crawl jobs and datasets.

        Parameters
        ----------
        name : str
            Project name

        description : typing.Optional[str]
            Project description

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectResponse
            Project created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.projects.create_project(
                name="Animal Classification",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_project(
            name=name, description=description, request_options=request_options
        )
        return _response.data

    async def get_project(
        self, project_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProjectResponse:
        """
        Retrieve detailed information about a specific project.

        Parameters
        ----------
        project_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectResponse
            Successfully retrieved project

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.projects.get_project(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_project(project_id, request_options=request_options)
        return _response.data

    async def delete_project(
        self, project_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Permanently delete a project and all associated crawl jobs.

        Parameters
        ----------
        project_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Project deleted successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.projects.delete_project(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_project(project_id, request_options=request_options)
        return _response.data

    async def update_project(
        self,
        project_id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProjectResponse:
        """
        Update project information such as name or description.

        Parameters
        ----------
        project_id : int

        name : typing.Optional[str]
            Project name

        description : typing.Optional[str]
            Project description

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProjectResponse
            Project updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.projects.update_project(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_project(
            project_id, name=name, description=description, request_options=request_options
        )
        return _response.data
