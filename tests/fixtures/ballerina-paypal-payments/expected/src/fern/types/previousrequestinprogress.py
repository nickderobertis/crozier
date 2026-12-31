

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .previousrequestinprogress_description import PreviousrequestinprogressDescription
from .previousrequestinprogress_issue import PreviousrequestinprogressIssue


class Previousrequestinprogress(UniversalBaseModel):
    issue: typing.Optional[PreviousrequestinprogressIssue] = None
    description: typing.Optional[PreviousrequestinprogressDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
