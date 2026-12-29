

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickAssistCardProtoCardType(enum.StrEnum):
    """
    Card type.
    """

    UNKNOWN_TYPE = "UNKNOWN_TYPE"
    AGENDA = "AGENDA"
    CHANGELISTS = "CHANGELISTS"
    CONFLICTING_MEETINGS = "CONFLICTING_MEETINGS"
    CREATE_NOTES_FOR_MEETING = "CREATE_NOTES_FOR_MEETING"
    CREATE_NOTES_FOR_MEETING_REQUEST = "CREATE_NOTES_FOR_MEETING_REQUEST"
    CUSTOMER_NEWS = "CUSTOMER_NEWS"
    FIND_MEETING_TIME = "FIND_MEETING_TIME"
    NEXT_MEETING = "NEXT_MEETING"
    PERSONALIZED_DOCS = "PERSONALIZED_DOCS"
    TRENDING_DOCS = "TRENDING_DOCS"
    UPCOMING_TRIP = "UPCOMING_TRIP"
    SUMMARY = "SUMMARY"
    MEETINGS = "MEETINGS"
    HOMEPAGE = "HOMEPAGE"
    SHARE_MEETING_DOCS = "SHARE_MEETING_DOCS"
    DISCOVER_PEOPLE = "DISCOVER_PEOPLE"
    HOMEPAGE_V3 = "HOMEPAGE_V3"
    AGENDA_GROUP = "AGENDA_GROUP"
    WORK_IN_PROGRESS = "WORK_IN_PROGRESS"
    GET_AND_KEEP_AHEAD = "GET_AND_KEEP_AHEAD"
    GENERIC_ANSWER_CARD = "GENERIC_ANSWER_CARD"
    THIRD_PARTY_ANSWER_CARD = "THIRD_PARTY_ANSWER_CARD"
    DOMAIN_TRENDING_DOCS = "DOMAIN_TRENDING_DOCS"
    TEAM_TRENDING_DOCS = "TEAM_TRENDING_DOCS"
    DOCUMENT_LIST_ANSWER_CARD = "DOCUMENT_LIST_ANSWER_CARD"
    SUGGESTED_QUERY_ANSWER_CARD = "SUGGESTED_QUERY_ANSWER_CARD"
    PERSON_ANSWER_CARD = "PERSON_ANSWER_CARD"
    RELATED_PEOPLE_ANSWER_CARD = "RELATED_PEOPLE_ANSWER_CARD"
    PERSON_KNOWLEDGE_CARD = "PERSON_KNOWLEDGE_CARD"
    PEOPLE_SEARCH_PROMOTION_CARD = "PEOPLE_SEARCH_PROMOTION_CARD"

    def visit(
        self,
        unknown_type: typing.Callable[[], T_Result],
        agenda: typing.Callable[[], T_Result],
        changelists: typing.Callable[[], T_Result],
        conflicting_meetings: typing.Callable[[], T_Result],
        create_notes_for_meeting: typing.Callable[[], T_Result],
        create_notes_for_meeting_request: typing.Callable[[], T_Result],
        customer_news: typing.Callable[[], T_Result],
        find_meeting_time: typing.Callable[[], T_Result],
        next_meeting: typing.Callable[[], T_Result],
        personalized_docs: typing.Callable[[], T_Result],
        trending_docs: typing.Callable[[], T_Result],
        upcoming_trip: typing.Callable[[], T_Result],
        summary: typing.Callable[[], T_Result],
        meetings: typing.Callable[[], T_Result],
        homepage: typing.Callable[[], T_Result],
        share_meeting_docs: typing.Callable[[], T_Result],
        discover_people: typing.Callable[[], T_Result],
        homepage_v3: typing.Callable[[], T_Result],
        agenda_group: typing.Callable[[], T_Result],
        work_in_progress: typing.Callable[[], T_Result],
        get_and_keep_ahead: typing.Callable[[], T_Result],
        generic_answer_card: typing.Callable[[], T_Result],
        third_party_answer_card: typing.Callable[[], T_Result],
        domain_trending_docs: typing.Callable[[], T_Result],
        team_trending_docs: typing.Callable[[], T_Result],
        document_list_answer_card: typing.Callable[[], T_Result],
        suggested_query_answer_card: typing.Callable[[], T_Result],
        person_answer_card: typing.Callable[[], T_Result],
        related_people_answer_card: typing.Callable[[], T_Result],
        person_knowledge_card: typing.Callable[[], T_Result],
        people_search_promotion_card: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.UNKNOWN_TYPE:
            return unknown_type()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.AGENDA:
            return agenda()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.CHANGELISTS:
            return changelists()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.CONFLICTING_MEETINGS:
            return conflicting_meetings()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.CREATE_NOTES_FOR_MEETING:
            return create_notes_for_meeting()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.CREATE_NOTES_FOR_MEETING_REQUEST:
            return create_notes_for_meeting_request()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.CUSTOMER_NEWS:
            return customer_news()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.FIND_MEETING_TIME:
            return find_meeting_time()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.NEXT_MEETING:
            return next_meeting()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.PERSONALIZED_DOCS:
            return personalized_docs()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.TRENDING_DOCS:
            return trending_docs()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.UPCOMING_TRIP:
            return upcoming_trip()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.SUMMARY:
            return summary()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.MEETINGS:
            return meetings()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.HOMEPAGE:
            return homepage()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.SHARE_MEETING_DOCS:
            return share_meeting_docs()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.DISCOVER_PEOPLE:
            return discover_people()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.HOMEPAGE_V3:
            return homepage_v3()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.AGENDA_GROUP:
            return agenda_group()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.WORK_IN_PROGRESS:
            return work_in_progress()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.GET_AND_KEEP_AHEAD:
            return get_and_keep_ahead()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.GENERIC_ANSWER_CARD:
            return generic_answer_card()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.THIRD_PARTY_ANSWER_CARD:
            return third_party_answer_card()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.DOMAIN_TRENDING_DOCS:
            return domain_trending_docs()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.TEAM_TRENDING_DOCS:
            return team_trending_docs()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.DOCUMENT_LIST_ANSWER_CARD:
            return document_list_answer_card()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.SUGGESTED_QUERY_ANSWER_CARD:
            return suggested_query_answer_card()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.PERSON_ANSWER_CARD:
            return person_answer_card()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.RELATED_PEOPLE_ANSWER_CARD:
            return related_people_answer_card()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.PERSON_KNOWLEDGE_CARD:
            return person_knowledge_card()
        if self is EnterpriseTopazSidekickAssistCardProtoCardType.PEOPLE_SEARCH_PROMOTION_CARD:
            return people_search_promotion_card()
