

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .visit_counts import VisitCounts


class AppVisitsTotals(UniversalBaseModel):
    last30days: typing_extensions.Annotated[
        VisitCounts, FieldMetadata(alias="last_30_days"), pydantic.Field(alias="last_30_days")
    ]
    last7days: typing_extensions.Annotated[
        VisitCounts, FieldMetadata(alias="last_7_days"), pydantic.Field(alias="last_7_days")
    ]
    today: VisitCounts

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
