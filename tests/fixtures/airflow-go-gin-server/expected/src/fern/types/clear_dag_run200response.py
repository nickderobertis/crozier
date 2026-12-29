

import typing

from .dag_run import DagRun
from .task_instance_collection import TaskInstanceCollection

ClearDagRun200Response = typing.Union[DagRun, TaskInstanceCollection]
