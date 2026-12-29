

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .context_onboarding_candidate import ContextOnboardingCandidate
from .context_onboarding_response_status import ContextOnboardingResponseStatus


class ContextOnboardingResponse(UniversalBaseModel):
    candidates: typing.List[ContextOnboardingCandidate]
    compatibility_generation: int
    completed_collection_id: typing.Optional[str] = None
    evaluated_at: typing.Optional[dt.datetime] = None
    offer_acknowledged: bool
    request_id: str
    selected_vector_configuration_id: typing.Optional[str] = None
    status: ContextOnboardingResponseStatus
    updated_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
