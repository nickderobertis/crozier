

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.project import Project
from .raw_client import AsyncRawProjectsClient, RawProjectsClient
from .types.list_projects_response import ListProjectsResponse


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

    def list_projects(
        self,
        *,
        app: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListProjectsResponse:
        """
        The projects of the context the token names, the one worked in most recently first: a conversation started in a project, and any change of it, moves it to the top. Every member of an organization lists the organization's projects. With `app`, only the projects that hold that app, the ones a client offers when a person starts a conversation from an app's page.

        Parameters
        ----------
        app : typing.Optional[str]
            An app's id: only the projects that hold it.

        limit : typing.Optional[int]
            The most projects a page holds, 50 when absent.

        cursor : typing.Optional[str]
            The `next_cursor` of the page before.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListProjectsResponse
            A page of projects.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.list_projects()
        """
        _response = self._raw_client.list_projects(app=app, limit=limit, cursor=cursor, request_options=request_options)
        return _response.data

    def create_project(
        self,
        *,
        name: str,
        apps: typing.Optional[typing.Sequence[str]] = OMIT,
        instructions: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Project:
        """
        Makes a project in the context the token names: the person's own in their personal context, the organization's in an organization's, where every member creates one. A project groups conversations, which name it when they start, and holds apps, whose source each conversation in it works on. `name` is one line of 1 to 100 characters, and need not be unique. `instructions` are what every conversation started in the project reads, at most 8192 bytes. `apps` are up to 5 app ids, each an app of the same context the caller can open, held in the order given. A context holds at most 100 projects.

        Parameters
        ----------
        name : str
            One line; surrounding spaces are trimmed.

        apps : typing.Optional[typing.Sequence[str]]
            App ids, held in this order.

        instructions : typing.Optional[str]
            At most 8192 bytes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            The project.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.create_project(
            apps=["5c1e7a2b-3d4f-4a6b-8c9d-0e1f2a3b4c5d"],
            instructions="Keep the site static. Use the harbor's own data when it is newer.",
            name="Tide tables",
        )
        """
        _response = self._raw_client.create_project(
            name=name, apps=apps, instructions=instructions, request_options=request_options
        )
        return _response.data

    def read_project(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Project:
        """
        One project of the context the token names. `apps` are the apps it holds, in the order they were added, with each one's address and name now. `actions` is what the caller may do with it now, so a client offers nothing that would be refused: in an organization, the project's creator and the organization's owners and admins change and delete it, and every other member reads it and starts conversations in it.

        Parameters
        ----------
        id : str
            A project's id, `prj_` and 26 characters, as the create and the list answer it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            The project.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.read_project(
            id="id",
        )
        """
        _response = self._raw_client.read_project(id, request_options=request_options)
        return _response.data

    def delete_project(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes the project. Its apps stay as they are, and so do its conversations, which then list without a project; their agents no longer reach the project's apps. A pin of the project is dropped when the pins are next read.

        Parameters
        ----------
        id : str
            A project's id, `prj_` and 26 characters, as the create and the list answer it.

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
        client.projects.delete_project(
            id="id",
        )
        """
        _response = self._raw_client.delete_project(id, request_options=request_options)
        return _response.data

    def update_project(
        self,
        id: str,
        *,
        instructions: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Project:
        """
        Changes any of `name` and `instructions`, each by the create's rule, and leaves the rest. A conversation already started keeps the instructions it started with; the next one reads the new ones.

        Parameters
        ----------
        id : str
            A project's id, `prj_` and 26 characters, as the create and the list answer it.

        instructions : typing.Optional[str]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            The project as it is now.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.update_project(
            id="id",
            name="Tide tables, 2027",
        )
        """
        _response = self._raw_client.update_project(
            id, instructions=instructions, name=name, request_options=request_options
        )
        return _response.data

    def add_project_app(
        self, id: str, app_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Project:
        """
        Adds an app, after the ones added before. The app must be one of the project's context that the caller can open: the person's own app in a personal project, the organization's in an organization's. An app may be in several projects, and a project holds at most 5. Adding an app the project holds already changes nothing. Every conversation started in the project afterwards begins with the app's source checked out at what the app serves now.

        Parameters
        ----------
        id : str
            A project's id, `prj_` and 26 characters, as the create and the list answer it.

        app_id : str
            An app's id, as the Apps API answers it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            The project held the app already.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.projects.add_project_app(
            id="id",
            app_id="app_id",
        )
        """
        _response = self._raw_client.add_project_app(id, app_id, request_options=request_options)
        return _response.data

    def remove_project_app(
        self, id: str, app_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Removes an app from the project; the app itself stays as it is. A conversation started in the project no longer pushes to it. Removing an app the project does not hold is no error.

        Parameters
        ----------
        id : str
            A project's id, `prj_` and 26 characters, as the create and the list answer it.

        app_id : str
            An app's id, as the Apps API answers it.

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
        client.projects.remove_project_app(
            id="id",
            app_id="app_id",
        )
        """
        _response = self._raw_client.remove_project_app(id, app_id, request_options=request_options)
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

    async def list_projects(
        self,
        *,
        app: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListProjectsResponse:
        """
        The projects of the context the token names, the one worked in most recently first: a conversation started in a project, and any change of it, moves it to the top. Every member of an organization lists the organization's projects. With `app`, only the projects that hold that app, the ones a client offers when a person starts a conversation from an app's page.

        Parameters
        ----------
        app : typing.Optional[str]
            An app's id: only the projects that hold it.

        limit : typing.Optional[int]
            The most projects a page holds, 50 when absent.

        cursor : typing.Optional[str]
            The `next_cursor` of the page before.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListProjectsResponse
            A page of projects.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.list_projects()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_projects(
            app=app, limit=limit, cursor=cursor, request_options=request_options
        )
        return _response.data

    async def create_project(
        self,
        *,
        name: str,
        apps: typing.Optional[typing.Sequence[str]] = OMIT,
        instructions: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Project:
        """
        Makes a project in the context the token names: the person's own in their personal context, the organization's in an organization's, where every member creates one. A project groups conversations, which name it when they start, and holds apps, whose source each conversation in it works on. `name` is one line of 1 to 100 characters, and need not be unique. `instructions` are what every conversation started in the project reads, at most 8192 bytes. `apps` are up to 5 app ids, each an app of the same context the caller can open, held in the order given. A context holds at most 100 projects.

        Parameters
        ----------
        name : str
            One line; surrounding spaces are trimmed.

        apps : typing.Optional[typing.Sequence[str]]
            App ids, held in this order.

        instructions : typing.Optional[str]
            At most 8192 bytes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            The project.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.create_project(
                apps=["5c1e7a2b-3d4f-4a6b-8c9d-0e1f2a3b4c5d"],
                instructions="Keep the site static. Use the harbor's own data when it is newer.",
                name="Tide tables",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_project(
            name=name, apps=apps, instructions=instructions, request_options=request_options
        )
        return _response.data

    async def read_project(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Project:
        """
        One project of the context the token names. `apps` are the apps it holds, in the order they were added, with each one's address and name now. `actions` is what the caller may do with it now, so a client offers nothing that would be refused: in an organization, the project's creator and the organization's owners and admins change and delete it, and every other member reads it and starts conversations in it.

        Parameters
        ----------
        id : str
            A project's id, `prj_` and 26 characters, as the create and the list answer it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            The project.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.read_project(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_project(id, request_options=request_options)
        return _response.data

    async def delete_project(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes the project. Its apps stay as they are, and so do its conversations, which then list without a project; their agents no longer reach the project's apps. A pin of the project is dropped when the pins are next read.

        Parameters
        ----------
        id : str
            A project's id, `prj_` and 26 characters, as the create and the list answer it.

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
            await client.projects.delete_project(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_project(id, request_options=request_options)
        return _response.data

    async def update_project(
        self,
        id: str,
        *,
        instructions: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Project:
        """
        Changes any of `name` and `instructions`, each by the create's rule, and leaves the rest. A conversation already started keeps the instructions it started with; the next one reads the new ones.

        Parameters
        ----------
        id : str
            A project's id, `prj_` and 26 characters, as the create and the list answer it.

        instructions : typing.Optional[str]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            The project as it is now.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.update_project(
                id="id",
                name="Tide tables, 2027",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_project(
            id, instructions=instructions, name=name, request_options=request_options
        )
        return _response.data

    async def add_project_app(
        self, id: str, app_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Project:
        """
        Adds an app, after the ones added before. The app must be one of the project's context that the caller can open: the person's own app in a personal project, the organization's in an organization's. An app may be in several projects, and a project holds at most 5. Adding an app the project holds already changes nothing. Every conversation started in the project afterwards begins with the app's source checked out at what the app serves now.

        Parameters
        ----------
        id : str
            A project's id, `prj_` and 26 characters, as the create and the list answer it.

        app_id : str
            An app's id, as the Apps API answers it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Project
            The project held the app already.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.projects.add_project_app(
                id="id",
                app_id="app_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_project_app(id, app_id, request_options=request_options)
        return _response.data

    async def remove_project_app(
        self, id: str, app_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Removes an app from the project; the app itself stays as it is. A conversation started in the project no longer pushes to it. Removing an app the project does not hold is no error.

        Parameters
        ----------
        id : str
            A project's id, `prj_` and 26 characters, as the create and the list answer it.

        app_id : str
            An app's id, as the Apps API answers it.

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
            await client.projects.remove_project_app(
                id="id",
                app_id="app_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_project_app(id, app_id, request_options=request_options)
        return _response.data
