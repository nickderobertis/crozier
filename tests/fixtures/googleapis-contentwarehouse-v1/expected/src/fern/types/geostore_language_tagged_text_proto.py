

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GeostoreLanguageTaggedTextProto(UniversalBaseModel):
    """
    Represents a piece of text with an associated language.
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    The external form of a Google International Identifiers Initiative (III) LanguageCode object. See google3/i18n/identifiers/languagecode.h for details. We place extra restrictions on languages in addition to what the III library requires. See http://go/geo-schema-reference/feature-properties/languages.md
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text (UTF-8 encoding).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
