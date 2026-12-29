

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_product_finance_rate_properties_additional_information_item_type import (
    AeProductFinanceRatePropertiesAdditionalInformationItemType,
)


class AeProductFinanceRatePropertiesAdditionalInformationItem(UniversalBaseModel):
    type: typing_extensions.Annotated[
        typing.Optional[AeProductFinanceRatePropertiesAdditionalInformationItemType],
        FieldMetadata(alias="Type"),
        pydantic.Field(alias="Type", description="The type of additional information."),
    ] = None
    """
    The type of additional information.
    """

    description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Description"),
        pydantic.Field(alias="Description", description="The description of the additional information."),
    ] = None
    """
    The description of the additional information.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
