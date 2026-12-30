

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lw_m2m_instance import LwM2MInstance


class LwM2MObject(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    LwM2M Object id.
    """

    key_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="keyId"),
        pydantic.Field(alias="keyId", description="LwM2M Object key id."),
    ] = None
    """
    LwM2M Object key id.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    LwM2M Object name.
    """

    multiple: typing.Optional[bool] = pydantic.Field(default=None)
    """
    LwM2M Object multiple.
    """

    mandatory: typing.Optional[bool] = pydantic.Field(default=None)
    """
    LwM2M Object mandatory.
    """

    instances: typing.Optional[typing.List[LwM2MInstance]] = pydantic.Field(default=None)
    """
    LwM2M Object instances.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
