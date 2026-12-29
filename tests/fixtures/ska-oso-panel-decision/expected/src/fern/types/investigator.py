

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Investigator(UniversalBaseModel):
    user_id: typing.Optional[str] = None
    given_name: typing.Optional[str] = None
    family_name: typing.Optional[str] = None
    email: typing.Optional[str] = None
    organization: typing.Optional[str] = None
    for_phd: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Is this to count towards a qualification
    """

    status: str = pydantic.Field()
    """
    Status of the invitation sent to co-investigators
    """

    principal_investigator: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Is this a principle investigator for the proposal
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
