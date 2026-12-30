

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .access_review_grant import AccessReviewGrant
from .access_review_group import AccessReviewGroup
from .access_review_principal import AccessReviewPrincipal


class AccessReviewPermissions(UniversalBaseModel):
    grants: typing.List[AccessReviewGrant]
    groups: typing.List[AccessReviewGroup]
    principal: AccessReviewPrincipal

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
