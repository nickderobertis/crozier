

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoFileSphericalMetadataMeshProjectionType(enum.StrEnum):
    """
    The mesh type field will only be populated when we have done analysis on the mesh. If this field is missing, mesh analysis has not been done.
    """

    MESH_TYPE_UNKNOWN = "MESH_TYPE_UNKNOWN"
    MESH_TYPE_WALLY_FISHEYE = "MESH_TYPE_WALLY_FISHEYE"
    MESH_TYPE_WALLY_CROPPED_EQUIRECT = "MESH_TYPE_WALLY_CROPPED_EQUIRECT"
    MESH_TYPE_WALLY_FOVEATED = "MESH_TYPE_WALLY_FOVEATED"

    def visit(
        self,
        mesh_type_unknown: typing.Callable[[], T_Result],
        mesh_type_wally_fisheye: typing.Callable[[], T_Result],
        mesh_type_wally_cropped_equirect: typing.Callable[[], T_Result],
        mesh_type_wally_foveated: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoFileSphericalMetadataMeshProjectionType.MESH_TYPE_UNKNOWN:
            return mesh_type_unknown()
        if self is VideoFileSphericalMetadataMeshProjectionType.MESH_TYPE_WALLY_FISHEYE:
            return mesh_type_wally_fisheye()
        if self is VideoFileSphericalMetadataMeshProjectionType.MESH_TYPE_WALLY_CROPPED_EQUIRECT:
            return mesh_type_wally_cropped_equirect()
        if self is VideoFileSphericalMetadataMeshProjectionType.MESH_TYPE_WALLY_FOVEATED:
            return mesh_type_wally_foveated()
