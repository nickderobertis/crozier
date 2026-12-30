

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_internal_apps_waldo_v1alpha_local_time_context import GoogleInternalAppsWaldoV1AlphaLocalTimeContext
from .google_internal_apps_waldo_v1alpha_upcoming_commitment_context import (
    GoogleInternalAppsWaldoV1AlphaUpcomingCommitmentContext,
)
from .google_internal_apps_waldo_v1alpha_upcoming_ooo_context import GoogleInternalAppsWaldoV1AlphaUpcomingOooContext
from .google_internal_apps_waldo_v1alpha_working_elsewhere_context import (
    GoogleInternalAppsWaldoV1AlphaWorkingElsewhereContext,
)


class GoogleInternalAppsWaldoV1AlphaUserContext(UniversalBaseModel):
    """
    Additional context about the user's current and/or future availability to give a better understanding of the status ("Working from Zurich").
    """

    local_time: typing_extensions.Annotated[
        typing.Optional[GoogleInternalAppsWaldoV1AlphaLocalTimeContext],
        FieldMetadata(alias="localTime"),
        pydantic.Field(
            alias="localTime",
            description="Helps to determine the user's local time by providing their current time zone.",
        ),
    ] = None
    """
    Helps to determine the user's local time by providing their current time zone.
    """

    upcoming_commitment_context: typing_extensions.Annotated[
        typing.Optional[GoogleInternalAppsWaldoV1AlphaUpcomingCommitmentContext],
        FieldMetadata(alias="upcomingCommitmentContext"),
        pydantic.Field(alias="upcomingCommitmentContext", description="Information about upcoming events."),
    ] = None
    """
    Information about upcoming events.
    """

    upcoming_ooo: typing_extensions.Annotated[
        typing.Optional[GoogleInternalAppsWaldoV1AlphaUpcomingOooContext],
        FieldMetadata(alias="upcomingOoo"),
        pydantic.Field(alias="upcomingOoo", description="Set if user has upcoming OOO."),
    ] = None
    """
    Set if user has upcoming OOO.
    """

    working_elsewhere: typing_extensions.Annotated[
        typing.Optional[GoogleInternalAppsWaldoV1AlphaWorkingElsewhereContext],
        FieldMetadata(alias="workingElsewhere"),
        pydantic.Field(
            alias="workingElsewhere",
            description="Set if the user has a working location. Not just elsewhere (legacy name).",
        ),
    ] = None
    """
    Set if the user has a working location. Not just elsewhere (legacy name).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
