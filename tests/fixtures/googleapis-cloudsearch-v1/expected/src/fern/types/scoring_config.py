

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ScoringConfig(UniversalBaseModel):
    """
    Scoring configurations for a source while processing a Search or Suggest request.
    """

    disable_freshness: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="disableFreshness"),
        pydantic.Field(
            alias="disableFreshness",
            description="Whether to use freshness as a ranking signal. By default, freshness is used as a ranking signal. Note that this setting is not available in the Admin UI.",
        ),
    ] = None
    """
    Whether to use freshness as a ranking signal. By default, freshness is used as a ranking signal. Note that this setting is not available in the Admin UI.
    """

    disable_personalization: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="disablePersonalization"),
        pydantic.Field(
            alias="disablePersonalization",
            description="Whether to personalize the results. By default, personal signals will be used to boost results.",
        ),
    ] = None
    """
    Whether to personalize the results. By default, personal signals will be used to boost results.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
