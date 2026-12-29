

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .beneficial_owners import BeneficialOwners
from .business import Business
from .currency_range import CurrencyRange


class BusinessEntity(Business):
    beneficial_owners: typing.Optional[BeneficialOwners] = pydantic.Field(default=None)
    """
    List of beneficial owners part of the entity. They can be either a Person or a business entity.
    """

    annual_sales_volume_range: typing.Optional[CurrencyRange] = pydantic.Field(default=None)
    """
    The range for the total annual sales volume of the business.
    """

    average_monthly_volume_range: typing.Optional[CurrencyRange] = pydantic.Field(default=None)
    """
    The range for the average monthly volume of the business.
    """

    purpose_code: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    The account's purpose code.
    """

    business_description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The business goals description. For example, a mission statement.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
