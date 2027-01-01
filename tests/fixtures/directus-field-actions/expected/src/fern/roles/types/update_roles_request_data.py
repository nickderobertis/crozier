

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UpdateRolesRequestData(UniversalBaseModel):
    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of the role.
    """

    enforce_tfa: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not this role enforces the use of 2FA.
    """

    external_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID used with external services in SCIM.
    """

    ip_access: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Array of IP addresses that are allowed to connect to the API as a user of this role.
    """

    module_listing: typing.Optional[str] = pydantic.Field(default=None)
    """
    Custom override for the admin app module bar navigation.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the role.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
