

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_android_app_info_activity_info_activity import (
    AssistantApiCoreTypesAndroidAppInfoActivityInfoActivity,
)


class AssistantApiCoreTypesAndroidAppInfoActivityInfo(UniversalBaseModel):
    """
    General information about activities in the app.
    """

    active_launchable_activities: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiCoreTypesAndroidAppInfoActivityInfoActivity]],
        FieldMetadata(alias="activeLaunchableActivities"),
        pydantic.Field(
            alias="activeLaunchableActivities",
            description="Activities that are currently active and tagged as ACTION_MAIN and CATEGORY_LAUNCHER. Includes the activity corresponding to android_intent if it falls under CATEGORY_LAUNCHER.",
        ),
    ] = None
    """
    Activities that are currently active and tagged as ACTION_MAIN and CATEGORY_LAUNCHER. Includes the activity corresponding to android_intent if it falls under CATEGORY_LAUNCHER.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
