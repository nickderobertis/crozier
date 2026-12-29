

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AeProductFinanceRatePropertiesAnnualPercentageRate(UniversalBaseModel):
    """
    The annual percentage rate for the product.
    """

    starting_from: typing_extensions.Annotated[
        typing.Optional[typing.Any],
        FieldMetadata(alias="StartingFrom"),
        pydantic.Field(alias="StartingFrom", description="The starting annual percentage rate."),
    ] = None
    """
    The starting annual percentage rate.
    """

    up_to: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="UpTo"),
        pydantic.Field(alias="UpTo", description="The maximum annual percentage rate."),
    ] = None
    """
    The maximum annual percentage rate.
    """

    additional_information: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="AdditionalInformation"),
        pydantic.Field(
            alias="AdditionalInformation",
            description="Additional notes or clarifications about the annual percentage rate.",
        ),
    ] = None
    """
    Additional notes or clarifications about the annual percentage rate.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
