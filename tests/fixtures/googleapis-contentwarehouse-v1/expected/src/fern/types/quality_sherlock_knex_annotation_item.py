

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualitySherlockKnexAnnotationItem(UniversalBaseModel):
    calibrated_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="calibratedScore"),
        pydantic.Field(alias="calibratedScore", description="in [0, 1]."),
    ] = None
    """
    in [0, 1].
    """

    debug_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="debugName"), pydantic.Field(alias="debugName")
    ] = None
    equivalent_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="equivalentMid"),
        pydantic.Field(alias="equivalentMid", description="in /m/ or /g/."),
    ] = None
    """
    in /m/ or /g/.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    in [0, 1].
    """

    version: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
