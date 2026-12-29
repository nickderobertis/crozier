

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingLocalLocationElementType(enum.StrEnum):
    PLACE_NAME = "PLACE_NAME"
    BUSINESS_NAME = "BUSINESS_NAME"
    BUSINESS_CATEGORY = "BUSINESS_CATEGORY"
    ALIAS = "ALIAS"
    GEO_MODIFIER = "GEO_MODIFIER"
    DIRECTIONAL_MODIFIER = "DIRECTIONAL_MODIFIER"
    NUMBER_MODIFIER = "NUMBER_MODIFIER"
    DETERMINER = "DETERMINER"
    ZIP_CODE = "ZIP_CODE"
    PERSONAL_MODIFIER = "PERSONAL_MODIFIER"
    TEXT = "TEXT"
    PUNCTUATION = "PUNCTUATION"
    STREET_NAME = "STREET_NAME"
    HIGHWAY_NAME = "HIGHWAY_NAME"
    OLC = "OLC"
    CONTACT = "CONTACT"
    CONTACT_AND_ALIAS = "CONTACT_AND_ALIAS"
    PERSONAL_PLACE_NAME = "PERSONAL_PLACE_NAME"
    PERSONAL_REFERENCE = "PERSONAL_REFERENCE"
    UNGROUNDED_LOCATION = "UNGROUNDED_LOCATION"
    LATITUDE_LONGITUDE = "LATITUDE_LONGITUDE"
    DIALOG_REFERENT = "DIALOG_REFERENT"
    LOCATION_REFERENT = "LOCATION_REFERENT"

    def visit(
        self,
        place_name: typing.Callable[[], T_Result],
        business_name: typing.Callable[[], T_Result],
        business_category: typing.Callable[[], T_Result],
        alias: typing.Callable[[], T_Result],
        geo_modifier: typing.Callable[[], T_Result],
        directional_modifier: typing.Callable[[], T_Result],
        number_modifier: typing.Callable[[], T_Result],
        determiner: typing.Callable[[], T_Result],
        zip_code: typing.Callable[[], T_Result],
        personal_modifier: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        punctuation: typing.Callable[[], T_Result],
        street_name: typing.Callable[[], T_Result],
        highway_name: typing.Callable[[], T_Result],
        olc: typing.Callable[[], T_Result],
        contact: typing.Callable[[], T_Result],
        contact_and_alias: typing.Callable[[], T_Result],
        personal_place_name: typing.Callable[[], T_Result],
        personal_reference: typing.Callable[[], T_Result],
        ungrounded_location: typing.Callable[[], T_Result],
        latitude_longitude: typing.Callable[[], T_Result],
        dialog_referent: typing.Callable[[], T_Result],
        location_referent: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingLocalLocationElementType.PLACE_NAME:
            return place_name()
        if self is NlpSemanticParsingLocalLocationElementType.BUSINESS_NAME:
            return business_name()
        if self is NlpSemanticParsingLocalLocationElementType.BUSINESS_CATEGORY:
            return business_category()
        if self is NlpSemanticParsingLocalLocationElementType.ALIAS:
            return alias()
        if self is NlpSemanticParsingLocalLocationElementType.GEO_MODIFIER:
            return geo_modifier()
        if self is NlpSemanticParsingLocalLocationElementType.DIRECTIONAL_MODIFIER:
            return directional_modifier()
        if self is NlpSemanticParsingLocalLocationElementType.NUMBER_MODIFIER:
            return number_modifier()
        if self is NlpSemanticParsingLocalLocationElementType.DETERMINER:
            return determiner()
        if self is NlpSemanticParsingLocalLocationElementType.ZIP_CODE:
            return zip_code()
        if self is NlpSemanticParsingLocalLocationElementType.PERSONAL_MODIFIER:
            return personal_modifier()
        if self is NlpSemanticParsingLocalLocationElementType.TEXT:
            return text()
        if self is NlpSemanticParsingLocalLocationElementType.PUNCTUATION:
            return punctuation()
        if self is NlpSemanticParsingLocalLocationElementType.STREET_NAME:
            return street_name()
        if self is NlpSemanticParsingLocalLocationElementType.HIGHWAY_NAME:
            return highway_name()
        if self is NlpSemanticParsingLocalLocationElementType.OLC:
            return olc()
        if self is NlpSemanticParsingLocalLocationElementType.CONTACT:
            return contact()
        if self is NlpSemanticParsingLocalLocationElementType.CONTACT_AND_ALIAS:
            return contact_and_alias()
        if self is NlpSemanticParsingLocalLocationElementType.PERSONAL_PLACE_NAME:
            return personal_place_name()
        if self is NlpSemanticParsingLocalLocationElementType.PERSONAL_REFERENCE:
            return personal_reference()
        if self is NlpSemanticParsingLocalLocationElementType.UNGROUNDED_LOCATION:
            return ungrounded_location()
        if self is NlpSemanticParsingLocalLocationElementType.LATITUDE_LONGITUDE:
            return latitude_longitude()
        if self is NlpSemanticParsingLocalLocationElementType.DIALOG_REFERENT:
            return dialog_referent()
        if self is NlpSemanticParsingLocalLocationElementType.LOCATION_REFERENT:
            return location_referent()
