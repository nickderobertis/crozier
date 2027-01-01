



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .add_header_name_structure import AddHeaderNameStructure
    from .column_type_mismatch import ColumnTypeMismatch
    from .column_type_mismatch_report import ColumnTypeMismatchReport
    from .convert_table_request_mode import ConvertTableRequestMode
    from .converter_type import ConverterType
    from .empty_column_report import EmptyColumnReport
    from .empty_header_report import EmptyHeaderReport
    from .empty_row_report import EmptyRowReport
    from .fill_empty_column_structure import FillEmptyColumnStructure
    from .fill_empty_row_structure import FillEmptyRowStructure
    from .grouped_header_report import GroupedHeaderReport
    from .header_placement_type import HeaderPlacementType
    from .match_type import MatchType
    from .matcher_type import MatcherType
    from .merge_columns_structure import MergeColumnsStructure
    from .mergeable_columns_report import MergeableColumnsReport
    from .missing_entry_report import MissingEntryReport
    from .oauth_scope import OauthScope
    from .pivot_matrix_structure import PivotMatrixStructure
    from .position import Position
    from .preview_convert_table_request import PreviewConvertTableRequest
    from .remove_column_by_index_structure import RemoveColumnByIndexStructure
    from .remove_columns_settings import RemoveColumnsSettings
    from .remove_footer_settings import RemoveFooterSettings
    from .remove_footer_structure import RemoveFooterStructure
    from .remove_grouped_header_structure import RemoveGroupedHeaderStructure
    from .remove_header_settings import RemoveHeaderSettings
    from .remove_header_structure import RemoveHeaderStructure
    from .remove_invalid_rows_settings import RemoveInvalidRowsSettings
    from .remove_invalid_rows_structure import RemoveInvalidRowsStructure
    from .remove_keyword_structure import RemoveKeywordStructure
    from .remove_keywords_settings import RemoveKeywordsSettings
    from .remove_keywords_settings_match_type import RemoveKeywordsSettingsMatchType
    from .remove_keywords_structure import RemoveKeywordsStructure
    from .remove_leading_column_settings import RemoveLeadingColumnSettings
    from .remove_leading_column_structure import RemoveLeadingColumnStructure
    from .remove_leading_columns_settings import RemoveLeadingColumnsSettings
    from .remove_row_by_index_structure import RemoveRowByIndexStructure
    from .remove_trailing_column_settings import RemoveTrailingColumnSettings
    from .remove_trailing_column_structure import RemoveTrailingColumnStructure
    from .replace_entries_structure import ReplaceEntriesStructure
    from .report import (
        Report,
        Report_ColumnTypeMismatch,
        Report_EmptyColumn,
        Report_EmptyHeader,
        Report_EmptyRow,
        Report_GroupedHeader,
        Report_MergeableColumns,
        Report_MissingEntry,
        Report_SameAsHeader,
        Report_SplitRow,
        Report_Sum,
        Report_TransposeMatrix,
    )
    from .report_type import ReportType
    from .same_as_header_report import SameAsHeaderReport
    from .split_cell_structure import SplitCellStructure
    from .split_cell_structure_mode import SplitCellStructureMode
    from .split_row_report import SplitRowReport
    from .structure import (
        Structure,
        Structure_AddHeaderName,
        Structure_FillEmptyColumn,
        Structure_FillEmptyRow,
        Structure_MergeColumns,
        Structure_PivotMatrix,
        Structure_RemoveColumnByIndex,
        Structure_RemoveFooter,
        Structure_RemoveGroupedHeader,
        Structure_RemoveHeader,
        Structure_RemoveInvalidRows,
        Structure_RemoveKeyword,
        Structure_RemoveLeadingColumn,
        Structure_RemoveRowByIndex,
        Structure_RemoveTrailingColumn,
        Structure_ReplaceEntries,
        Structure_SplitCell,
        Structure_TransposeMatrix,
    )
    from .structure_summary import StructureSummary
    from .sum_report import SumReport
    from .table_structure import TableStructure
    from .table_structure_generation_response import TableStructureGenerationResponse
    from .table_structure_generation_settings import TableStructureGenerationSettings
    from .table_structure_summary import TableStructureSummary
    from .transpose_matrix_report import TransposeMatrixReport
    from .transpose_matrix_structure import TransposeMatrixStructure
_dynamic_imports: typing.Dict[str, str] = {
    "AddHeaderNameStructure": ".add_header_name_structure",
    "ColumnTypeMismatch": ".column_type_mismatch",
    "ColumnTypeMismatchReport": ".column_type_mismatch_report",
    "ConvertTableRequestMode": ".convert_table_request_mode",
    "ConverterType": ".converter_type",
    "EmptyColumnReport": ".empty_column_report",
    "EmptyHeaderReport": ".empty_header_report",
    "EmptyRowReport": ".empty_row_report",
    "FillEmptyColumnStructure": ".fill_empty_column_structure",
    "FillEmptyRowStructure": ".fill_empty_row_structure",
    "GroupedHeaderReport": ".grouped_header_report",
    "HeaderPlacementType": ".header_placement_type",
    "MatchType": ".match_type",
    "MatcherType": ".matcher_type",
    "MergeColumnsStructure": ".merge_columns_structure",
    "MergeableColumnsReport": ".mergeable_columns_report",
    "MissingEntryReport": ".missing_entry_report",
    "OauthScope": ".oauth_scope",
    "PivotMatrixStructure": ".pivot_matrix_structure",
    "Position": ".position",
    "PreviewConvertTableRequest": ".preview_convert_table_request",
    "RemoveColumnByIndexStructure": ".remove_column_by_index_structure",
    "RemoveColumnsSettings": ".remove_columns_settings",
    "RemoveFooterSettings": ".remove_footer_settings",
    "RemoveFooterStructure": ".remove_footer_structure",
    "RemoveGroupedHeaderStructure": ".remove_grouped_header_structure",
    "RemoveHeaderSettings": ".remove_header_settings",
    "RemoveHeaderStructure": ".remove_header_structure",
    "RemoveInvalidRowsSettings": ".remove_invalid_rows_settings",
    "RemoveInvalidRowsStructure": ".remove_invalid_rows_structure",
    "RemoveKeywordStructure": ".remove_keyword_structure",
    "RemoveKeywordsSettings": ".remove_keywords_settings",
    "RemoveKeywordsSettingsMatchType": ".remove_keywords_settings_match_type",
    "RemoveKeywordsStructure": ".remove_keywords_structure",
    "RemoveLeadingColumnSettings": ".remove_leading_column_settings",
    "RemoveLeadingColumnStructure": ".remove_leading_column_structure",
    "RemoveLeadingColumnsSettings": ".remove_leading_columns_settings",
    "RemoveRowByIndexStructure": ".remove_row_by_index_structure",
    "RemoveTrailingColumnSettings": ".remove_trailing_column_settings",
    "RemoveTrailingColumnStructure": ".remove_trailing_column_structure",
    "ReplaceEntriesStructure": ".replace_entries_structure",
    "Report": ".report",
    "ReportType": ".report_type",
    "Report_ColumnTypeMismatch": ".report",
    "Report_EmptyColumn": ".report",
    "Report_EmptyHeader": ".report",
    "Report_EmptyRow": ".report",
    "Report_GroupedHeader": ".report",
    "Report_MergeableColumns": ".report",
    "Report_MissingEntry": ".report",
    "Report_SameAsHeader": ".report",
    "Report_SplitRow": ".report",
    "Report_Sum": ".report",
    "Report_TransposeMatrix": ".report",
    "SameAsHeaderReport": ".same_as_header_report",
    "SplitCellStructure": ".split_cell_structure",
    "SplitCellStructureMode": ".split_cell_structure_mode",
    "SplitRowReport": ".split_row_report",
    "Structure": ".structure",
    "StructureSummary": ".structure_summary",
    "Structure_AddHeaderName": ".structure",
    "Structure_FillEmptyColumn": ".structure",
    "Structure_FillEmptyRow": ".structure",
    "Structure_MergeColumns": ".structure",
    "Structure_PivotMatrix": ".structure",
    "Structure_RemoveColumnByIndex": ".structure",
    "Structure_RemoveFooter": ".structure",
    "Structure_RemoveGroupedHeader": ".structure",
    "Structure_RemoveHeader": ".structure",
    "Structure_RemoveInvalidRows": ".structure",
    "Structure_RemoveKeyword": ".structure",
    "Structure_RemoveLeadingColumn": ".structure",
    "Structure_RemoveRowByIndex": ".structure",
    "Structure_RemoveTrailingColumn": ".structure",
    "Structure_ReplaceEntries": ".structure",
    "Structure_SplitCell": ".structure",
    "Structure_TransposeMatrix": ".structure",
    "SumReport": ".sum_report",
    "TableStructure": ".table_structure",
    "TableStructureGenerationResponse": ".table_structure_generation_response",
    "TableStructureGenerationSettings": ".table_structure_generation_settings",
    "TableStructureSummary": ".table_structure_summary",
    "TransposeMatrixReport": ".transpose_matrix_report",
    "TransposeMatrixStructure": ".transpose_matrix_structure",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "AddHeaderNameStructure",
    "ColumnTypeMismatch",
    "ColumnTypeMismatchReport",
    "ConvertTableRequestMode",
    "ConverterType",
    "EmptyColumnReport",
    "EmptyHeaderReport",
    "EmptyRowReport",
    "FillEmptyColumnStructure",
    "FillEmptyRowStructure",
    "GroupedHeaderReport",
    "HeaderPlacementType",
    "MatchType",
    "MatcherType",
    "MergeColumnsStructure",
    "MergeableColumnsReport",
    "MissingEntryReport",
    "OauthScope",
    "PivotMatrixStructure",
    "Position",
    "PreviewConvertTableRequest",
    "RemoveColumnByIndexStructure",
    "RemoveColumnsSettings",
    "RemoveFooterSettings",
    "RemoveFooterStructure",
    "RemoveGroupedHeaderStructure",
    "RemoveHeaderSettings",
    "RemoveHeaderStructure",
    "RemoveInvalidRowsSettings",
    "RemoveInvalidRowsStructure",
    "RemoveKeywordStructure",
    "RemoveKeywordsSettings",
    "RemoveKeywordsSettingsMatchType",
    "RemoveKeywordsStructure",
    "RemoveLeadingColumnSettings",
    "RemoveLeadingColumnStructure",
    "RemoveLeadingColumnsSettings",
    "RemoveRowByIndexStructure",
    "RemoveTrailingColumnSettings",
    "RemoveTrailingColumnStructure",
    "ReplaceEntriesStructure",
    "Report",
    "ReportType",
    "Report_ColumnTypeMismatch",
    "Report_EmptyColumn",
    "Report_EmptyHeader",
    "Report_EmptyRow",
    "Report_GroupedHeader",
    "Report_MergeableColumns",
    "Report_MissingEntry",
    "Report_SameAsHeader",
    "Report_SplitRow",
    "Report_Sum",
    "Report_TransposeMatrix",
    "SameAsHeaderReport",
    "SplitCellStructure",
    "SplitCellStructureMode",
    "SplitRowReport",
    "Structure",
    "StructureSummary",
    "Structure_AddHeaderName",
    "Structure_FillEmptyColumn",
    "Structure_FillEmptyRow",
    "Structure_MergeColumns",
    "Structure_PivotMatrix",
    "Structure_RemoveColumnByIndex",
    "Structure_RemoveFooter",
    "Structure_RemoveGroupedHeader",
    "Structure_RemoveHeader",
    "Structure_RemoveInvalidRows",
    "Structure_RemoveKeyword",
    "Structure_RemoveLeadingColumn",
    "Structure_RemoveRowByIndex",
    "Structure_RemoveTrailingColumn",
    "Structure_ReplaceEntries",
    "Structure_SplitCell",
    "Structure_TransposeMatrix",
    "SumReport",
    "TableStructure",
    "TableStructureGenerationResponse",
    "TableStructureGenerationSettings",
    "TableStructureSummary",
    "TransposeMatrixReport",
    "TransposeMatrixStructure",
]
