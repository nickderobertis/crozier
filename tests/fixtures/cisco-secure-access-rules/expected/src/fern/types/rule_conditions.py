

import typing

from .rule_conditions_inner import RuleConditionsInner

RuleConditions = typing.List[RuleConditionsInner]
"""
The list of conditions that are set on the rule. Updates to "ReadOnly" attributes are ignored.
"""
