

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoPipelineViperVsiColumnDataVsiStats(UniversalBaseModel):
    """
    The stats of each output vsi.
    """

    partial_vsi: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="partialVsi"),
        pydantic.Field(alias="partialVsi", description="True if the output vsi is a partial vsi."),
    ] = None
    """
    True if the output vsi is a partial vsi.
    """

    vsi_time: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="vsiTime"),
        pydantic.Field(
            alias="vsiTime", description="The time (in secondes) from vsi_engine init to vsi written to output buffer."
        ),
    ] = None
    """
    The time (in secondes) from vsi_engine init to vsi written to output buffer.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
