

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DuplicateResolveGroupDto(UniversalBaseModel):
    duplicate_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="duplicateId"), pydantic.Field(alias="duplicateId")
    ]
    keep_asset_ids: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="keepAssetIds"),
        pydantic.Field(alias="keepAssetIds", description="Asset IDs to keep"),
    ]
    """
    Asset IDs to keep
    """

    trash_asset_ids: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="trashAssetIds"),
        pydantic.Field(alias="trashAssetIds", description="Asset IDs to trash or delete"),
    ]
    """
    Asset IDs to trash or delete
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
