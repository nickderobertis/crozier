

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MissionChangeType(enum.StrEnum):
    CREATE_MISSION = "CREATE_MISSION"
    DELETE_MISSION = "DELETE_MISSION"
    ADD_CONTENT = "ADD_CONTENT"
    REMOVE_CONTENT = "REMOVE_CONTENT"
    CREATE_DATA_FEED = "CREATE_DATA_FEED"
    DELETE_DATA_FEED = "DELETE_DATA_FEED"

    def visit(
        self,
        create_mission: typing.Callable[[], T_Result],
        delete_mission: typing.Callable[[], T_Result],
        add_content: typing.Callable[[], T_Result],
        remove_content: typing.Callable[[], T_Result],
        create_data_feed: typing.Callable[[], T_Result],
        delete_data_feed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MissionChangeType.CREATE_MISSION:
            return create_mission()
        if self is MissionChangeType.DELETE_MISSION:
            return delete_mission()
        if self is MissionChangeType.ADD_CONTENT:
            return add_content()
        if self is MissionChangeType.REMOVE_CONTENT:
            return remove_content()
        if self is MissionChangeType.CREATE_DATA_FEED:
            return create_data_feed()
        if self is MissionChangeType.DELETE_DATA_FEED:
            return delete_data_feed()
