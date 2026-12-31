

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .workflow_goal import WorkflowGoal


class GoalAvailability(UniversalBaseModel):
    available: bool
    goal: WorkflowGoal
    reason: typing.Optional[str] = None
    reason_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="reasonCode"), pydantic.Field(alias="reasonCode")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
