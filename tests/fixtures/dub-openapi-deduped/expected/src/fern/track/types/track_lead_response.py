

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .track_lead_response_click import TrackLeadResponseClick
from .track_lead_response_customer import TrackLeadResponseCustomer


class TrackLeadResponse(UniversalBaseModel):
    click: TrackLeadResponseClick
    customer: TrackLeadResponseCustomer

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
