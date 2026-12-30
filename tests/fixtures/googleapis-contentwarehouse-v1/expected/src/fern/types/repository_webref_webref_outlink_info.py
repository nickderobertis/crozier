

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefWebrefOutlinkInfo(UniversalBaseModel):
    """
    Information about the outlinks for one specific target URL, from a given annotated document. Next available tag: 7
    """

    byte_length: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="byteLength"),
        pydantic.Field(
            alias="byteLength",
            description='The length in bytes of such a link (including internal spaces); e.g. if the link text is "click here" then the length is 10.',
        ),
    ] = None
    """
    The length in bytes of such a link (including internal spaces); e.g. if the link text is "click here" then the length is 10.
    """

    byte_offset: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="byteOffset"),
        pydantic.Field(
            alias="byteOffset",
            description="The byte offset of the start of a link with this target URL, in the content of the annotated document.",
        ),
    ] = None
    """
    The byte offset of the start of a link with this target URL, in the content of the annotated document.
    """

    is_nofollow: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isNofollow"),
        pydantic.Field(
            alias="isNofollow",
            description="Whether this is a nofollow link (https://en.wikipedia.org/wiki/Nofollow). If the page has multiple links to the same url, all of them must be nofollow to set this field.",
        ),
    ] = None
    """
    Whether this is a nofollow link (https://en.wikipedia.org/wiki/Nofollow). If the page has multiple links to the same url, all of them must be nofollow to set this field.
    """

    topicality_weight: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="topicalityWeight"),
        pydantic.Field(
            alias="topicalityWeight", description="The topicality_weight for each link with this target URL."
        ),
    ] = None
    """
    The topicality_weight for each link with this target URL.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The target URL of the link.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
