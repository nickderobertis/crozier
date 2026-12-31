

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .organisation_serializer_basic import OrganisationSerializerBasic
from .role_enum import RoleEnum


class UserOrganisation(UniversalBaseModel):
    role: RoleEnum
    organisation: typing.Optional[OrganisationSerializerBasic] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
