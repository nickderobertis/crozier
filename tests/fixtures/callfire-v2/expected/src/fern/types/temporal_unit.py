

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .duration import Duration


class TemporalUnit(UniversalBaseModel):
    """
    ~
    """

    date_based: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="dateBased"), pydantic.Field(alias="dateBased", description="~")
    ] = None
    """
    ~
    """

    duration: typing.Optional[Duration] = None
    duration_estimated: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="durationEstimated"),
        pydantic.Field(alias="durationEstimated", description="~"),
    ] = None
    """
    ~
    """

    time_based: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="timeBased"), pydantic.Field(alias="timeBased", description="~")
    ] = None
    """
    ~
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
