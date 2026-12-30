

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_search_image_selection_info import ImageSearchImageSelectionInfo
from .image_search_unindexed_image_link import ImageSearchUnindexedImageLink


class ImageSearchImageIndexingInfo(UniversalBaseModel):
    image_link_selection_info: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageSearchImageSelectionInfo]],
        FieldMetadata(alias="imageLinkSelectionInfo"),
        pydantic.Field(alias="imageLinkSelectionInfo", description="Image Selection Info"),
    ] = None
    """
    Image Selection Info
    """

    rejected_not_indexed_image_link: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageSearchUnindexedImageLink]],
        FieldMetadata(alias="rejectedNotIndexedImageLink"),
        pydantic.Field(
            alias="rejectedNotIndexedImageLink",
            description="URLs and Amarna status of images on the page for which image data is not yet available and weren't selected for indexing in image search. Used by consumers of docjoins that need a complete view of image urls on the page (i.e. Digdug).",
        ),
    ] = None
    """
    URLs and Amarna status of images on the page for which image data is not yet available and weren't selected for indexing in image search. Used by consumers of docjoins that need a complete view of image urls on the page (i.e. Digdug).
    """

    selected_not_indexed_image_link: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageSearchUnindexedImageLink]],
        FieldMetadata(alias="selectedNotIndexedImageLink"),
        pydantic.Field(
            alias="selectedNotIndexedImageLink",
            description="URLs and Amarna status of images on the page for which image data is not yet available and were otherwise selected for indexing in image search. Used by consumers of docjoins that need a complete view of selected image urls on the page (i.e. Hearse, the index selection testbed).",
        ),
    ] = None
    """
    URLs and Amarna status of images on the page for which image data is not yet available and were otherwise selected for indexing in image search. Used by consumers of docjoins that need a complete view of selected image urls on the page (i.e. Hearse, the index selection testbed).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
