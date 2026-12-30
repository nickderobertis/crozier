

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UninviteFromMissionRequestType(enum.StrEnum):
    CLIENT_UID = "clientUid"
    CALLSIGN = "callsign"
    USER_NAME = "userName"
    GROUP = "group"
    TEAM = "team"

    def visit(
        self,
        client_uid: typing.Callable[[], T_Result],
        callsign: typing.Callable[[], T_Result],
        user_name: typing.Callable[[], T_Result],
        group: typing.Callable[[], T_Result],
        team: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UninviteFromMissionRequestType.CLIENT_UID:
            return client_uid()
        if self is UninviteFromMissionRequestType.CALLSIGN:
            return callsign()
        if self is UninviteFromMissionRequestType.USER_NAME:
            return user_name()
        if self is UninviteFromMissionRequestType.GROUP:
            return group()
        if self is UninviteFromMissionRequestType.TEAM:
            return team()
