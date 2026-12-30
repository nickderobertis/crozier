

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class StorageGraphBfgAuthorityFeedbackMetadata(UniversalBaseModel):
    """
    go/entity-authority NB: currently all facts associated with Authority Feedback are externally traceable to the requests from which they originate.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
