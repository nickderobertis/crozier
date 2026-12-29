

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v1agents_response_agents_item import GetApiV1AgentsResponseAgentsItem


class GetApiV1AgentsResponse(UniversalBaseModel):
    harbor_revision: str
    agents: typing.List[GetApiV1AgentsResponseAgentsItem]
    job_schema: typing.Dict[str, typing.Any]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
