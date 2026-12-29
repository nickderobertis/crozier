

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .experimental_console_list_orgs_response_orgs_item import ExperimentalConsoleListOrgsResponseOrgsItem


class ExperimentalConsoleListOrgsResponse(UniversalBaseModel):
    orgs: typing.List[ExperimentalConsoleListOrgsResponseOrgsItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
