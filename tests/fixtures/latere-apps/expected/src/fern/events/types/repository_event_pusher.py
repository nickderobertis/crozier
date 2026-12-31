

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RepositoryEventPusher(UniversalBaseModel):
    sub: typing.Optional[str] = pydantic.Field(default=None)
    """
    The subject that pushed, as `<issuer>|<subject>`, which the authorizer is asked about.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
