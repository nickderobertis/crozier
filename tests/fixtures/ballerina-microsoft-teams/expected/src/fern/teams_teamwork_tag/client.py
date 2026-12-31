

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.teamwork_tag_tag_type import TeamworkTagTagType
from .raw_client import AsyncRawTeamsTeamworkTagClient, RawTeamsTeamworkTagClient


OMIT = typing.cast(typing.Any, ...)


class TeamsTeamworkTagClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTeamsTeamworkTagClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTeamsTeamworkTagClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTeamsTeamworkTagClient
        """
        return self._raw_client

    def list_tags(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get a list of the tag objects and their properties.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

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
        client.teams_teamwork_tag.list_tags(
            team_id="teamId",
        )
        """
        _response = self._raw_client.list_tags(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def create_tag(
        self,
        team_id_: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        member_count: typing.Optional[int] = OMIT,
        team_id: typing.Optional[str] = OMIT,
        tag_type: typing.Optional[TeamworkTagTagType] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Create a standard tag for members in a team.

        Parameters
        ----------
        team_id_ : str
            The unique identifier of team

        display_name : typing.Optional[str]
            The name of the tag as it appears to the user in Microsoft Teams

        odata_type : typing.Optional[str]

        member_count : typing.Optional[int]
            The number of users assigned to the tag

        team_id : typing.Optional[str]
            ID of the team in which the tag is defined

        tag_type : typing.Optional[TeamworkTagTagType]
            The type of the tag. Default is standard

        description : typing.Optional[str]
            The description of the tag as it appears to the user in Microsoft Teams. A teamworkTag can't have more than 200 teamworkTagMembers

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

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
        client.teams_teamwork_tag.create_tag(
            team_id_="teamId",
        )
        """
        _response = self._raw_client.create_tag(
            team_id_,
            display_name=display_name,
            odata_type=odata_type,
            member_count=member_count,
            team_id=team_id,
            tag_type=tag_type,
            description=description,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_tag(
        self,
        team_id: str,
        teamwork_tag_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Read the properties and relationships of a tag object.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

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
        client.teams_teamwork_tag.get_tag(
            team_id="teamId",
            teamwork_tag_id="teamworkTagId",
        )
        """
        _response = self._raw_client.get_tag(
            team_id, teamwork_tag_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    def delete_tag(
        self,
        team_id: str,
        teamwork_tag_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a tag object permanently.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        if_match : typing.Optional[str]
            ETag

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
        client.teams_teamwork_tag.delete_tag(
            team_id="teamId",
            teamwork_tag_id="teamworkTagId",
        )
        """
        _response = self._raw_client.delete_tag(
            team_id, teamwork_tag_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    def update_tag(
        self,
        team_id_: str,
        teamwork_tag_id: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        member_count: typing.Optional[int] = OMIT,
        team_id: typing.Optional[str] = OMIT,
        tag_type: typing.Optional[TeamworkTagTagType] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update the properties of a tag object.

        Parameters
        ----------
        team_id_ : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        display_name : typing.Optional[str]
            The name of the tag as it appears to the user in Microsoft Teams

        odata_type : typing.Optional[str]

        member_count : typing.Optional[int]
            The number of users assigned to the tag

        team_id : typing.Optional[str]
            ID of the team in which the tag is defined

        tag_type : typing.Optional[TeamworkTagTagType]
            The type of the tag. Default is standard

        description : typing.Optional[str]
            The description of the tag as it appears to the user in Microsoft Teams. A teamworkTag can't have more than 200 teamworkTagMembers

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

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
        client.teams_teamwork_tag.update_tag(
            team_id_="teamId",
            teamwork_tag_id="teamworkTagId",
        )
        """
        _response = self._raw_client.update_tag(
            team_id_,
            teamwork_tag_id,
            display_name=display_name,
            odata_type=odata_type,
            member_count=member_count,
            team_id=team_id,
            tag_type=tag_type,
            description=description,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def list_tag_members(
        self,
        team_id: str,
        teamwork_tag_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get a list of the members of a standard tag in a team and their properties.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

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
        client.teams_teamwork_tag.list_tag_members(
            team_id="teamId",
            teamwork_tag_id="teamworkTagId",
        )
        """
        _response = self._raw_client.list_tag_members(
            team_id,
            teamwork_tag_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def create_tag_member(
        self,
        team_id: str,
        teamwork_tag_id: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Create a new teamworkTagMember object in a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        display_name : typing.Optional[str]
            The member's display name

        odata_type : typing.Optional[str]

        tenant_id : typing.Optional[str]
            The ID of the tenant that the tag member is a part of

        user_id : typing.Optional[str]
            The user ID of the member

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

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
        client.teams_teamwork_tag.create_tag_member(
            team_id="teamId",
            teamwork_tag_id="teamworkTagId",
        )
        """
        _response = self._raw_client.create_tag_member(
            team_id,
            teamwork_tag_id,
            display_name=display_name,
            odata_type=odata_type,
            tenant_id=tenant_id,
            user_id=user_id,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_tag_member(
        self,
        team_id: str,
        teamwork_tag_id: str,
        teamwork_tag_member_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get the properties and relationships of a member of a standard tag in a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        teamwork_tag_member_id : str
            The unique identifier of teamworkTagMember

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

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
        client.teams_teamwork_tag.get_tag_member(
            team_id="teamId",
            teamwork_tag_id="teamworkTagId",
            teamwork_tag_member_id="teamworkTagMemberId",
        )
        """
        _response = self._raw_client.get_tag_member(
            team_id,
            teamwork_tag_id,
            teamwork_tag_member_id,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    def delete_tag_member(
        self,
        team_id: str,
        teamwork_tag_id: str,
        teamwork_tag_member_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a member from a standard tag in a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        teamwork_tag_member_id : str
            The unique identifier of teamworkTagMember

        if_match : typing.Optional[str]
            ETag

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
        client.teams_teamwork_tag.delete_tag_member(
            team_id="teamId",
            teamwork_tag_id="teamworkTagId",
            teamwork_tag_member_id="teamworkTagMemberId",
        )
        """
        _response = self._raw_client.delete_tag_member(
            team_id, teamwork_tag_id, teamwork_tag_member_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    def update_tag_member(
        self,
        team_id: str,
        teamwork_tag_id: str,
        teamwork_tag_member_id: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        teamwork_tag_member_id : str
            The unique identifier of teamworkTagMember

        display_name : typing.Optional[str]
            The member's display name

        odata_type : typing.Optional[str]

        tenant_id : typing.Optional[str]
            The ID of the tenant that the tag member is a part of

        user_id : typing.Optional[str]
            The user ID of the member

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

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
        client.teams_teamwork_tag.update_tag_member(
            team_id="teamId",
            teamwork_tag_id="teamworkTagId",
            teamwork_tag_member_id="teamworkTagMemberId",
        )
        """
        _response = self._raw_client.update_tag_member(
            team_id,
            teamwork_tag_id,
            teamwork_tag_member_id,
            display_name=display_name,
            odata_type=odata_type,
            tenant_id=tenant_id,
            user_id=user_id,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def count_tag_members(
        self,
        team_id: str,
        teamwork_tag_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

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
        client.teams_teamwork_tag.count_tag_members(
            team_id="teamId",
            teamwork_tag_id="teamworkTagId",
        )
        """
        _response = self._raw_client.count_tag_members(
            team_id, teamwork_tag_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    def count_tags(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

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
        client.teams_teamwork_tag.count_tags(
            team_id="teamId",
        )
        """
        _response = self._raw_client.count_tags(team_id, search=search, filter=filter, request_options=request_options)
        return _response.data


class AsyncTeamsTeamworkTagClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTeamsTeamworkTagClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTeamsTeamworkTagClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTeamsTeamworkTagClient
        """
        return self._raw_client

    async def list_tags(
        self,
        team_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get a list of the tag objects and their properties.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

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
            await client.teams_teamwork_tag.list_tags(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tags(
            team_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def create_tag(
        self,
        team_id_: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        member_count: typing.Optional[int] = OMIT,
        team_id: typing.Optional[str] = OMIT,
        tag_type: typing.Optional[TeamworkTagTagType] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Create a standard tag for members in a team.

        Parameters
        ----------
        team_id_ : str
            The unique identifier of team

        display_name : typing.Optional[str]
            The name of the tag as it appears to the user in Microsoft Teams

        odata_type : typing.Optional[str]

        member_count : typing.Optional[int]
            The number of users assigned to the tag

        team_id : typing.Optional[str]
            ID of the team in which the tag is defined

        tag_type : typing.Optional[TeamworkTagTagType]
            The type of the tag. Default is standard

        description : typing.Optional[str]
            The description of the tag as it appears to the user in Microsoft Teams. A teamworkTag can't have more than 200 teamworkTagMembers

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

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
            await client.teams_teamwork_tag.create_tag(
                team_id_="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_tag(
            team_id_,
            display_name=display_name,
            odata_type=odata_type,
            member_count=member_count,
            team_id=team_id,
            tag_type=tag_type,
            description=description,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_tag(
        self,
        team_id: str,
        teamwork_tag_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Read the properties and relationships of a tag object.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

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
            await client.teams_teamwork_tag.get_tag(
                team_id="teamId",
                teamwork_tag_id="teamworkTagId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tag(
            team_id, teamwork_tag_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def delete_tag(
        self,
        team_id: str,
        teamwork_tag_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a tag object permanently.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        if_match : typing.Optional[str]
            ETag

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
            await client.teams_teamwork_tag.delete_tag(
                team_id="teamId",
                teamwork_tag_id="teamworkTagId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_tag(
            team_id, teamwork_tag_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def update_tag(
        self,
        team_id_: str,
        teamwork_tag_id: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        member_count: typing.Optional[int] = OMIT,
        team_id: typing.Optional[str] = OMIT,
        tag_type: typing.Optional[TeamworkTagTagType] = OMIT,
        description: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update the properties of a tag object.

        Parameters
        ----------
        team_id_ : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        display_name : typing.Optional[str]
            The name of the tag as it appears to the user in Microsoft Teams

        odata_type : typing.Optional[str]

        member_count : typing.Optional[int]
            The number of users assigned to the tag

        team_id : typing.Optional[str]
            ID of the team in which the tag is defined

        tag_type : typing.Optional[TeamworkTagTagType]
            The type of the tag. Default is standard

        description : typing.Optional[str]
            The description of the tag as it appears to the user in Microsoft Teams. A teamworkTag can't have more than 200 teamworkTagMembers

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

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
            await client.teams_teamwork_tag.update_tag(
                team_id_="teamId",
                teamwork_tag_id="teamworkTagId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_tag(
            team_id_,
            teamwork_tag_id,
            display_name=display_name,
            odata_type=odata_type,
            member_count=member_count,
            team_id=team_id,
            tag_type=tag_type,
            description=description,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def list_tag_members(
        self,
        team_id: str,
        teamwork_tag_id: str,
        *,
        top: typing.Optional[int] = None,
        skip: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        count: typing.Optional[bool] = None,
        orderby: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get a list of the members of a standard tag in a team and their properties.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        top : typing.Optional[int]
            Show only the first n items

        skip : typing.Optional[int]
            Skip the first n items

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

        count : typing.Optional[bool]
            Include count of items

        orderby : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Order items by property values

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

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
            await client.teams_teamwork_tag.list_tag_members(
                team_id="teamId",
                teamwork_tag_id="teamworkTagId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tag_members(
            team_id,
            teamwork_tag_id,
            top=top,
            skip=skip,
            search=search,
            filter=filter,
            count=count,
            orderby=orderby,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def create_tag_member(
        self,
        team_id: str,
        teamwork_tag_id: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Create a new teamworkTagMember object in a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        display_name : typing.Optional[str]
            The member's display name

        odata_type : typing.Optional[str]

        tenant_id : typing.Optional[str]
            The ID of the tenant that the tag member is a part of

        user_id : typing.Optional[str]
            The user ID of the member

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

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
            await client.teams_teamwork_tag.create_tag_member(
                team_id="teamId",
                teamwork_tag_id="teamworkTagId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_tag_member(
            team_id,
            teamwork_tag_id,
            display_name=display_name,
            odata_type=odata_type,
            tenant_id=tenant_id,
            user_id=user_id,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_tag_member(
        self,
        team_id: str,
        teamwork_tag_id: str,
        teamwork_tag_member_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Get the properties and relationships of a member of a standard tag in a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        teamwork_tag_member_id : str
            The unique identifier of teamworkTagMember

        select : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Select properties to be returned

        expand : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Expand related entities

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
            await client.teams_teamwork_tag.get_tag_member(
                team_id="teamId",
                teamwork_tag_id="teamworkTagId",
                teamwork_tag_member_id="teamworkTagMemberId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tag_member(
            team_id,
            teamwork_tag_id,
            teamwork_tag_member_id,
            select=select,
            expand=expand,
            request_options=request_options,
        )
        return _response.data

    async def delete_tag_member(
        self,
        team_id: str,
        teamwork_tag_id: str,
        teamwork_tag_member_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a member from a standard tag in a team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        teamwork_tag_member_id : str
            The unique identifier of teamworkTagMember

        if_match : typing.Optional[str]
            ETag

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
            await client.teams_teamwork_tag.delete_tag_member(
                team_id="teamId",
                teamwork_tag_id="teamworkTagId",
                teamwork_tag_member_id="teamworkTagMemberId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_tag_member(
            team_id, teamwork_tag_id, teamwork_tag_member_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def update_tag_member(
        self,
        team_id: str,
        teamwork_tag_id: str,
        teamwork_tag_member_id: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        teamwork_tag_member_id : str
            The unique identifier of teamworkTagMember

        display_name : typing.Optional[str]
            The member's display name

        odata_type : typing.Optional[str]

        tenant_id : typing.Optional[str]
            The ID of the tenant that the tag member is a part of

        user_id : typing.Optional[str]
            The user ID of the member

        id : typing.Optional[str]
            The unique identifier for an entity. Read-only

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
            await client.teams_teamwork_tag.update_tag_member(
                team_id="teamId",
                teamwork_tag_id="teamworkTagId",
                teamwork_tag_member_id="teamworkTagMemberId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_tag_member(
            team_id,
            teamwork_tag_id,
            teamwork_tag_member_id,
            display_name=display_name,
            odata_type=odata_type,
            tenant_id=tenant_id,
            user_id=user_id,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def count_tag_members(
        self,
        team_id: str,
        teamwork_tag_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        teamwork_tag_id : str
            The unique identifier of teamworkTag

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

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
            await client.teams_teamwork_tag.count_tag_members(
                team_id="teamId",
                teamwork_tag_id="teamworkTagId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_tag_members(
            team_id, teamwork_tag_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data

    async def count_tags(
        self,
        team_id: str,
        *,
        search: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

        search : typing.Optional[str]
            Search items by search phrases

        filter : typing.Optional[str]
            Filter items by property values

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
            await client.teams_teamwork_tag.count_tags(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.count_tags(
            team_id, search=search, filter=filter, request_options=request_options
        )
        return _response.data
