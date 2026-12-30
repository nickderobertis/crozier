

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiCoreTypesGovernedRingtoneTaskMetadataRoutineAlarmMetadata(UniversalBaseModel):
    routine_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="routineId"),
        pydantic.Field(
            alias="routineId",
            description="The unique id for each routine. When the alrm is dismissed, it will trigger the routine of the routine alarm's creator if feasible.",
        ),
    ] = None
    """
    The unique id for each routine. When the alrm is dismissed, it will trigger the routine of the routine alarm's creator if feasible.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
