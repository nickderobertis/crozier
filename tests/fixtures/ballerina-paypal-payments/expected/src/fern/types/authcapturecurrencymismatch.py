

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .authcapturecurrencymismatch_description import AuthcapturecurrencymismatchDescription
from .authcapturecurrencymismatch_issue import AuthcapturecurrencymismatchIssue


class Authcapturecurrencymismatch(UniversalBaseModel):
    issue: typing.Optional[AuthcapturecurrencymismatchIssue] = None
    description: typing.Optional[AuthcapturecurrencymismatchDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
