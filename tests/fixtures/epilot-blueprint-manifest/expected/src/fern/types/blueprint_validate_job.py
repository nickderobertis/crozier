

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, update_forward_refs
from .blueprint_id import BlueprintId
from .blueprint_validate_job_status import BlueprintValidateJobStatus
from .common_blueprint_job_fields import CommonBlueprintJobFields
from .formatted_error import FormattedError


class BlueprintValidateJob(CommonBlueprintJobFields):
    blueprint_id: typing.Optional[BlueprintId] = None
    status: typing.Optional[BlueprintValidateJobStatus] = None
    valid: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Present when status is SUCCESS or FAILED.
    """

    errors: typing.Optional[typing.List[FormattedError]] = pydantic.Field(default=None)
    """
    Present when valid is false.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(BlueprintValidateJob)
