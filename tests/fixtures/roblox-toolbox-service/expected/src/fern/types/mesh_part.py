

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .asset import Asset


class MeshPart(Asset):
    """
    Representation of a mesh asset.
    """

    mesh_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="meshId"),
        pydantic.Field(alias="meshId", description="The mesh id of the meshpart."),
    ] = None
    """
    The mesh id of the meshpart.
    """

    texture_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="textureId"),
        pydantic.Field(alias="textureId", description="The texture id of the meshpart."),
    ] = None
    """
    The texture id of the meshpart.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
