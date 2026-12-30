

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GeostoreLocaleLanguageProto(UniversalBaseModel):
    """
    This message describes the details of a single language within a locale.
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    The language associated with this preference. The external form of a Google International Identifiers Initiative (III) LanguageCode object. See google3/i18n/identifiers/languagecode.h for details. We place extra restrictions on languages in addition to what the III library requires. See http://go/geo-schema-reference/feature-properties/languages.md
    """

    official: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Flag to indicate if the associated language is "official" within a locale.
    """

    preference: typing.Optional[float] = pydantic.Field(default=None)
    """
    This value represents the preference of the associated language within a locale. It must be between 0.0 and 1.0.
    """

    speaking_percent: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="speakingPercent"),
        pydantic.Field(
            alias="speakingPercent",
            description="Percentage of population that can speak the associated language within a locale. It must be between 0 and 100.",
        ),
    ] = None
    """
    Percentage of population that can speak the associated language within a locale. It must be between 0 and 100.
    """

    writing_percent: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="writingPercent"),
        pydantic.Field(
            alias="writingPercent",
            description="Percentage of population that can write the associated language within a locale. It must be between 0 and 100.",
        ),
    ] = None
    """
    Percentage of population that can write the associated language within a locale. It must be between 0 and 100.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
