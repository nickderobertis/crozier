

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AbuseiamClusterEvaluationContext(UniversalBaseModel):
    """
    Extra information regarding evaluations received through cluster review.
    """

    cluster_family: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clusterFamily"),
        pydantic.Field(
            alias="clusterFamily", description="The family of the cluster where the case received the evaluation."
        ),
    ] = None
    """
    The family of the cluster where the case received the evaluation.
    """

    cluster_rowkey: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clusterRowkey"),
        pydantic.Field(
            alias="clusterRowkey",
            description="The AbuseIAm rowkey of the cluster where the case received an evaluation.",
        ),
    ] = None
    """
    The AbuseIAm rowkey of the cluster where the case received an evaluation.
    """

    gaia_id_to_escalate: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gaiaIdToEscalate"),
        pydantic.Field(
            alias="gaiaIdToEscalate",
            description="The gaia id of a mail box that ops can send inquiries to for appeals. Used only by user clusters to fill a required gatekeeper param. See gaia_disableserver.DisableSpec.escalate_to field.",
        ),
    ] = None
    """
    The gaia id of a mail box that ops can send inquiries to for appeals. Used only by user clusters to fill a required gatekeeper param. See gaia_disableserver.DisableSpec.escalate_to field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
