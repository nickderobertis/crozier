

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .address_dto_address_categories_item import AddressDtoAddressCategoriesItem
from .coordinates_dto import CoordinatesDto


class AddressDto(UniversalBaseModel):
    """
    Address model
    """

    address_categories: typing_extensions.Annotated[
        typing.List[AddressDtoAddressCategoriesItem],
        FieldMetadata(alias="addressCategories"),
        pydantic.Field(
            alias="addressCategories",
            description="An address can have one or more address categories. For example, it can be the same address that is to be used for mail and invoices.",
        ),
    ]
    """
    An address can have one or more address categories. For example, it can be the same address that is to be used for mail and invoices.
    """

    street: typing.Optional[str] = None
    house_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="houseNumber"), pydantic.Field(alias="houseNumber")
    ] = None
    postal_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="postalCode"), pydantic.Field(alias="postalCode")
    ] = None
    city: typing.Optional[str] = None
    country: typing.Optional[str] = None
    care_of: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="careOf"), pydantic.Field(alias="careOf", description="c/o")
    ] = None
    """
    c/o
    """

    attention: typing.Optional[str] = None
    property_designation: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="propertyDesignation"), pydantic.Field(alias="propertyDesignation")
    ] = None
    appartment_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="appartmentNumber"), pydantic.Field(alias="appartmentNumber")
    ] = None
    location: typing.Optional[CoordinatesDto] = pydantic.Field(default=None)
    """
    The address coordinates
    """

    is_zoning_plan_area: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isZoningPlanArea"),
        pydantic.Field(alias="isZoningPlanArea", description="Is the address in zoning plan area?"),
    ] = None
    """
    Is the address in zoning plan area?
    """

    invoice_marking: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="invoiceMarking"),
        pydantic.Field(alias="invoiceMarking", description="Only in combination with addressCategory: INVOICE_ADDRESS"),
    ] = None
    """
    Only in combination with addressCategory: INVOICE_ADDRESS
    """

    extra_parameters: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]],
        FieldMetadata(alias="extraParameters"),
        pydantic.Field(alias="extraParameters", description="Extra parameters for the address."),
    ] = None
    """
    Extra parameters for the address.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
