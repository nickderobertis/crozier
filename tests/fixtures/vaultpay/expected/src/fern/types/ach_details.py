

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ach_details_sec_code import AchDetailsSecCode


class AchDetails(UniversalBaseModel):
    """
    Required fields for ACH payments
    """

    sec_code: typing.Optional[AchDetailsSecCode] = pydantic.Field(default=None)
    """
    NACHA Standard Entry Class code:
    - `CCD` — Corporate Credit or Debit
    - `PPD` — Prearranged Payment and Deposit
    - `WEB` — Internet-initiated
    - `TEL` — Telephone-initiated
    """

    entry_description: typing.Optional[str] = pydantic.Field(default=None)
    """
    10-character description that appears on the recipient's bank statement
    """

    effective_date: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    Requested settlement date (YYYY-MM-DD). Must be a banking day.
    """

    batch_mode: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true, the charge is queued for batch processing at 4:00 PM ET.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
