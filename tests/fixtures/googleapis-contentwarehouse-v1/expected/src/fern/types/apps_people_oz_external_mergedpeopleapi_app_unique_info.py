

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_app_unique_info_contact_info_source import (
    AppsPeopleOzExternalMergedpeopleapiAppUniqueInfoContactInfoSource,
)


class AppsPeopleOzExternalMergedpeopleapiAppUniqueInfo(UniversalBaseModel):
    """
    Store all app unique info that are needed for app action fulfillment.
    """

    app_unique_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="appUniqueId"),
        pydantic.Field(
            alias="appUniqueId",
            description='Store the app unique id endpoint. This will be passed over to app to fulfill the action. For example, app_unique_id for Whatsapp will be "11234567890@s.whatsapp.net"',
        ),
    ] = None
    """
    Store the app unique id endpoint. This will be passed over to app to fulfill the action. For example, app_unique_id for Whatsapp will be "11234567890@s.whatsapp.net"
    """

    contact_info_source: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiAppUniqueInfoContactInfoSource],
        FieldMetadata(alias="contactInfoSource"),
        pydantic.Field(
            alias="contactInfoSource",
            description="Where this contact info was retrieved from. Note: only added for Assistant usage, and will not be populated by PAPI. This is due to the coupling between Assistant Proto, and PAPI proto. (//depot/google3/quality/qrewrite/servlets/proto/focus_name.proto)",
        ),
    ] = None
    """
    Where this contact info was retrieved from. Note: only added for Assistant usage, and will not be populated by PAPI. This is due to the coupling between Assistant Proto, and PAPI proto. (//depot/google3/quality/qrewrite/servlets/proto/focus_name.proto)
    """

    display_app_unique_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayAppUniqueId"),
        pydantic.Field(
            alias="displayAppUniqueId",
            description='Store third party endpoint that is displayed to users. For example, display_app_unique_id for Whatsapp will be "Message +11234567890".',
        ),
    ] = None
    """
    Store third party endpoint that is displayed to users. For example, display_app_unique_id for Whatsapp will be "Message +11234567890".
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    Store third party endpoint label. For example, "HOME", "WORK"
    """

    mimetype: typing.Optional[str] = pydantic.Field(default=None)
    """
    Store mimetype of this endpoint. We will use this as the differentiator for Assistant to know whether to use the RawContact for messaging, call or video call. For example, send message mimetype for whatsapp: "vnd.android.cursor.item/vnd.com.whatsapp.profile" voice call mimetype for whatsapp: "vnd.android.cursor.item/vnd.com.whatsapp.voip.call"
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
