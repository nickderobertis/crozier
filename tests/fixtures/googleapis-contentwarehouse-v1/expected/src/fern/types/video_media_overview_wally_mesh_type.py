

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoMediaOverviewWallyMeshType(enum.StrEnum):
    """
    This only applies when: projection = PROJECTION_PARTIALLY_SPHERICAL
    """

    MESH_TYPE_UNKNOWN = "MESH_TYPE_UNKNOWN"
    MESH_TYPE_WALLY_FISHEYE = "MESH_TYPE_WALLY_FISHEYE"
    MESH_TYPE_WALLY_CROPPED_EQUIRECT = "MESH_TYPE_WALLY_CROPPED_EQUIRECT"

    def visit(
        self,
        mesh_type_unknown: typing.Callable[[], T_Result],
        mesh_type_wally_fisheye: typing.Callable[[], T_Result],
        mesh_type_wally_cropped_equirect: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoMediaOverviewWallyMeshType.MESH_TYPE_UNKNOWN:
            return mesh_type_unknown()
        if self is VideoMediaOverviewWallyMeshType.MESH_TYPE_WALLY_FISHEYE:
            return mesh_type_wally_fisheye()
        if self is VideoMediaOverviewWallyMeshType.MESH_TYPE_WALLY_CROPPED_EQUIRECT:
            return mesh_type_wally_cropped_equirect()
