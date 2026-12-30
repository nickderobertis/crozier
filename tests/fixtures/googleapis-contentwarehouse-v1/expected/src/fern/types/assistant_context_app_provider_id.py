

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantContextAppProviderId(UniversalBaseModel):
    """
    LINT.IfChange Identifier for an application provider. NOTE: AppProviderId contains surface-specific info, such as the Android package name of the application. This was necessary for supporting current use cases that rely on surface-specific info in feature code. Eventually we want to deprecate AppProviderId and fetch surface-specific info in some other way (e.g. in a surface-translation layer). But until then, we may continue extending AppProviderId with other surface-specific info.
    """

    activity_class_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="activityClassName"),
        pydantic.Field(
            alias="activityClassName",
            description="The activity class name. E.g. com.google.android.gm.ui.MailActivityGmail",
        ),
    ] = None
    """
    The activity class name. E.g. com.google.android.gm.ui.MailActivityGmail
    """

    android_package_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="androidPackageName"),
        pydantic.Field(
            alias="androidPackageName",
            description="Unique package name that identifies an Android app of the provider.",
        ),
    ] = None
    """
    Unique package name that identifies an Android app of the provider.
    """

    cast_app_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="castAppId"),
        pydantic.Field(alias="castAppId", description="Unique cast app id that identifies a Cast app of the provider."),
    ] = None
    """
    Unique cast app id that identifies a Cast app of the provider.
    """

    version_code: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="versionCode"),
        pydantic.Field(alias="versionCode", description="Version code of the application."),
    ] = None
    """
    Version code of the application.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
