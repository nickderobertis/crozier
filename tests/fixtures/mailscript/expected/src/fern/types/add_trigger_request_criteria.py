

import typing

from .criteria import Criteria
from .criteria_operand import CriteriaOperand

AddTriggerRequestCriteria = typing.Union[Criteria, CriteriaOperand]
