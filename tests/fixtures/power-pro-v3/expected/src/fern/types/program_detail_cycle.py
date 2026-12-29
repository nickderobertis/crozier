

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .program_detail_cycle_weeks_item import ProgramDetailCycleWeeksItem


class ProgramDetailCycle(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    length_weeks: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lengthWeeks"), pydantic.Field(alias="lengthWeeks")
    ] = None
    weeks: typing.Optional[typing.List[ProgramDetailCycleWeeksItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
