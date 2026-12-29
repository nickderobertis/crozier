

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .preflight_blocker import PreflightBlocker
from .preflight_check import PreflightCheck
from .preflight_ownership import PreflightOwnership
from .preflight_response_classification import PreflightResponseClassification


class PreflightResponse(UniversalBaseModel):
    blockers: typing.List[PreflightBlocker]
    checks: typing.List[PreflightCheck]
    classification: PreflightResponseClassification
    eligible: bool
    normalized_request: typing.Dict[str, typing.Any]
    ownership: PreflightOwnership
    planned_actions: typing.List[typing.Dict[str, typing.Any]]
    request_id: str
    source_identity: typing.Dict[str, str]
    warnings: typing.List[typing.Dict[str, typing.Any]]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
