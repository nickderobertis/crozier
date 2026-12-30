

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FatcatCompactRephilClustersCluster(UniversalBaseModel):
    discrete_weight: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="discreteWeight"),
        pydantic.Field(alias="discreteWeight", description="0...127 corresponds to 0.0 - 1.0"),
    ] = None
    """
    0...127 corresponds to 0.0 - 1.0
    """

    id: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
