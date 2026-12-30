

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .associate_id import AssociateId
from .mobility_status import MobilityStatus


class MobilityProcedureSubscriptionFilterCriteria(UniversalBaseModel):
    """
    List of filtering criteria for the subscription. Any filtering criteria from below, which is included in the request, shall also be included in the response.
    """

    app_instance_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="appInstanceId"),
        pydantic.Field(
            alias="appInstanceId",
            description="Identifier of the application instance that registers the Application Mobility Service.",
        ),
    ] = None
    """
    Identifier of the application instance that registers the Application Mobility Service.
    """

    associate_id: typing_extensions.Annotated[
        typing.Optional[typing.List[AssociateId]],
        FieldMetadata(alias="associateId"),
        pydantic.Field(
            alias="associateId",
            description="0 to N identifiers to associate the information for specific UE(s) and flow(s).",
        ),
    ] = None
    """
    0 to N identifiers to associate the information for specific UE(s) and flow(s).
    """

    mobility_status: typing_extensions.Annotated[
        typing.Optional[typing.List[MobilityStatus]],
        FieldMetadata(alias="mobilityStatus"),
        pydantic.Field(
            alias="mobilityStatus",
            description="In case mobilityStatus is not included in the subscription request, the default value 1 = INTER_HOST_MOBILITY_TRIGGERED shall be used and included in the response.",
        ),
    ] = None
    """
    In case mobilityStatus is not included in the subscription request, the default value 1 = INTER_HOST_MOBILITY_TRIGGERED shall be used and included in the response.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
