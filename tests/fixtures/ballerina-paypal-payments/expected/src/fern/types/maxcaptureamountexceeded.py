

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .maxcaptureamountexceeded_description import MaxcaptureamountexceededDescription
from .maxcaptureamountexceeded_issue import MaxcaptureamountexceededIssue


class Maxcaptureamountexceeded(UniversalBaseModel):
    issue: typing.Optional[MaxcaptureamountexceededIssue] = None
    description: typing.Optional[MaxcaptureamountexceededDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
