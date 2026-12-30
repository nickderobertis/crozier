

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SecurityCredentialsCloudPrincipalProto(UniversalBaseModel):
    """
    Principal associated with a Cloud Principal representing third party user.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Format: "{identity-pool}:{subject}#" Details: go/cloud-principal-identifiers
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
