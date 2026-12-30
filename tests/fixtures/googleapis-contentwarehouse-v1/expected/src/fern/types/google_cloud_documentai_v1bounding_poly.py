

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_documentai_v1normalized_vertex import GoogleCloudDocumentaiV1NormalizedVertex
from .google_cloud_documentai_v1vertex import GoogleCloudDocumentaiV1Vertex


class GoogleCloudDocumentaiV1BoundingPoly(UniversalBaseModel):
    """
    A bounding polygon for the detected image annotation.
    """

    normalized_vertices: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudDocumentaiV1NormalizedVertex]],
        FieldMetadata(alias="normalizedVertices"),
        pydantic.Field(alias="normalizedVertices", description="The bounding polygon normalized vertices."),
    ] = None
    """
    The bounding polygon normalized vertices.
    """

    vertices: typing.Optional[typing.List[GoogleCloudDocumentaiV1Vertex]] = pydantic.Field(default=None)
    """
    The bounding polygon vertices.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
