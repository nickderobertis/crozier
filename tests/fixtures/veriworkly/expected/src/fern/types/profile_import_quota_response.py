

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .profile_import_quota_response_data import ProfileImportQuotaResponseData


class ProfileImportQuotaResponse(UniversalBaseModel):
    success: bool
    message: str
    data: ProfileImportQuotaResponseData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
