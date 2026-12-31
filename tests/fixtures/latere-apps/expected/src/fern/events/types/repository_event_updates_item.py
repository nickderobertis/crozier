

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RepositoryEventUpdatesItem(UniversalBaseModel):
    after: typing.Optional[str] = pydantic.Field(default=None)
    """
    The commit the reference names after the push; empty or all zeros when the push deleted it.
    """

    before: typing.Optional[str] = None
    forced: typing.Optional[bool] = None
    ref: typing.Optional[str] = pydantic.Field(default=None)
    """
    The full reference name.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
