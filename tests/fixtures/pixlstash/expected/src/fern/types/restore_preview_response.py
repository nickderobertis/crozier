

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .restore_preview_resource import RestorePreviewResource
from .restore_preview_snapshot import RestorePreviewSnapshot


class RestorePreviewResponse(UniversalBaseModel):
    snapshot: typing.Optional[RestorePreviewSnapshot] = None
    resources: typing.Optional[typing.List[RestorePreviewResource]] = None
    summary: typing.Optional[typing.Any] = None
    warnings: typing.Optional[typing.Any] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
