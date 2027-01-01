

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sale_attributes import SaleAttributes


class Sale(UniversalBaseModel):
    """
    An object represents product sale
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Sale identifier
    """

    type: str = pydantic.Field()
    """
    Resource type
    """

    attributes: SaleAttributes

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
