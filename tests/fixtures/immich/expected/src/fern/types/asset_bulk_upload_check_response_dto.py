

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .asset_bulk_upload_check_result import AssetBulkUploadCheckResult


class AssetBulkUploadCheckResponseDto(UniversalBaseModel):
    results: typing.List[AssetBulkUploadCheckResult] = pydantic.Field()
    """
    Upload check results
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
