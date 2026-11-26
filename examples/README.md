# Aspose.Cells Cloud Python SDK examples

These examples mirror the Java SDK examples and target the new-model v4.0
API. They run against `sdks/python_sdk` and use the hand-written facades or
the generated request classes.

The examples live in the repository, not in the published Python package.

## Prerequisites

```bash
export CellsCloudClientId=your-client-id
export CellsCloudClientSecret=your-client-secret
# Optional; defaults to https://api.aspose.cloud
export CellsCloudApiBaseUrl=https://api.aspose.cloud
```

PowerShell:

```powershell
$env:CellsCloudClientId = "your-client-id"
$env:CellsCloudClientSecret = "your-client-secret"
```

`ProductClientId` / `ProductClientSecret` are accepted as aliases.

## Running

From this directory:

```bash
cd examples
python Example_QuickStart.py
python Example_ConvertWorkbook.py
python Example_StorageManagement.py
python Example_WorksheetManagement.py
python Example_MergeWorkbooks.py
python Example_SplitWorkbook.py
python Example_TextProcessing.py
python Example_Protection.py
python Example_GetWorksheetCell.py
python Example_CalculateFormula.py
```

`_common.py` puts the SDK root on `sys.path`, so the examples work without
installing the package. Outputs are written to `examples/output/`
(git-ignored); cloud examples use the `PythonSDKExamples` folder.

## Sample map

| Example | What it shows |
| --- | --- |
| `Example_QuickStart.py` | `converter.convert` local xlsx -> PDF |
| `Example_ConvertWorkbook.py` | Local PDF/CSV, cloud workbook and worksheet export |
| `Example_StorageManagement.py` | Upload, list, download, delete storage files |
| `Example_WorksheetManagement.py` | Create/add/rename/list worksheets |
| `Example_MergeWorkbooks.py` | Local merge; `PostWorkbooksMergeRequest` |
| `Example_SplitWorkbook.py` | Local split zip; `split_remote_spreadsheet` |
| `Example_TextProcessing.py` | Local and cloud text replacement |
| `Example_Protection.py` | `PostProtectWorkbookRequest` / `DeleteUnProtectWorkbookRequest` |
| `Example_GetWorksheetCell.py` | `GetWorksheetCellRequest` |
| `Example_CalculateFormula.py` | `PostWorkbookCalculateFormulaRequest` |

## Notes

- Import paths: `aspose.cells.cloud.converter`, `aspose.cells.cloud.editor`,
  `aspose.cells.cloud.searcher`, `aspose.cells.cloud.dataprocessing`,
  `aspose.cells.cloud.datasource`, `aspose.cells.cloud.requests.*`,
  `aspose.cells.cloud.models`.
- Inputs/outputs use `FilePathSource` / `FilePathSink` (or `BytesSource` /
  `BytesSink`); facades write response bytes to the sink.
- In the v4.0 API a local split returns a zip archive; a local merge merges
  the worksheets of one workbook. Use the remote variants to merge separate
  cloud files or split into a cloud folder.
