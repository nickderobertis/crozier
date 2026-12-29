

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .rule_filter_destinations_example import RuleFilterDestinationsExample
from .rule_filter_sources_example import RuleFilterSourcesExample


class RuleSourceDestFilters(UniversalBaseModel):
    """
    The source and destination properties. Use these properties to filter your collection of rules.
    """

    sources: typing.Optional[typing.List[RuleFilterSourcesExample]] = pydantic.Field(default=None)
    """
    The list of sources to filter your collection of rules.
    """

    destinations: typing.Optional[typing.List[RuleFilterDestinationsExample]] = pydantic.Field(default=None)
    """
    The list of destinations to filter your collection of rules.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
