

import typing

from .ats_full_report import AtsFullReport
from .ats_restricted_report import AtsRestrictedReport

AtsReport = typing.Union[AtsFullReport, AtsRestrictedReport]
