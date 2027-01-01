

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PlanRequest(UniversalBaseModel):
    id: str
    session_id: typing_extensions.Annotated[str, FieldMetadata(alias="sessionID"), pydantic.Field(alias="sessionID")]
    call_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="callID"),
        pydantic.Field(alias="callID", description="The tool_use_id of the ExitPlanMode call"),
    ]
    """
    The tool_use_id of the ExitPlanMode call
    """

    plan: str = pydantic.Field()
    """
    The plan content for approval
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
