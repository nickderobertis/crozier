

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_internal_apps_waldo_v1alpha_user_status import GoogleInternalAppsWaldoV1AlphaUserStatus


class GoogleInternalAppsWaldoV1AlphaUpcomingCommitmentContext(UniversalBaseModel):
    next_commitment_status: typing_extensions.Annotated[
        typing.Optional[GoogleInternalAppsWaldoV1AlphaUserStatus],
        FieldMetadata(alias="nextCommitmentStatus"),
        pydantic.Field(alias="nextCommitmentStatus", description="The status of the commitment above."),
    ] = None
    """
    The status of the commitment above.
    """

    next_commitment_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextCommitmentTime"),
        pydantic.Field(
            alias="nextCommitmentTime",
            description="The most relevant upcoming commitment (InMeeting, DoNotDisturb, CalendarBusy or OutOfOffice). This context is set only if there is an upcoming commitment to show, and only on non commitments. Priority is given to the next closest commitment if its start is close enough to this event, otherwise the next large OOO if there is one.",
        ),
    ] = None
    """
    The most relevant upcoming commitment (InMeeting, DoNotDisturb, CalendarBusy or OutOfOffice). This context is set only if there is an upcoming commitment to show, and only on non commitments. Priority is given to the next closest commitment if its start is close enough to this event, otherwise the next large OOO if there is one.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
