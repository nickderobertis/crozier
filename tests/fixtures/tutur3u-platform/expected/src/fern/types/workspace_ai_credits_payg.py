

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WorkspaceAiCreditsPayg(UniversalBaseModel):
    total_granted: typing_extensions.Annotated[
        float, FieldMetadata(alias="totalGranted"), pydantic.Field(alias="totalGranted")
    ]
    total_used: typing_extensions.Annotated[float, FieldMetadata(alias="totalUsed"), pydantic.Field(alias="totalUsed")]
    remaining: float
    next_expiry: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="nextExpiry"), pydantic.Field(alias="nextExpiry")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
