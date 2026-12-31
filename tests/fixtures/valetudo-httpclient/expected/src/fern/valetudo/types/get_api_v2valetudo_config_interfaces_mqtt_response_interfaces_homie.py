

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetApiV2ValetudoConfigInterfacesMqttResponseInterfacesHomie(UniversalBaseModel):
    enabled: bool
    add_icbinv_map_property: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="addICBINVMapProperty"),
        pydantic.Field(
            alias="addICBINVMapProperty",
            description="If true, adds Homie definitions for ICBINV's PNG map topic as that's not possible to add in ICBINV itself.",
        ),
    ]
    """
    If true, adds Homie definitions for ICBINV's PNG map topic as that's not possible to add in ICBINV itself.
    """

    clean_attributes_on_shutdown: typing_extensions.Annotated[
        bool, FieldMetadata(alias="cleanAttributesOnShutdown"), pydantic.Field(alias="cleanAttributesOnShutdown")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
