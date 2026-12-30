

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GeostoreAddressLinesProto(UniversalBaseModel):
    """
    Represents the unparsed portion of an address with an associated language.
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    The external form of a Google International Identifiers Initiative (III) LanguageCode object. See google3/i18n/identifiers/languagecode.h for details. We place extra restrictions on languages in addition to what the III library requires. See http://go/geo-schema-reference/feature-properties/languages.md
    """

    line: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    These lines are in display order.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
