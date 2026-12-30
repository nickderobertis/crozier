

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_channel_data import AppsPeopleOzExternalMergedpeopleapiChannelData
from .apps_people_oz_external_mergedpeopleapi_product_profile_failure import (
    AppsPeopleOzExternalMergedpeopleapiProductProfileFailure,
)


class AppsPeopleOzExternalMergedpeopleapiYoutubeExtendedData(UniversalBaseModel):
    """
    Extension data for use in Youtube Product Profile.
    """

    channel_data: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiChannelData]],
        FieldMetadata(alias="channelData"),
        pydantic.Field(
            alias="channelData",
            description="Information about a channel created by the user. A user can create multiple Youtube channels.",
        ),
    ] = None
    """
    Information about a channel created by the user. A user can create multiple Youtube channels.
    """

    failure: typing.Optional[AppsPeopleOzExternalMergedpeopleapiProductProfileFailure] = pydantic.Field(default=None)
    """
    Failure type if there is an error when fetching product profile data.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
