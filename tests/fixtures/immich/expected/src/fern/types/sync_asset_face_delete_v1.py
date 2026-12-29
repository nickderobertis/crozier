

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SyncAssetFaceDeleteV1(UniversalBaseModel):
    asset_face_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="assetFaceId"), pydantic.Field(alias="assetFaceId", description="Asset face ID")
    ]
    """
    Asset face ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
