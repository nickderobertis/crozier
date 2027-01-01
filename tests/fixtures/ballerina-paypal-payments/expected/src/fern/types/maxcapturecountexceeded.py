

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .maxcapturecountexceeded_description import MaxcapturecountexceededDescription
from .maxcapturecountexceeded_issue import MaxcapturecountexceededIssue


class Maxcapturecountexceeded(UniversalBaseModel):
    issue: typing.Optional[MaxcapturecountexceededIssue] = None
    description: typing.Optional[MaxcapturecountexceededDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
