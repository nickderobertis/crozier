

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_backup_snapshots_response_snapshots_item import GetApiBackupSnapshotsResponseSnapshotsItem


class GetApiBackupSnapshotsResponse(UniversalBaseModel):
    snapshots: typing.Optional[typing.List[GetApiBackupSnapshotsResponseSnapshotsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
