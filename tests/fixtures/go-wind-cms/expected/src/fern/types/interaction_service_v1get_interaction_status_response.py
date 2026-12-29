

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .interaction_service_v1interaction_status import InteractionServiceV1InteractionStatus


class InteractionServiceV1GetInteractionStatusResponse(UniversalBaseModel):
    statuses: typing.Optional[typing.Dict[str, InteractionServiceV1InteractionStatus]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
