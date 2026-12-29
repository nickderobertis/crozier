

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GeneratedSet(UniversalBaseModel):
    set_number: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="setNumber"), pydantic.Field(alias="setNumber")
    ] = None
    weight: typing.Optional[float] = None
    target_reps: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="targetReps"), pydantic.Field(alias="targetReps")
    ] = None
    is_work_set: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isWorkSet"), pydantic.Field(alias="isWorkSet")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
