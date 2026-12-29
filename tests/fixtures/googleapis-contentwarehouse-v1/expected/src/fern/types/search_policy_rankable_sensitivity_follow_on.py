

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SearchPolicyRankableSensitivityFollowOn(UniversalBaseModel):
    """
    Sensitivity is marked at end of the last turn. See go/followon-sensitivity for more details.
    """

    block_non_v2search_backends: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="blockNonV2SearchBackends"),
        pydantic.Field(
            alias="blockNonV2SearchBackends",
            description="Should e2e search candidates running in parallel with QU (eg. GBot) be blocked.",
        ),
    ] = None
    """
    Should e2e search candidates running in parallel with QU (eg. GBot) be blocked.
    """

    ignore_query_understanding: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ignoreQueryUnderstanding"),
        pydantic.Field(
            alias="ignoreQueryUnderstanding",
            description="Iff true this follow-on sensitivity will rank above the ones determined by query understanding (QU).",
        ),
    ] = None
    """
    Iff true this follow-on sensitivity will rank above the ones determined by query understanding (QU).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
