

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiCoreTypesAndroidAppInfoActivityInfoActivity(UniversalBaseModel):
    """
    Information about an individual activity.
    """

    localized_activity_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="localizedActivityName"),
        pydantic.Field(alias="localizedActivityName", description="The localized user visible activity name."),
    ] = None
    """
    The localized user visible activity name.
    """

    short_class_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="shortClassName"),
        pydantic.Field(
            alias="shortClassName",
            description="Short class name for activity, following https://developer.android.com/reference/android/content/ComponentName#getShortClassName()",
        ),
    ] = None
    """
    Short class name for activity, following https://developer.android.com/reference/android/content/ComponentName#getShortClassName()
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
