

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .certificate import Certificate


class InboundCertificate(Certificate):
    hub_ca_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="hubCAId"),
        pydantic.Field(alias="hubCAId", description="Hub CA Id which created the Certificate"),
    ] = None
    """
    Hub CA Id which created the Certificate
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
