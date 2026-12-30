

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LegalDate(UniversalBaseModel):
    day: typing_extensions.Annotated[typing.Optional[int], FieldMetadata(alias="Day"), pydantic.Field(alias="Day")] = (
        None
    )
    month: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Month"), pydantic.Field(alias="Month")
    ] = None
    year: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Year"), pydantic.Field(alias="Year")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
