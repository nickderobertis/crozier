

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MediaIndexEntityFieldSource(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    ICA_LABELS = "ICA_LABELS"
    VISUAL_DICTIONARY = "VISUAL_DICTIONARY"
    VISUAL_SEARCH_LANDMARK = "VISUAL_SEARCH_LANDMARK"
    WEBREF_ANNOTATIONS = "WEBREF_ANNOTATIONS"
    KG_KP = "KG_KP"
    SMEARED_VISUAL_DICTIONARY = "SMEARED_VISUAL_DICTIONARY"
    SMEARED_VISUAL_SEARCH_LANDMARK = "SMEARED_VISUAL_SEARCH_LANDMARK"
    CURATED_SIGNAL = "CURATED_SIGNAL"
    LAVD_BONES = "LAVD_BONES"
    ICA_H_TOPICALITY = "ICA_H_TOPICALITY"
    WEBREF_CONFIDENCE = "WEBREF_CONFIDENCE"
    LAVD_TRAVEL_SNAPWIRE = "LAVD_TRAVEL_SNAPWIRE"
    LAVD_TRAVEL500PX = "LAVD_TRAVEL_500PX"
    LAVD_TRAVEL_ALAMY = "LAVD_TRAVEL_ALAMY"
    LAVD_TRAVEL_EYEEM = "LAVD_TRAVEL_EYEEM"
    LAVD_TRAVEL_SHUTTERSTOCK = "LAVD_TRAVEL_SHUTTERSTOCK"
    LAVD_TRAVEL_GETTY = "LAVD_TRAVEL_GETTY"
    PROVIDED_PEOPLE = "PROVIDED_PEOPLE"
    KG_AUTOMOTIVE = "KG_AUTOMOTIVE"
    SMEARED_NAVBOOST = "SMEARED_NAVBOOST"
    KIWI_ENTITY_VISUAL_SCORE = "KIWI_ENTITY_VISUAL_SCORE"
    KIWI_ENTITY_RANK = "KIWI_ENTITY_RANK"
    KIWI_ENTITY_VISUAL_SCORE_EXP = "KIWI_ENTITY_VISUAL_SCORE_EXP"
    KIWI_ENTITY_RANK_EXP = "KIWI_ENTITY_RANK_EXP"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        ica_labels: typing.Callable[[], T_Result],
        visual_dictionary: typing.Callable[[], T_Result],
        visual_search_landmark: typing.Callable[[], T_Result],
        webref_annotations: typing.Callable[[], T_Result],
        kg_kp: typing.Callable[[], T_Result],
        smeared_visual_dictionary: typing.Callable[[], T_Result],
        smeared_visual_search_landmark: typing.Callable[[], T_Result],
        curated_signal: typing.Callable[[], T_Result],
        lavd_bones: typing.Callable[[], T_Result],
        ica_h_topicality: typing.Callable[[], T_Result],
        webref_confidence: typing.Callable[[], T_Result],
        lavd_travel_snapwire: typing.Callable[[], T_Result],
        lavd_travel500px: typing.Callable[[], T_Result],
        lavd_travel_alamy: typing.Callable[[], T_Result],
        lavd_travel_eyeem: typing.Callable[[], T_Result],
        lavd_travel_shutterstock: typing.Callable[[], T_Result],
        lavd_travel_getty: typing.Callable[[], T_Result],
        provided_people: typing.Callable[[], T_Result],
        kg_automotive: typing.Callable[[], T_Result],
        smeared_navboost: typing.Callable[[], T_Result],
        kiwi_entity_visual_score: typing.Callable[[], T_Result],
        kiwi_entity_rank: typing.Callable[[], T_Result],
        kiwi_entity_visual_score_exp: typing.Callable[[], T_Result],
        kiwi_entity_rank_exp: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MediaIndexEntityFieldSource.UNKNOWN:
            return unknown()
        if self is MediaIndexEntityFieldSource.ICA_LABELS:
            return ica_labels()
        if self is MediaIndexEntityFieldSource.VISUAL_DICTIONARY:
            return visual_dictionary()
        if self is MediaIndexEntityFieldSource.VISUAL_SEARCH_LANDMARK:
            return visual_search_landmark()
        if self is MediaIndexEntityFieldSource.WEBREF_ANNOTATIONS:
            return webref_annotations()
        if self is MediaIndexEntityFieldSource.KG_KP:
            return kg_kp()
        if self is MediaIndexEntityFieldSource.SMEARED_VISUAL_DICTIONARY:
            return smeared_visual_dictionary()
        if self is MediaIndexEntityFieldSource.SMEARED_VISUAL_SEARCH_LANDMARK:
            return smeared_visual_search_landmark()
        if self is MediaIndexEntityFieldSource.CURATED_SIGNAL:
            return curated_signal()
        if self is MediaIndexEntityFieldSource.LAVD_BONES:
            return lavd_bones()
        if self is MediaIndexEntityFieldSource.ICA_H_TOPICALITY:
            return ica_h_topicality()
        if self is MediaIndexEntityFieldSource.WEBREF_CONFIDENCE:
            return webref_confidence()
        if self is MediaIndexEntityFieldSource.LAVD_TRAVEL_SNAPWIRE:
            return lavd_travel_snapwire()
        if self is MediaIndexEntityFieldSource.LAVD_TRAVEL500PX:
            return lavd_travel500px()
        if self is MediaIndexEntityFieldSource.LAVD_TRAVEL_ALAMY:
            return lavd_travel_alamy()
        if self is MediaIndexEntityFieldSource.LAVD_TRAVEL_EYEEM:
            return lavd_travel_eyeem()
        if self is MediaIndexEntityFieldSource.LAVD_TRAVEL_SHUTTERSTOCK:
            return lavd_travel_shutterstock()
        if self is MediaIndexEntityFieldSource.LAVD_TRAVEL_GETTY:
            return lavd_travel_getty()
        if self is MediaIndexEntityFieldSource.PROVIDED_PEOPLE:
            return provided_people()
        if self is MediaIndexEntityFieldSource.KG_AUTOMOTIVE:
            return kg_automotive()
        if self is MediaIndexEntityFieldSource.SMEARED_NAVBOOST:
            return smeared_navboost()
        if self is MediaIndexEntityFieldSource.KIWI_ENTITY_VISUAL_SCORE:
            return kiwi_entity_visual_score()
        if self is MediaIndexEntityFieldSource.KIWI_ENTITY_RANK:
            return kiwi_entity_rank()
        if self is MediaIndexEntityFieldSource.KIWI_ENTITY_VISUAL_SCORE_EXP:
            return kiwi_entity_visual_score_exp()
        if self is MediaIndexEntityFieldSource.KIWI_ENTITY_RANK_EXP:
            return kiwi_entity_rank_exp()
