

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sdr_scroll_to_on_page_matches import SdrScrollToOnPageMatches


class SdrScrollTo(UniversalBaseModel):
    """
    Data needed to construct a go/scroll-to text fragment. The url fragment is: #:~:text=[prefix-,]text_start,text_end
    """

    onpage_matches: typing_extensions.Annotated[
        typing.Optional[SdrScrollToOnPageMatches],
        FieldMetadata(alias="onpageMatches"),
        pydantic.Field(alias="onpageMatches"),
    ] = None
    prefix: typing.Optional[str] = pydantic.Field(default=None)
    """
    Prefix to help with disambiguating between multiple text matches on page. Optional.
    """

    suffix: typing.Optional[str] = pydantic.Field(default=None)
    """
    Suffix to help with disambiguating between multiple text matches on page. Optional.
    """

    text_end: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="textEnd"),
        pydantic.Field(alias="textEnd", description="End of the text span to be highlighted. Optional."),
    ] = None
    """
    End of the text span to be highlighted. Optional.
    """

    text_start: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="textStart"),
        pydantic.Field(alias="textStart", description="Start of the text span to be highlighted."),
    ] = None
    """
    Start of the text span to be highlighted.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
