

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EnrollmentResponseDataState(UniversalBaseModel):
    current_week: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="currentWeek"), pydantic.Field(alias="currentWeek")
    ] = None
    current_cycle_iteration: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="currentCycleIteration"),
        pydantic.Field(alias="currentCycleIteration"),
    ] = None
    current_day_index: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="currentDayIndex"), pydantic.Field(alias="currentDayIndex")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
