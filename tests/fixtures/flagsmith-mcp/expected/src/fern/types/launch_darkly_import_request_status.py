

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .launch_darkly_import_request_status_result import LaunchDarklyImportRequestStatusResult


class LaunchDarklyImportRequestStatus(UniversalBaseModel):
    requested_environment_count: typing.Optional[int] = None
    requested_flag_count: typing.Optional[int] = None
    deprecated_flag_count: typing.Optional[int] = None
    result: typing.Optional[LaunchDarklyImportRequestStatusResult] = None
    error_messages: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
