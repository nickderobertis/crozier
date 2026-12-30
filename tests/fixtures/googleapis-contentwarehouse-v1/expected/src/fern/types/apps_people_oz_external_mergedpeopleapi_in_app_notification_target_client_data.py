

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_in_app_notification_target_client_data_app import (
    AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp,
)


class AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientData(UniversalBaseModel):
    """
    Client-specific data pertaining to app reachability. No PII data or user content should be stored in this blob.
    """

    app: typing.Optional[AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp] = pydantic.Field(
        default=None
    )
    """
    The app to which this client data applies.
    """

    byte_value: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="byteValue"), pydantic.Field(alias="byteValue")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
