

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Album(UniversalBaseModel):
    cover_image_item_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="coverImageItemId"),
        pydantic.Field(
            alias="coverImageItemId", description="Unique identifier of the driveItem that is the cover of the album"
        ),
    ] = None
    """
    Unique identifier of the driveItem that is the cover of the album
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
