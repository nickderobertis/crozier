

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .abac import Abac
from .access_scope import AccessScope
from .organization_token_dto import OrganizationTokenDto
from .user_token_dto import UserTokenDto


class AccessToken(UniversalBaseModel):
    id: str
    ttl: float
    created: str
    user: typing.Optional[UserTokenDto] = None
    organization_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="organizationId"), pydantic.Field(alias="organizationId")
    ] = None
    organization: typing.Optional[OrganizationTokenDto] = None
    abac: typing.List[Abac]
    bearer: typing.Optional[str] = None
    scope: typing.Optional[typing.List[AccessScope]] = None
    organization_descendants: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="organizationDescendants"),
        pydantic.Field(alias="organizationDescendants"),
    ]
    organization_ancestors: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="organizationAncestors"), pydantic.Field(alias="organizationAncestors")
    ]
    organization_insured: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="organizationInsured"), pydantic.Field(alias="organizationInsured")
    ]
    roles: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
