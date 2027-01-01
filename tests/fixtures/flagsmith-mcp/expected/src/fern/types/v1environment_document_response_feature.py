

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .type_d77enum import TypeD77Enum


class V1EnvironmentDocumentResponseFeature(UniversalBaseModel):
    """
    Represents a Flagsmith feature, defined at project level.
    """

    id: int
    name: str
    type: TypeD77Enum

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
