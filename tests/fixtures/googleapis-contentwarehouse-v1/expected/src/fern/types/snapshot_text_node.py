

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .snapshot_box import SnapshotBox


class SnapshotTextNode(UniversalBaseModel):
    """
    The SnapshotDocument contains a list of TextNode's. Each node contains a string of text of the webpage, its bounding box in the agove snapshot image, and its font size (in number of pixels in the snapshot, which could be a fraction number since the snapshot image is typically shrinked). This list of text nodes are extracted from the output from the rendering service: htmlrender_webkit_headless_proto.Document The extraction is done by TrimDocument defined in ./shared/doctrimmer.cc
    """

    bounding_box: typing_extensions.Annotated[
        typing.Optional[SnapshotBox], FieldMetadata(alias="boundingBox"), pydantic.Field(alias="boundingBox")
    ] = None
    font_size: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="fontSize"), pydantic.Field(alias="fontSize")
    ] = None
    in_link: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="inLink"),
        pydantic.Field(
            alias="inLink", description="One if the current text node is within a link; otherwise zero/not present."
        ),
    ] = None
    """
    One if the current text node is within a link; otherwise zero/not present.
    """

    max_split: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxSplit"),
        pydantic.Field(
            alias="maxSplit",
            description='A value in the range [0,7] (zero if not present) indicating the most "powerful" splitting tag since the last text node. See "enum Category" in mustang/snippets/taginfo.h.',
        ),
    ] = None
    """
    A value in the range [0,7] (zero if not present) indicating the most "powerful" splitting tag since the last text node. See "enum Category" in mustang/snippets/taginfo.h.
    """

    text: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
