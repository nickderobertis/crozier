

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TelescopeCapabilities(UniversalBaseModel):
    mid: typing_extensions.Annotated[str, FieldMetadata(alias="Mid"), pydantic.Field(alias="Mid")]
    low: typing_extensions.Annotated[str, FieldMetadata(alias="Low"), pydantic.Field(alias="Low")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
