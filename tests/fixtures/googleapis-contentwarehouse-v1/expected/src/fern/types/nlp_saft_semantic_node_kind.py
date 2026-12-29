

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftSemanticNodeKind(enum.StrEnum):
    """
    Encodes the kind of this node and, possibly, the entire subgraph rooted at this node. For example, if this node represents a predicate-argument structure in PropBank, then this node's kind will be PROPBANK, its phrase field will be set to correspond to the span of tokens corresponding to the predicate (such as a verb) and it will have one arc per argument. If the kind is MONOTONIC this node corresponds to a semantic graph node, and arcs correspond to semantic graph edges outgoing from the node. If the kind field is not set, then this node is not directly connected to any type system. In such a case, this node may still optionally have a concrete "payload" in the form of references to an entity mention, measure or span of tokens (Phrase) in a SAFT document. The values or existence of the kind field need not be identical in any subgraph. For example, even if this node's kind field is not set, it may still be the destination node of an arc from some other node whose kind field is set.
    """

    PROPBANK = "PROPBANK"
    MONOTONIC = "MONOTONIC"
    FRAMENET = "FRAMENET"
    OPEN_RELATION = "OPEN_RELATION"
    PATTERN_CLUSTERS = "PATTERN_CLUSTERS"
    OED_WORD_SENSE = "OED_WORD_SENSE"
    EVENT = "EVENT"
    NAME = "NAME"
    TIME_EXPRESSION = "TIME_EXPRESSION"
    MOLECULE = "MOLECULE"
    WORDNET = "WORDNET"
    HYPERNYM = "HYPERNYM"
    DIALOGUE = "DIALOGUE"
    ANAPHOR = "ANAPHOR"
    SENSE_ANTECEDENT = "SENSE_ANTECEDENT"
    NOUN_COMPOUND = "NOUN_COMPOUND"
    ISTA = "ISTA"

    def visit(
        self,
        propbank: typing.Callable[[], T_Result],
        monotonic: typing.Callable[[], T_Result],
        framenet: typing.Callable[[], T_Result],
        open_relation: typing.Callable[[], T_Result],
        pattern_clusters: typing.Callable[[], T_Result],
        oed_word_sense: typing.Callable[[], T_Result],
        event: typing.Callable[[], T_Result],
        name: typing.Callable[[], T_Result],
        time_expression: typing.Callable[[], T_Result],
        molecule: typing.Callable[[], T_Result],
        wordnet: typing.Callable[[], T_Result],
        hypernym: typing.Callable[[], T_Result],
        dialogue: typing.Callable[[], T_Result],
        anaphor: typing.Callable[[], T_Result],
        sense_antecedent: typing.Callable[[], T_Result],
        noun_compound: typing.Callable[[], T_Result],
        ista: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSaftSemanticNodeKind.PROPBANK:
            return propbank()
        if self is NlpSaftSemanticNodeKind.MONOTONIC:
            return monotonic()
        if self is NlpSaftSemanticNodeKind.FRAMENET:
            return framenet()
        if self is NlpSaftSemanticNodeKind.OPEN_RELATION:
            return open_relation()
        if self is NlpSaftSemanticNodeKind.PATTERN_CLUSTERS:
            return pattern_clusters()
        if self is NlpSaftSemanticNodeKind.OED_WORD_SENSE:
            return oed_word_sense()
        if self is NlpSaftSemanticNodeKind.EVENT:
            return event()
        if self is NlpSaftSemanticNodeKind.NAME:
            return name()
        if self is NlpSaftSemanticNodeKind.TIME_EXPRESSION:
            return time_expression()
        if self is NlpSaftSemanticNodeKind.MOLECULE:
            return molecule()
        if self is NlpSaftSemanticNodeKind.WORDNET:
            return wordnet()
        if self is NlpSaftSemanticNodeKind.HYPERNYM:
            return hypernym()
        if self is NlpSaftSemanticNodeKind.DIALOGUE:
            return dialogue()
        if self is NlpSaftSemanticNodeKind.ANAPHOR:
            return anaphor()
        if self is NlpSaftSemanticNodeKind.SENSE_ANTECEDENT:
            return sense_antecedent()
        if self is NlpSaftSemanticNodeKind.NOUN_COMPOUND:
            return noun_compound()
        if self is NlpSaftSemanticNodeKind.ISTA:
            return ista()
