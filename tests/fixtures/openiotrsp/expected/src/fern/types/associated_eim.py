

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssociatedEim(UniversalBaseModel):
    eim_id: typing_extensions.Annotated[str, FieldMetadata(alias="eimId"), pydantic.Field(alias="eimId")]
    eim_fqdn: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="eimFqdn"), pydantic.Field(alias="eimFqdn")
    ] = None
    eim_id_type: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="eimIdType"), pydantic.Field(alias="eimIdType")
    ] = None
    counter_value: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="counterValue"), pydantic.Field(alias="counterValue")
    ] = None
    association_token: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="associationToken"), pydantic.Field(alias="associationToken")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
