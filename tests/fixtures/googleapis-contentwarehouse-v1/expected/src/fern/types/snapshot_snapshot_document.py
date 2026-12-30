

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .snapshot_image_node import SnapshotImageNode
from .snapshot_text_node import SnapshotTextNode
from .teragoogle_document_info import TeragoogleDocumentInfo


class SnapshotSnapshotDocument(UniversalBaseModel):
    image_node: typing_extensions.Annotated[
        typing.Optional[typing.List[SnapshotImageNode]],
        FieldMetadata(alias="imageNode"),
        pydantic.Field(alias="imageNode"),
    ] = None
    meta_no_preview: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="metaNoPreview"), pydantic.Field(alias="metaNoPreview")
    ] = None
    meta_no_snippet: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="metaNoSnippet"),
        pydantic.Field(alias="metaNoSnippet", description="These are set from tags in the web page:"),
    ] = None
    """
    These are set from tags in the web page:
    """

    teradoc: typing.Optional[TeragoogleDocumentInfo] = pydantic.Field(default=None)
    """
    If this is present it supercedes all the above data.
    """

    text_node: typing_extensions.Annotated[
        typing.Optional[typing.List[SnapshotTextNode]],
        FieldMetadata(alias="textNode"),
        pydantic.Field(alias="textNode"),
    ] = None
    title: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
