

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .proto2bridge_message_set import Proto2BridgeMessageSet
from .storage_graph_bfg_livegraph_provenance_metadata import StorageGraphBfgLivegraphProvenanceMetadata
from .storage_graph_bfg_policy_metadata import StorageGraphBfgPolicyMetadata
from .storage_graph_bfg_spii_certification import StorageGraphBfgSpiiCertification
from .storage_graph_bfg_triple_provenance_access_required import StorageGraphBfgTripleProvenanceAccessRequired
from .storage_graph_bfg_triple_provenance_restrictions_item import StorageGraphBfgTripleProvenanceRestrictionsItem
from .storage_graph_bfg_triple_provenance_source_category_item import StorageGraphBfgTripleProvenanceSourceCategoryItem


class StorageGraphBfgTripleProvenance(UniversalBaseModel):
    """
    a message containing information about the source of this triple. Note for freebase data: that this is an unpacking of the creator/attribution chain. The creator below is the actual creator of the attribution node, and the rest of the attribution data sits along side. Next id: 22
    """

    access_required: typing_extensions.Annotated[
        typing.Optional[StorageGraphBfgTripleProvenanceAccessRequired],
        FieldMetadata(alias="accessRequired"),
        pydantic.Field(
            alias="accessRequired", description="Data providers shall use this to specify access requirement."
        ),
    ] = None
    """
    Data providers shall use this to specify access requirement.
    """

    access_required_int: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="accessRequiredInt"),
        pydantic.Field(
            alias="accessRequiredInt",
            description="For KE internal use only. Data providers shall *not* set this. At ingress, LG Record service will read access_required and properly translate it to access_required_int. KE horizontal systems shall use this field instead of access_required; so that binaries would not depend on the release of a newly introduced AccessRequirement enum. (go/easy-ar-onboarding)",
        ),
    ] = None
    """
    For KE internal use only. Data providers shall *not* set this. At ingress, LG Record service will read access_required and properly translate it to access_required_int. KE horizontal systems shall use this field instead of access_required; so that binaries would not depend on the release of a newly introduced AccessRequirement enum. (go/easy-ar-onboarding)
    """

    authoring_timestamp: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="authoringTimestamp"), pydantic.Field(alias="authoringTimestamp")
    ] = None
    creator: typing.Optional[str] = pydantic.Field(default=None)
    """
    Freebase: the freebase user id in the form '/user/userid' KG: the Google LDAP of the developer or MDB group that set up the triplification and import pipeline for this data source.
    """

    dataset: typing.Optional[str] = pydantic.Field(default=None)
    """
    Freebase & KG: the dataset the assertion was loaded from
    """

    extraction_pattern: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="extractionPattern"), pydantic.Field(alias="extractionPattern")
    ] = None
    extraction_timestamp: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="extractionTimestamp"), pydantic.Field(alias="extractionTimestamp")
    ] = None
    freebase_attribution: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="freebaseAttribution"),
        pydantic.Field(
            alias="freebaseAttribution",
            description="Below are deprecated Provenance fields. They are not indexed or served in KE infrastructure (they are stripped at ingress in Livegraph).",
        ),
    ] = None
    """
    Below are deprecated Provenance fields. They are not indexed or served in KE infrastructure (they are stripped at ingress in Livegraph).
    """

    is_supporting_data: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSupportingData"),
        pydantic.Field(
            alias="isSupportingData",
            description="Indicates that the corresponding data is supporting evidence for reconciliation only, and is *not* an assertion that should be visible to other systems or to external users. Note that this also means that no provenances indicating supporting data will be visible in the composed graph. Please see go/supporting-kg-triples-design-doc for additional details and background. If a triple is sent to Livegraph with multiple provenances each of them must have is_supporting_data bit set for it to be considered valid supporting evidence triple.",
        ),
    ] = None
    """
    Indicates that the corresponding data is supporting evidence for reconciliation only, and is *not* an assertion that should be visible to other systems or to external users. Note that this also means that no provenances indicating supporting data will be visible in the composed graph. Please see go/supporting-kg-triples-design-doc for additional details and background. If a triple is sent to Livegraph with multiple provenances each of them must have is_supporting_data bit set for it to be considered valid supporting evidence triple.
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
    Used to uniquely identify data sources. Freebase: the OAuth application KG: the name of the source directory the triple was loaded from (eg, "amg", "tms ", "collections"). KV: identifier of an extraction system, e.g., SAFT or Tractzor.
    """

    provenance_extension: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="provenanceExtension"),
        pydantic.Field(alias="provenanceExtension"),
    ] = None
    ranking_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rankingToken"),
        pydantic.Field(
            alias="rankingToken",
            description="'ranking_token' (which must be accompanied by the 'process' field above or will be ignored) is used to distinguish subsets of data within a single process, solely for the purposes of composition in Livegraph. This field is useful when partitioning of data is needed, but using a separate process is intractable due to organizational or infrastructure limitations. For example, if a process such as \"geo\" wishes to distinguish some of their /type/object/name triples as higher priority in Composer's conflict resolution rules, then they can add a config entry with a dedicated ranking_token and tag the relevant triples with that ranking_token. This field should only be used in conjunction with a Composer-side configuration to use it for value selection. It is not appropriate to use this field as free-form metadata. This value must match [[:alnum:]][[:alnum:]_-]{0,127} (i.e., [a-zA-Z0-9]+[a-zA-Z0-9_-]* and must be less than 128 characters in length) , or else its containing triple will be considered malformed and will be rejected by Livegraph at ingress. As of 2018-02-14, this field is used within Livegraph's Composer and is exposed in Livegraph's Lookup APIs to aid debugging, but it is not indexed or served by TopicServer. ",
        ),
    ] = None
    """
    'ranking_token' (which must be accompanied by the 'process' field above or will be ignored) is used to distinguish subsets of data within a single process, solely for the purposes of composition in Livegraph. This field is useful when partitioning of data is needed, but using a separate process is intractable due to organizational or infrastructure limitations. For example, if a process such as "geo" wishes to distinguish some of their /type/object/name triples as higher priority in Composer's conflict resolution rules, then they can add a config entry with a dedicated ranking_token and tag the relevant triples with that ranking_token. This field should only be used in conjunction with a Composer-side configuration to use it for value selection. It is not appropriate to use this field as free-form metadata. This value must match [[:alnum:]][[:alnum:]_-]{0,127} (i.e., [a-zA-Z0-9]+[a-zA-Z0-9_-]* and must be less than 128 characters in length) , or else its containing triple will be considered malformed and will be rejected by Livegraph at ingress. As of 2018-02-14, this field is used within Livegraph's Composer and is exposed in Livegraph's Lookup APIs to aid debugging, but it is not indexed or served by TopicServer. 
    """

    requires_triangulation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="requiresTriangulation"),
        pydantic.Field(
            alias="requiresTriangulation",
            description="When specified as part of triples input to Livegraph (go/livegraph), this indicates that the triple needs to be triangulated by 3 different sources before it can be served in production. A triple's source is identified by its URL(provenance.source).host(). Please see go/baike-triangulation for more background on this. WARNING: If you're a new client trying to enable triangulation for your feed, please contact lg-composition@/kashk@ before using this feature. ",
        ),
    ] = None
    """
    When specified as part of triples input to Livegraph (go/livegraph), this indicates that the triple needs to be triangulated by 3 different sources before it can be served in production. A triple's source is identified by its URL(provenance.source).host(). Please see go/baike-triangulation for more background on this. WARNING: If you're a new client trying to enable triangulation for your feed, please contact lg-composition@/kashk@ before using this feature. 
    """

    restrictions: typing.Optional[typing.List[StorageGraphBfgTripleProvenanceRestrictionsItem]] = None
    source: typing.Optional[str] = pydantic.Field(default=None)
    """
    Freebase & KG: if the triples were extracted from the web, the source URL where the assertion was found. (generally empty in freebase-sourced triples) TopicServer will serve/populate/retain if REQUIRES_CITATION is also set, or if the process is explicitly allowed. http://g/topic-server/vn9PBWtVKqI/arQEDqKTAgAJ
    """

    source_category: typing_extensions.Annotated[
        typing.Optional[typing.List[StorageGraphBfgTripleProvenanceSourceCategoryItem]],
        FieldMetadata(alias="sourceCategory"),
        pydantic.Field(alias="sourceCategory"),
    ] = None
    source_doc_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="sourceDocId"), pydantic.Field(alias="sourceDocId")
    ] = None
    spii_certification: typing_extensions.Annotated[
        typing.Optional[StorageGraphBfgSpiiCertification],
        FieldMetadata(alias="spiiCertification"),
        pydantic.Field(alias="spiiCertification"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
