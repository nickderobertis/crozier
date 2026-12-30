

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefEntityLinkSourceType(enum.StrEnum):
    UNKNOWN_LINK_SOURCE = "UNKNOWN_LINK_SOURCE"
    REFERENCE_PAGE_MENTIONS = "REFERENCE_PAGE_MENTIONS"
    OYSTER_RELATIONS = "OYSTER_RELATIONS"
    TYPE_BASED_LINKS = "TYPE_BASED_LINKS"
    TIME_LINKS = "TIME_LINKS"
    COMPOUND_LINKS = "COMPOUND_LINKS"
    HUMAN_LANGUAGE_LINKS = "HUMAN_LANGUAGE_LINKS"
    NEW_TOPIC_PROPERTY = "NEW_TOPIC_PROPERTY"
    EXPERIMENTAL_LINKS = "EXPERIMENTAL_LINKS"
    PERSONAL_LINKS = "PERSONAL_LINKS"
    EBSE = "EBSE"

    def visit(
        self,
        unknown_link_source: typing.Callable[[], T_Result],
        reference_page_mentions: typing.Callable[[], T_Result],
        oyster_relations: typing.Callable[[], T_Result],
        type_based_links: typing.Callable[[], T_Result],
        time_links: typing.Callable[[], T_Result],
        compound_links: typing.Callable[[], T_Result],
        human_language_links: typing.Callable[[], T_Result],
        new_topic_property: typing.Callable[[], T_Result],
        experimental_links: typing.Callable[[], T_Result],
        personal_links: typing.Callable[[], T_Result],
        ebse: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefEntityLinkSourceType.UNKNOWN_LINK_SOURCE:
            return unknown_link_source()
        if self is RepositoryWebrefEntityLinkSourceType.REFERENCE_PAGE_MENTIONS:
            return reference_page_mentions()
        if self is RepositoryWebrefEntityLinkSourceType.OYSTER_RELATIONS:
            return oyster_relations()
        if self is RepositoryWebrefEntityLinkSourceType.TYPE_BASED_LINKS:
            return type_based_links()
        if self is RepositoryWebrefEntityLinkSourceType.TIME_LINKS:
            return time_links()
        if self is RepositoryWebrefEntityLinkSourceType.COMPOUND_LINKS:
            return compound_links()
        if self is RepositoryWebrefEntityLinkSourceType.HUMAN_LANGUAGE_LINKS:
            return human_language_links()
        if self is RepositoryWebrefEntityLinkSourceType.NEW_TOPIC_PROPERTY:
            return new_topic_property()
        if self is RepositoryWebrefEntityLinkSourceType.EXPERIMENTAL_LINKS:
            return experimental_links()
        if self is RepositoryWebrefEntityLinkSourceType.PERSONAL_LINKS:
            return personal_links()
        if self is RepositoryWebrefEntityLinkSourceType.EBSE:
            return ebse()
