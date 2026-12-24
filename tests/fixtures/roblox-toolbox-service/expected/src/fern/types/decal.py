

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .asset import Asset


class Decal(Asset):
    """
    Representation of a decal asset.
    """

    texture_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="textureId"),
        pydantic.Field(alias="textureId", description="The texture id of the decal."),
    ] = None
    """
    The texture id of the decal.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
