

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodocSymbolSymbolVariant(UniversalBaseModel):
    code: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Code"), pydantic.Field(alias="Code")
    ] = None
    confidence: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="Confidence"), pydantic.Field(alias="Confidence")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
