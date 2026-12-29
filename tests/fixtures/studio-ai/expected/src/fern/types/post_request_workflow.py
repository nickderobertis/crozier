

import typing

from .workflow_step import WorkflowStep

PostRequestWorkflow = typing.Union[WorkflowStep, typing.List[WorkflowStep]]
