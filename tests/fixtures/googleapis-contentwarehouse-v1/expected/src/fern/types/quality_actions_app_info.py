

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_actions_app_info_source import QualityActionsAppInfoSource
from .quality_actions_app_info_source_data import QualityActionsAppInfoSourceData
from .quality_actions_app_understanding_category import QualityActionsAppUnderstandingCategory


class QualityActionsAppInfo(UniversalBaseModel):
    """
    Information of the app to be annotated for the query. It contains the name of the app, the package name associated with it. It also contains the confidence associated with {app, package} pair. This confidence is calculated from different signals like navboost, ranking etc. which later is used for ranking the apps for a particular query. The source of this app information is also indicated. This app info can either be from installed app (collected from device content) or from the fastmap. LINT.IfChange
    """

    android_intent: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="androidIntent"),
        pydantic.Field(
            alias="androidIntent", description="The list of android intents that the app is capable of executing."
        ),
    ] = None
    """
    The list of android intents that the app is capable of executing.
    """

    app_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="appName"),
        pydantic.Field(alias="appName", description="This is the string matched from the query."),
    ] = None
    """
    This is the string matched from the query.
    """

    category: typing.Optional[QualityActionsAppUnderstandingCategory] = pydantic.Field(default=None)
    """
    Category of this package.
    """

    confidence: typing.Optional[float] = None
    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(
            alias="displayName", description="This is the display name of the app as shown below the app icon."
        ),
    ] = None
    """
    This is the display name of the app as shown below the app icon.
    """

    fallback_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fallbackUrl"),
        pydantic.Field(alias="fallbackUrl", description="URL for the website associated with this app."),
    ] = None
    """
    URL for the website associated with this app.
    """

    package_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="packageName"),
        pydantic.Field(
            alias="packageName",
            description='Note that the package_name could be empty for two reasons: - The AppInfo is annotated by device content. - The ngram exists in app name fastmap, but there are a lot of packages associated with it. e.g., there could be a lot of apps for app name "recipes app".',
        ),
    ] = None
    """
    Note that the package_name could be empty for two reasons: - The AppInfo is annotated by device content. - The ngram exists in app name fastmap, but there are a lot of packages associated with it. e.g., there could be a lot of apps for app name "recipes app".
    """

    source: typing.Optional[QualityActionsAppInfoSource] = pydantic.Field(default=None)
    """
    For the future source, use the field in source_data.source().
    """

    source_data: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityActionsAppInfoSourceData]],
        FieldMetadata(alias="sourceData"),
        pydantic.Field(alias="sourceData"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
