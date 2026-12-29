

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BusinessIndustry(UniversalBaseModel):
    """
    The category, subcategory and MCC code of the business.
    """

    category: str = pydantic.Field()
    """
    The customer's business category code. PayPal uses industry standard seller category codes.
    """

    mcc_code: str = pydantic.Field()
    """
    The customer's business seller category code. PayPal uses industry standard seller category codes.
    """

    subcategory: str = pydantic.Field()
    """
    The customer's business subcategory code. PayPal uses industry standard seller subcategory codes.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
