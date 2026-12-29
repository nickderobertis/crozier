

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .resource_flag_category import ResourceFlagCategory
from .resource_flag_severity import ResourceFlagSeverity


class ResourceFlag(UniversalBaseModel):
    """
    A single issue found by the risk scanner, backed by evidence.
    """

    category: ResourceFlagCategory
    severity: ResourceFlagSeverity
    evidence_quote: str
    explanation: str
    suggested_action: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
