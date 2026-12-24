

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ModelInstanceType(enum.StrEnum):
    """
    A list of model instance types. See Toolbox.Service.Models.Internal.InstanceCounts and [Instance](https://create.roblox.com/docs/reference/engine/classes/Instance) for more details.
    """

    SCRIPT = "Script"
    MESH_PART = "MeshPart"
    DECAL = "Decal"
    ANIMATION = "Animation"
    AUDIO = "Audio"
    TOOL = "Tool"

    def visit(
        self,
        script: typing.Callable[[], T_Result],
        mesh_part: typing.Callable[[], T_Result],
        decal: typing.Callable[[], T_Result],
        animation: typing.Callable[[], T_Result],
        audio: typing.Callable[[], T_Result],
        tool: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ModelInstanceType.SCRIPT:
            return script()
        if self is ModelInstanceType.MESH_PART:
            return mesh_part()
        if self is ModelInstanceType.DECAL:
            return decal()
        if self is ModelInstanceType.ANIMATION:
            return animation()
        if self is ModelInstanceType.AUDIO:
            return audio()
        if self is ModelInstanceType.TOOL:
            return tool()
