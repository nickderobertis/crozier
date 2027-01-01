

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .base_jws_cert import BaseJwsCert


class DfspjwsCertInput(BaseJwsCert):
    """
    The BaseJWSCert certificate with the dfpsId.
    """

    dfsp_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dfspId"), pydantic.Field(alias="dfspId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
