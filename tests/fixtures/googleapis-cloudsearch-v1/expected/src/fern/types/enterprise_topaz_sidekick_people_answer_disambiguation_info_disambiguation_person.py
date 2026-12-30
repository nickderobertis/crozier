

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class EnterpriseTopazSidekickPeopleAnswerDisambiguationInfoDisambiguationPerson(UniversalBaseModel):
    """
    A person that also matches the query, but was not selected due to a lower affinity with the requesting user.
    """

    person: typing.Optional["EnterpriseTopazSidekickCommonPerson"] = pydantic.Field(default=None)
    """
    The profile of this person.
    """

    query: typing.Optional[str] = pydantic.Field(default=None)
    """
    The query that can be used to produce an answer card with the same attribute, but for this person.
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
    EnterpriseTopazSidekickPeopleAnswerDisambiguationInfoDisambiguationPerson,
    EnterpriseTopazSidekickCommonPerson=EnterpriseTopazSidekickCommonPerson,
)
