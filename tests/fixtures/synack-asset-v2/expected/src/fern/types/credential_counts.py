

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CredentialCounts(UniversalBaseModel):
    """
    Credential counts by credential status in context of a user role.
    """

    unchecked: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total of credentials in context of a user role with unchecked status.
    """

    invalid: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total of credentials in context of a user role with invalid status.
    """

    valid: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total of credentials in context of a user role with valid status.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
