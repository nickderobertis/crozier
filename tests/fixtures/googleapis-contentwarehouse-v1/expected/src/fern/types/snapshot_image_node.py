

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .snapshot_box import SnapshotBox


class SnapshotImageNode(UniversalBaseModel):
    bounding_box: typing_extensions.Annotated[
        typing.Optional[SnapshotBox], FieldMetadata(alias="boundingBox"), pydantic.Field(alias="boundingBox")
    ] = None
    is_external: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isExternal"),
        pydantic.Field(
            alias="isExternal",
            description="An image is considered external iff both: 1. The image appears in a link that is not in the same org as the document, or the target URL is in a different org. 2. The image src is not in the same org as the document.",
        ),
    ] = None
    """
    An image is considered external iff both: 1. The image appears in a link that is not in the same org as the document, or the target URL is in a different org. 2. The image src is not in the same org as the document.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The absolute url of the image as present in the page.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
