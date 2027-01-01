

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WorkspaceAiCreditsIncluded(UniversalBaseModel):
    total_allocated: typing_extensions.Annotated[
        float, FieldMetadata(alias="totalAllocated"), pydantic.Field(alias="totalAllocated")
    ]
    total_used: typing_extensions.Annotated[float, FieldMetadata(alias="totalUsed"), pydantic.Field(alias="totalUsed")]
    bonus_credits: typing_extensions.Annotated[
        float, FieldMetadata(alias="bonusCredits"), pydantic.Field(alias="bonusCredits")
    ]
    remaining: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
