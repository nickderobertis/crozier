

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_reject_reason import AssetRejectReason
from .asset_upload_action import AssetUploadAction


class AssetBulkUploadCheckResult(UniversalBaseModel):
    action: AssetUploadAction
    asset_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="assetId"),
        pydantic.Field(alias="assetId", description="Existing asset ID if duplicate"),
    ] = None
    """
    Existing asset ID if duplicate
    """

    id: str = pydantic.Field()
    """
    Client-side identifier echoed from the request to match results to inputs
    """

    is_trashed: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isTrashed"),
        pydantic.Field(alias="isTrashed", description="Whether existing asset is trashed"),
    ] = None
    """
    Whether existing asset is trashed
    """

    reason: typing.Optional[AssetRejectReason] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
