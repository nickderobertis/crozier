

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_people_answer_disambiguation_info import (
    EnterpriseTopazSidekickPeopleAnswerDisambiguationInfo,
)
from .enterprise_topaz_sidekick_people_answer_people_answer_card_header import (
    EnterpriseTopazSidekickPeopleAnswerPeopleAnswerCardHeader,
)
from .enterprise_topaz_sidekick_people_answer_related_people_answer_card_relation_type import (
    EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardRelationType,
)
from .enterprise_topaz_sidekick_people_answer_related_people_answer_card_response_status import (
    EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardResponseStatus,
)


class EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCard(UniversalBaseModel):
    """
    An answer card for a list of people that are related to the subject of the query.
    """

    disambiguation_info: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickPeopleAnswerDisambiguationInfo],
        FieldMetadata(alias="disambiguationInfo"),
        pydantic.Field(alias="disambiguationInfo", description="Disambiguation information."),
    ] = None
    """
    Disambiguation information.
    """

    header: typing.Optional[EnterpriseTopazSidekickPeopleAnswerPeopleAnswerCardHeader] = pydantic.Field(default=None)
    """
    The header to display for the card.
    """

    related_people: typing_extensions.Annotated[
        typing.Optional[typing.List["EnterpriseTopazSidekickCommonPerson"]],
        FieldMetadata(alias="relatedPeople"),
        pydantic.Field(alias="relatedPeople", description="A list of people that are related to the query subject."),
    ] = None
    """
    A list of people that are related to the query subject.
    """

    relation_type: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardRelationType],
        FieldMetadata(alias="relationType"),
        pydantic.Field(
            alias="relationType",
            description="Defines the type of relation the list of people have with the subject of the card.",
        ),
    ] = None
    """
    Defines the type of relation the list of people have with the subject of the card.
    """

    response_status: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardResponseStatus],
        FieldMetadata(alias="responseStatus"),
        pydantic.Field(alias="responseStatus", description="The response status."),
    ] = None
    """
    The response status.
    """

    status_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="statusMessage"),
        pydantic.Field(
            alias="statusMessage",
            description="Localized user friendly message to display to the user in the case of missing data or an error.",
        ),
    ] = None
    """
    Localized user friendly message to display to the user in the case of missing data or an error.
    """

    subject: typing.Optional["EnterpriseTopazSidekickCommonPerson"] = pydantic.Field(default=None)
    """
    The profile of the person that was the subject of the query.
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
    EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCard,
    EnterpriseTopazSidekickCommonPerson=EnterpriseTopazSidekickCommonPerson,
)
