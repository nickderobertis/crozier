

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WorkloadSpecConfidentialService(UniversalBaseModel):
    confidential_session_hash: str
    service_id: str
    request_envelope: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Encrypted request envelope for the confidential session.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
