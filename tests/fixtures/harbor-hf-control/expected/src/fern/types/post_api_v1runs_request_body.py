

import typing

from .preset_submission import PresetSubmission
from .workbench_submission import WorkbenchSubmission

PostApiV1RunsRequestBody = typing.Union[PresetSubmission, WorkbenchSubmission]
