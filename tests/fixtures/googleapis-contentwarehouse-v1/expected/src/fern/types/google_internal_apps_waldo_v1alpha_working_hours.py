

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_internal_apps_waldo_v1alpha_availability_period import GoogleInternalAppsWaldoV1AlphaAvailabilityPeriod


class GoogleInternalAppsWaldoV1AlphaWorkingHours(UniversalBaseModel):
    """
    Information about the user's working hours.
    """

    available_time: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleInternalAppsWaldoV1AlphaAvailabilityPeriod]],
        FieldMetadata(alias="availableTime"),
        pydantic.Field(
            alias="availableTime",
            description="A list of availability periods representing the user's working hours as configured in calendar.",
        ),
    ] = None
    """
    A list of availability periods representing the user's working hours as configured in calendar.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
