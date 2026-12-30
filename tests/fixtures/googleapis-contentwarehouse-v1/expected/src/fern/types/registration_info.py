

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RegistrationInfo(UniversalBaseModel):
    """
    Domain registration information for the document. NEXT ID TO USE: 3
    """

    created_date: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="createdDate"),
        pydantic.Field(
            alias="createdDate",
            description="This is the number of days since January 1st 1995 that this domain was last created. This should always fit in 15 bits.",
        ),
    ] = None
    """
    This is the number of days since January 1st 1995 that this domain was last created. This should always fit in 15 bits.
    """

    expired_date: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="expiredDate"),
        pydantic.Field(
            alias="expiredDate",
            description="This is the number of days since January 1st 1995 that this domain last expired. This should always fit in 15 bits. Jan 1st 1995 was chosen by the history project as a special epoch date. Both the registrationinfo dates and the linkage dates are measured in days since this epoch.",
        ),
    ] = None
    """
    This is the number of days since January 1st 1995 that this domain last expired. This should always fit in 15 bits. Jan 1st 1995 was chosen by the history project as a special epoch date. Both the registrationinfo dates and the linkage dates are measured in days since this epoch.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
