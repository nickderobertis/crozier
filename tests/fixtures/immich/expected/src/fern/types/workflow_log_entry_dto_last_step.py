

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WorkflowLogEntryDtoLastStep(UniversalBaseModel):
    """
    Last step ran, if the workflow ended early
    """

    index: int = pydantic.Field()
    """
    Index of the step in the workflow
    """

    method: str = pydantic.Field()
    """
    Method of the step
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
