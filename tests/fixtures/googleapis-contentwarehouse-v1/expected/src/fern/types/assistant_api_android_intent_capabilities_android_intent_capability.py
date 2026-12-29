

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiAndroidIntentCapabilitiesAndroidIntentCapability(UniversalBaseModel):
    intent_action_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="intentActionName"),
        pydantic.Field(
            alias="intentActionName",
            description="The Action name of the Android Intent in standard notation (https://developer.android.com/reference/android/content/Intent#getAction()).",
        ),
    ] = None
    """
    The Action name of the Android Intent in standard notation (https://developer.android.com/reference/android/content/Intent#getAction()).
    """

    package_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="packageNames"),
        pydantic.Field(
            alias="packageNames",
            description='The Android provider packages that support the intent, e.g. "com.google.android.deskclock".',
        ),
    ] = None
    """
    The Android provider packages that support the intent, e.g. "com.google.android.deskclock".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
