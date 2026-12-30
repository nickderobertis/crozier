

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_query_indices import RepositoryWebrefQueryIndices


class RepositoryWebrefImageQueryIndices(UniversalBaseModel):
    """
    Identifies a set of Image NavBoost queries in the CompositeDoc. Each CompositeDoc can contain several images, so we store the image index from the CompositeDoc::doc_images with the index of the particular query inside ImageData::image_data_navboost.
    """

    canonical_docid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="canonicalDocid"),
        pydantic.Field(
            alias="canonicalDocid",
            description="The (canonical) image docid of the ImageData this image query is part of. Useful for identifying the ImageData even after doc_images are updated in between Webref annotation runs. Use docid only when canonical_docid == 0.",
        ),
    ] = None
    """
    The (canonical) image docid of the ImageData this image query is part of. Useful for identifying the ImageData even after doc_images are updated in between Webref annotation runs. Use docid only when canonical_docid == 0.
    """

    docid: typing.Optional[str] = None
    image_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="imageIndex"),
        pydantic.Field(
            alias="imageIndex",
            description="WARNING: The doc_images in docjoins are subject to updates including non-deterministic reordering of doc_images and their image_nb_data extensions. This means that without re-running WebrefAnnotator one cannot rely on the accuracy or even consistency of either image_index or query_index when parsing a cdoc from docjoins. In those situations one ought to rely on canonical_docid (or docid when canonical_docid is absent viz. 0). The index of the source image in CompositeDoc::doc_images.",
        ),
    ] = None
    """
    WARNING: The doc_images in docjoins are subject to updates including non-deterministic reordering of doc_images and their image_nb_data extensions. This means that without re-running WebrefAnnotator one cannot rely on the accuracy or even consistency of either image_index or query_index when parsing a cdoc from docjoins. In those situations one ought to rely on canonical_docid (or docid when canonical_docid is absent viz. 0). The index of the source image in CompositeDoc::doc_images.
    """

    query_index: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefQueryIndices],
        FieldMetadata(alias="queryIndex"),
        pydantic.Field(alias="queryIndex", description="Queries index in ImageData::image_data_navboost."),
    ] = None
    """
    Queries index in ImageData::image_data_navboost.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
