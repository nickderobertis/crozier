

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class EnterpriseTopazSidekickPeopleDisambiguationCard(UniversalBaseModel):
    person: typing.Optional[typing.List["EnterpriseTopazSidekickCommonPerson"]] = pydantic.Field(default=None)
    """
    Candidate persons for the query.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .enterprise_topaz_sidekick_common_person import EnterpriseTopazSidekickCommonPerson

update_forward_refs(
    EnterpriseTopazSidekickPeopleDisambiguationCard,
    EnterpriseTopazSidekickCommonPerson=EnterpriseTopazSidekickCommonPerson,
)
