

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.team_fun_settings import TeamFunSettings
from ..types.team_guest_settings import TeamGuestSettings
from ..types.team_member_settings import TeamMemberSettings
from ..types.team_messaging_settings import TeamMessagingSettings
from ..types.team_specialization import TeamSpecialization
from ..types.team_summary import TeamSummary
from ..types.team_visibility import TeamVisibility
from .raw_client import AsyncRawTeamsTeamClient, RawTeamsTeamClient


OMIT = typing.cast(typing.Any, ...)


class TeamsTeamClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTeamsTeamClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTeamsTeamClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTeamsTeamClient
        """
        return self._raw_client

    def create_team(
        self,
        *,
        summary: typing.Optional[TeamSummary] = OMIT,
        guest_settings: typing.Optional[TeamGuestSettings] = OMIT,
        visibility: typing.Optional[TeamVisibility] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_archived: typing.Optional[bool] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        first_channel_name: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        classification: typing.Optional[str] = OMIT,
        internal_id: typing.Optional[str] = OMIT,
        messaging_settings: typing.Optional[TeamMessagingSettings] = OMIT,
        fun_settings: typing.Optional[TeamFunSettings] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        specialization: typing.Optional[TeamSpecialization] = OMIT,
        member_settings: typing.Optional[TeamMemberSettings] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Create a new team.

        Parameters
        ----------
        summary : typing.Optional[TeamSummary]
            Contains summary information about the team, including number of owners, members, and guests

        guest_settings : typing.Optional[TeamGuestSettings]
            Settings to configure whether guests can create, update, or delete channels in the team

        visibility : typing.Optional[TeamVisibility]
            The visibility of the group and team. Defaults to Public

        display_name : typing.Optional[str]
            The name of the team

        is_archived : typing.Optional[bool]
            Whether this team is in read-only mode

        odata_type : typing.Optional[str]

        first_channel_name : typing.Optional[str]
            The name of the first channel in the team. This is an optional property, only used during team creation and isn't returned in methods to get and list teams

        created_date_time : typing.Optional[dt.datetime]
            Timestamp at which the team was created

        description : typing.Optional[str]
            An optional description for the team. Maximum length: 1,024 characters

        classification : typing.Optional[str]
            An optional label. Typically describes the data or business sensitivity of the team. Must match one of a preconfigured set in the tenant's directory

        internal_id : typing.Optional[str]
            A unique ID for the team that was used in a few places such as the audit log/Office 365 Management Activity API

        messaging_settings : typing.Optional[TeamMessagingSettings]
            Settings to configure messaging and mentions in the team

        fun_settings : typing.Optional[TeamFunSettings]
            Settings to configure use of Giphy, memes, and stickers in the team

        web_url : typing.Optional[str]
            A hyperlink that goes to the team in the Microsoft Teams client. You get this URL when you right-click a team in the Microsoft Teams client and select Get link to team. This URL should be treated as an opaque blob, and not parsed

        tenant_id : typing.Optional[str]
            The ID of the Microsoft Entra tenant

        specialization : typing.Optional[TeamSpecialization]
            Optional. Indicates whether the team is intended for a particular use case. Each team specialization has access to unique behaviors and experiences targeted to its use case

        member_settings : typing.Optional[TeamMemberSettings]
            Settings to configure whether members can perform certain actions, for example, create channels and add bots, in the team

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
        client.teams_team.create_team()
        """
        _response = self._raw_client.create_team(
            summary=summary,
            guest_settings=guest_settings,
            visibility=visibility,
            display_name=display_name,
            is_archived=is_archived,
            odata_type=odata_type,
            first_channel_name=first_channel_name,
            created_date_time=created_date_time,
            description=description,
            classification=classification,
            internal_id=internal_id,
            messaging_settings=messaging_settings,
            fun_settings=fun_settings,
            web_url=web_url,
            tenant_id=tenant_id,
            specialization=specialization,
            member_settings=member_settings,
            id=id,
            request_options=request_options,
        )
        return _response.data

    def get_team(
        self,
        team_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the properties and relationships of the specified team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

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
        client.teams_team.get_team(
            team_id="teamId",
        )
        """
        _response = self._raw_client.get_team(team_id, select=select, expand=expand, request_options=request_options)
        return _response.data

    def delete_team(
        self,
        team_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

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
        client.teams_team.delete_team(
            team_id="teamId",
        )
        """
        _response = self._raw_client.delete_team(team_id, if_match=if_match, request_options=request_options)
        return _response.data

    def update_team(
        self,
        team_id: str,
        *,
        summary: typing.Optional[TeamSummary] = OMIT,
        guest_settings: typing.Optional[TeamGuestSettings] = OMIT,
        visibility: typing.Optional[TeamVisibility] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_archived: typing.Optional[bool] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        first_channel_name: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        classification: typing.Optional[str] = OMIT,
        internal_id: typing.Optional[str] = OMIT,
        messaging_settings: typing.Optional[TeamMessagingSettings] = OMIT,
        fun_settings: typing.Optional[TeamFunSettings] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        specialization: typing.Optional[TeamSpecialization] = OMIT,
        member_settings: typing.Optional[TeamMemberSettings] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update the properties of the specified team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        summary : typing.Optional[TeamSummary]
            Contains summary information about the team, including number of owners, members, and guests

        guest_settings : typing.Optional[TeamGuestSettings]
            Settings to configure whether guests can create, update, or delete channels in the team

        visibility : typing.Optional[TeamVisibility]
            The visibility of the group and team. Defaults to Public

        display_name : typing.Optional[str]
            The name of the team

        is_archived : typing.Optional[bool]
            Whether this team is in read-only mode

        odata_type : typing.Optional[str]

        first_channel_name : typing.Optional[str]
            The name of the first channel in the team. This is an optional property, only used during team creation and isn't returned in methods to get and list teams

        created_date_time : typing.Optional[dt.datetime]
            Timestamp at which the team was created

        description : typing.Optional[str]
            An optional description for the team. Maximum length: 1,024 characters

        classification : typing.Optional[str]
            An optional label. Typically describes the data or business sensitivity of the team. Must match one of a preconfigured set in the tenant's directory

        internal_id : typing.Optional[str]
            A unique ID for the team that was used in a few places such as the audit log/Office 365 Management Activity API

        messaging_settings : typing.Optional[TeamMessagingSettings]
            Settings to configure messaging and mentions in the team

        fun_settings : typing.Optional[TeamFunSettings]
            Settings to configure use of Giphy, memes, and stickers in the team

        web_url : typing.Optional[str]
            A hyperlink that goes to the team in the Microsoft Teams client. You get this URL when you right-click a team in the Microsoft Teams client and select Get link to team. This URL should be treated as an opaque blob, and not parsed

        tenant_id : typing.Optional[str]
            The ID of the Microsoft Entra tenant

        specialization : typing.Optional[TeamSpecialization]
            Optional. Indicates whether the team is intended for a particular use case. Each team specialization has access to unique behaviors and experiences targeted to its use case

        member_settings : typing.Optional[TeamMemberSettings]
            Settings to configure whether members can perform certain actions, for example, create channels and add bots, in the team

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
        client.teams_team.update_team(
            team_id="teamId",
        )
        """
        _response = self._raw_client.update_team(
            team_id,
            summary=summary,
            guest_settings=guest_settings,
            visibility=visibility,
            display_name=display_name,
            is_archived=is_archived,
            odata_type=odata_type,
            first_channel_name=first_channel_name,
            created_date_time=created_date_time,
            description=description,
            classification=classification,
            internal_id=internal_id,
            messaging_settings=messaging_settings,
            fun_settings=fun_settings,
            web_url=web_url,
            tenant_id=tenant_id,
            specialization=specialization,
            member_settings=member_settings,
            id=id,
            request_options=request_options,
        )
        return _response.data


class AsyncTeamsTeamClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTeamsTeamClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTeamsTeamClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTeamsTeamClient
        """
        return self._raw_client

    async def create_team(
        self,
        *,
        summary: typing.Optional[TeamSummary] = OMIT,
        guest_settings: typing.Optional[TeamGuestSettings] = OMIT,
        visibility: typing.Optional[TeamVisibility] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_archived: typing.Optional[bool] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        first_channel_name: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        classification: typing.Optional[str] = OMIT,
        internal_id: typing.Optional[str] = OMIT,
        messaging_settings: typing.Optional[TeamMessagingSettings] = OMIT,
        fun_settings: typing.Optional[TeamFunSettings] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        specialization: typing.Optional[TeamSpecialization] = OMIT,
        member_settings: typing.Optional[TeamMemberSettings] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Create a new team.

        Parameters
        ----------
        summary : typing.Optional[TeamSummary]
            Contains summary information about the team, including number of owners, members, and guests

        guest_settings : typing.Optional[TeamGuestSettings]
            Settings to configure whether guests can create, update, or delete channels in the team

        visibility : typing.Optional[TeamVisibility]
            The visibility of the group and team. Defaults to Public

        display_name : typing.Optional[str]
            The name of the team

        is_archived : typing.Optional[bool]
            Whether this team is in read-only mode

        odata_type : typing.Optional[str]

        first_channel_name : typing.Optional[str]
            The name of the first channel in the team. This is an optional property, only used during team creation and isn't returned in methods to get and list teams

        created_date_time : typing.Optional[dt.datetime]
            Timestamp at which the team was created

        description : typing.Optional[str]
            An optional description for the team. Maximum length: 1,024 characters

        classification : typing.Optional[str]
            An optional label. Typically describes the data or business sensitivity of the team. Must match one of a preconfigured set in the tenant's directory

        internal_id : typing.Optional[str]
            A unique ID for the team that was used in a few places such as the audit log/Office 365 Management Activity API

        messaging_settings : typing.Optional[TeamMessagingSettings]
            Settings to configure messaging and mentions in the team

        fun_settings : typing.Optional[TeamFunSettings]
            Settings to configure use of Giphy, memes, and stickers in the team

        web_url : typing.Optional[str]
            A hyperlink that goes to the team in the Microsoft Teams client. You get this URL when you right-click a team in the Microsoft Teams client and select Get link to team. This URL should be treated as an opaque blob, and not parsed

        tenant_id : typing.Optional[str]
            The ID of the Microsoft Entra tenant

        specialization : typing.Optional[TeamSpecialization]
            Optional. Indicates whether the team is intended for a particular use case. Each team specialization has access to unique behaviors and experiences targeted to its use case

        member_settings : typing.Optional[TeamMemberSettings]
            Settings to configure whether members can perform certain actions, for example, create channels and add bots, in the team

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
            await client.teams_team.create_team()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_team(
            summary=summary,
            guest_settings=guest_settings,
            visibility=visibility,
            display_name=display_name,
            is_archived=is_archived,
            odata_type=odata_type,
            first_channel_name=first_channel_name,
            created_date_time=created_date_time,
            description=description,
            classification=classification,
            internal_id=internal_id,
            messaging_settings=messaging_settings,
            fun_settings=fun_settings,
            web_url=web_url,
            tenant_id=tenant_id,
            specialization=specialization,
            member_settings=member_settings,
            id=id,
            request_options=request_options,
        )
        return _response.data

    async def get_team(
        self,
        team_id: str,
        *,
        select: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        expand: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Retrieve the properties and relationships of the specified team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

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
            await client.teams_team.get_team(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_team(
            team_id, select=select, expand=expand, request_options=request_options
        )
        return _response.data

    async def delete_team(
        self,
        team_id: str,
        *,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        team_id : str
            The unique identifier of team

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
            await client.teams_team.delete_team(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_team(team_id, if_match=if_match, request_options=request_options)
        return _response.data

    async def update_team(
        self,
        team_id: str,
        *,
        summary: typing.Optional[TeamSummary] = OMIT,
        guest_settings: typing.Optional[TeamGuestSettings] = OMIT,
        visibility: typing.Optional[TeamVisibility] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        is_archived: typing.Optional[bool] = OMIT,
        odata_type: typing.Optional[str] = OMIT,
        first_channel_name: typing.Optional[str] = OMIT,
        created_date_time: typing.Optional[dt.datetime] = OMIT,
        description: typing.Optional[str] = OMIT,
        classification: typing.Optional[str] = OMIT,
        internal_id: typing.Optional[str] = OMIT,
        messaging_settings: typing.Optional[TeamMessagingSettings] = OMIT,
        fun_settings: typing.Optional[TeamFunSettings] = OMIT,
        web_url: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        specialization: typing.Optional[TeamSpecialization] = OMIT,
        member_settings: typing.Optional[TeamMemberSettings] = OMIT,
        id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update the properties of the specified team.

        Parameters
        ----------
        team_id : str
            The unique identifier of team

        summary : typing.Optional[TeamSummary]
            Contains summary information about the team, including number of owners, members, and guests

        guest_settings : typing.Optional[TeamGuestSettings]
            Settings to configure whether guests can create, update, or delete channels in the team

        visibility : typing.Optional[TeamVisibility]
            The visibility of the group and team. Defaults to Public

        display_name : typing.Optional[str]
            The name of the team

        is_archived : typing.Optional[bool]
            Whether this team is in read-only mode

        odata_type : typing.Optional[str]

        first_channel_name : typing.Optional[str]
            The name of the first channel in the team. This is an optional property, only used during team creation and isn't returned in methods to get and list teams

        created_date_time : typing.Optional[dt.datetime]
            Timestamp at which the team was created

        description : typing.Optional[str]
            An optional description for the team. Maximum length: 1,024 characters

        classification : typing.Optional[str]
            An optional label. Typically describes the data or business sensitivity of the team. Must match one of a preconfigured set in the tenant's directory

        internal_id : typing.Optional[str]
            A unique ID for the team that was used in a few places such as the audit log/Office 365 Management Activity API

        messaging_settings : typing.Optional[TeamMessagingSettings]
            Settings to configure messaging and mentions in the team

        fun_settings : typing.Optional[TeamFunSettings]
            Settings to configure use of Giphy, memes, and stickers in the team

        web_url : typing.Optional[str]
            A hyperlink that goes to the team in the Microsoft Teams client. You get this URL when you right-click a team in the Microsoft Teams client and select Get link to team. This URL should be treated as an opaque blob, and not parsed

        tenant_id : typing.Optional[str]
            The ID of the Microsoft Entra tenant

        specialization : typing.Optional[TeamSpecialization]
            Optional. Indicates whether the team is intended for a particular use case. Each team specialization has access to unique behaviors and experiences targeted to its use case

        member_settings : typing.Optional[TeamMemberSettings]
            Settings to configure whether members can perform certain actions, for example, create channels and add bots, in the team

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
            await client.teams_team.update_team(
                team_id="teamId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_team(
            team_id,
            summary=summary,
            guest_settings=guest_settings,
            visibility=visibility,
            display_name=display_name,
            is_archived=is_archived,
            odata_type=odata_type,
            first_channel_name=first_channel_name,
            created_date_time=created_date_time,
            description=description,
            classification=classification,
            internal_id=internal_id,
            messaging_settings=messaging_settings,
            fun_settings=fun_settings,
            web_url=web_url,
            tenant_id=tenant_id,
            specialization=specialization,
            member_settings=member_settings,
            id=id,
            request_options=request_options,
        )
        return _response.data
