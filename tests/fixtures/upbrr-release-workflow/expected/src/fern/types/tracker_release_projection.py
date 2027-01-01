

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .episode_title_mode import EpisodeTitleMode
from .readiness_status import ReadinessStatus
from .required_action import RequiredAction
from .tracker_artifact_requirements import TrackerArtifactRequirements
from .tracker_derived_flag import TrackerDerivedFlag
from .tracker_duplicate_criteria import TrackerDuplicateCriteria
from .tracker_duplicate_target import TrackerDuplicateTarget
from .tracker_id import TrackerId
from .tracker_policy_decision import TrackerPolicyDecision
from .tracker_provider_id import TrackerProviderId
from .tracker_questionnaire_requirement import TrackerQuestionnaireRequirement
from .tracker_release_name import TrackerReleaseName
from .tracker_taxonomy import TrackerTaxonomy
from .workflow_failure import WorkflowFailure
from .workflow_fingerprint import WorkflowFingerprint


class TrackerReleaseProjection(UniversalBaseModel):
    additional_names: typing_extensions.Annotated[
        typing.Optional[typing.List[TrackerReleaseName]],
        FieldMetadata(alias="additionalNames"),
        pydantic.Field(alias="additionalNames"),
    ] = None
    artifacts: TrackerArtifactRequirements
    canonical_release_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="canonicalReleaseName"), pydantic.Field(alias="canonicalReleaseName")
    ]
    catalog_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="catalogFingerprint"), pydantic.Field(alias="catalogFingerprint")
    ]
    config_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="configFingerprint"), pydantic.Field(alias="configFingerprint")
    ]
    criteria_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="criteriaFingerprint"), pydantic.Field(alias="criteriaFingerprint")
    ]
    derived_flags: typing_extensions.Annotated[
        typing.Optional[typing.List[TrackerDerivedFlag]],
        FieldMetadata(alias="derivedFlags"),
        pydantic.Field(alias="derivedFlags"),
    ] = None
    description_group: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="descriptionGroup"), pydantic.Field(alias="descriptionGroup")
    ] = None
    display_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="displayName"), pydantic.Field(alias="displayName")
    ]
    dupe_ready: typing_extensions.Annotated[bool, FieldMetadata(alias="dupeReady"), pydantic.Field(alias="dupeReady")]
    duplicate_criteria: typing_extensions.Annotated[
        TrackerDuplicateCriteria, FieldMetadata(alias="duplicateCriteria"), pydantic.Field(alias="duplicateCriteria")
    ]
    duplicate_policy_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint,
        FieldMetadata(alias="duplicatePolicyFingerprint"),
        pydantic.Field(alias="duplicatePolicyFingerprint"),
    ]
    duplicate_policy_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="duplicatePolicyId"), pydantic.Field(alias="duplicatePolicyId")
    ]
    duplicate_search_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint,
        FieldMetadata(alias="duplicateSearchFingerprint"),
        pydantic.Field(alias="duplicateSearchFingerprint"),
    ]
    duplicate_target: typing_extensions.Annotated[
        TrackerDuplicateTarget, FieldMetadata(alias="duplicateTarget"), pydantic.Field(alias="duplicateTarget")
    ]
    duplicate_target_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint,
        FieldMetadata(alias="duplicateTargetFingerprint"),
        pydantic.Field(alias="duplicateTargetFingerprint"),
    ]
    episode_title_mode: typing_extensions.Annotated[
        EpisodeTitleMode, FieldMetadata(alias="episodeTitleMode"), pydantic.Field(alias="episodeTitleMode")
    ]
    failures: typing.Optional[typing.List[WorkflowFailure]] = None
    input_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="inputFingerprint"), pydantic.Field(alias="inputFingerprint")
    ]
    metadata_locale: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="metadataLocale"), pydantic.Field(alias="metadataLocale")
    ] = None
    naming_element_policy_version: typing_extensions.Annotated[
        str, FieldMetadata(alias="namingElementPolicyVersion"), pydantic.Field(alias="namingElementPolicyVersion")
    ]
    naming_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="namingFingerprint"), pydantic.Field(alias="namingFingerprint")
    ]
    naming_policy_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="namingPolicyId"), pydantic.Field(alias="namingPolicyId")
    ]
    policy_decisions: typing_extensions.Annotated[
        typing.Optional[typing.List[TrackerPolicyDecision]],
        FieldMetadata(alias="policyDecisions"),
        pydantic.Field(alias="policyDecisions"),
    ] = None
    prepared_resource_fingerprint: typing_extensions.Annotated[
        typing.Optional[WorkflowFingerprint],
        FieldMetadata(alias="preparedResourceFingerprint"),
        pydantic.Field(alias="preparedResourceFingerprint"),
    ] = None
    projector_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="projectorFingerprint"), pydantic.Field(alias="projectorFingerprint")
    ]
    provider_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[TrackerProviderId]],
        FieldMetadata(alias="providerIds"),
        pydantic.Field(alias="providerIds"),
    ] = None
    questionnaire: typing.Optional[typing.List[TrackerQuestionnaireRequirement]] = None
    readiness: ReadinessStatus
    required_actions: typing_extensions.Annotated[
        typing.Optional[typing.List[RequiredAction]],
        FieldMetadata(alias="requiredActions"),
        pydantic.Field(alias="requiredActions"),
    ] = None
    rule_authorization_fingerprint: typing_extensions.Annotated[
        typing.Optional[WorkflowFingerprint],
        FieldMetadata(alias="ruleAuthorizationFingerprint"),
        pydantic.Field(alias="ruleAuthorizationFingerprint"),
    ] = None
    taxonomy: TrackerTaxonomy
    tracker_id: typing_extensions.Annotated[
        TrackerId, FieldMetadata(alias="trackerId"), pydantic.Field(alias="trackerId")
    ]
    upload_ready: typing_extensions.Annotated[
        bool, FieldMetadata(alias="uploadReady"), pydantic.Field(alias="uploadReady")
    ]
    upload_release_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="uploadReleaseName"), pydantic.Field(alias="uploadReleaseName")
    ]
    waivable_rule_fingerprint: typing_extensions.Annotated[
        typing.Optional[WorkflowFingerprint],
        FieldMetadata(alias="waivableRuleFingerprint"),
        pydantic.Field(alias="waivableRuleFingerprint"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
