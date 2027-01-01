

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .parameter_source_priority_item import ParameterSourcePriorityItem
from .parameter_source_sources import ParameterSourceSources


class ParameterSource(UniversalBaseModel):
    """
    Defines how a parameter value should be sourced
    """

    priority: typing.Optional[typing.List[ParameterSourcePriorityItem]] = pydantic.Field(default=None)
    """
    Source types in priority order
    """

    sources: typing.Optional[ParameterSourceSources] = pydantic.Field(default=None)
    """
    Source definitions for the parameter
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
