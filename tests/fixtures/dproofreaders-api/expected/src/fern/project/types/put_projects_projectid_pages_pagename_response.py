

import typing

from ...types.checkin_response import CheckinResponse
from ...types.page_text_state import PageTextState
from ...types.proof_page import ProofPage

PutProjectsProjectidPagesPagenameResponse = typing.Union[CheckinResponse, ProofPage, PageTextState]
