

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .v1identities_response_trait import V1IdentitiesResponseTrait
from .v1identities_response_v1flag import V1IdentitiesResponseV1Flag


class V1IdentitiesResponse(UniversalBaseModel):
    """
    `/api/v1/identities/` response.

    Represents the identity created or updated, along with its flags.
    """

    identifier: str
    flags: typing.List[V1IdentitiesResponseV1Flag]
    traits: typing.List[V1IdentitiesResponseTrait]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
