

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .purpose import Purpose


class ManagedDidKeyTemplate(UniversalBaseModel):
    """
    key-pair template to add to DID document.
    """

    id: str = pydantic.Field()
    """
    Identifier of a verification material in the DID Document
    """

    purpose: Purpose

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
