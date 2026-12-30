

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_graph_triple_provenance_restrictions_item import KnowledgeGraphTripleProvenanceRestrictionsItem
from .knowledge_graph_triple_provenance_source_category import KnowledgeGraphTripleProvenanceSourceCategory
from .storage_graph_bfg_livegraph_provenance_metadata import StorageGraphBfgLivegraphProvenanceMetadata
from .storage_graph_bfg_policy_metadata import StorageGraphBfgPolicyMetadata
from .storage_graph_bfg_spii_certification import StorageGraphBfgSpiiCertification


class KnowledgeGraphTripleProvenance(UniversalBaseModel):
    """
    Message containing information about the source of this triple. See go/kg-provenance for an explanation of the fields.
    """

    access_required: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="accessRequired"),
        pydantic.Field(
            alias="accessRequired",
            description="Specifies the contract or legal visibility required to see the Triple. See go/kg-triple-level-access-controls for details and background. Note that we use an int32 here so that we won't lose values when decoding on a stale binary. The int32 references to the enum storage_graph_bfg.Triple.Provenance.AccessRequirement.",
        ),
    ] = None
    """
    Specifies the contract or legal visibility required to see the Triple. See go/kg-triple-level-access-controls for details and background. Note that we use an int32 here so that we won't lose values when decoding on a stale binary. The int32 references to the enum storage_graph_bfg.Triple.Provenance.AccessRequirement.
    """

    creator: typing.Optional[str] = pydantic.Field(default=None)
    """
    Historically, this field was used to encode the Freebase User ID, Google username, or Google MDB group that was responsible for the pipeline that is producing this data. However, there is currently no horizontal validation in place, and as of Q3 2018, this field is used essentially as a free-form string by multiple data providers. NOTE: Do not use this field in new pipelines without first consulting with the OWNERS of this proto. 
    """

    dataset_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="datasetMid"),
        pydantic.Field(
            alias="datasetMid",
            description="The dataset which asserted this data. Must be a valid mid. See go/kg-provenance",
        ),
    ] = None
    """
    The dataset which asserted this data. Must be a valid mid. See go/kg-provenance
    """

    is_supporting_data: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSupportingData"),
        pydantic.Field(
            alias="isSupportingData",
            description="Indicates that the corresponding data is supporting evidence for reconciliation only, and is *not* an assertion that should be visible to other systems or to external users. Note that this also means that no provenances indicating supporting data will be visible in the composed graph. Please see go/supporting-kg-triples-design-doc for additional details and background.",
        ),
    ] = None
    """
    Indicates that the corresponding data is supporting evidence for reconciliation only, and is *not* an assertion that should be visible to other systems or to external users. Note that this also means that no provenances indicating supporting data will be visible in the composed graph. Please see go/supporting-kg-triples-design-doc for additional details and background.
    """

    lg_metadata: typing_extensions.Annotated[
        typing.Optional[StorageGraphBfgLivegraphProvenanceMetadata],
        FieldMetadata(alias="lgMetadata"),
        pydantic.Field(
            alias="lgMetadata",
            description="Internal metadata used by Livegraph and possibly other horizontal KG infra systems. This is not part of the logical triple or its provenance, and contents may not be visible downstream of LG.",
        ),
    ] = None
    """
    Internal metadata used by Livegraph and possibly other horizontal KG infra systems. This is not part of the logical triple or its provenance, and contents may not be visible downstream of LG.
    """

    policy_metadata: typing_extensions.Annotated[
        typing.Optional[StorageGraphBfgPolicyMetadata],
        FieldMetadata(alias="policyMetadata"),
        pydantic.Field(
            alias="policyMetadata",
            description="Metadata specifying data governance policies. This information will be processed and enforced in KE systems. For more context, see go/ke-triple-dg-policy-and-metadata. WARNING: This field is WIP and please do not populate it without consulting ke-data-governance@.",
        ),
    ] = None
    """
    Metadata specifying data governance policies. This information will be processed and enforced in KE systems. For more context, see go/ke-triple-dg-policy-and-metadata. WARNING: This field is WIP and please do not populate it without consulting ke-data-governance@.
    """

    process: typing.Optional[str] = pydantic.Field(default=None)
    """
    An identifier for the process that asserted this triple.
    """

    restrictions: typing.Optional[typing.List[KnowledgeGraphTripleProvenanceRestrictionsItem]] = None
    source_category: typing_extensions.Annotated[
        typing.Optional[KnowledgeGraphTripleProvenanceSourceCategory],
        FieldMetadata(alias="sourceCategory"),
        pydantic.Field(
            alias="sourceCategory", description="Used to measure impact of 3P contributions. See go/ke-metrics."
        ),
    ] = None
    """
    Used to measure impact of 3P contributions. See go/ke-metrics.
    """

    source_doc_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceDocId"),
        pydantic.Field(
            alias="sourceDocId",
            description="The websearch doc_id of the source_url. Used in conjunction with source_category for measuring 3P contributions.",
        ),
    ] = None
    """
    The websearch doc_id of the source_url. Used in conjunction with source_category for measuring 3P contributions.
    """

    source_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceUrl"),
        pydantic.Field(
            alias="sourceUrl",
            description="If the triple was extracted from the web, the source URL where the assertion was found. Used for citation if needed (see restrictions field below).",
        ),
    ] = None
    """
    If the triple was extracted from the web, the source URL where the assertion was found. Used for citation if needed (see restrictions field below).
    """

    spii_certification: typing_extensions.Annotated[
        typing.Optional[StorageGraphBfgSpiiCertification],
        FieldMetadata(alias="spiiCertification"),
        pydantic.Field(
            alias="spiiCertification",
            description='A fact about potentially sensitive personal info (http://what/SPII) can be "certified" iff it meets specific requirements. See go/kg-spii-certification for details.',
        ),
    ] = None
    """
    A fact about potentially sensitive personal info (http://what/SPII) can be "certified" iff it meets specific requirements. See go/kg-spii-certification for details.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
