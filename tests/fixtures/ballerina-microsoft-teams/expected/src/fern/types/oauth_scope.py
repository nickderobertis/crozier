

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    OFFLINE_ACCESS = "offline_access"
    """
    Maintain access to data you have given it access to (issues a refresh token)
    """

    TEAM_READ_BASIC_ALL = "Team.ReadBasic.All"
    """
    Read the names and descriptions of teams
    """

    TEAM_CREATE = "Team.Create"
    """
    Create teams
    """

    TEAM_SETTINGS_READ_ALL = "TeamSettings.Read.All"
    """
    Read teams' settings
    """

    TEAM_SETTINGS_READ_WRITE_ALL = "TeamSettings.ReadWrite.All"
    """
    Read and change teams' settings
    """

    TEAM_MEMBER_READ_ALL = "TeamMember.Read.All"
    """
    Read the members of teams
    """

    TEAM_MEMBER_READ_WRITE_ALL = "TeamMember.ReadWrite.All"
    """
    Add and remove members from teams
    """

    CHANNEL_READ_BASIC_ALL = "Channel.ReadBasic.All"
    """
    Read the names and descriptions of channels
    """

    CHANNEL_CREATE = "Channel.Create"
    """
    Create channels
    """

    CHANNEL_DELETE_ALL = "Channel.Delete.All"
    """
    Delete channels
    """

    CHANNEL_SETTINGS_READ_ALL = "ChannelSettings.Read.All"
    """
    Read the names, descriptions, and settings of channels
    """

    CHANNEL_SETTINGS_READ_WRITE_ALL = "ChannelSettings.ReadWrite.All"
    """
    Read and change the names, descriptions, and settings of channels
    """

    CHANNEL_MEMBER_READ_ALL = "ChannelMember.Read.All"
    """
    Read the members of channels
    """

    CHANNEL_MEMBER_READ_WRITE_ALL = "ChannelMember.ReadWrite.All"
    """
    Add and remove members from channels
    """

    CHANNEL_MESSAGE_READ_ALL = "ChannelMessage.Read.All"
    """
    Read user channel messages
    """

    CHANNEL_MESSAGE_SEND = "ChannelMessage.Send"
    """
    Send channel messages
    """

    CHANNEL_MESSAGE_EDIT = "ChannelMessage.Edit"
    """
    Edit user's channel messages
    """

    TEAMS_TAB_READ_ALL = "TeamsTab.Read.All"
    """
    Read tabs in Microsoft Teams
    """

    TEAMS_TAB_CREATE = "TeamsTab.Create"
    """
    Create tabs in Microsoft Teams
    """

    TEAMS_TAB_READ_WRITE_ALL = "TeamsTab.ReadWrite.All"
    """
    Read and write tabs in Microsoft Teams
    """

    TEAMWORK_TAG_READ = "TeamworkTag.Read"
    """
    Read tags in Teams
    """

    TEAMWORK_TAG_READ_WRITE = "TeamworkTag.ReadWrite"
    """
    Read and write tags in Teams
    """

    TEAMS_ACTIVITY_SEND = "TeamsActivity.Send"
    """
    Send a teamwork activity as the user
    """

    FILES_READ_ALL = "Files.Read.All"
    """
    Read all files the user can access (channel filesFolder)
    """

    def visit(
        self,
        offline_access: typing.Callable[[], T_Result],
        team_read_basic_all: typing.Callable[[], T_Result],
        team_create: typing.Callable[[], T_Result],
        team_settings_read_all: typing.Callable[[], T_Result],
        team_settings_read_write_all: typing.Callable[[], T_Result],
        team_member_read_all: typing.Callable[[], T_Result],
        team_member_read_write_all: typing.Callable[[], T_Result],
        channel_read_basic_all: typing.Callable[[], T_Result],
        channel_create: typing.Callable[[], T_Result],
        channel_delete_all: typing.Callable[[], T_Result],
        channel_settings_read_all: typing.Callable[[], T_Result],
        channel_settings_read_write_all: typing.Callable[[], T_Result],
        channel_member_read_all: typing.Callable[[], T_Result],
        channel_member_read_write_all: typing.Callable[[], T_Result],
        channel_message_read_all: typing.Callable[[], T_Result],
        channel_message_send: typing.Callable[[], T_Result],
        channel_message_edit: typing.Callable[[], T_Result],
        teams_tab_read_all: typing.Callable[[], T_Result],
        teams_tab_create: typing.Callable[[], T_Result],
        teams_tab_read_write_all: typing.Callable[[], T_Result],
        teamwork_tag_read: typing.Callable[[], T_Result],
        teamwork_tag_read_write: typing.Callable[[], T_Result],
        teams_activity_send: typing.Callable[[], T_Result],
        files_read_all: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OauthScope.OFFLINE_ACCESS:
            return offline_access()
        if self is OauthScope.TEAM_READ_BASIC_ALL:
            return team_read_basic_all()
        if self is OauthScope.TEAM_CREATE:
            return team_create()
        if self is OauthScope.TEAM_SETTINGS_READ_ALL:
            return team_settings_read_all()
        if self is OauthScope.TEAM_SETTINGS_READ_WRITE_ALL:
            return team_settings_read_write_all()
        if self is OauthScope.TEAM_MEMBER_READ_ALL:
            return team_member_read_all()
        if self is OauthScope.TEAM_MEMBER_READ_WRITE_ALL:
            return team_member_read_write_all()
        if self is OauthScope.CHANNEL_READ_BASIC_ALL:
            return channel_read_basic_all()
        if self is OauthScope.CHANNEL_CREATE:
            return channel_create()
        if self is OauthScope.CHANNEL_DELETE_ALL:
            return channel_delete_all()
        if self is OauthScope.CHANNEL_SETTINGS_READ_ALL:
            return channel_settings_read_all()
        if self is OauthScope.CHANNEL_SETTINGS_READ_WRITE_ALL:
            return channel_settings_read_write_all()
        if self is OauthScope.CHANNEL_MEMBER_READ_ALL:
            return channel_member_read_all()
        if self is OauthScope.CHANNEL_MEMBER_READ_WRITE_ALL:
            return channel_member_read_write_all()
        if self is OauthScope.CHANNEL_MESSAGE_READ_ALL:
            return channel_message_read_all()
        if self is OauthScope.CHANNEL_MESSAGE_SEND:
            return channel_message_send()
        if self is OauthScope.CHANNEL_MESSAGE_EDIT:
            return channel_message_edit()
        if self is OauthScope.TEAMS_TAB_READ_ALL:
            return teams_tab_read_all()
        if self is OauthScope.TEAMS_TAB_CREATE:
            return teams_tab_create()
        if self is OauthScope.TEAMS_TAB_READ_WRITE_ALL:
            return teams_tab_read_write_all()
        if self is OauthScope.TEAMWORK_TAG_READ:
            return teamwork_tag_read()
        if self is OauthScope.TEAMWORK_TAG_READ_WRITE:
            return teamwork_tag_read_write()
        if self is OauthScope.TEAMS_ACTIVITY_SEND:
            return teams_activity_send()
        if self is OauthScope.FILES_READ_ALL:
            return files_read_all()
