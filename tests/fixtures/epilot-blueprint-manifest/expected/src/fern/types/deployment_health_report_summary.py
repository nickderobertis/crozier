

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DeploymentHealthReportSummary(UniversalBaseModel):
    resources_scanned: typing.Optional[int] = None
    unchecked: typing.Optional[int] = None
    errors: typing.Optional[int] = None
    warnings: typing.Optional[int] = None
    infos: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
