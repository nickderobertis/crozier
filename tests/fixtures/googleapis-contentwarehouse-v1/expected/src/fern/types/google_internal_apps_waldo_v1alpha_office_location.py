

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleInternalAppsWaldoV1AlphaOfficeLocation(UniversalBaseModel):
    """
    Office location.
    """

    experimental_building_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="experimentalBuildingId"),
        pydantic.Field(
            alias="experimentalBuildingId",
            description='Experimental. Can change or disappear without warning or notice. References a building from http://google3/ccc/hosted/api/rosy/resources/calendar/building.proto For example "US-NYC-9TH".',
        ),
    ] = None
    """
    Experimental. Can change or disappear without warning or notice. References a building from http://google3/ccc/hosted/api/rosy/resources/calendar/building.proto For example "US-NYC-9TH".
    """

    experimental_desk_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="experimentalDeskId"),
        pydantic.Field(
            alias="experimentalDeskId",
            description='Experimental. Can change or disappear without warning or notice. The desk id. For example "11E358K".',
        ),
    ] = None
    """
    Experimental. Can change or disappear without warning or notice. The desk id. For example "11E358K".
    """

    experimental_floor_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="experimentalFloorId"),
        pydantic.Field(
            alias="experimentalFloorId",
            description='Experimental. Can change or disappear without warning or notice. The floor id. For example "11".',
        ),
    ] = None
    """
    Experimental. Can change or disappear without warning or notice. The floor id. For example "11".
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    The display label of this office location. For example a building name.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
