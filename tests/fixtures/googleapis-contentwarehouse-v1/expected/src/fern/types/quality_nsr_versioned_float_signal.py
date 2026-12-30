

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityNsrVersionedFloatSignal(UniversalBaseModel):
    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    The corresponding float value.
    """

    version_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="versionId"),
        pydantic.Field(alias="versionId", description="Unique version id."),
    ] = None
    """
    Unique version id.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
