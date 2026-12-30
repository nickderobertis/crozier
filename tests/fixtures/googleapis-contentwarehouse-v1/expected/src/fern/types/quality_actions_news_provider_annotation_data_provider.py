

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityActionsNewsProviderAnnotationDataProvider(UniversalBaseModel):
    """
    NextId: 6
    """

    locales: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of supported locales for this provider. Must follow the format from go/iii, e.g.: 'en', 'en-US', 'en-GB', etc. Short forms without regions codes, such as, 'en' match all possible regions: en-US, en-GB, en-IN, etc.
    """

    official_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="officialName"),
        pydantic.Field(
            alias="officialName", description="The official name of the provider. Used in TTS and should be localized."
        ),
    ] = None
    """
    The official name of the provider. Used in TTS and should be localized.
    """

    official_name_pronunciation: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="officialNamePronunciation"),
        pydantic.Field(
            alias="officialNamePronunciation",
            description='TTS hint for the pronunciation of the name. Should be left blank unless TTS performs poorly on official_name. Example: Without hinting, TTS mispronounces "The Daily 202" as "the daily two hundred and two". Feeding tts the string "the daily two oh two" produces correct TTS.',
        ),
    ] = None
    """
    TTS hint for the pronunciation of the name. Should be left blank unless TTS performs poorly on official_name. Example: Without hinting, TTS mispronounces "The Daily 202" as "the daily two hundred and two". Feeding tts the string "the daily two oh two" produces correct TTS.
    """

    provider_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="providerId"),
        pydantic.Field(
            alias="providerId",
            description="The provider id used for news source URL lookup in Kansas. See b/27250779 for details.",
        ),
    ] = None
    """
    The provider id used for news source URL lookup in Kansas. See b/27250779 for details.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    A score of how confident the annotated span is a news provider. For example, a high score is assigned for span "bbc news", but a low score for span "bbc", which only triggers narrative news aqua parse for a query with explicit news intent, e.g [play news from bbc].
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
