

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CompanionMetricsWatchers(UniversalBaseModel):
    active: int
    events_total: typing_extensions.Annotated[
        int, FieldMetadata(alias="eventsTotal"), pydantic.Field(alias="eventsTotal")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
