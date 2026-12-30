

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_outputs_output import RunOutputsOutput


class RunResponse(UniversalBaseModel):
    """
    Run response schema.
    """

    outputs: typing.Optional[typing.List[RunOutputsOutput]] = None
    session_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
