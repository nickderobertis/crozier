

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PartnershipCreateRequestDataAttributes(UniversalBaseModel):
    """
    A partnership request attributes
    """

    cohort: str = pydantic.Field()
    """
    The cohort for which you are reporting the partnership
    """

    school_id: str = pydantic.Field()
    """
    The Unique ID of the school you are partnering with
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
