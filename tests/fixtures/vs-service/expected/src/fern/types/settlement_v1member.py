

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SettlementV1Member(UniversalBaseModel):
    user_id: str
    role_ids: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Role ids held by this member. "owner" denotes a settlement leader.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
