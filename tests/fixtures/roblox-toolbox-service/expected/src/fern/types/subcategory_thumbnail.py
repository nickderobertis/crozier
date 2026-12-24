

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SubcategoryThumbnail(UniversalBaseModel):
    """
    Data class representing a subcategory thumbnail
    These property names are lower-case because obelix doesn't support DataContract/DataMember yet
    """

    asset_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="assetId"),
        pydantic.Field(alias="assetId", description="The asset id to use for the thumbnail image"),
    ] = None
    """
    The asset id to use for the thumbnail image
    """

    background_color: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="backgroundColor"),
        pydantic.Field(
            alias="backgroundColor",
            description="The color to use for the background gradient, in hex format, ex: #FFFFFF",
        ),
    ] = None
    """
    The color to use for the background gradient, in hex format, ex: #FFFFFF
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
