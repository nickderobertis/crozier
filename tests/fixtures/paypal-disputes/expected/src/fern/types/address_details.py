

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AddressDetails(UniversalBaseModel):
    """
    The non-portable additional address details that are sometimes needed for compliance, risk, or other scenarios where fine-grain address information might be needed. Not portable with common third party and open source. Redundant with core fields.<br/>For example, `address_portable.address_line_1` is usually a combination of `address_details.street_number`, `street_name`, and `street_type`.
    """

    street_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    The street number.
    """

    street_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The street name. Just `Drury` in `Drury Lane`.
    """

    street_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The street type. For example, avenue, boulevard, road, or expressway.
    """

    delivery_service: typing.Optional[str] = pydantic.Field(default=None)
    """
    The delivery service. Post office box, bag number, or post office name.
    """

    building_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A named locations that represents the premise. Usually a building name or number or collection of buildings with a common name or number. For example, <code>Craven House</code>.
    """

    sub_building: typing.Optional[str] = pydantic.Field(default=None)
    """
    The first-order entity below a named building or location that represents the sub-premises. Usually a single building within a collection of buildings with a common name. Can be a flat, story, floor, room, or apartment.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
