

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tracking_info_carrier_name import TrackingInfoCarrierName


class TrackingInfo(UniversalBaseModel):
    """
    The tracking information.
    """

    carrier_name: TrackingInfoCarrierName = pydantic.Field()
    """
    The name of the shipment carrier for the transaction for this dispute.
    """

    carrier_name_other: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of carrier in free-form text for unavailable carriers. This field is mandatory when <code>carrier_name</code> is <code>OTHER</code>.
    """

    tracking_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL to track the dispute-related transaction shipment.
    """

    tracking_number: str = pydantic.Field()
    """
    The number to track the dispute-related transaction shipment.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
