

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EnrollmentResponseDataProgram(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    slug: typing.Optional[str] = None
    description: typing.Optional[str] = None
    cycle_length_weeks: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="cycleLengthWeeks"), pydantic.Field(alias="cycleLengthWeeks")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
