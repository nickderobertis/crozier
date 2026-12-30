

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ClaimsQuery(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for this claim query
    """

    path: typing.List[str] = pydantic.Field()
    """
    Array representing path to claim in credential
    """

    values: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Expected values for value matching
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
