

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TelephoneNumber(UniversalBaseModel):
    area_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="areaCode"),
        pydantic.Field(alias="areaCode", description='The local "area code", if there is such a concept.'),
    ] = None
    """
    The local "area code", if there is such a concept.
    """

    country_code: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="countryCode"),
        pydantic.Field(
            alias="countryCode",
            description="The international direct dialing code for the country, as per ITU E.164: http://www.itu.int/itudoc/itu-t/ob-lists/icc/e164_763.html",
        ),
    ] = None
    """
    The international direct dialing code for the country, as per ITU E.164: http://www.itu.int/itudoc/itu-t/ob-lists/icc/e164_763.html
    """

    extension: typing.Optional[str] = pydantic.Field(default=None)
    """
    Extension (to be dialed after connection).
    """

    national_prefix: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nationalPrefix"),
        pydantic.Field(
            alias="nationalPrefix",
            description="To call this number from within the same country, the national call prefix may be necessary. This is 1 in the US, 0 in the UK, etc. In the US, it's reasonable to omit the leading 1 when writing the number, but in other countries it is less optional.",
        ),
    ] = None
    """
    To call this number from within the same country, the national call prefix may be necessary. This is 1 in the US, 0 in the UK, etc. In the US, it's reasonable to omit the leading 1 when writing the number, but in other countries it is less optional.
    """

    number: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The actual number, broken down into sections as per local convention. Note that the actual formatting of these sections (hyphen vs space, usage of parentheses) will vary according to local custom.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
