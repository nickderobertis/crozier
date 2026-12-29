

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .eval_log_line import EvalLogLine


class EvalLogsResponse(UniversalBaseModel):
    """
    Response containing evaluation subprocess stdout/stderr output.
    """

    lines: typing.List[EvalLogLine]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
