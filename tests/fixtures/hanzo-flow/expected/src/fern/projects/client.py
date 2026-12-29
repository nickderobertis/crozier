

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.flow_read import FlowRead
from ..types.folder_read import FolderRead
from .raw_client import AsyncRawProjectsClient, RawProjectsClient
from .types.read_project_api_v1projects_project_id_get_response import ReadProjectApiV1ProjectsProjectIdGetResponse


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

    def read_projects(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[FolderRead]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FolderRead]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.projects.read_projects()
        """
        _response = self._raw_client.read_projects(request_options=request_options)
        return _response.data

    def create_project(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        auth_settings: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        components_list: typing.Optional[typing.Sequence[str]] = OMIT,
        flows_list: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FolderRead:
        """
        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        auth_settings : typing.Optional[typing.Dict[str, typing.Any]]
            Authentication settings for the folder/project

        components_list : typing.Optional[typing.Sequence[str]]

        flows_list : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FolderRead
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.projects.create_project(
            name="name",
        )
        """
        _response = self._raw_client.create_project(
            name=name,
            description=description,
            auth_settings=auth_settings,
            components_list=components_list,
            flows_list=flows_list,
            request_options=request_options,
        )
        return _response.data

    def read_project(
        self,
        project_id: str,
        *,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        is_component: typing.Optional[bool] = None,
        is_flow: typing.Optional[bool] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReadProjectApiV1ProjectsProjectIdGetResponse:
        """
        Parameters
        ----------
        project_id : str

        page : typing.Optional[int]

        size : typing.Optional[int]

        is_component : typing.Optional[bool]

        is_flow : typing.Optional[bool]

        search : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadProjectApiV1ProjectsProjectIdGetResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.projects.read_project(
            project_id="project_id",
        )
        """
        _response = self._raw_client.read_project(
            project_id,
            page=page,
            size=size,
            is_component=is_component,
            is_flow=is_flow,
            search=search,
            request_options=request_options,
        )
        return _response.data

    def delete_project(self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.projects.delete_project(
            project_id="project_id",
        )
        """
        _response = self._raw_client.delete_project(project_id, request_options=request_options)
        return _response.data

    def update_project(
        self,
        project_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        parent_id: typing.Optional[str] = OMIT,
        components: typing.Optional[typing.Sequence[str]] = OMIT,
        flows: typing.Optional[typing.Sequence[str]] = OMIT,
        auth_settings: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FolderRead:
        """
        Parameters
        ----------
        project_id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        parent_id : typing.Optional[str]

        components : typing.Optional[typing.Sequence[str]]

        flows : typing.Optional[typing.Sequence[str]]

        auth_settings : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FolderRead
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.projects.update_project(
            project_id="project_id",
        )
        """
        _response = self._raw_client.update_project(
            project_id,
            name=name,
            description=description,
            parent_id=parent_id,
            components=components,
            flows=flows,
            auth_settings=auth_settings,
            request_options=request_options,
        )
        return _response.data

    def download_file(self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Download all flows from project as a zip file.

        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.projects.download_file(
            project_id="project_id",
        )
        """
        _response = self._raw_client.download_file(project_id, request_options=request_options)
        return _response.data

    def upload_file(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FlowRead]:
        """
        Upload flows from a file.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FlowRead]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.projects.upload_file()
        """
        _response = self._raw_client.upload_file(file=file, request_options=request_options)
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

    async def read_projects(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FolderRead]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FolderRead]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.projects.read_projects()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_projects(request_options=request_options)
        return _response.data

    async def create_project(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        auth_settings: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        components_list: typing.Optional[typing.Sequence[str]] = OMIT,
        flows_list: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FolderRead:
        """
        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        auth_settings : typing.Optional[typing.Dict[str, typing.Any]]
            Authentication settings for the folder/project

        components_list : typing.Optional[typing.Sequence[str]]

        flows_list : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FolderRead
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.projects.create_project(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_project(
            name=name,
            description=description,
            auth_settings=auth_settings,
            components_list=components_list,
            flows_list=flows_list,
            request_options=request_options,
        )
        return _response.data

    async def read_project(
        self,
        project_id: str,
        *,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        is_component: typing.Optional[bool] = None,
        is_flow: typing.Optional[bool] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReadProjectApiV1ProjectsProjectIdGetResponse:
        """
        Parameters
        ----------
        project_id : str

        page : typing.Optional[int]

        size : typing.Optional[int]

        is_component : typing.Optional[bool]

        is_flow : typing.Optional[bool]

        search : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadProjectApiV1ProjectsProjectIdGetResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.projects.read_project(
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_project(
            project_id,
            page=page,
            size=size,
            is_component=is_component,
            is_flow=is_flow,
            search=search,
            request_options=request_options,
        )
        return _response.data

    async def delete_project(self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        project_id : str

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.projects.delete_project(
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_project(project_id, request_options=request_options)
        return _response.data

    async def update_project(
        self,
        project_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        parent_id: typing.Optional[str] = OMIT,
        components: typing.Optional[typing.Sequence[str]] = OMIT,
        flows: typing.Optional[typing.Sequence[str]] = OMIT,
        auth_settings: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FolderRead:
        """
        Parameters
        ----------
        project_id : str

        name : typing.Optional[str]

        description : typing.Optional[str]

        parent_id : typing.Optional[str]

        components : typing.Optional[typing.Sequence[str]]

        flows : typing.Optional[typing.Sequence[str]]

        auth_settings : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FolderRead
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.projects.update_project(
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_project(
            project_id,
            name=name,
            description=description,
            parent_id=parent_id,
            components=components,
            flows=flows,
            auth_settings=auth_settings,
            request_options=request_options,
        )
        return _response.data

    async def download_file(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Download all flows from project as a zip file.

        Parameters
        ----------
        project_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.projects.download_file(
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_file(project_id, request_options=request_options)
        return _response.data

    async def upload_file(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[FlowRead]:
        """
        Upload flows from a file.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[FlowRead]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.projects.upload_file()


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_file(file=file, request_options=request_options)
        return _response.data
