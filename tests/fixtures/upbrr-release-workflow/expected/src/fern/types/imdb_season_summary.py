

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ImdbSeasonSummary(UniversalBaseModel):
    season: typing_extensions.Annotated[int, FieldMetadata(alias="Season"), pydantic.Field(alias="Season")]
    year: typing_extensions.Annotated[int, FieldMetadata(alias="Year"), pydantic.Field(alias="Year")]
    year_range: typing_extensions.Annotated[str, FieldMetadata(alias="YearRange"), pydantic.Field(alias="YearRange")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
