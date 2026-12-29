

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FixedSetScheme(UniversalBaseModel):
    sets: typing.Optional[int] = None
    reps: typing.Optional[int] = None
    is_amrap: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isAmrap"), pydantic.Field(alias="isAmrap")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
