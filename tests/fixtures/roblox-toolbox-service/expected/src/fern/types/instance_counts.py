

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class InstanceCounts(UniversalBaseModel):
    """
    Represents the count of various instance types within an asset.
    See [Instance](https://create.roblox.com/docs/reference/engine/classes/Instance).
    """

    script: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of Script instances.
    """

    mesh_part: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="meshPart"),
        pydantic.Field(alias="meshPart", description="The number of MeshPart instances."),
    ] = None
    """
    The number of MeshPart instances.
    """

    animation: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of Animation instances.
    """

    decal: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of Decal instances.
    """

    audio: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of Audio instances.
    """

    tool: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of Tool instances.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
