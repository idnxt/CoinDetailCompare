# OCR scanned coin-catalog PDFs via Windows.Media.Ocr + Windows.Data.Pdf.
# ASCII-only literals (PowerShell 5.1 reads .ps1 as ANSI).
#
# Usage:
#   powershell -File ocr.ps1 -Pdf <path> -Out <txt> [-Lang en-US|ru-RU] [-Start 0] [-Count -1] [-Scale 3.0] [-SelfTest]
param(
    [Parameter(Mandatory=$true)][string]$Pdf,
    [Parameter(Mandatory=$true)][string]$Out,
    [string]$Lang = 'en-US',
    [int]$Start = 0,
    [int]$Count = -1,
    [double]$Scale = 3.0,
    [switch]$SelfTest
)
$ErrorActionPreference = 'Stop'

Add-Type -AssemblyName System.Runtime.WindowsRuntime
$ext = [System.WindowsRuntimeSystemExtensions]
$asTaskOp = ($ext.GetMethods() | Where-Object {
    $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and
    $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
$asTaskAct = ($ext.GetMethods() | Where-Object {
    $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and
    $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncAction' })[0]

function AwaitOp($op, [System.Type]$type) {
    $m = $asTaskOp.MakeGenericMethod($type)
    $t = $m.Invoke($null, @($op)); $t.Wait(); return $t.Result
}
function AwaitAct($op) {
    $t = $asTaskAct.Invoke($null, @($op)); $t.Wait()
}
function T([string]$full, [string]$asm) {
    return [System.Type]::GetType("$full, $asm, ContentType=WindowsRuntime")
}

$StorageFile  = T 'Windows.Storage.StorageFile' 'Windows.Storage'
$PdfDocument  = T 'Windows.Data.Pdf.PdfDocument' 'Windows.Data'
$PdfPage      = T 'Windows.Data.Pdf.PdfPage' 'Windows.Data'
$RenderOpts   = T 'Windows.Data.Pdf.PdfPageRenderOptions' 'Windows.Data'
$IRandStream  = T 'Windows.Storage.Streams.IRandomAccessStream' 'Windows.Storage'
$InMemoryRand = T 'Windows.Storage.Streams.InMemoryRandomAccessStream' 'Windows.Storage'
$BitmapDecoder= T 'Windows.Graphics.Imaging.BitmapDecoder' 'Windows.Graphics'
$SoftBitmap   = T 'Windows.Graphics.Imaging.SoftwareBitmap' 'Windows.Graphics'
$OcrEngine    = T 'Windows.Media.Ocr.OcrEngine' 'Windows.Media'
$OcrResult    = T 'Windows.Media.Ocr.OcrResult' 'Windows.Media'
$Language     = T 'Windows.Globalization.Language' 'Windows.Globalization'

# RenderToStreamAsync(IRandomAccessStream, PdfPageRenderOptions) via reflection
# (PowerShell overload resolution fails on the WinRT interface parameter).
$renderMI = $null
foreach ($m in $PdfPage.GetMethods()) {
    if ($m.Name -eq 'RenderToStreamAsync' -and $m.GetParameters().Count -eq 2) {
        $renderMI = $m; break
    }
}
if ($null -eq $renderMI) { throw 'RenderToStreamAsync(stream,options) MethodInfo not found' }

$ocr = $OcrEngine::TryCreateFromLanguage([Activator]::CreateInstance($Language, @($Lang)))
if ($null -eq $ocr) { throw "OCR language '$Lang' unavailable" }
Write-Host ("OCR lang=" + $ocr.RecognizerLanguage)

$sf = AwaitOp ($StorageFile::GetFileFromPathAsync($Pdf)) $StorageFile
$pdfDoc = AwaitOp ($PdfDocument::LoadFromFileAsync($sf)) $PdfDocument
$total = [int]$pdfDoc.PageCount
$n = if ($Count -lt 0) { $total - $Start } else { [Math]::Min($Count, $total - $Start) }
Write-Host ("pages total=$total proc $Start.." + ($Start + $n - 1))

$sw = [System.Diagnostics.Stopwatch]::StartNew()
$writer = New-Object System.IO.StreamWriter($Out, $false, [System.Text.Encoding]::UTF8)
$sb = New-Object System.Text.StringBuilder
$errCount = 0

for ($i = $Start; $i -lt ($Start + $n); $i++) {
    [void]$sb.Clear()
    [void]$sb.AppendLine('=== PAGE ' + $i + ' ===')
    try {
        $page = $pdfDoc.GetPage([uint32]$i)
        $size = $page.Size
        $out = [Activator]::CreateInstance($InMemoryRand)
        $opts = [Activator]::CreateInstance($RenderOpts)
        $opts.DestinationWidth  = [uint32][Math]::Max(1, $size.Width  * $Scale)
        $opts.DestinationHeight = [uint32][Math]::Max(1, $size.Height * $Scale)
        AwaitAct ($renderMI.Invoke($page, @($out, $opts)))
        $out.Seek(0)
        $decoder = AwaitOp ($BitmapDecoder::CreateAsync($out)) $BitmapDecoder
        $bmp = AwaitOp ($decoder.GetSoftwareBitmapAsync()) $SoftBitmap
        $res = AwaitOp ($ocr.RecognizeAsync($bmp)) $OcrResult
        foreach ($line in $res.Lines) { [void]$sb.AppendLine($line.Text) }
        if ($SelfTest) {
            Write-Host ('--- page ' + $i + ' bitmap ' + $bmp.PixelWidth + 'x' + $bmp.PixelHeight + ' ---')
            Write-Host ($sb.ToString())
        }
    } catch {
        $errCount++
        [void]$sb.AppendLine('!! OCR ERROR page ' + $i + ': ' + $_.Exception.Message)
        Write-Host ('ERR page ' + $i + ': ' + $_.Exception.Message)
    }
    $writer.Write($sb.ToString())
    $writer.Flush()

    $done = $i - $Start + 1
    if (($done % 20) -eq 0 -or $done -eq $n) {
        Write-Host ('  ' + $done + '/' + $n + ' pages, errors=' + $errCount + ', ' + $sw.Elapsed.ToString())
    }
}
$writer.Close()
Write-Host ('DONE -> ' + $Out + ' (' + $n + ' pages, errors=' + $errCount + ', ' + $sw.Elapsed.ToString() + ')')