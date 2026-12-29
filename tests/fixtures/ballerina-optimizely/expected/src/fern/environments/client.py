

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.datafile import Datafile
from ..types.environment import Environment
from .raw_client import AsyncRawEnvironmentsClient, RawEnvironmentsClient


OMIT = typing.cast(typing.Any, ...)


class EnvironmentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEnvironmentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEnvironmentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEnvironmentsClient
        """
        return self._raw_client

    def list_environments(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Environment]:
        """
        (BETA) Get all of the Environments that have been created in a given Project

        Parameters
        ----------
        project_id : int
            The ID of the project for which you would like to get Environments

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Environment]
            Return all Environments in a specified Project

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.environments.list_environments(
            project_id=1,
        )
        """
        _response = self._raw_client.list_environments(
            project_id=project_id, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    def create_environment(
        self,
        *,
        key: str,
        name: str,
        project_id: int,
        archived: typing.Optional[bool] = OMIT,
        created: typing.Optional[str] = OMIT,
        datafile: typing.Optional[Datafile] = OMIT,
        description: typing.Optional[str] = OMIT,
        has_restricted_permissions: typing.Optional[bool] = OMIT,
        id: typing.Optional[int] = OMIT,
        is_primary: typing.Optional[bool] = OMIT,
        last_modified: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Environment:
        """
        (BETA) Create an Environment in a provided Project

        Parameters
        ----------
        key : str
            Unique string identifier for this Environment within the Project.

        name : str
            Name of the Environment.

        project_id : int
            ID of the project of the Environment.

        archived : typing.Optional[bool]
            Boolean representing whether the Environment is archived.

        created : typing.Optional[str]
            Created time.

        datafile : typing.Optional[Datafile]

        description : typing.Optional[str]
            A short description of the Environment.

        has_restricted_permissions : typing.Optional[bool]
            Boolean representing whether starting experiments should be restricted to publishers and above in this Environment.

        id : typing.Optional[int]
            ID of this Environment.

        is_primary : typing.Optional[bool]
            Boolean representing if this is the primary (default) Environment.

        last_modified : typing.Optional[str]
            Last modification time.

        priority : typing.Optional[int]
            Integer representing the priority of the Environment. This is used for ordering in the UI.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Environment
            Return the created Environment

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.environments.create_environment(
            key="key",
            name="Staging",
            project_id=1,
        )
        """
        _response = self._raw_client.create_environment(
            key=key,
            name=name,
            project_id=project_id,
            archived=archived,
            created=created,
            datafile=datafile,
            description=description,
            has_restricted_permissions=has_restricted_permissions,
            id=id,
            is_primary=is_primary,
            last_modified=last_modified,
            priority=priority,
            request_options=request_options,
        )
        return _response.data

    def get_environment(
        self, environment_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Environment:
        """
        (BETA) Get all the properties of a single Environment

        Parameters
        ----------
        environment_id : int
            The unique identifier for the Environment

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Environment
            Successfully retrieved the Environment

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.environments.get_environment(
            environment_id=1,
        )
        """
        _response = self._raw_client.get_environment(environment_id, request_options=request_options)
        return _response.data

    def delete_environment(
        self, environment_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        (BETA) Archive an Environment

        Parameters
        ----------
        environment_id : int
            The ID of the Environment you'd like to archive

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
        client.environments.delete_environment(
            environment_id=1,
        )
        """
        _response = self._raw_client.delete_environment(environment_id, request_options=request_options)
        return _response.data

    def update_environment(
        self,
        environment_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        has_restricted_permissions: typing.Optional[bool] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Environment:
        """
        (BETA) Update an Environment by ID

        Parameters
        ----------
        environment_id : int
            The unique identifier for the Environment

        archived : typing.Optional[bool]
            Boolean representing whether the Environment is archived.

        description : typing.Optional[str]
            Text description of the Environment.

        has_restricted_permissions : typing.Optional[bool]
            Boolean representing whether starting experiments should be restricted to publishers and above in this Environment.

        key : typing.Optional[str]
            Unique string identifier for this Environment within the Project.

        name : typing.Optional[str]
            Name of the Environment.

        priority : typing.Optional[int]
            Integer representing the priority of the Environment. This is used for ordering in the UI.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Environment
            Successfully updated the Environment

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.environments.update_environment(
            environment_id=1,
        )
        """
        _response = self._raw_client.update_environment(
            environment_id,
            archived=archived,
            description=description,
            has_restricted_permissions=has_restricted_permissions,
            key=key,
            name=name,
            priority=priority,
            request_options=request_options,
        )
        return _response.data

    def get_datafile(
        self, environment_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Get the datafile for an Environment.
        The <a href="https://docs.developers.optimizely.com/full-stack/docs/example-datafile">Datafile</a> is a JSON
        string that describes to the Full Stack SDK all the experiments and features running in a given environment and
        dependent entities like audiences and attributes. Normally, you won't need to interact
        with the datafile directly. The SDK exposes methods that operate on it internally.

        Parameters
        ----------
        environment_id : int
            The Environment ID for the datafile you want to get.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Return Datafile for the Environment specified

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.environments.get_datafile(
            environment_id=1,
        )
        """
        _response = self._raw_client.get_datafile(environment_id, request_options=request_options)
        return _response.data


class AsyncEnvironmentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEnvironmentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEnvironmentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEnvironmentsClient
        """
        return self._raw_client

    async def list_environments(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Environment]:
        """
        (BETA) Get all of the Environments that have been created in a given Project

        Parameters
        ----------
        project_id : int
            The ID of the project for which you would like to get Environments

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Environment]
            Return all Environments in a specified Project

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.environments.list_environments(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_environments(
            project_id=project_id, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    async def create_environment(
        self,
        *,
        key: str,
        name: str,
        project_id: int,
        archived: typing.Optional[bool] = OMIT,
        created: typing.Optional[str] = OMIT,
        datafile: typing.Optional[Datafile] = OMIT,
        description: typing.Optional[str] = OMIT,
        has_restricted_permissions: typing.Optional[bool] = OMIT,
        id: typing.Optional[int] = OMIT,
        is_primary: typing.Optional[bool] = OMIT,
        last_modified: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Environment:
        """
        (BETA) Create an Environment in a provided Project

        Parameters
        ----------
        key : str
            Unique string identifier for this Environment within the Project.

        name : str
            Name of the Environment.

        project_id : int
            ID of the project of the Environment.

        archived : typing.Optional[bool]
            Boolean representing whether the Environment is archived.

        created : typing.Optional[str]
            Created time.

        datafile : typing.Optional[Datafile]

        description : typing.Optional[str]
            A short description of the Environment.

        has_restricted_permissions : typing.Optional[bool]
            Boolean representing whether starting experiments should be restricted to publishers and above in this Environment.

        id : typing.Optional[int]
            ID of this Environment.

        is_primary : typing.Optional[bool]
            Boolean representing if this is the primary (default) Environment.

        last_modified : typing.Optional[str]
            Last modification time.

        priority : typing.Optional[int]
            Integer representing the priority of the Environment. This is used for ordering in the UI.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Environment
            Return the created Environment

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.environments.create_environment(
                key="key",
                name="Staging",
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_environment(
            key=key,
            name=name,
            project_id=project_id,
            archived=archived,
            created=created,
            datafile=datafile,
            description=description,
            has_restricted_permissions=has_restricted_permissions,
            id=id,
            is_primary=is_primary,
            last_modified=last_modified,
            priority=priority,
            request_options=request_options,
        )
        return _response.data

    async def get_environment(
        self, environment_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Environment:
        """
        (BETA) Get all the properties of a single Environment

        Parameters
        ----------
        environment_id : int
            The unique identifier for the Environment

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Environment
            Successfully retrieved the Environment

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.environments.get_environment(
                environment_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_environment(environment_id, request_options=request_options)
        return _response.data

    async def delete_environment(
        self, environment_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        (BETA) Archive an Environment

        Parameters
        ----------
        environment_id : int
            The ID of the Environment you'd like to archive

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
            await client.environments.delete_environment(
                environment_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_environment(environment_id, request_options=request_options)
        return _response.data

    async def update_environment(
        self,
        environment_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        has_restricted_permissions: typing.Optional[bool] = OMIT,
        key: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Environment:
        """
        (BETA) Update an Environment by ID

        Parameters
        ----------
        environment_id : int
            The unique identifier for the Environment

        archived : typing.Optional[bool]
            Boolean representing whether the Environment is archived.

        description : typing.Optional[str]
            Text description of the Environment.

        has_restricted_permissions : typing.Optional[bool]
            Boolean representing whether starting experiments should be restricted to publishers and above in this Environment.

        key : typing.Optional[str]
            Unique string identifier for this Environment within the Project.

        name : typing.Optional[str]
            Name of the Environment.

        priority : typing.Optional[int]
            Integer representing the priority of the Environment. This is used for ordering in the UI.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Environment
            Successfully updated the Environment

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.environments.update_environment(
                environment_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_environment(
            environment_id,
            archived=archived,
            description=description,
            has_restricted_permissions=has_restricted_permissions,
            key=key,
            name=name,
            priority=priority,
            request_options=request_options,
        )
        return _response.data

    async def get_datafile(
        self, environment_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Get the datafile for an Environment.
        The <a href="https://docs.developers.optimizely.com/full-stack/docs/example-datafile">Datafile</a> is a JSON
        string that describes to the Full Stack SDK all the experiments and features running in a given environment and
        dependent entities like audiences and attributes. Normally, you won't need to interact
        with the datafile directly. The SDK exposes methods that operate on it internally.

        Parameters
        ----------
        environment_id : int
            The Environment ID for the datafile you want to get.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Return Datafile for the Environment specified

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.environments.get_datafile(
                environment_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_datafile(environment_id, request_options=request_options)
        return _response.data
