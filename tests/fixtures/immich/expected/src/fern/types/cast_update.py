

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CastUpdate(UniversalBaseModel):
    g_cast_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="gCastEnabled"),
        pydantic.Field(alias="gCastEnabled", description="Whether Google Cast is enabled"),
    ] = None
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
