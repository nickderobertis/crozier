

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .country_code import CountryCode
from .date_no_time import DateNoTime
from .file_reference_list import FileReferenceList
from .labels_list import LabelsList
from .link_description_list import LinkDescriptionList


class Document(UniversalBaseModel):
    """
    The document object.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The encrypted identifier for the document.
    """

    labels: typing.Optional[LabelsList] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The file name.
    """

    identification_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    The number for the document. It is the ID number if the document is `ID CARD`, the passport number if the document is `PASSPORT`, etc.
    """

    issue_date: typing.Optional[DateNoTime] = pydantic.Field(default=None)
    """
    The issue date of the document.
    """

    expiry_date: typing.Optional[DateNoTime] = pydantic.Field(default=None)
    """
    The expire data of the document.
    """

    issuing_country_code: typing.Optional[CountryCode] = pydantic.Field(default=None)
    """
    The country code of the document.
    """

    files: typing.Optional[FileReferenceList] = None
    links: typing.Optional[LinkDescriptionList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
