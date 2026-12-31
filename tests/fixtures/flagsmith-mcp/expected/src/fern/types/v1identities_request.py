

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .v1identities_request_trait_input import V1IdentitiesRequestTraitInput


class V1IdentitiesRequest(UniversalBaseModel):
    """
    `/api/v1/identities/` request.

    Used to retrieve flags for an identity and store its traits.
    """

    identifier: str
    traits: typing.Optional[typing.List[V1IdentitiesRequestTraitInput]] = None
    transient: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
