

import typing

from .detailed_page import DetailedPage
from .page import Page

ListNotesResponse = typing.Union[Page, DetailedPage]
