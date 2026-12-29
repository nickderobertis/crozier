

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class HostPhase2RecoveryImageId(UniversalBaseModel):
    """
    Identity of a host phase2 recovery image.
    """

    sha256hash: typing_extensions.Annotated[
        str, FieldMetadata(alias="sha256_hash"), pydantic.Field(alias="sha256_hash")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
