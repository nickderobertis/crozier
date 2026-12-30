

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreRelationProtoRelation(enum.StrEnum):
    """
    The relationship of the feature that contains this RelationProto to the feature other_feature_id. Note the relation_is_reversed field below. Some relations imply weak references, other strong ones. Strong references are annotated above but you can also refer to IsRelationStrong() in geostore/base/public/relation.h.
    """

    RELATION_OVERLAPS = "RELATION_OVERLAPS"
    RELATION_CONTAINED_BY = "RELATION_CONTAINED_BY"
    RELATION_EQUAL_TO = "RELATION_EQUAL_TO"
    RELATION_POLITICAL_DEPRECATED = "RELATION_POLITICAL_DEPRECATED"
    RELATION_CAPITAL_OF = "RELATION_CAPITAL_OF"
    RELATION_DISAMBIGUATED_BY = "RELATION_DISAMBIGUATED_BY"
    RELATION_NEIGHBOR_OF = "RELATION_NEIGHBOR_OF"
    RELATION_OPPOSITE_TO = "RELATION_OPPOSITE_TO"
    RELATION_NEXT_TO = "RELATION_NEXT_TO"
    RELATION_RIGHT_OF = "RELATION_RIGHT_OF"
    RELATION_LEFT_OF = "RELATION_LEFT_OF"
    RELATION_BEHIND = "RELATION_BEHIND"
    RELATION_IN_FRONT_OF = "RELATION_IN_FRONT_OF"
    RELATION_SAME_BUILDING = "RELATION_SAME_BUILDING"
    RELATION_ABOVE = "RELATION_ABOVE"
    RELATION_BELOW = "RELATION_BELOW"
    RELATION_NEAR = "RELATION_NEAR"
    RELATION_ORGANIZATIONALLY_PART_OF = "RELATION_ORGANIZATIONALLY_PART_OF"
    RELATION_DEPARTMENT_OF = "RELATION_DEPARTMENT_OF"
    RELATION_WORKS_AT = "RELATION_WORKS_AT"
    RELATION_INDEPENDENT_ESTABLISHMENT_IN = "RELATION_INDEPENDENT_ESTABLISHMENT_IN"
    RELATION_ON_LEVEL = "RELATION_ON_LEVEL"
    RELATION_OCCUPIES = "RELATION_OCCUPIES"
    RELATION_BUSINESS_LIFE_CYCLE = "RELATION_BUSINESS_LIFE_CYCLE"
    RELATION_BUSINESS_MOVED = "RELATION_BUSINESS_MOVED"
    RELATION_BUSINESS_REBRANDED = "RELATION_BUSINESS_REBRANDED"
    RELATION_MEMBER_OF_CHAIN = "RELATION_MEMBER_OF_CHAIN"
    RELATION_AUTHORIZED_DEALER_FOR_CHAIN = "RELATION_AUTHORIZED_DEALER_FOR_CHAIN"
    RELATION_SUBSIDIARY_OF = "RELATION_SUBSIDIARY_OF"
    RELATION_PRIMARILY_OCCUPIED_BY = "RELATION_PRIMARILY_OCCUPIED_BY"
    RELATION_VARIATION = "RELATION_VARIATION"
    RELATION_HAS_VARIANT = "RELATION_HAS_VARIANT"
    RELATION_VARIANT_OF = "RELATION_VARIANT_OF"
    RELATION_VARIANT_SIBLING = "RELATION_VARIANT_SIBLING"
    RELATION_CLIENT_DEFINED = "RELATION_CLIENT_DEFINED"

    def visit(
        self,
        relation_overlaps: typing.Callable[[], T_Result],
        relation_contained_by: typing.Callable[[], T_Result],
        relation_equal_to: typing.Callable[[], T_Result],
        relation_political_deprecated: typing.Callable[[], T_Result],
        relation_capital_of: typing.Callable[[], T_Result],
        relation_disambiguated_by: typing.Callable[[], T_Result],
        relation_neighbor_of: typing.Callable[[], T_Result],
        relation_opposite_to: typing.Callable[[], T_Result],
        relation_next_to: typing.Callable[[], T_Result],
        relation_right_of: typing.Callable[[], T_Result],
        relation_left_of: typing.Callable[[], T_Result],
        relation_behind: typing.Callable[[], T_Result],
        relation_in_front_of: typing.Callable[[], T_Result],
        relation_same_building: typing.Callable[[], T_Result],
        relation_above: typing.Callable[[], T_Result],
        relation_below: typing.Callable[[], T_Result],
        relation_near: typing.Callable[[], T_Result],
        relation_organizationally_part_of: typing.Callable[[], T_Result],
        relation_department_of: typing.Callable[[], T_Result],
        relation_works_at: typing.Callable[[], T_Result],
        relation_independent_establishment_in: typing.Callable[[], T_Result],
        relation_on_level: typing.Callable[[], T_Result],
        relation_occupies: typing.Callable[[], T_Result],
        relation_business_life_cycle: typing.Callable[[], T_Result],
        relation_business_moved: typing.Callable[[], T_Result],
        relation_business_rebranded: typing.Callable[[], T_Result],
        relation_member_of_chain: typing.Callable[[], T_Result],
        relation_authorized_dealer_for_chain: typing.Callable[[], T_Result],
        relation_subsidiary_of: typing.Callable[[], T_Result],
        relation_primarily_occupied_by: typing.Callable[[], T_Result],
        relation_variation: typing.Callable[[], T_Result],
        relation_has_variant: typing.Callable[[], T_Result],
        relation_variant_of: typing.Callable[[], T_Result],
        relation_variant_sibling: typing.Callable[[], T_Result],
        relation_client_defined: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreRelationProtoRelation.RELATION_OVERLAPS:
            return relation_overlaps()
        if self is GeostoreRelationProtoRelation.RELATION_CONTAINED_BY:
            return relation_contained_by()
        if self is GeostoreRelationProtoRelation.RELATION_EQUAL_TO:
            return relation_equal_to()
        if self is GeostoreRelationProtoRelation.RELATION_POLITICAL_DEPRECATED:
            return relation_political_deprecated()
        if self is GeostoreRelationProtoRelation.RELATION_CAPITAL_OF:
            return relation_capital_of()
        if self is GeostoreRelationProtoRelation.RELATION_DISAMBIGUATED_BY:
            return relation_disambiguated_by()
        if self is GeostoreRelationProtoRelation.RELATION_NEIGHBOR_OF:
            return relation_neighbor_of()
        if self is GeostoreRelationProtoRelation.RELATION_OPPOSITE_TO:
            return relation_opposite_to()
        if self is GeostoreRelationProtoRelation.RELATION_NEXT_TO:
            return relation_next_to()
        if self is GeostoreRelationProtoRelation.RELATION_RIGHT_OF:
            return relation_right_of()
        if self is GeostoreRelationProtoRelation.RELATION_LEFT_OF:
            return relation_left_of()
        if self is GeostoreRelationProtoRelation.RELATION_BEHIND:
            return relation_behind()
        if self is GeostoreRelationProtoRelation.RELATION_IN_FRONT_OF:
            return relation_in_front_of()
        if self is GeostoreRelationProtoRelation.RELATION_SAME_BUILDING:
            return relation_same_building()
        if self is GeostoreRelationProtoRelation.RELATION_ABOVE:
            return relation_above()
        if self is GeostoreRelationProtoRelation.RELATION_BELOW:
            return relation_below()
        if self is GeostoreRelationProtoRelation.RELATION_NEAR:
            return relation_near()
        if self is GeostoreRelationProtoRelation.RELATION_ORGANIZATIONALLY_PART_OF:
            return relation_organizationally_part_of()
        if self is GeostoreRelationProtoRelation.RELATION_DEPARTMENT_OF:
            return relation_department_of()
        if self is GeostoreRelationProtoRelation.RELATION_WORKS_AT:
            return relation_works_at()
        if self is GeostoreRelationProtoRelation.RELATION_INDEPENDENT_ESTABLISHMENT_IN:
            return relation_independent_establishment_in()
        if self is GeostoreRelationProtoRelation.RELATION_ON_LEVEL:
            return relation_on_level()
        if self is GeostoreRelationProtoRelation.RELATION_OCCUPIES:
            return relation_occupies()
        if self is GeostoreRelationProtoRelation.RELATION_BUSINESS_LIFE_CYCLE:
            return relation_business_life_cycle()
        if self is GeostoreRelationProtoRelation.RELATION_BUSINESS_MOVED:
            return relation_business_moved()
        if self is GeostoreRelationProtoRelation.RELATION_BUSINESS_REBRANDED:
            return relation_business_rebranded()
        if self is GeostoreRelationProtoRelation.RELATION_MEMBER_OF_CHAIN:
            return relation_member_of_chain()
        if self is GeostoreRelationProtoRelation.RELATION_AUTHORIZED_DEALER_FOR_CHAIN:
            return relation_authorized_dealer_for_chain()
        if self is GeostoreRelationProtoRelation.RELATION_SUBSIDIARY_OF:
            return relation_subsidiary_of()
        if self is GeostoreRelationProtoRelation.RELATION_PRIMARILY_OCCUPIED_BY:
            return relation_primarily_occupied_by()
        if self is GeostoreRelationProtoRelation.RELATION_VARIATION:
            return relation_variation()
        if self is GeostoreRelationProtoRelation.RELATION_HAS_VARIANT:
            return relation_has_variant()
        if self is GeostoreRelationProtoRelation.RELATION_VARIANT_OF:
            return relation_variant_of()
        if self is GeostoreRelationProtoRelation.RELATION_VARIANT_SIBLING:
            return relation_variant_sibling()
        if self is GeostoreRelationProtoRelation.RELATION_CLIENT_DEFINED:
            return relation_client_defined()
