

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleInternalAppsWaldoV1AlphaDoNotDisturb(UniversalBaseModel):
    """
    The status indicating the user should not be disturbed.
    """

    committed_until: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="committedUntil"),
        pydantic.Field(
            alias="committedUntil",
            description="The time when the user will either stop being committed or change commitment type (i.e. InMeeting, DoNotDisturb, Busy or OutOfOffice < Xh). Note that the goal of this field is to provide information to help users decide how to communicate with a user (see also http://shortn/_wXYXtZScgh).",
        ),
    ] = None
    """
    The time when the user will either stop being committed or change commitment type (i.e. InMeeting, DoNotDisturb, Busy or OutOfOffice < Xh). Note that the goal of this field is to provide information to help users decide how to communicate with a user (see also http://shortn/_wXYXtZScgh).
    """

    next_available: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextAvailable"),
        pydantic.Field(
            alias="nextAvailable",
            description="The next time when the user will be available, i.e., when their status will be neither InMeeting, CalendarBusy, DoNotDisturb, OutsideWorkingHours, nor OutOfOffice.",
        ),
    ] = None
    """
    The next time when the user will be available, i.e., when their status will be neither InMeeting, CalendarBusy, DoNotDisturb, OutsideWorkingHours, nor OutOfOffice.
    """

    occupied_until: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="occupiedUntil"),
        pydantic.Field(
            alias="occupiedUntil",
            description="The time when the user will stop being occupied, i.e., when their status will be neither inMeeting, Busy nor DoNotDisturb.",
        ),
    ] = None
    """
    The time when the user will stop being occupied, i.e., when their status will be neither inMeeting, Busy nor DoNotDisturb.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
