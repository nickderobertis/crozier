

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawProjectsClient, RawProjectsClient
from .types.add_project_member_response import AddProjectMemberResponse
from .types.create_project_response import CreateProjectResponse
from .types.delete_project_response import DeleteProjectResponse
from .types.get_project_members_response import GetProjectMembersResponse
from .types.get_project_response import GetProjectResponse
from .types.get_projects_response_item import GetProjectsResponseItem
from .types.update_project_member_response import UpdateProjectMemberResponse
from .types.update_project_response import UpdateProjectResponse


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

    def get_projects(
        self, org_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetProjectsResponseItem]:
        """
        Retrieve a list of projects for a specific organization.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetProjectsResponseItem]
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.projects.get_projects(
            org_id="org_id",
        )
        """
        _response = self._raw_client.get_projects(org_id, request_options=request_options)
        return _response.data

    def create_project(
        self, org_id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateProjectResponse:
        """
        Create a new project within an organization.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        name : str
            Name of the project to be created

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateProjectResponse
            Project created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.projects.create_project(
            org_id="org_id",
            name="name",
        )
        """
        _response = self._raw_client.create_project(org_id, name=name, request_options=request_options)
        return _response.data

    def get_project(
        self, org_id: str, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetProjectResponse:
        """
        Retrieve details of a specific project within an organization.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        project_id : str
            Unique identifier of the project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetProjectResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.projects.get_project(
            org_id="org_id",
            project_id="project_id",
        )
        """
        _response = self._raw_client.get_project(org_id, project_id, request_options=request_options)
        return _response.data

    def delete_project(
        self, org_id: str, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteProjectResponse:
        """
        Delete a specific project and its related data.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        project_id : str
            Unique identifier of the project to be deleted

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteProjectResponse
            Project and related data deleted successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.projects.delete_project(
            org_id="org_id",
            project_id="project_id",
        )
        """
        _response = self._raw_client.delete_project(org_id, project_id, request_options=request_options)
        return _response.data

    def update_project(
        self,
        org_id: str,
        project_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        custom_instructions: typing.Optional[typing.Sequence[str]] = OMIT,
        custom_categories: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateProjectResponse:
        """
        Update a specific project's settings.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        project_id : str
            Unique identifier of the project to be updated

        name : typing.Optional[str]
            Name of the project

        description : typing.Optional[str]
            Description of the project

        custom_instructions : typing.Optional[typing.Sequence[str]]
            Custom instructions for memory processing in this project

        custom_categories : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]
            List of custom categories to be used for memory categorization

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateProjectResponse
            Project updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.projects.update_project(
            org_id="org_id",
            project_id="project_id",
        )
        """
        _response = self._raw_client.update_project(
            org_id,
            project_id,
            name=name,
            description=description,
            custom_instructions=custom_instructions,
            custom_categories=custom_categories,
            request_options=request_options,
        )
        return _response.data

    def get_project_members(
        self, org_id: str, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetProjectMembersResponse:
        """
        Retrieve a list of members for a specific project.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        project_id : str
            Unique identifier of the project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetProjectMembersResponse
            Successfully retrieved project members

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.projects.get_project_members(
            org_id="org_id",
            project_id="project_id",
        )
        """
        _response = self._raw_client.get_project_members(org_id, project_id, request_options=request_options)
        return _response.data

    def add_project_member(
        self,
        org_id: str,
        project_id: str,
        *,
        username: str,
        role: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AddProjectMemberResponse:
        """
        Add a new member to a specific project within an organization.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        project_id : str
            Unique identifier of the project

        username : str
            Username of the member to be added

        role : str
            Role of the member in the project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddProjectMemberResponse
            User added to the project successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.projects.add_project_member(
            org_id="org_id",
            project_id="project_id",
            username="username",
            role="role",
        )
        """
        _response = self._raw_client.add_project_member(
            org_id, project_id, username=username, role=role, request_options=request_options
        )
        return _response.data

    def update_project_member(
        self,
        org_id: str,
        project_id: str,
        *,
        username: str,
        role: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateProjectMemberResponse:
        """
        Update the role of a member in a specific project within an organization.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        project_id : str
            Unique identifier of the project

        username : str
            Username of the member to be updated

        role : str
            New role of the member in the project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateProjectMemberResponse
            User role updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.projects.update_project_member(
            org_id="org_id",
            project_id="project_id",
            username="username",
            role="role",
        )
        """
        _response = self._raw_client.update_project_member(
            org_id, project_id, username=username, role=role, request_options=request_options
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

    async def get_projects(
        self, org_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetProjectsResponseItem]:
        """
        Retrieve a list of projects for a specific organization.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetProjectsResponseItem]
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.projects.get_projects(
                org_id="org_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_projects(org_id, request_options=request_options)
        return _response.data

    async def create_project(
        self, org_id: str, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateProjectResponse:
        """
        Create a new project within an organization.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        name : str
            Name of the project to be created

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateProjectResponse
            Project created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.projects.create_project(
                org_id="org_id",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_project(org_id, name=name, request_options=request_options)
        return _response.data

    async def get_project(
        self, org_id: str, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetProjectResponse:
        """
        Retrieve details of a specific project within an organization.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        project_id : str
            Unique identifier of the project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetProjectResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.projects.get_project(
                org_id="org_id",
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_project(org_id, project_id, request_options=request_options)
        return _response.data

    async def delete_project(
        self, org_id: str, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteProjectResponse:
        """
        Delete a specific project and its related data.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        project_id : str
            Unique identifier of the project to be deleted

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteProjectResponse
            Project and related data deleted successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.projects.delete_project(
                org_id="org_id",
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_project(org_id, project_id, request_options=request_options)
        return _response.data

    async def update_project(
        self,
        org_id: str,
        project_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        custom_instructions: typing.Optional[typing.Sequence[str]] = OMIT,
        custom_categories: typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateProjectResponse:
        """
        Update a specific project's settings.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        project_id : str
            Unique identifier of the project to be updated

        name : typing.Optional[str]
            Name of the project

        description : typing.Optional[str]
            Description of the project

        custom_instructions : typing.Optional[typing.Sequence[str]]
            Custom instructions for memory processing in this project

        custom_categories : typing.Optional[typing.Sequence[typing.Dict[str, typing.Any]]]
            List of custom categories to be used for memory categorization

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateProjectResponse
            Project updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.projects.update_project(
                org_id="org_id",
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_project(
            org_id,
            project_id,
            name=name,
            description=description,
            custom_instructions=custom_instructions,
            custom_categories=custom_categories,
            request_options=request_options,
        )
        return _response.data

    async def get_project_members(
        self, org_id: str, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetProjectMembersResponse:
        """
        Retrieve a list of members for a specific project.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        project_id : str
            Unique identifier of the project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetProjectMembersResponse
            Successfully retrieved project members

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.projects.get_project_members(
                org_id="org_id",
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_project_members(org_id, project_id, request_options=request_options)
        return _response.data

    async def add_project_member(
        self,
        org_id: str,
        project_id: str,
        *,
        username: str,
        role: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AddProjectMemberResponse:
        """
        Add a new member to a specific project within an organization.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        project_id : str
            Unique identifier of the project

        username : str
            Username of the member to be added

        role : str
            Role of the member in the project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AddProjectMemberResponse
            User added to the project successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.projects.add_project_member(
                org_id="org_id",
                project_id="project_id",
                username="username",
                role="role",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_project_member(
            org_id, project_id, username=username, role=role, request_options=request_options
        )
        return _response.data

    async def update_project_member(
        self,
        org_id: str,
        project_id: str,
        *,
        username: str,
        role: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateProjectMemberResponse:
        """
        Update the role of a member in a specific project within an organization.

        Parameters
        ----------
        org_id : str
            Unique identifier of the organization

        project_id : str
            Unique identifier of the project

        username : str
            Username of the member to be updated

        role : str
            New role of the member in the project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateProjectMemberResponse
            User role updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.projects.update_project_member(
                org_id="org_id",
                project_id="project_id",
                username="username",
                role="role",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_project_member(
            org_id, project_id, username=username, role=role, request_options=request_options
        )
        return _response.data
