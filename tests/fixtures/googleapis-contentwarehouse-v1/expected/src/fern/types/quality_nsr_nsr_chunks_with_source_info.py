

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_nsr_nsr_chunks_proto import QualityNsrNsrChunksProto
from .quality_nsr_nsr_chunks_with_source_info_site_chunk_source import QualityNsrNsrChunksWithSourceInfoSiteChunkSource


class QualityNsrNsrChunksWithSourceInfo(UniversalBaseModel):
    nsr_chunks: typing_extensions.Annotated[
        typing.Optional[QualityNsrNsrChunksProto], FieldMetadata(alias="nsrChunks"), pydantic.Field(alias="nsrChunks")
    ] = None
    site_chunk_source: typing_extensions.Annotated[
        typing.Optional[QualityNsrNsrChunksWithSourceInfoSiteChunkSource],
        FieldMetadata(alias="siteChunkSource"),
        pydantic.Field(
            alias="siteChunkSource", description="Annotated in the SitechunksAnnotator and copied over in NsrAnnotator."
        ),
    ] = None
    """
    Annotated in the SitechunksAnnotator and copied over in NsrAnnotator.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
