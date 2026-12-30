

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CastResponse(UniversalBaseModel):
    g_cast_enabled: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="gCastEnabled"),
        pydantic.Field(alias="gCastEnabled", description="Whether Google Cast is enabled"),
    ]
    """
    Whether Google Cast is enabled
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
