

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .declaration_attributes import DeclarationAttributes
from .declaration_type import DeclarationType
from .id_attribute import IdAttribute


class Declaration(UniversalBaseModel):
    """
    A participant declaration.
    """

    id: IdAttribute
    type: DeclarationType = pydantic.Field()
    """
    The data type.
    """

    attributes: DeclarationAttributes

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
