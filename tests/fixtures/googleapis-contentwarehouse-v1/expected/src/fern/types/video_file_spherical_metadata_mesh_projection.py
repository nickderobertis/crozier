

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .video_file_spherical_metadata_fov_bounds import VideoFileSphericalMetadataFovBounds
from .video_file_spherical_metadata_mesh_projection_type import VideoFileSphericalMetadataMeshProjectionType


class VideoFileSphericalMetadataMeshProjection(UniversalBaseModel):
    """
    Specifies usage of mesh projection. "content" contains the mshp atom: version/flags, CRC, compression method, description of the mesh(es) (vertices, coordinates corresponding to each vertex, and vertex lists to describe the projection). See go/pir-spec for mshp atom data layout.
    """

    bounds: typing.Optional[VideoFileSphericalMetadataFovBounds] = pydantic.Field(default=None)
    """
    Once mesh is analyzed, this field contains the bounds of the mesh(es) In case of stereo mesh, this will be the aggregate of both eye meshes
    """

    content: typing.Optional[str] = None
    type: typing.Optional[VideoFileSphericalMetadataMeshProjectionType] = pydantic.Field(default=None)
    """
    The mesh type field will only be populated when we have done analysis on the mesh. If this field is missing, mesh analysis has not been done.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
