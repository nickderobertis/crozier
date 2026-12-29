

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PolicyModel(UniversalBaseModel):
    version: typing.Optional[str] = pydantic.Field(default=None)
    """
    AWS Policy Version
    """

    policy_document: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    JSON policy document
    """

    policy_sha256: typing.Optional[str] = pydantic.Field(default=None)
    """
    hash of the policy_document json
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
