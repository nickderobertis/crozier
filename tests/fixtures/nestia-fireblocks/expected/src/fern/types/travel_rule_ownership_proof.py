

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TravelRuleOwnershipProof(UniversalBaseModel):
    type: str = pydantic.Field()
    """
    Type of ownership proof
    """

    id: str = pydantic.Field()
    """
    Identification number
    """

    name: str = pydantic.Field()
    """
    Name of owner
    """

    country: str = pydantic.Field()
    """
    Country of issuance
    """

    issue_date: typing_extensions.Annotated[
        str, FieldMetadata(alias="issueDate"), pydantic.Field(alias="issueDate", description="Date of issuance")
    ]
    """
    Date of issuance
    """

    issuer: str = pydantic.Field()
    """
    Name of issuing entity
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
