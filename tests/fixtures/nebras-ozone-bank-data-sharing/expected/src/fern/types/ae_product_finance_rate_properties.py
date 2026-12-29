

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_product_conditions import AeProductConditions
from .ae_product_finance_rate_properties_additional_information_item import (
    AeProductFinanceRatePropertiesAdditionalInformationItem,
)
from .ae_product_finance_rate_properties_annual_percentage_rate import (
    AeProductFinanceRatePropertiesAnnualPercentageRate,
)
from .ae_product_finance_rate_properties_tiers_item import AeProductFinanceRatePropertiesTiersItem


class AeProductFinanceRateProperties(UniversalBaseModel):
    """
    Details of the annual percentage rate
    """

    annual_percentage_rate: typing_extensions.Annotated[
        typing.Optional[AeProductFinanceRatePropertiesAnnualPercentageRate],
        FieldMetadata(alias="AnnualPercentageRate"),
        pydantic.Field(alias="AnnualPercentageRate", description="The annual percentage rate for the product."),
    ] = None
    """
    The annual percentage rate for the product.
    """

    tiers: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductFinanceRatePropertiesTiersItem]],
        FieldMetadata(alias="Tiers"),
        pydantic.Field(alias="Tiers", description="The tiers of the finance profit rate product."),
    ] = None
    """
    The tiers of the finance profit rate product.
    """

    conditions: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductConditions]],
        FieldMetadata(alias="Conditions"),
        pydantic.Field(alias="Conditions", description="A set of conditions under which the finance rate applies."),
    ] = None
    """
    A set of conditions under which the finance rate applies.
    """

    notes: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Notes"),
        pydantic.Field(alias="Notes", description="Additional notes or clarifications about the rate structure/charge"),
    ] = None
    """
    Additional notes or clarifications about the rate structure/charge
    """

    additional_information: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductFinanceRatePropertiesAdditionalInformationItem]],
        FieldMetadata(alias="AdditionalInformation"),
        pydantic.Field(
            alias="AdditionalInformation", description="The additional information of the finance profit rate product."
        ),
    ] = None
    """
    The additional information of the finance profit rate product.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
