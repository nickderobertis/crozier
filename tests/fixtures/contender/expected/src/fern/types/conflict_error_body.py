

import typing

from .application_conflict import ApplicationConflict
from .export_blocked import ExportBlocked

ConflictErrorBody = typing.Union[ApplicationConflict, ExportBlocked]
