

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_recurrence import AssistantApiRecurrence


class QualityActionsReminderRecurrenceInfo(UniversalBaseModel):
    """
    Recurrence rule for specifying time-based repeating reminders.
    """

    client_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clientId"),
        pydantic.Field(alias="clientId", description="OPTIONAL. Client-assigned-id for the recurring reminder"),
    ] = None
    """
    OPTIONAL. Client-assigned-id for the recurring reminder
    """

    recurrence: typing.Optional[AssistantApiRecurrence] = pydantic.Field(default=None)
    """
    The recurrence pattern.
    """

    recurrence_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="recurrenceId"),
        pydantic.Field(alias="recurrenceId", description="An id which uniquely identifies a recurrence series. "),
    ] = None
    """
    An id which uniquely identifies a recurrence series. 
    """

    server_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serverId"),
        pydantic.Field(alias="serverId", description="REQUIRED. Server-assigned-id for the recurring reminder"),
    ] = None
    """
    REQUIRED. Server-assigned-id for the recurring reminder
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
