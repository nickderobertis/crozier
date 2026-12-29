

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .abuseiam_client import AbuseiamClient
from .abuseiam_evaluation import AbuseiamEvaluation
from .abuseiam_hash import AbuseiamHash
from .abuseiam_name_value_pair import AbuseiamNameValuePair
from .abuseiam_region import AbuseiamRegion
from .abuseiam_target import AbuseiamTarget
from .abuseiam_user_notification import AbuseiamUserNotification
from .abuseiam_verdict_decision import AbuseiamVerdictDecision
from .abuseiam_verdict_restriction import AbuseiamVerdictRestriction
from .abuseiam_verdict_strike_category import AbuseiamVerdictStrikeCategory


class AbuseiamVerdict(UniversalBaseModel):
    """
    Verdict against a target. AbuseIAm generates a verdict based on evaluations. AbuseIAm can send such verdicts to clients for enforcement.
    """

    client: typing.Optional[AbuseiamClient] = pydantic.Field(default=None)
    """
    Target client of the verdict. It can be used to differentiate verdicts from multiple clients when such verdicts are processed in one common place.
    """

    comment: typing.Optional[str] = pydantic.Field(default=None)
    """
    Additional info regarding the verdict.
    """

    decision: typing.Optional[AbuseiamVerdictDecision] = None
    duration_mins: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="durationMins"),
        pydantic.Field(alias="durationMins", description="Time duration (in minutes) of the verdict."),
    ] = None
    """
    Time duration (in minutes) of the verdict.
    """

    evaluation: typing.Optional[typing.List[AbuseiamEvaluation]] = pydantic.Field(default=None)
    """
    Evaluations relevant to this verdict. Every Verdict should contain at least one Evaluation.
    """

    hashes: typing.Optional[typing.List[AbuseiamHash]] = pydantic.Field(default=None)
    """
    Details of all the hashes that can be computed on a message, such as simhash and attachment hash
    """

    is_legal_issued: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isLegalIssued"),
        pydantic.Field(alias="isLegalIssued", description="Is this verdict issued by legal?"),
    ] = None
    """
    Is this verdict issued by legal?
    """

    misc_scores: typing_extensions.Annotated[
        typing.Optional[typing.List[AbuseiamNameValuePair]],
        FieldMetadata(alias="miscScores"),
        pydantic.Field(
            alias="miscScores",
            description="This field is used to pass relevant / necessary scores to our clients. For eg: ASBE propogates these scores to moonshine.",
        ),
    ] = None
    """
    This field is used to pass relevant / necessary scores to our clients. For eg: ASBE propogates these scores to moonshine.
    """

    reason_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="reasonCode"),
        pydantic.Field(
            alias="reasonCode", description="A short description of the reason why the verdict decision is made."
        ),
    ] = None
    """
    A short description of the reason why the verdict decision is made.
    """

    region: typing.Optional[typing.List[AbuseiamRegion]] = pydantic.Field(default=None)
    """
    The regions in which this verdict should be enforced. Absence of this field indicates that the verdict is applicable everywhere.
    """

    restriction: typing.Optional[typing.List[AbuseiamVerdictRestriction]] = pydantic.Field(default=None)
    """
    Restrictions on where this verdict applies. If any restriction is met, the verdict is applied there. If no restrictions are present, the verdict is considered global.
    """

    strike_category: typing_extensions.Annotated[
        typing.Optional[AbuseiamVerdictStrikeCategory],
        FieldMetadata(alias="strikeCategory"),
        pydantic.Field(alias="strikeCategory", description="Category of the strike if this is a strike verdict."),
    ] = None
    """
    Category of the strike if this is a strike verdict.
    """

    target: typing.Optional[AbuseiamTarget] = None
    target_timestamp_micros: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="targetTimestampMicros"),
        pydantic.Field(
            alias="targetTimestampMicros",
            description="The timestamp of the target. E.g., the time when the target was updated.",
        ),
    ] = None
    """
    The timestamp of the target. E.g., the time when the target was updated.
    """

    timestamp_micros: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timestampMicros"),
        pydantic.Field(alias="timestampMicros", description="When the verdict is generated"),
    ] = None
    """
    When the verdict is generated
    """

    user_notification: typing_extensions.Annotated[
        typing.Optional[typing.List[AbuseiamUserNotification]],
        FieldMetadata(alias="userNotification"),
        pydantic.Field(
            alias="userNotification",
            description="Extra notification(s) to be delivered to target user or message owner about the verdict.",
        ),
    ] = None
    """
    Extra notification(s) to be delivered to target user or message owner about the verdict.
    """

    version: typing.Optional[str] = pydantic.Field(default=None)
    """
    version of decision script
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(AbuseiamVerdict)
