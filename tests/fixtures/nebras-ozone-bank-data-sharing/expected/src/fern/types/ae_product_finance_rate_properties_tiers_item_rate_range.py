

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AeProductFinanceRatePropertiesTiersItemRateRange(UniversalBaseModel):
    """
    Required when `Unit` is set to `Rate`. Defines the minimum and maximum interest rate or profit rate range that a customer may be eligibility for, depending on factors such as their credit score, income, etc.
    """

    minimum_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="MinimumRate"),
        pydantic.Field(alias="MinimumRate", description="Minimum rate range"),
    ] = None
    """
    Minimum rate range
    """

    maximum_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="MaximumRate"),
        pydantic.Field(alias="MaximumRate", description="Maximum rate range"),
    ] = None
    """
    Maximum rate range
    """

    additional_information: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="AdditionalInformation"),
        pydantic.Field(alias="AdditionalInformation", description="Additional information on rate range"),
    ] = None
    """
    Additional information on rate range
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
