

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CustomerIdentifier(UniversalBaseModel):
    """
    Provides the unique identifier and name for a given customer at the LFI
    """

    id: str = pydantic.Field()
    """
    Identifier within the LFI for the customer.
    """

    customer_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="customerName"),
        pydantic.Field(alias="customerName", description="Name of the customer."),
    ]
    """
    Name of the customer.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
