

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefEntityNameSourceType(enum.StrEnum):
    """
    Describes where the data comes from.
    """

    SOURCE_TITLE = "SOURCE_TITLE"
    SOURCE_QUERY = "SOURCE_QUERY"
    SOURCE_ANCHOR = "SOURCE_ANCHOR"
    PRODUCT_TITLE = "PRODUCT_TITLE"
    PRODUCT_QUERY = "PRODUCT_QUERY"
    COMMON_NGRAM_CONCEPT_BOOST = "COMMON_NGRAM_CONCEPT_BOOST"
    FREEBASE_NAME = "FREEBASE_NAME"
    TYPE_BASED_INVERSE_DEMOTION_FACTOR = "TYPE_BASED_INVERSE_DEMOTION_FACTOR"
    STRONG_IDENTIFIER = "STRONG_IDENTIFIER"
    UNTRUSTED_ANCHOR = "UNTRUSTED_ANCHOR"
    PERSON_NAME = "PERSON_NAME"
    OYSTER_NAME = "OYSTER_NAME"
    UNTRUSTED_QUERY = "UNTRUSTED_QUERY"
    OYSTER_NAME_DERIVED = "OYSTER_NAME_DERIVED"
    RELATED_CONTEXT = "RELATED_CONTEXT"
    WIKI_DESCRIPTION = "WIKI_DESCRIPTION"
    WIKI_INFOBOX = "WIKI_INFOBOX"
    FREEBASE_PROPERTY = "FREEBASE_PROPERTY"
    WIKI_IS_A_TYPE = "WIKI_IS_A_TYPE"
    OYSTER_TYPE = "OYSTER_TYPE"
    OYSTER_ADDRESS = "OYSTER_ADDRESS"
    SOURCE_MODEL = "SOURCE_MODEL"
    LEAKED_NAME_DEMOTION = "LEAKED_NAME_DEMOTION"
    PRODUCT_TITLE_VARIATION = "PRODUCT_TITLE_VARIATION"
    TRUSTED_NAME = "TRUSTED_NAME"
    SUBSET_NAME = "SUBSET_NAME"
    UNTRUSTED_COOCCURRENCE_NAME = "UNTRUSTED_COOCCURRENCE_NAME"
    RESULTS_ENTITIES_QUERY = "RESULTS_ENTITIES_QUERY"
    RELATED_ENTITIES_NGRAM = "RELATED_ENTITIES_NGRAM"
    CLIENT_PROVIDED_NAME = "CLIENT_PROVIDED_NAME"
    GENERATED_CONTAINING_CONTEXT = "GENERATED_CONTAINING_CONTEXT"
    DOC_NAME_AGGREGATES = "DOC_NAME_AGGREGATES"
    QUERY_NAME_AGGREGATES = "QUERY_NAME_AGGREGATES"
    SOURCE_LEARNED_QUERY = "SOURCE_LEARNED_QUERY"
    COMPANY_OR_WEBSITE_DERIVED_NAME = "COMPANY_OR_WEBSITE_DERIVED_NAME"
    GENERATED_SPARSE_CONTEXT = "GENERATED_SPARSE_CONTEXT"
    GENERATED_ARTIFICIAL_CONTEXT = "GENERATED_ARTIFICIAL_CONTEXT"
    GENERATED_S2CELL_CONTEXT = "GENERATED_S2CELL_CONTEXT"

    def visit(
        self,
        source_title: typing.Callable[[], T_Result],
        source_query: typing.Callable[[], T_Result],
        source_anchor: typing.Callable[[], T_Result],
        product_title: typing.Callable[[], T_Result],
        product_query: typing.Callable[[], T_Result],
        common_ngram_concept_boost: typing.Callable[[], T_Result],
        freebase_name: typing.Callable[[], T_Result],
        type_based_inverse_demotion_factor: typing.Callable[[], T_Result],
        strong_identifier: typing.Callable[[], T_Result],
        untrusted_anchor: typing.Callable[[], T_Result],
        person_name: typing.Callable[[], T_Result],
        oyster_name: typing.Callable[[], T_Result],
        untrusted_query: typing.Callable[[], T_Result],
        oyster_name_derived: typing.Callable[[], T_Result],
        related_context: typing.Callable[[], T_Result],
        wiki_description: typing.Callable[[], T_Result],
        wiki_infobox: typing.Callable[[], T_Result],
        freebase_property: typing.Callable[[], T_Result],
        wiki_is_a_type: typing.Callable[[], T_Result],
        oyster_type: typing.Callable[[], T_Result],
        oyster_address: typing.Callable[[], T_Result],
        source_model: typing.Callable[[], T_Result],
        leaked_name_demotion: typing.Callable[[], T_Result],
        product_title_variation: typing.Callable[[], T_Result],
        trusted_name: typing.Callable[[], T_Result],
        subset_name: typing.Callable[[], T_Result],
        untrusted_cooccurrence_name: typing.Callable[[], T_Result],
        results_entities_query: typing.Callable[[], T_Result],
        related_entities_ngram: typing.Callable[[], T_Result],
        client_provided_name: typing.Callable[[], T_Result],
        generated_containing_context: typing.Callable[[], T_Result],
        doc_name_aggregates: typing.Callable[[], T_Result],
        query_name_aggregates: typing.Callable[[], T_Result],
        source_learned_query: typing.Callable[[], T_Result],
        company_or_website_derived_name: typing.Callable[[], T_Result],
        generated_sparse_context: typing.Callable[[], T_Result],
        generated_artificial_context: typing.Callable[[], T_Result],
        generated_s2cell_context: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefEntityNameSourceType.SOURCE_TITLE:
            return source_title()
        if self is RepositoryWebrefEntityNameSourceType.SOURCE_QUERY:
            return source_query()
        if self is RepositoryWebrefEntityNameSourceType.SOURCE_ANCHOR:
            return source_anchor()
        if self is RepositoryWebrefEntityNameSourceType.PRODUCT_TITLE:
            return product_title()
        if self is RepositoryWebrefEntityNameSourceType.PRODUCT_QUERY:
            return product_query()
        if self is RepositoryWebrefEntityNameSourceType.COMMON_NGRAM_CONCEPT_BOOST:
            return common_ngram_concept_boost()
        if self is RepositoryWebrefEntityNameSourceType.FREEBASE_NAME:
            return freebase_name()
        if self is RepositoryWebrefEntityNameSourceType.TYPE_BASED_INVERSE_DEMOTION_FACTOR:
            return type_based_inverse_demotion_factor()
        if self is RepositoryWebrefEntityNameSourceType.STRONG_IDENTIFIER:
            return strong_identifier()
        if self is RepositoryWebrefEntityNameSourceType.UNTRUSTED_ANCHOR:
            return untrusted_anchor()
        if self is RepositoryWebrefEntityNameSourceType.PERSON_NAME:
            return person_name()
        if self is RepositoryWebrefEntityNameSourceType.OYSTER_NAME:
            return oyster_name()
        if self is RepositoryWebrefEntityNameSourceType.UNTRUSTED_QUERY:
            return untrusted_query()
        if self is RepositoryWebrefEntityNameSourceType.OYSTER_NAME_DERIVED:
            return oyster_name_derived()
        if self is RepositoryWebrefEntityNameSourceType.RELATED_CONTEXT:
            return related_context()
        if self is RepositoryWebrefEntityNameSourceType.WIKI_DESCRIPTION:
            return wiki_description()
        if self is RepositoryWebrefEntityNameSourceType.WIKI_INFOBOX:
            return wiki_infobox()
        if self is RepositoryWebrefEntityNameSourceType.FREEBASE_PROPERTY:
            return freebase_property()
        if self is RepositoryWebrefEntityNameSourceType.WIKI_IS_A_TYPE:
            return wiki_is_a_type()
        if self is RepositoryWebrefEntityNameSourceType.OYSTER_TYPE:
            return oyster_type()
        if self is RepositoryWebrefEntityNameSourceType.OYSTER_ADDRESS:
            return oyster_address()
        if self is RepositoryWebrefEntityNameSourceType.SOURCE_MODEL:
            return source_model()
        if self is RepositoryWebrefEntityNameSourceType.LEAKED_NAME_DEMOTION:
            return leaked_name_demotion()
        if self is RepositoryWebrefEntityNameSourceType.PRODUCT_TITLE_VARIATION:
            return product_title_variation()
        if self is RepositoryWebrefEntityNameSourceType.TRUSTED_NAME:
            return trusted_name()
        if self is RepositoryWebrefEntityNameSourceType.SUBSET_NAME:
            return subset_name()
        if self is RepositoryWebrefEntityNameSourceType.UNTRUSTED_COOCCURRENCE_NAME:
            return untrusted_cooccurrence_name()
        if self is RepositoryWebrefEntityNameSourceType.RESULTS_ENTITIES_QUERY:
            return results_entities_query()
        if self is RepositoryWebrefEntityNameSourceType.RELATED_ENTITIES_NGRAM:
            return related_entities_ngram()
        if self is RepositoryWebrefEntityNameSourceType.CLIENT_PROVIDED_NAME:
            return client_provided_name()
        if self is RepositoryWebrefEntityNameSourceType.GENERATED_CONTAINING_CONTEXT:
            return generated_containing_context()
        if self is RepositoryWebrefEntityNameSourceType.DOC_NAME_AGGREGATES:
            return doc_name_aggregates()
        if self is RepositoryWebrefEntityNameSourceType.QUERY_NAME_AGGREGATES:
            return query_name_aggregates()
        if self is RepositoryWebrefEntityNameSourceType.SOURCE_LEARNED_QUERY:
            return source_learned_query()
        if self is RepositoryWebrefEntityNameSourceType.COMPANY_OR_WEBSITE_DERIVED_NAME:
            return company_or_website_derived_name()
        if self is RepositoryWebrefEntityNameSourceType.GENERATED_SPARSE_CONTEXT:
            return generated_sparse_context()
        if self is RepositoryWebrefEntityNameSourceType.GENERATED_ARTIFICIAL_CONTEXT:
            return generated_artificial_context()
        if self is RepositoryWebrefEntityNameSourceType.GENERATED_S2CELL_CONTEXT:
            return generated_s2cell_context()
