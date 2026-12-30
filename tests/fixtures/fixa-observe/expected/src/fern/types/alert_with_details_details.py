

import typing

from .eval_set_alert_details import EvalSetAlertDetails
from .latency_alert_details import LatencyAlertDetails

AlertWithDetailsDetails = typing.Union[LatencyAlertDetails, EvalSetAlertDetails]
