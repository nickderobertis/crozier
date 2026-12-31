

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ReleaseWorkflowUploadTrackerConfig(UniversalBaseModel):
    anon: typing.Optional[bool] = None
    channel: typing.Optional[str] = None
    draft: typing.Optional[bool] = None
    modq: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
