

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .v3storage_type import V3StorageType


class V3ServersStorage(UniversalBaseModel):
    type: V3StorageType
    iops: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="IOPS"),
        pydantic.Field(
            alias="IOPS",
            description='Min 3000 for GP3, 1000 if IO2. If storageType="GP3", max = 16000.  If storageType= "IO2", max= 64000',
        ),
    ]
    """
    Min 3000 for GP3, 1000 if IO2. If storageType="GP3", max = 16000.  If storageType= "IO2", max= 64000
    """

    size: int = pydantic.Field()
    """
    Min 50Gb, max 16Tb
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
