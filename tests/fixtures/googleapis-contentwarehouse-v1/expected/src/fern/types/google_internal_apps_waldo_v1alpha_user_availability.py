

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_internal_apps_waldo_v1alpha_time_range import GoogleInternalAppsWaldoV1AlphaTimeRange
from .google_internal_apps_waldo_v1alpha_user_context import GoogleInternalAppsWaldoV1AlphaUserContext
from .google_internal_apps_waldo_v1alpha_user_status import GoogleInternalAppsWaldoV1AlphaUserStatus


class GoogleInternalAppsWaldoV1AlphaUserAvailability(UniversalBaseModel):
    """
    A single availability range. The displayed status should be the same during the entire time range.
    """

    contexts: typing.Optional[GoogleInternalAppsWaldoV1AlphaUserContext] = pydantic.Field(default=None)
    """
    The contexts contain additional information about the current user's availability or its upcoming changes. The client doesn't need to extract certain bits to visualize the status or apply custom logic based on the content of this field: the status field should contain everything needed for the correct visualization.
    """

    status: typing.Optional[GoogleInternalAppsWaldoV1AlphaUserStatus] = pydantic.Field(default=None)
    """
    The user status during the time range.
    """

    time_range: typing_extensions.Annotated[
        typing.Optional[GoogleInternalAppsWaldoV1AlphaTimeRange],
        FieldMetadata(alias="timeRange"),
        pydantic.Field(alias="timeRange", description="The time range when this availability should be displayed."),
    ] = None
    """
    The time range when this availability should be displayed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
