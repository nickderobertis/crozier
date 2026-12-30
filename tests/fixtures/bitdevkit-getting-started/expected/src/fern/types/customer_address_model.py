

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CustomerAddressModel(UniversalBaseModel):
    """
    Data transfer object (DTO) representing a customer address.
    Used by the application and presentation layers to expose address details to clients.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Gets or sets the unique identifier of the address.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Gets or sets the optional name or label for this address.
    """

    line1: typing.Optional[str] = pydantic.Field(default=None)
    """
    Gets or sets the first line of the address (street, number, etc.).
    """

    line2: typing.Optional[str] = pydantic.Field(default=None)
    """
    Gets or sets the optional second line of the address (apartment, suite, etc.).
    """

    postal_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="postalCode"),
        pydantic.Field(alias="postalCode", description="Gets or sets the optional postal code."),
    ] = None
    """
    Gets or sets the optional postal code.
    """

    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    Gets or sets the city name.
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    Gets or sets the country name.
    """

    is_primary: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPrimary"),
        pydantic.Field(
            alias="isPrimary", description="Gets or sets a value indicating whether this is the primary address."
        ),
    ] = None
    """
    Gets or sets a value indicating whether this is the primary address.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
