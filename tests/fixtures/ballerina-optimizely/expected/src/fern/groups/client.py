

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.group import Group
from ..types.group_entity import GroupEntity
from .raw_client import AsyncRawGroupsClient, RawGroupsClient


OMIT = typing.cast(typing.Any, ...)


class GroupsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawGroupsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawGroupsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawGroupsClient
        """
        return self._raw_client

    def list_groups(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Group]:
        """
        List Exclusion Groups under a Project

        Parameters
        ----------
        project_id : int
            The ID of the Project you would like to list all Exclusion Groups for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Group]
            Return all Exclusion Groups in the specified Project

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.groups.list_groups(
            project_id=1,
        )
        """
        _response = self._raw_client.list_groups(
            project_id=project_id, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    def create_group(
        self,
        *,
        name: str,
        project_id: int,
        archived: typing.Optional[bool] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        entities: typing.Optional[typing.Sequence[GroupEntity]] = OMIT,
        id: typing.Optional[int] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Group:
        """
        Create a new Exclusion Group in a provided project

        Parameters
        ----------
        name : str
            Name of the Exclusion Group

        project_id : int
            The Project the Exclusion Group is in

        archived : typing.Optional[bool]
            Whether the group is archived

        created : typing.Optional[dt.datetime]
            The time when the Exclusion Group was initially created

        description : typing.Optional[str]
            The description for an Exclusion Group

        entities : typing.Optional[typing.Sequence[GroupEntity]]
            Array of Group Entities in the Exclusion Group

        id : typing.Optional[int]
            The unique identifier for the Exclusion Group

        last_modified : typing.Optional[dt.datetime]
            The last time the Exclusion Group was modified

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Group
            Return the created Exclusion Group

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.groups.create_group(
            name="Homepage Group",
            project_id=1000,
        )
        """
        _response = self._raw_client.create_group(
            name=name,
            project_id=project_id,
            archived=archived,
            created=created,
            description=description,
            entities=entities,
            id=id,
            last_modified=last_modified,
            request_options=request_options,
        )
        return _response.data

    def get_group(self, group_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Group:
        """
        Get an Exclusion Group by ID

        Parameters
        ----------
        group_id : int
            The ID of the Exclusion Group you'd like to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Group
            Return Exclusion Group info

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.groups.get_group(
            group_id=1,
        )
        """
        _response = self._raw_client.get_group(group_id, request_options=request_options)
        return _response.data

    def delete_group(self, group_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Archive an Exclusion Group by ID

        Parameters
        ----------
        group_id : int
            The ID of the Exclusion Group you'd like to archive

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
        client.groups.delete_group(
            group_id=1,
        )
        """
        _response = self._raw_client.delete_group(group_id, request_options=request_options)
        return _response.data

    def update_group(
        self,
        group_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        entities: typing.Optional[typing.Sequence[GroupEntity]] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Group:
        """
        Update an Exclusion Group

        Parameters
        ----------
        group_id : int
            The group ID of the Exclusion Group you want to change

        archived : typing.Optional[bool]
            Whether the Exclusion Group has been archived

        description : typing.Optional[str]
            The updated description of the Exclusion Group

        entities : typing.Optional[typing.Sequence[GroupEntity]]
            Array of experiments or campaigns in the Exclusion Group, represented as a GroupEntity object

        name : typing.Optional[str]
            The updated name of the Exclusion Group

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Group
            Return the updated Exclusion Group

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.groups.update_group(
            group_id=1,
        )
        """
        _response = self._raw_client.update_group(
            group_id,
            archived=archived,
            description=description,
            entities=entities,
            name=name,
            request_options=request_options,
        )
        return _response.data


class AsyncGroupsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawGroupsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawGroupsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawGroupsClient
        """
        return self._raw_client

    async def list_groups(
        self,
        *,
        project_id: int,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Group]:
        """
        List Exclusion Groups under a Project

        Parameters
        ----------
        project_id : int
            The ID of the Project you would like to list all Exclusion Groups for

        per_page : typing.Optional[int]
            Optional pagination argument that specifies the maximum number of objects to return per request

        page : typing.Optional[int]
            Optional pagination argument that specifies the page to return. If you have 140 objects and you choose to return 100 objects per page you will be able to access the last 40 objects on page 2. The default value is 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Group]
            Return all Exclusion Groups in the specified Project

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.groups.list_groups(
                project_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_groups(
            project_id=project_id, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    async def create_group(
        self,
        *,
        name: str,
        project_id: int,
        archived: typing.Optional[bool] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        entities: typing.Optional[typing.Sequence[GroupEntity]] = OMIT,
        id: typing.Optional[int] = OMIT,
        last_modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Group:
        """
        Create a new Exclusion Group in a provided project

        Parameters
        ----------
        name : str
            Name of the Exclusion Group

        project_id : int
            The Project the Exclusion Group is in

        archived : typing.Optional[bool]
            Whether the group is archived

        created : typing.Optional[dt.datetime]
            The time when the Exclusion Group was initially created

        description : typing.Optional[str]
            The description for an Exclusion Group

        entities : typing.Optional[typing.Sequence[GroupEntity]]
            Array of Group Entities in the Exclusion Group

        id : typing.Optional[int]
            The unique identifier for the Exclusion Group

        last_modified : typing.Optional[dt.datetime]
            The last time the Exclusion Group was modified

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Group
            Return the created Exclusion Group

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.groups.create_group(
                name="Homepage Group",
                project_id=1000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_group(
            name=name,
            project_id=project_id,
            archived=archived,
            created=created,
            description=description,
            entities=entities,
            id=id,
            last_modified=last_modified,
            request_options=request_options,
        )
        return _response.data

    async def get_group(self, group_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Group:
        """
        Get an Exclusion Group by ID

        Parameters
        ----------
        group_id : int
            The ID of the Exclusion Group you'd like to get

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Group
            Return Exclusion Group info

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.groups.get_group(
                group_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_group(group_id, request_options=request_options)
        return _response.data

    async def delete_group(self, group_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Archive an Exclusion Group by ID

        Parameters
        ----------
        group_id : int
            The ID of the Exclusion Group you'd like to archive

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
            await client.groups.delete_group(
                group_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_group(group_id, request_options=request_options)
        return _response.data

    async def update_group(
        self,
        group_id: int,
        *,
        archived: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        entities: typing.Optional[typing.Sequence[GroupEntity]] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Group:
        """
        Update an Exclusion Group

        Parameters
        ----------
        group_id : int
            The group ID of the Exclusion Group you want to change

        archived : typing.Optional[bool]
            Whether the Exclusion Group has been archived

        description : typing.Optional[str]
            The updated description of the Exclusion Group

        entities : typing.Optional[typing.Sequence[GroupEntity]]
            Array of experiments or campaigns in the Exclusion Group, represented as a GroupEntity object

        name : typing.Optional[str]
            The updated name of the Exclusion Group

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Group
            Return the updated Exclusion Group

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.groups.update_group(
                group_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_group(
            group_id,
            archived=archived,
            description=description,
            entities=entities,
            name=name,
            request_options=request_options,
        )
        return _response.data
