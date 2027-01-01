

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .health_chain import HealthChain
from .health_contracts import HealthContracts
from .health_ingestion import HealthIngestion
from .health_status import HealthStatus
from .hex_string import HexString


class Health(UniversalBaseModel):
    """
    Service health and binding information
    """

    status: HealthStatus
    contracts: HealthContracts
    sealing_pub_key: typing_extensions.Annotated[
        HexString, FieldMetadata(alias="sealingPubKey"), pydantic.Field(alias="sealingPubKey")
    ]
    chain: HealthChain
    ingestion: HealthIngestion

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
