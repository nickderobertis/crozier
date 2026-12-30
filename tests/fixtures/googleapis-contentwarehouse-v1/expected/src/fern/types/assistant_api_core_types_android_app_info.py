

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_android_app_info_activity_info import AssistantApiCoreTypesAndroidAppInfoActivityInfo
from .assistant_api_core_types_android_app_info_provider_type import AssistantApiCoreTypesAndroidAppInfoProviderType


class AssistantApiCoreTypesAndroidAppInfo(UniversalBaseModel):
    """
    The android app information of the provider. Like, Spotify. Next ID: 17 LINT.IfChange
    """

    account_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="accountType"), pydantic.Field(alias="accountType")
    ] = None
    activity_info: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesAndroidAppInfoActivityInfo],
        FieldMetadata(alias="activityInfo"),
        pydantic.Field(alias="activityInfo"),
    ] = None
    android_intent: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="androidIntent"),
        pydantic.Field(
            alias="androidIntent",
            description="Intent associated with the app. We include intents here as different versions of the same app may support different intents. In those cases, the package_name is not enough to identify the app and we should use the combination of package_name and android_intent. This field might contain sensitive data, if represents ClientOp with encapsulated PII such as user query.",
        ),
    ] = None
    """
    Intent associated with the app. We include intents here as different versions of the same app may support different intents. In those cases, the package_name is not enough to identify the app and we should use the combination of package_name and android_intent. This field might contain sensitive data, if represents ClientOp with encapsulated PII such as user query.
    """

    app_unique_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="appUniqueId"),
        pydantic.Field(
            alias="appUniqueId",
            description="Store the app unique id endpoint. This will be passed over to app to fulfill the action.",
        ),
    ] = None
    """
    Store the app unique id endpoint. This will be passed over to app to fulfill the action.
    """

    app_version: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="appVersion"),
        pydantic.Field(
            alias="appVersion",
            description="The android app version. Deprecated because https://developer.android.com/reference/android/content/pm/PackageInfo.html#getLongVersionCode",
        ),
    ] = None
    """
    The android app version. Deprecated because https://developer.android.com/reference/android/content/pm/PackageInfo.html#getLongVersionCode
    """

    data_mimetype: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dataMimetype"),
        pydantic.Field(
            alias="dataMimetype",
            description="data_mimetype and account_type are the what AGSA uses to filter which contacts support this Android app in ContactProvider.",
        ),
    ] = None
    """
    data_mimetype and account_type are the what AGSA uses to filter which contacts support this Android app in ContactProvider.
    """

    is_broadcast_intent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isBroadcastIntent"),
        pydantic.Field(
            alias="isBroadcastIntent",
            description="If true, client should broadcast the intent instead of open the intent.",
        ),
    ] = None
    """
    If true, client should broadcast the intent instead of open the intent.
    """

    is_default: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDefault"),
        pydantic.Field(
            alias="isDefault",
            description="App is the default app for it's core functionality. For example, it will be true for Android messages if it is the default app to send and receive SMS on the phone.",
        ),
    ] = None
    """
    App is the default app for it's core functionality. For example, it will be true for Android messages if it is the default app to send and receive SMS on the phone.
    """

    localized_app_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="localizedAppName"),
        pydantic.Field(alias="localizedAppName", description="The localized app name."),
    ] = None
    """
    The localized app name.
    """

    long_version_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="longVersionCode"),
        pydantic.Field(alias="longVersionCode", description="The long android app version."),
    ] = None
    """
    The long android app version.
    """

    mimetype: typing.Optional[str] = pydantic.Field(default=None)
    """
    Store mimetype of this endpoint. We will use this as the differentiator for Assistant to know whether to use the RawContact for messaging, call or video call. For example, send message mimetype for whatsapp: "vnd.android.cursor.item/vnd.com.whatsapp.profile" voice call mimetype for whatsapp: "vnd.android.cursor.item/vnd.com.whatsapp.voip.call"
    """

    package_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="packageName"),
        pydantic.Field(
            alias="packageName", description='The android app package of the provider, like "com.spotify.music".'
        ),
    ] = None
    """
    The android app package of the provider, like "com.spotify.music".
    """

    provider_type: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesAndroidAppInfoProviderType],
        FieldMetadata(alias="providerType"),
        pydantic.Field(
            alias="providerType",
            description="The OemProviderType is specific for OEM system Android apps. For example, in Auto Embedded, the OEM will have a system Radio/Media app. The system app’s capabilities/core functionalities are captured here. For physical media sources, the OEM may decide to implement one media app (thus, one package name) that handles multiple physical media sources. For these cases, each physical media source will be sent as different providers even though the package name is the same.",
        ),
    ] = None
    """
    The OemProviderType is specific for OEM system Android apps. For example, in Auto Embedded, the OEM will have a system Radio/Media app. The system app’s capabilities/core functionalities are captured here. For physical media sources, the OEM may decide to implement one media app (thus, one package name) that handles multiple physical media sources. For these cases, each physical media source will be sent as different providers even though the package name is the same.
    """

    shortcut_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="shortcutId"),
        pydantic.Field(
            alias="shortcutId",
            description='Id of the app\'s Android shortcut to be launched by Assistant. The client is expected to use the Android LauncherApps API to execute this shortcut which in turn will open the app. For example, Whatsapp may create an Android shortcut for a frequently messaged contact with an id "contact_123". This field will contain that id and the client can execute it to open up the chat with that particular contact. If this field is set, the package_name field must also be set since both will be used by the LauncherApps API for execution. If this field is set, the intent related fields will be ignored and not used as a fallback. Design: go/shortcut-id-in-provider-open-clientop This field should only be set for devices with Android API level >= 25 (since that is the version from which the LauncherApps startShortcut API is available)',
        ),
    ] = None
    """
    Id of the app's Android shortcut to be launched by Assistant. The client is expected to use the Android LauncherApps API to execute this shortcut which in turn will open the app. For example, Whatsapp may create an Android shortcut for a frequently messaged contact with an id "contact_123". This field will contain that id and the client can execute it to open up the chat with that particular contact. If this field is set, the package_name field must also be set since both will be used by the LauncherApps API for execution. If this field is set, the intent related fields will be ignored and not used as a fallback. Design: go/shortcut-id-in-provider-open-clientop This field should only be set for devices with Android API level >= 25 (since that is the version from which the LauncherApps startShortcut API is available)
    """

    target_class: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="targetClass"),
        pydantic.Field(
            alias="targetClass",
            description='The fully qualified target class name of the provider, like "com.example.myapp.GetOrderService".',
        ),
    ] = None
    """
    The fully qualified target class name of the provider, like "com.example.myapp.GetOrderService".
    """

    version_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="versionName"),
        pydantic.Field(
            alias="versionName",
            description='The android app version name, like "4.1.091.05.40d", "11.2.7.21.alpha". Android Docs: https://developer.android.com/reference/android/content/pm/PackageInfo#versionName',
        ),
    ] = None
    """
    The android app version name, like "4.1.091.05.40d", "11.2.7.21.alpha". Android Docs: https://developer.android.com/reference/android/content/pm/PackageInfo#versionName
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
