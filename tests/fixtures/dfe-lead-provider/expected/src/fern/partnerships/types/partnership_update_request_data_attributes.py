

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PartnershipUpdateRequestDataAttributes(UniversalBaseModel):
    """
    A partnership update request attributes
    """

    delivery_partner_id: str = pydantic.Field()
    """
    The unique ID of the delivery partner you will work with for this school partnership
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
