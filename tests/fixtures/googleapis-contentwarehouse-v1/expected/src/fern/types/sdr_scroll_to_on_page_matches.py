

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SdrScrollToOnPageMatches(UniversalBaseModel):
    """
    Number of matches in the page when using text alone, prefix + text, text + suffix, and prefix + text + suffix. The match is case-insensitive to align with go/scroll-to behavior.
    """

    text: typing.Optional[int] = None
    text_with_prefix: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="textWithPrefix"), pydantic.Field(alias="textWithPrefix")
    ] = None
    text_with_prefix_suffix: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="textWithPrefixSuffix"), pydantic.Field(alias="textWithPrefixSuffix")
    ] = None
    text_with_suffix: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="textWithSuffix"), pydantic.Field(alias="textWithSuffix")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
