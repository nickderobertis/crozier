

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GeostoreTextAffixProto(UniversalBaseModel):
    """
    Represents text (with an associated language) that is affixed to the beginning and/or end of a primary text.
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    The external form of a Google International Identifiers Initiative (III) LanguageCode object. See google3/i18n/identifiers/languagecode.h for details. These strings should be treated as opaque blobs. You can use LanguageCodeConverter::FromOther to convert the string to a LanguageCode reference. You can then call methods on the LanguageCode class to extract language/script/region subtags (if any). See also http://g3doc/i18n/identifiers/g3doc/using-iii. We place extra restrictions on languages in addition to what the III library requires. See http://go/geo-schema-reference/feature-properties/languages.md
    """

    prefix: typing.Optional[str] = pydantic.Field(default=None)
    """
    Text to prepend to the primary text, including any necessary trailing whitespace. At least one of prefix or suffix is required.
    """

    suffix: typing.Optional[str] = pydantic.Field(default=None)
    """
    Text to append to the end of the primary text, including any necessary leading whitespace. At least one of prefix or suffix is required.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
