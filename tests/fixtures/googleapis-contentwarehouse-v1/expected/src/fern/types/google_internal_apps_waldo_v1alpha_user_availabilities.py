

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_internal_apps_waldo_v1alpha_user_availability import GoogleInternalAppsWaldoV1AlphaUserAvailability
from .google_internal_apps_waldo_v1alpha_working_hours import GoogleInternalAppsWaldoV1AlphaWorkingHours


class GoogleInternalAppsWaldoV1AlphaUserAvailabilities(UniversalBaseModel):
    """
    The current and future availabilities of a user. The response contains a timeline, which starts before or at the request time, and the timeline is split into a set of disjoint intervals (without gaps), where the first range always contains the request time. Each range represents what should be displayed in the UI during this time range. The time range might be different from the actual time range of the underlying status. For example, if the user is OOO from 09:00 to 10:00, and a request is made at 8:00, the response might contain two intervals: [08:00, 09:00) - "User is INACTIVE, but leaving the office soon" [09:00, 10:00) - "User is OOO till 10:00" For intervals that don't have a clear availability signal coming from Calendar (e.g. OOO), we return INACTIVE. For more details, please see https://docs.google.com/presentation/d/1ADCTxGawjF9UqMnfuVrVNxGvdyjeiV8h4D7p0a9zYgw/edit#slide=id.g3e2824ac6c_12_94 The service returns availabilities for some short period of time - likely one day, but the client should stick to the "next_poll_time" to decide when to query the server again at the latest. Below there is an example response from the server. Let's assume the client calls the service at 17:59:45. The client receives the message and, assuming its current time is between [17:59:45, 18:00:00), it displays "inactive". When the current time becomes 18:00:00 it displays "outside working hours". At 18:00:40 the client issues another rpc which will return the availabilities for the next minute. The original response looks like availabilities { time_range { start_time: 17:59:45 end_time: 18:00:00 } status { inactive {} } } availabilities { time_range { start_time: 18:00:00 end_time: 18:00:45 } status { outside_working_hours { } } } next_poll_time: 18:00:40
    """

    availabilities: typing.Optional[typing.List[GoogleInternalAppsWaldoV1AlphaUserAvailability]] = pydantic.Field(
        default=None
    )
    """
    A list of user availabilities having contiguous time ranges which are ordered chronologically. The first one starts at the time of the request or before, and is guaranteed to contain the request time. That means the first element always indicates the current status of a user. A client that wants to display a user's availability in real time should display the availability whose time range contains the current time.
    """

    next_poll_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextPollTime"),
        pydantic.Field(
            alias="nextPollTime",
            description="The time at which the client should issue the next availability query for this user. This field should only be used to control the polling frequency. This time is always before the end of the time range of the last availability so that the client always knows the current availability.",
        ),
    ] = None
    """
    The time at which the client should issue the next availability query for this user. This field should only be used to control the polling frequency. This time is always before the end of the time range of the last availability so that the client always knows the current availability.
    """

    working_hours: typing_extensions.Annotated[
        typing.Optional[GoogleInternalAppsWaldoV1AlphaWorkingHours],
        FieldMetadata(alias="workingHours"),
        pydantic.Field(
            alias="workingHours",
            description="Information about the user's working hours. This will only be set in case working hours are enabled in their calendar settings.",
        ),
    ] = None
    """
    Information about the user's working hours. This will only be set in case working hours are enabled in their calendar settings.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
