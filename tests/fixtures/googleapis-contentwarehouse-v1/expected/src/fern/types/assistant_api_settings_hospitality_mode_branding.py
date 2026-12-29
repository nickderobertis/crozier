

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSettingsHospitalityModeBranding(UniversalBaseModel):
    """
    TODO(b/169423976) Consider moving Branding out of user level settings into enterprise level settings. Partner branding fields used to customize the ui. Next ID: 7
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="Brand display in the UI"),
    ] = None
    """
    Brand display in the UI
    """

    display_name_for_language: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]],
        FieldMetadata(alias="displayNameForLanguage"),
        pydantic.Field(
            alias="displayNameForLanguage",
            description="Brand display in the UI for languages that the enterprise has a localized name that is different from its global branding name. For example, Hilton is 'ヒルトン' in Japanese and '希爾頓' in Chinese. The keys are hospitality supported display locales, e.g. en, ja-JP, etc, defined in experiment parameter Hospitality__hospitality_display_supported_locales.",
        ),
    ] = None
    """
    Brand display in the UI for languages that the enterprise has a localized name that is different from its global branding name. For example, Hilton is 'ヒルトン' in Japanese and '希爾頓' in Chinese. The keys are hospitality supported display locales, e.g. en, ja-JP, etc, defined in experiment parameter Hospitality__hospitality_display_supported_locales.
    """

    large_logo_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="largeLogoUrl"), pydantic.Field(alias="largeLogoUrl")
    ] = None
    small_logo_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="smallLogoUrl"), pydantic.Field(alias="smallLogoUrl")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
