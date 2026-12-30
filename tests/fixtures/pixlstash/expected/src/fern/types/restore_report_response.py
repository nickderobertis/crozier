

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RestoreReportResponse(UniversalBaseModel):
    snapshot_id: typing.Optional[int] = None
    resource_type: typing.Optional[str] = None
    resource_id: typing.Optional[int] = None
    missing_files_count: typing.Optional[int] = None
    permanently_deleted_count: typing.Optional[int] = None
    upserted_count: typing.Optional[int] = None
    errors: typing.Optional[typing.Any] = None
    dry_run: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
