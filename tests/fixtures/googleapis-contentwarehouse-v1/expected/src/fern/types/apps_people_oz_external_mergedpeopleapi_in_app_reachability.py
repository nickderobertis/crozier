

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_in_app_reachability_app_type import (
    AppsPeopleOzExternalMergedpeopleapiInAppReachabilityAppType,
)
from .apps_people_oz_external_mergedpeopleapi_in_app_reachability_reachability_key import (
    AppsPeopleOzExternalMergedpeopleapiInAppReachabilityReachabilityKey,
)
from .apps_people_oz_external_mergedpeopleapi_in_app_reachability_status import (
    AppsPeopleOzExternalMergedpeopleapiInAppReachabilityStatus,
)
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)


class AppsPeopleOzExternalMergedpeopleapiInAppReachability(UniversalBaseModel):
    """
    This is deprecated in PEOPLE_API/SHARPEN, and should only be used for PROFILES. Clients should use InAppNotificationTarget field instead. Which apps the person has indicated they are reachable at for the requester. See go/d13y and com.google.focus.proto.InAppReachability.
    """

    app_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiInAppReachabilityAppType],
        FieldMetadata(alias="appType"),
        pydantic.Field(alias="appType"),
    ] = None
    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    reachability_key: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiInAppReachabilityReachabilityKey],
        FieldMetadata(alias="reachabilityKey"),
        pydantic.Field(alias="reachabilityKey"),
    ] = None
    status: typing.Optional[AppsPeopleOzExternalMergedpeopleapiInAppReachabilityStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
