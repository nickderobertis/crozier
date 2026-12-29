

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .address_details import AddressDetails
from .country_code import CountryCode


class AddressPortable(UniversalBaseModel):
    """
    The portable international postal address. Maps to [AddressValidationMetadata](https://github.com/googlei18n/libaddressinput/wiki/AddressValidationMetadata) and HTML 5.1 [Autofilling form controls: the autocomplete attribute](https://www.w3.org/TR/html51/sec-forms.html#autofilling-form-controls-the-autocomplete-attribute).
    """

    address_line1: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="address_line_1"),
        pydantic.Field(
            alias="address_line_1",
            description="The first line of the address. For example, number or street. For example, `173 Drury Lane`. Required for data entry and compliance and risk checks. Must contain the full address.",
        ),
    ] = None
    """
    The first line of the address. For example, number or street. For example, `173 Drury Lane`. Required for data entry and compliance and risk checks. Must contain the full address.
    """

    address_line2: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="address_line_2"),
        pydantic.Field(
            alias="address_line_2",
            description="The second line of the address. For example, suite or apartment number.",
        ),
    ] = None
    """
    The second line of the address. For example, suite or apartment number.
    """

    address_line3: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="address_line_3"),
        pydantic.Field(
            alias="address_line_3",
            description="The third line of the address, if needed. For example, a street complement for Brazil, direction text, such as `next to Walmart`, or a landmark in an Indian address.",
        ),
    ] = None
    """
    The third line of the address, if needed. For example, a street complement for Brazil, direction text, such as `next to Walmart`, or a landmark in an Indian address.
    """

    admin_area4: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="admin_area_4"),
        pydantic.Field(
            alias="admin_area_4",
            description="The neighborhood, ward, or district. Smaller than `admin_area_level_3` or `sub_locality`. Value is:<ul><li>The postal sorting code for Guernsey and many French territories, such as French Guiana.</li><li>The fine-grained administrative levels in China.</li></ul>",
        ),
    ] = None
    """
    The neighborhood, ward, or district. Smaller than `admin_area_level_3` or `sub_locality`. Value is:<ul><li>The postal sorting code for Guernsey and many French territories, such as French Guiana.</li><li>The fine-grained administrative levels in China.</li></ul>
    """

    admin_area3: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="admin_area_3"),
        pydantic.Field(
            alias="admin_area_3",
            description="A sub-locality, suburb, neighborhood, or district. Smaller than `admin_area_level_2`. Value is:<ul><li>Brazil. Suburb, bairro, or neighborhood.</li><li>India. Sub-locality or district. Street name information is not always available but a sub-locality or district can be a very small area.</li></ul>",
        ),
    ] = None
    """
    A sub-locality, suburb, neighborhood, or district. Smaller than `admin_area_level_2`. Value is:<ul><li>Brazil. Suburb, bairro, or neighborhood.</li><li>India. Sub-locality or district. Street name information is not always available but a sub-locality or district can be a very small area.</li></ul>
    """

    admin_area2: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="admin_area_2"),
        pydantic.Field(
            alias="admin_area_2", description="A city, town, or village. Smaller than `admin_area_level_1`."
        ),
    ] = None
    """
    A city, town, or village. Smaller than `admin_area_level_1`.
    """

    admin_area1: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="admin_area_1"),
        pydantic.Field(
            alias="admin_area_1",
            description="The highest level sub-division in a country, which is usually a province, state, or ISO-3166-2 subdivision. Format for postal delivery. For example, `CA` and not `California`. Value, by country, is:<ul><li>UK. A county.</li><li>US. A state.</li><li>Canada. A province.</li><li>Japan. A prefecture.</li><li>Switzerland. A kanton.</li></ul>",
        ),
    ] = None
    """
    The highest level sub-division in a country, which is usually a province, state, or ISO-3166-2 subdivision. Format for postal delivery. For example, `CA` and not `California`. Value, by country, is:<ul><li>UK. A county.</li><li>US. A state.</li><li>Canada. A province.</li><li>Japan. A prefecture.</li><li>Switzerland. A kanton.</li></ul>
    """

    postal_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The postal code, which is the zip code or equivalent. Typically required for countries with a postal code or an equivalent. See [postal code](https://en.wikipedia.org/wiki/Postal_code).
    """

    country_code: CountryCode
    address_details: typing.Optional[AddressDetails] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
