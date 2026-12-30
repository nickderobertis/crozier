

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .id_attribute import IdAttribute
from .partnership_attributes import PartnershipAttributes
from .partnership_type import PartnershipType


class Partnership(UniversalBaseModel):
    """
    A partnership.
    """

    id: IdAttribute
    type: PartnershipType = pydantic.Field()
    """
    The data type.
    """

    attributes: PartnershipAttributes

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
