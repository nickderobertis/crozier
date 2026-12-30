

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GeoOndemandAssistantSupportedActions(UniversalBaseModel):
    """
    Actions supported by Madden for a local entity.
    """

    allows_guest_checkout: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowsGuestCheckout"),
        pydantic.Field(
            alias="allowsGuestCheckout", description="Whether this local entity allows guest checkout for reservations."
        ),
    ] = None
    """
    Whether this local entity allows guest checkout for reservations.
    """

    is_asynchronous_restaurant_reservation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isAsynchronousRestaurantReservation"),
        pydantic.Field(
            alias="isAsynchronousRestaurantReservation",
            description="Whether or not this local entity supports asynchronous restaurant reservations, through the above restaurant_reservation_url.",
        ),
    ] = None
    """
    Whether or not this local entity supports asynchronous restaurant reservations, through the above restaurant_reservation_url.
    """

    restaurant_reservation_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="restaurantReservationUrl"),
        pydantic.Field(
            alias="restaurantReservationUrl",
            description="URL for the Madden restaurant reservation flow, e.g. for display in a WebView. Not populated if restaurant reservations are not supported for the local entity.",
        ),
    ] = None
    """
    URL for the Madden restaurant reservation flow, e.g. for display in a WebView. Not populated if restaurant reservations are not supported for the local entity.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
