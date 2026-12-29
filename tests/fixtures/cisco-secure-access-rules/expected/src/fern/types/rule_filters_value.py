

import typing

from .rule_conditions import RuleConditions
from .rule_source_dest_filters import RuleSourceDestFilters

RuleFiltersValue = typing.Union[RuleConditions, RuleSourceDestFilters]
