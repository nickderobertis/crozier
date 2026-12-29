

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CredentialSetQuery(UniversalBaseModel):
    options: typing.List[typing.List[str]] = pydantic.Field()
    """
    Array of credential ID combinations that satisfy the requirement
    """

    required: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether this credential set is required
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
