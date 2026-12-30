

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantLogsReminderLog(UniversalBaseModel):
    """
    Annotate a single reminder instance.
    """

    created_seconds_ago: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createdSecondsAgo"),
        pydantic.Field(
            alias="createdSecondsAgo",
            description="The reminder is created N seconds ago. This helps tracking how the user issues follow-up actions after reminder is created. For example, whether the user likes to issues another [show reminders] query right after reminder is created?",
        ),
    ] = None
    """
    The reminder is created N seconds ago. This helps tracking how the user issues follow-up actions after reminder is created. For example, whether the user likes to issues another [show reminders] query right after reminder is created?
    """

    retrieved_ranking_class: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="retrievedRankingClass"),
        pydantic.Field(
            alias="retrievedRankingClass",
            description="If the reminder is retrieved by a ranking class (see go/opa-reminders-ranker), this will be populated with the class info. Refer to assistant.productivity.ReminderRankingClass.RankingType. Since that proto is in proto2 format, we can only wire by int type.",
        ),
    ] = None
    """
    If the reminder is retrieved by a ranking class (see go/opa-reminders-ranker), this will be populated with the class info. Refer to assistant.productivity.ReminderRankingClass.RankingType. Since that proto is in proto2 format, we can only wire by int type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
