

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_internal_apps_waldo_v1alpha_time_range import GoogleInternalAppsWaldoV1AlphaTimeRange


class GoogleInternalAppsWaldoV1AlphaUpcomingOooContext(UniversalBaseModel):
    """
    The context indicating the user's upcoming Out of Office event.
    """

    time_range: typing_extensions.Annotated[
        typing.Optional[GoogleInternalAppsWaldoV1AlphaTimeRange],
        FieldMetadata(alias="timeRange"),
        pydantic.Field(
            alias="timeRange",
            description="The future period of absence. The start of this timerange is the start of the future Out of Office event. The end of this timerange represents the come back time of the user from that future OOO event. Note that the come back time might be different (greater) than the end of the corresponding future OOO event due to other non-working user status intervals that it may be followed by.",
        ),
    ] = None
    """
    The future period of absence. The start of this timerange is the start of the future Out of Office event. The end of this timerange represents the come back time of the user from that future OOO event. Note that the come back time might be different (greater) than the end of the corresponding future OOO event due to other non-working user status intervals that it may be followed by.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
