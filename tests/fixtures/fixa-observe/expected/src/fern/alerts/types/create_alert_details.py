

import typing

from ...types.eval_set_alert_details import EvalSetAlertDetails
from ...types.latency_alert_details import LatencyAlertDetails

CreateAlertDetails = typing.Union[LatencyAlertDetails, EvalSetAlertDetails]
