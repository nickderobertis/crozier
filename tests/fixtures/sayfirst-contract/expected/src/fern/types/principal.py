

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .principal_groups_status import PrincipalGroupsStatus


class Principal(UniversalBaseModel):
    """
    The identity a decision is evaluated against and evidence records.
    """

    established_at: str
    established_by: str
    gid: int
    groups: typing.Optional[typing.List[str]] = None
    groups_status: PrincipalGroupsStatus
    kind: str
    name: typing.Optional[str] = None
    reference: str
    uid: int
    unnamed_group_ids: typing.List[int]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
