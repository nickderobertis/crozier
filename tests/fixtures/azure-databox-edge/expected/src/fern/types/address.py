

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Address(UniversalBaseModel):
    """
    The shipping address of the customer.
    """

    address_line1: typing_extensions.Annotated[
        str, FieldMetadata(alias="addressLine1"), pydantic.Field(alias="addressLine1", description="The address line1.")
    ]
    """
    The address line1.
    """

    address_line2: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="addressLine2"),
        pydantic.Field(alias="addressLine2", description="The address line2."),
    ] = None
    """
    The address line2.
    """

    address_line3: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="addressLine3"),
        pydantic.Field(alias="addressLine3", description="The address line3."),
    ] = None
    """
    The address line3.
    """

    city: str = pydantic.Field()
    """
    The city name.
    """

    country: str = pydantic.Field()
    """
    The country name.
    """

    postal_code: typing_extensions.Annotated[
        str, FieldMetadata(alias="postalCode"), pydantic.Field(alias="postalCode", description="The postal code.")
    ]
    """
    The postal code.
    """

    state: str = pydantic.Field()
    """
    The state name.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
