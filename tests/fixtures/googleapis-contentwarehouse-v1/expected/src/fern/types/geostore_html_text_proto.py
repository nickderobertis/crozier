

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_html_text_proto_type import GeostoreHtmlTextProtoType
from .geostore_language_tagged_text_proto import GeostoreLanguageTaggedTextProto


class GeostoreHtmlTextProto(UniversalBaseModel):
    """
    Represents HTML text associated with a feature.
    """

    text: typing.Optional[typing.List[GeostoreLanguageTaggedTextProto]] = pydantic.Field(default=None)
    """
    Zero or more texts of the specified type, in various languages. If this is a HTML_DESCRIPTION blob then these texts would hold the description in English, German, and so forth. The text is an HTML fragment, not a full page. The fragment should be suitable for including in a DIV. It must have balanced HTML tags. It may use HTML's "class" attributes to assign classes to HTML elements. This allows the HTML to be formatted by an (external) style sheet. The HTML should not have embedded style sheet definitions, nor should it have embedded JavaScript.
    """

    type: typing.Optional[GeostoreHtmlTextProtoType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
