

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .declaration_create_attributes import DeclarationCreateAttributes
from .declaration_create_type import DeclarationCreateType
from .id_attribute import IdAttribute


class DeclarationCreate(UniversalBaseModel):
    """
    A participant declaration.
    """

    id: IdAttribute
    type: DeclarationCreateType = pydantic.Field()
    """
    The data type.
    """

    attributes: DeclarationCreateAttributes

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
