

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SafesearchImageOffensiveAnnotation(UniversalBaseModel):
    hateful_derogatory_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="hatefulDerogatoryScore"),
        pydantic.Field(alias="hatefulDerogatoryScore"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
