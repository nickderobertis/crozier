

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefPreprocessingNameVariantSignalsSource(enum.StrEnum):
    """
    The source of this NameVariantSignals proto
    """

    INVALID = "INVALID"
    KG = "KG"
    KG_NAME = "KG_NAME"
    KG_ALIAS = "KG_ALIAS"
    KG_ISBN13 = "KG_ISBN13"
    KG_GTIN = "KG_GTIN"
    KG_STOCK_TICKER = "KG_STOCK_TICKER"
    KG_AVIATION = "KG_AVIATION"
    KG_TRUSTED_ALIAS = "KG_TRUSTED_ALIAS"
    KG_CHEMICAL_SYMBOL = "KG_CHEMICAL_SYMBOL"
    KG_RADIO_STATION = "KG_RADIO_STATION"
    KG_REVERSE_UNIQUE_PROPERTY = "KG_REVERSE_UNIQUE_PROPERTY"
    KG_TRANSIT_STATION_CODE = "KG_TRANSIT_STATION_CODE"
    KG_SYMBOL = "KG_SYMBOL"
    KG_ALLCAPS_NAME = "KG_ALLCAPS_NAME"
    KG_NICKNAME = "KG_NICKNAME"
    KG_WORDGRAPH_NAME = "KG_WORDGRAPH_NAME"
    KG_SOCIAL_PROFILE_ID = "KG_SOCIAL_PROFILE_ID"
    KG_SOCIAL_PROFILE_SITECHUNK = "KG_SOCIAL_PROFILE_SITECHUNK"
    ENTITY_NAME_TRANSLATIONS_GENERATOR = "ENTITY_NAME_TRANSLATIONS_GENERATOR"
    MAPFACTS = "MAPFACTS"
    MAPFACTS_PHONENUMBER = "MAPFACTS_PHONENUMBER"
    MAPFACTS_STREET_NAME_GENERATOR = "MAPFACTS_STREET_NAME_GENERATOR"
    MAPFACTS_FUZZY_PHONENUMBER = "MAPFACTS_FUZZY_PHONENUMBER"
    MAPFACTS_NAME_GENERATOR = "MAPFACTS_NAME_GENERATOR"
    MAPFACTS_GEOCODES_ADDRESS_LINES = "MAPFACTS_GEOCODES_ADDRESS_LINES"
    MAPFACTS_GEOCODES_UNLINKED = "MAPFACTS_GEOCODES_UNLINKED"
    MAPFACTS_TRIMMED_POSTAL_CODE = "MAPFACTS_TRIMMED_POSTAL_CODE"
    MAPFACTS_MERGED_POSTAL_CODE = "MAPFACTS_MERGED_POSTAL_CODE"
    MAPFACTS_POSTAL_CODE_WITH_COUNTRY_CODE = "MAPFACTS_POSTAL_CODE_WITH_COUNTRY_CODE"
    MAPFACTS_TRANSIT_LINE_NAME_GENERATOR = "MAPFACTS_TRANSIT_LINE_NAME_GENERATOR"
    MAPFACTS_HOUSE_ID = "MAPFACTS_HOUSE_ID"
    CDOCS = "CDOCS"
    CDOCS_ANCHOR = "CDOCS_ANCHOR"
    CDOCS_NAVBOOST = "CDOCS_NAVBOOST"
    CDOCS_REFERENCE_PAGE_URL = "CDOCS_REFERENCE_PAGE_URL"
    WIKIJOINS = "WIKIJOINS"
    WIKIDATA_AKA = "WIKIDATA_AKA"
    WIKIDATA_LABEL = "WIKIDATA_LABEL"
    PRODUCT = "PRODUCT"
    PRODUCT_TITLE = "PRODUCT_TITLE"
    PRODUCT_MANUFACTURER_PART_NUMBER = "PRODUCT_MANUFACTURER_PART_NUMBER"
    PRODUCT_MODEL_VARIATION = "PRODUCT_MODEL_VARIATION"
    PRODUCT_COMPANY_OR_BRAND_STRIPPING = "PRODUCT_COMPANY_OR_BRAND_STRIPPING"
    PRODUCT_AGGRESSIVE_STRIP = "PRODUCT_AGGRESSIVE_STRIP"
    PRODUCT_AGGRESSIVE_BRAND_STRIP = "PRODUCT_AGGRESSIVE_BRAND_STRIP"
    SCORER = "SCORER"
    SCORER_CATEGORICAL_NAME_SUPPRESSOR = "SCORER_CATEGORICAL_NAME_SUPPRESSOR"
    SCORER_BAD_SUBNAME_DEMOTION = "SCORER_BAD_SUBNAME_DEMOTION"
    SCORER_YEAR_NAME_DEMOTION = "SCORER_YEAR_NAME_DEMOTION"
    SCORER_NAME_BLACKLIST = "SCORER_NAME_BLACKLIST"
    NAME_LEAKAGE_PREVENTION = "NAME_LEAKAGE_PREVENTION"
    INCOMPATIBLE_NUMBER_DEMOTION = "INCOMPATIBLE_NUMBER_DEMOTION"
    BAD_STRIPPED_NAME = "BAD_STRIPPED_NAME"
    BAD_FRINGE_NAME = "BAD_FRINGE_NAME"
    BAD_PERSON_NAME = "BAD_PERSON_NAME"
    PERSON_NAME_GENERATOR = "PERSON_NAME_GENERATOR"
    PERSON_NAME_GENERATOR_WITH_INITIALS = "PERSON_NAME_GENERATOR_WITH_INITIALS"
    INJECTED = "INJECTED"
    AFFIXED_NAME_GENERATOR = "AFFIXED_NAME_GENERATOR"
    BUSINESS_SUFFIX_STRIPPED_NAME = "BUSINESS_SUFFIX_STRIPPED_NAME"
    CHAIN_NAME_GENERATOR = "CHAIN_NAME_GENERATOR"
    LOCATION_STRIPPED_NAME = "LOCATION_STRIPPED_NAME"
    PUNCTUATION_STRIPPED_NAME = "PUNCTUATION_STRIPPED_NAME"
    LEXICON_GENERATOR = "LEXICON_GENERATOR"
    COMPOUND_NAME = "COMPOUND_NAME"
    INDIC_NORMALIZER = "INDIC_NORMALIZER"
    STRIP_FIRST_STOPWORD = "STRIP_FIRST_STOPWORD"
    MIX_CASE_NORMALIZE = "MIX_CASE_NORMALIZE"
    MOVIE_YEAR = "MOVIE_YEAR"
    STRIP_IMPLICATION = "STRIP_IMPLICATION"
    MIX_STRIP = "MIX_STRIP"
    OYSTER_NAME = "OYSTER_NAME"
    STRIP_WIKI = "STRIP_WIKI"
    CIVICS_NAME_GENERATOR = "CIVICS_NAME_GENERATOR"
    STRIPPED_THEATER_NAME = "STRIPPED_THEATER_NAME"
    NUMBER_VARIANT_GENERATOR = "NUMBER_VARIANT_GENERATOR"
    PERSONAL_MEDIA_NAME_GENERATOR = "PERSONAL_MEDIA_NAME_GENERATOR"
    MRF_INDEXING_NAME_TV_SHOWS = "MRF_INDEXING_NAME_TV_SHOWS"
    MATCH_WITH_MIDDLE_INITIALS = "MATCH_WITH_MIDDLE_INITIALS"
    COMBINED = "COMBINED"

    def visit(
        self,
        invalid: typing.Callable[[], T_Result],
        kg: typing.Callable[[], T_Result],
        kg_name: typing.Callable[[], T_Result],
        kg_alias: typing.Callable[[], T_Result],
        kg_isbn13: typing.Callable[[], T_Result],
        kg_gtin: typing.Callable[[], T_Result],
        kg_stock_ticker: typing.Callable[[], T_Result],
        kg_aviation: typing.Callable[[], T_Result],
        kg_trusted_alias: typing.Callable[[], T_Result],
        kg_chemical_symbol: typing.Callable[[], T_Result],
        kg_radio_station: typing.Callable[[], T_Result],
        kg_reverse_unique_property: typing.Callable[[], T_Result],
        kg_transit_station_code: typing.Callable[[], T_Result],
        kg_symbol: typing.Callable[[], T_Result],
        kg_allcaps_name: typing.Callable[[], T_Result],
        kg_nickname: typing.Callable[[], T_Result],
        kg_wordgraph_name: typing.Callable[[], T_Result],
        kg_social_profile_id: typing.Callable[[], T_Result],
        kg_social_profile_sitechunk: typing.Callable[[], T_Result],
        entity_name_translations_generator: typing.Callable[[], T_Result],
        mapfacts: typing.Callable[[], T_Result],
        mapfacts_phonenumber: typing.Callable[[], T_Result],
        mapfacts_street_name_generator: typing.Callable[[], T_Result],
        mapfacts_fuzzy_phonenumber: typing.Callable[[], T_Result],
        mapfacts_name_generator: typing.Callable[[], T_Result],
        mapfacts_geocodes_address_lines: typing.Callable[[], T_Result],
        mapfacts_geocodes_unlinked: typing.Callable[[], T_Result],
        mapfacts_trimmed_postal_code: typing.Callable[[], T_Result],
        mapfacts_merged_postal_code: typing.Callable[[], T_Result],
        mapfacts_postal_code_with_country_code: typing.Callable[[], T_Result],
        mapfacts_transit_line_name_generator: typing.Callable[[], T_Result],
        mapfacts_house_id: typing.Callable[[], T_Result],
        cdocs: typing.Callable[[], T_Result],
        cdocs_anchor: typing.Callable[[], T_Result],
        cdocs_navboost: typing.Callable[[], T_Result],
        cdocs_reference_page_url: typing.Callable[[], T_Result],
        wikijoins: typing.Callable[[], T_Result],
        wikidata_aka: typing.Callable[[], T_Result],
        wikidata_label: typing.Callable[[], T_Result],
        product: typing.Callable[[], T_Result],
        product_title: typing.Callable[[], T_Result],
        product_manufacturer_part_number: typing.Callable[[], T_Result],
        product_model_variation: typing.Callable[[], T_Result],
        product_company_or_brand_stripping: typing.Callable[[], T_Result],
        product_aggressive_strip: typing.Callable[[], T_Result],
        product_aggressive_brand_strip: typing.Callable[[], T_Result],
        scorer: typing.Callable[[], T_Result],
        scorer_categorical_name_suppressor: typing.Callable[[], T_Result],
        scorer_bad_subname_demotion: typing.Callable[[], T_Result],
        scorer_year_name_demotion: typing.Callable[[], T_Result],
        scorer_name_blacklist: typing.Callable[[], T_Result],
        name_leakage_prevention: typing.Callable[[], T_Result],
        incompatible_number_demotion: typing.Callable[[], T_Result],
        bad_stripped_name: typing.Callable[[], T_Result],
        bad_fringe_name: typing.Callable[[], T_Result],
        bad_person_name: typing.Callable[[], T_Result],
        person_name_generator: typing.Callable[[], T_Result],
        person_name_generator_with_initials: typing.Callable[[], T_Result],
        injected: typing.Callable[[], T_Result],
        affixed_name_generator: typing.Callable[[], T_Result],
        business_suffix_stripped_name: typing.Callable[[], T_Result],
        chain_name_generator: typing.Callable[[], T_Result],
        location_stripped_name: typing.Callable[[], T_Result],
        punctuation_stripped_name: typing.Callable[[], T_Result],
        lexicon_generator: typing.Callable[[], T_Result],
        compound_name: typing.Callable[[], T_Result],
        indic_normalizer: typing.Callable[[], T_Result],
        strip_first_stopword: typing.Callable[[], T_Result],
        mix_case_normalize: typing.Callable[[], T_Result],
        movie_year: typing.Callable[[], T_Result],
        strip_implication: typing.Callable[[], T_Result],
        mix_strip: typing.Callable[[], T_Result],
        oyster_name: typing.Callable[[], T_Result],
        strip_wiki: typing.Callable[[], T_Result],
        civics_name_generator: typing.Callable[[], T_Result],
        stripped_theater_name: typing.Callable[[], T_Result],
        number_variant_generator: typing.Callable[[], T_Result],
        personal_media_name_generator: typing.Callable[[], T_Result],
        mrf_indexing_name_tv_shows: typing.Callable[[], T_Result],
        match_with_middle_initials: typing.Callable[[], T_Result],
        combined: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.INVALID:
            return invalid()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.KG:
            return kg()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.KG_NAME:
            return kg_name()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.KG_ALIAS:
            return kg_alias()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.KG_ISBN13:
            return kg_isbn13()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.KG_GTIN:
            return kg_gtin()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.KG_STOCK_TICKER:
            return kg_stock_ticker()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.KG_AVIATION:
            return kg_aviation()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.KG_TRUSTED_ALIAS:
            return kg_trusted_alias()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.KG_CHEMICAL_SYMBOL:
            return kg_chemical_symbol()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.KG_RADIO_STATION:
            return kg_radio_station()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.KG_REVERSE_UNIQUE_PROPERTY:
            return kg_reverse_unique_property()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.KG_TRANSIT_STATION_CODE:
            return kg_transit_station_code()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.KG_SYMBOL:
            return kg_symbol()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.KG_ALLCAPS_NAME:
            return kg_allcaps_name()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.KG_NICKNAME:
            return kg_nickname()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.KG_WORDGRAPH_NAME:
            return kg_wordgraph_name()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.KG_SOCIAL_PROFILE_ID:
            return kg_social_profile_id()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.KG_SOCIAL_PROFILE_SITECHUNK:
            return kg_social_profile_sitechunk()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.ENTITY_NAME_TRANSLATIONS_GENERATOR:
            return entity_name_translations_generator()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.MAPFACTS:
            return mapfacts()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.MAPFACTS_PHONENUMBER:
            return mapfacts_phonenumber()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.MAPFACTS_STREET_NAME_GENERATOR:
            return mapfacts_street_name_generator()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.MAPFACTS_FUZZY_PHONENUMBER:
            return mapfacts_fuzzy_phonenumber()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.MAPFACTS_NAME_GENERATOR:
            return mapfacts_name_generator()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.MAPFACTS_GEOCODES_ADDRESS_LINES:
            return mapfacts_geocodes_address_lines()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.MAPFACTS_GEOCODES_UNLINKED:
            return mapfacts_geocodes_unlinked()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.MAPFACTS_TRIMMED_POSTAL_CODE:
            return mapfacts_trimmed_postal_code()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.MAPFACTS_MERGED_POSTAL_CODE:
            return mapfacts_merged_postal_code()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.MAPFACTS_POSTAL_CODE_WITH_COUNTRY_CODE:
            return mapfacts_postal_code_with_country_code()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.MAPFACTS_TRANSIT_LINE_NAME_GENERATOR:
            return mapfacts_transit_line_name_generator()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.MAPFACTS_HOUSE_ID:
            return mapfacts_house_id()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.CDOCS:
            return cdocs()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.CDOCS_ANCHOR:
            return cdocs_anchor()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.CDOCS_NAVBOOST:
            return cdocs_navboost()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.CDOCS_REFERENCE_PAGE_URL:
            return cdocs_reference_page_url()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.WIKIJOINS:
            return wikijoins()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.WIKIDATA_AKA:
            return wikidata_aka()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.WIKIDATA_LABEL:
            return wikidata_label()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.PRODUCT:
            return product()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.PRODUCT_TITLE:
            return product_title()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.PRODUCT_MANUFACTURER_PART_NUMBER:
            return product_manufacturer_part_number()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.PRODUCT_MODEL_VARIATION:
            return product_model_variation()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.PRODUCT_COMPANY_OR_BRAND_STRIPPING:
            return product_company_or_brand_stripping()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.PRODUCT_AGGRESSIVE_STRIP:
            return product_aggressive_strip()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.PRODUCT_AGGRESSIVE_BRAND_STRIP:
            return product_aggressive_brand_strip()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.SCORER:
            return scorer()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.SCORER_CATEGORICAL_NAME_SUPPRESSOR:
            return scorer_categorical_name_suppressor()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.SCORER_BAD_SUBNAME_DEMOTION:
            return scorer_bad_subname_demotion()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.SCORER_YEAR_NAME_DEMOTION:
            return scorer_year_name_demotion()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.SCORER_NAME_BLACKLIST:
            return scorer_name_blacklist()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.NAME_LEAKAGE_PREVENTION:
            return name_leakage_prevention()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.INCOMPATIBLE_NUMBER_DEMOTION:
            return incompatible_number_demotion()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.BAD_STRIPPED_NAME:
            return bad_stripped_name()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.BAD_FRINGE_NAME:
            return bad_fringe_name()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.BAD_PERSON_NAME:
            return bad_person_name()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.PERSON_NAME_GENERATOR:
            return person_name_generator()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.PERSON_NAME_GENERATOR_WITH_INITIALS:
            return person_name_generator_with_initials()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.INJECTED:
            return injected()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.AFFIXED_NAME_GENERATOR:
            return affixed_name_generator()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.BUSINESS_SUFFIX_STRIPPED_NAME:
            return business_suffix_stripped_name()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.CHAIN_NAME_GENERATOR:
            return chain_name_generator()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.LOCATION_STRIPPED_NAME:
            return location_stripped_name()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.PUNCTUATION_STRIPPED_NAME:
            return punctuation_stripped_name()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.LEXICON_GENERATOR:
            return lexicon_generator()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.COMPOUND_NAME:
            return compound_name()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.INDIC_NORMALIZER:
            return indic_normalizer()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.STRIP_FIRST_STOPWORD:
            return strip_first_stopword()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.MIX_CASE_NORMALIZE:
            return mix_case_normalize()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.MOVIE_YEAR:
            return movie_year()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.STRIP_IMPLICATION:
            return strip_implication()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.MIX_STRIP:
            return mix_strip()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.OYSTER_NAME:
            return oyster_name()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.STRIP_WIKI:
            return strip_wiki()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.CIVICS_NAME_GENERATOR:
            return civics_name_generator()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.STRIPPED_THEATER_NAME:
            return stripped_theater_name()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.NUMBER_VARIANT_GENERATOR:
            return number_variant_generator()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.PERSONAL_MEDIA_NAME_GENERATOR:
            return personal_media_name_generator()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.MRF_INDEXING_NAME_TV_SHOWS:
            return mrf_indexing_name_tv_shows()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.MATCH_WITH_MIDDLE_INITIALS:
            return match_with_middle_initials()
        if self is RepositoryWebrefPreprocessingNameVariantSignalsSource.COMBINED:
            return combined()
