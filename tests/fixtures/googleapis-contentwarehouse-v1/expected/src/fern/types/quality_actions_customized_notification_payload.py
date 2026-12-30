

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class QualityActionsCustomizedNotificationPayload(UniversalBaseModel):
    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Currently for payload we only support raw string url. More structured options may be added in the future
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
