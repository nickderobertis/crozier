

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_product_charges_item_type import AeProductChargesItemType
from .ae_product_conditions import AeProductConditions
from .ae_product_financial_calculation_measure import AeProductFinancialCalculationMeasure


class AeProductChargesItem(UniversalBaseModel):
    """
    Properties of the charges applied
    """

    type: typing_extensions.Annotated[
        typing.Optional[AeProductChargesItemType],
        FieldMetadata(alias="Type"),
        pydantic.Field(alias="Type", description="Type of charge."),
    ] = None
    """
    Type of charge.
    """

    name: typing_extensions.Annotated[
        str, FieldMetadata(alias="Name"), pydantic.Field(alias="Name", description="Name of the charge")
    ]
    """
    Name of the charge
    """

    description: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="Description"),
        pydantic.Field(alias="Description", description="Description of the fee, including purpose and applicability"),
    ]
    """
    Description of the fee, including purpose and applicability
    """

    charge: typing_extensions.Annotated[
        typing.List[AeProductFinancialCalculationMeasure],
        FieldMetadata(alias="Charge"),
        pydantic.Field(
            alias="Charge", description="Array of charge components including amount, currency, and applicable rate"
        ),
    ]
    """
    Array of charge components including amount, currency, and applicable rate
    """

    conditions: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductConditions]],
        FieldMetadata(alias="Conditions"),
        pydantic.Field(alias="Conditions", description="Array of conditions that trigger the fee"),
    ] = None
    """
    Array of conditions that trigger the fee
    """

    justification: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Justification"),
        pydantic.Field(
            alias="Justification", description="Reasoning or business logic behind the imposition of the fee"
        ),
    ] = None
    """
    Reasoning or business logic behind the imposition of the fee
    """

    frequency: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Frequency"),
        pydantic.Field(
            alias="Frequency",
            description="Frequency or trigger logic for the reward or fee, such as monthly if balance < 1000, or periodic  Hibah distribution",
        ),
    ] = None
    """
    Frequency or trigger logic for the reward or fee, such as monthly if balance < 1000, or periodic  Hibah distribution
    """

    donated_to_charity: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="DonatedToCharity"),
        pydantic.Field(
            alias="DonatedToCharity",
            description="Confirmation if the charge will be donated to charity when the product is Sharia compliant",
        ),
    ] = None
    """
    Confirmation if the charge will be donated to charity when the product is Sharia compliant
    """

    notes: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Notes"),
        pydantic.Field(alias="Notes", description="Additional notes or clarifications about the rate structure"),
    ] = None
    """
    Additional notes or clarifications about the rate structure
    """

    supplementary_information: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="SupplementaryInformation"),
        pydantic.Field(
            alias="SupplementaryInformation",
            description="Optional object for supplementary metadata, such as Sharia compliance notes or reward history",
        ),
    ] = None
    """
    Optional object for supplementary metadata, such as Sharia compliance notes or reward history
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
