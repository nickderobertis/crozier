

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BodyGetProposalsBatchSkaOsoServicesOsoApiV5PhtPrslsBatchPost(UniversalBaseModel):
    prsl_ids: typing.List[str] = pydantic.Field()
    """
    List of proposal IDs
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
