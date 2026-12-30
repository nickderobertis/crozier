

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SearchPolicyRankableSensitivityQueryUnderstanding(UniversalBaseModel):
    """
    Sensitivity is produced by QU.
    """

    intent_only_no_pii: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="intentOnlyNoPii"),
        pydantic.Field(
            alias="intentOnlyNoPii",
            description="QU dectects a sensitive intent with no sensitive content (eg., [Send email]). This flag is only used to trigger a sensitive feature because as a precaution all sensitive features should check current sensitivity mode before triggering; but will NOT block any backends, which means all other features can compete fairly.",
        ),
    ] = None
    """
    QU dectects a sensitive intent with no sensitive content (eg., [Send email]). This flag is only used to trigger a sensitive feature because as a precaution all sensitive features should check current sensitivity mode before triggering; but will NOT block any backends, which means all other features can compete fairly.
    """

    rewritten_query: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rewrittenQuery"),
        pydantic.Field(
            alias="rewrittenQuery",
            description="The rewritten query this sensitivity is for. Note different query rewrites could produce different sensitivities.",
        ),
    ] = None
    """
    The rewritten query this sensitivity is for. Note different query rewrites could produce different sensitivities.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
