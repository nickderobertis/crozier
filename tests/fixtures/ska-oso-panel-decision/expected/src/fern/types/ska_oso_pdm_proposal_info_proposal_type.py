

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SkaOsoPdmProposalInfoProposalType(UniversalBaseModel):
    """
    Represents the categories of a proposal.
    """

    main_type: str = pydantic.Field()
    """
    Type of the proposal
    """

    attributes: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Optional sub-type of the proposal
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
