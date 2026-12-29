

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .maps_quality_special_words_flags import MapsQualitySpecialWordsFlags
from .maps_quality_special_words_proto_position import MapsQualitySpecialWordsProtoPosition


class MapsQualitySpecialWordsProto(UniversalBaseModel):
    """
    The goal of the special words are to: - Canonicalize the user query by rewriting abbreviations into the canonical version that is indexed. - Figure out at index time for each element which tokens are important. We use this to decide if an address component is matched or not. For instance in "1600 Pennsylvania Ave NW" since "NW" is recognised as a directional (and "Ave" is recognised as a street visible type), "Pennsylvania" becomes the name and you can't match this street by just specifying "avenue" or "NW".
    """

    alternate: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Alternate versions of this canonical form. This is mainly abbreviations of the canonical form e.g. "St", "NE", etc. This should be present as it is used in the specified language with the correct capitalization, accents, etc. in UTF-8.
    """

    canonical: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Canonical versions: the version which is in oyster. This should be present as it is used in the specified language with the correct capitalization, accents, etc. in UTF-8. The canonical can be a single or a multi-token string. There can be several canonicals, e.g. "center" and "centre" in English.
    """

    country: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    If empty, apply this rule to any country. Otherwise, a list of ISO 3166-1 alpha-2 (2-letter uppercase) country codes that this description applies to.
    """

    flags: typing.Optional[MapsQualitySpecialWordsFlags] = pydantic.Field(default=None)
    """
    Boolean flags indicating what type of special word this is.
    """

    language: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The III language code of the language that this description applies to. No language means that this applies worldwide. This could be useful for codes like country codes or airport codes or for displayed language neutral icons. A special word with a language code here also applies to the regional variants of that language (e.g. "en" applies to "en-GB" and "en-US" as well).
    """

    position: typing.Optional[MapsQualitySpecialWordsProtoPosition] = None
    visible_type_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="visibleTypeId"),
        pydantic.Field(
            alias="visibleTypeId",
            description="visible_type_id from VisibleTypeProto for visible types converted to the special words. For original special words this field is empty.",
        ),
    ] = None
    """
    visible_type_id from VisibleTypeProto for visible types converted to the special words. For original special words this field is empty.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
