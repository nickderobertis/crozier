

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .asset import Asset
from .instance_counts import InstanceCounts
from .model_sub_type import ModelSubType
from .object_mesh_summary import ObjectMeshSummary


class Model(Asset):
    """
    Representation of a model asset.
    """

    sub_types: typing_extensions.Annotated[
        typing.Optional[typing.List[ModelSubType]],
        FieldMetadata(alias="subTypes"),
        pydantic.Field(alias="subTypes", description="The subtypes that the model belongs to."),
    ] = None
    """
    The subtypes that the model belongs to.
    """

    has_scripts: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasScripts"),
        pydantic.Field(alias="hasScripts", description="Whether the model has scripts."),
    ] = None
    """
    Whether the model has scripts.
    """

    script_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="scriptCount"),
        pydantic.Field(alias="scriptCount", description="The number of scripts that are in the model."),
    ] = None
    """
    The number of scripts that are in the model.
    """

    object_mesh_summary: typing_extensions.Annotated[
        typing.Optional[ObjectMeshSummary],
        FieldMetadata(alias="objectMeshSummary"),
        pydantic.Field(
            alias="objectMeshSummary", description="The summary of the meshes within the model, if they exist."
        ),
    ] = None
    """
    The summary of the meshes within the model, if they exist.
    """

    instance_counts: typing_extensions.Annotated[
        typing.Optional[InstanceCounts],
        FieldMetadata(alias="instanceCounts"),
        pydantic.Field(
            alias="instanceCounts",
            description="The number of studio Instance types in the model.\r\nSee [Instance](https://create.roblox.com/docs/reference/engine/classes/Instance).\r\nThese are broken down into specific types, such as MeshPart, Part, Script,\r\nTool, Animation, etc.",
        ),
    ] = None
    """
    The number of studio Instance types in the model.
    See [Instance](https://create.roblox.com/docs/reference/engine/classes/Instance).
    These are broken down into specific types, such as MeshPart, Part, Script,
    Tool, Animation, etc.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
