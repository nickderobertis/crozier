

import typing

from .task_arp import TaskArp
from .task_check_http import TaskCheckHttp
from .task_ping import TaskPing

OneOfTask = typing.Union[TaskPing, TaskArp, TaskCheckHttp]
