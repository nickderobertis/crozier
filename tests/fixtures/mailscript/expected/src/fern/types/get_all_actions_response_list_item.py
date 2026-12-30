

import typing

from .action_combine import ActionCombine
from .action_send import ActionSend

GetAllActionsResponseListItem = typing.Union[ActionSend, ActionCombine]
