using System.Diagnostics;
using Windows.Data.Pdf;
using Windows.Graphics.Imaging;
using Windows.Media.Ocr;
using Windows.Storage;
using Windows.Storage.Streams;
using Windows.Globalization;

// OCR-инструмент для сканированных PDF-каталогов монет.
// Рендерит страницы через Windows.Data.Pdf (RenderToStreamAsync в
// InMemoryRandomAccessStream) и распознаёт текст встроенным движком
// Windows.Media.Ocr (en-US / ru). Ссылки на WinMD из System32\WinMetadata.
//
// Использование:
//   ocrpdf <pdf> <out.txt> [lang=en-US] [start=0] [count=-1] [scale=3.0]

if (args.Length < 2)
{
    Console.Error.WriteLine("usage: ocrpdf <pdf> <out.txt> [lang=en-US] [start=0] [count=-1] [scale=3.0]");
    return 1;
}

var pdfPath = args[0];
var outPath = args[1];
var langTag = args.Length > 2 ? args[2] : "en-US";
int start = args.Length > 3 ? int.Parse(args[3]) : 0;
int count = args.Length > 4 ? int.Parse(args[4]) : -1;
double scale = args.Length > 5
    ? double.Parse(args[5], System.Globalization.CultureInfo.InvariantCulture) : 3.0;

var ocr = OcrEngine.TryCreateFromLanguage(new Language(langTag))
    ?? throw new InvalidOperationException($"OCR language '{langTag}' недоступен");
Console.WriteLine($"OCR lang={ocr.RecognizerLanguage}");

var file = await StorageFile.GetFileFromPathAsync(pdfPath);
var pdf = await PdfDocument.LoadFromFileAsync(file);
int total = (int)pdf.PageCount;
int n = count < 0 ? total - start : Math.Min(count, total - start);
Console.WriteLine($"pages total={total} proc {start}..{start + n - 1}");

using var writer = new StreamWriter(outPath, append: false, System.Text.Encoding.UTF8);
var sw = Stopwatch.StartNew();
int errCount = 0;

for (int i = start; i < start + n; i++)
{
    try
    {
        var page = pdf.GetPage((uint)i);
        var size = page.Size;
        var opts = new PdfPageRenderOptions
        {
            DestinationWidth = (uint)Math.Max(1, size.Width * scale),
            DestinationHeight = (uint)Math.Max(1, size.Height * scale),
        };
        using var stream = new InMemoryRandomAccessStream();
        await page.RenderToStreamAsync(stream, opts);
        stream.Seek(0);
        var decoder = await BitmapDecoder.CreateAsync(stream);
        using var bmp = await decoder.GetSoftwareBitmapAsync();
        OcrResult res = await ocr.RecognizeAsync(bmp);

        writer.WriteLine($"=== PAGE {i} ===");
        foreach (var line in res.Lines)
            writer.WriteLine(line.Text);

        int done = i - start + 1;
        if (done % 20 == 0 || done == n)
            Console.WriteLine($"  {done}/{n} pages, errors={errCount}, {sw.Elapsed:hh\\:mm\\:ss}");
    }
    catch (Exception ex)
    {
        errCount++;
        writer.WriteLine($"=== PAGE {i} ===");
        writer.WriteLine($"!! OCR ERROR: {ex.Message}");
        Console.WriteLine($"ERR page {i}: {ex.Message}");
    }
    writer.Flush();
}

// Sentinel-маркер полного завершения (для resumable-батча: файл с этим
// маркером считается готовым и пропускается при повторном запуске).
writer.WriteLine("=== OCR COMPLETE ===");
writer.Close();
Console.WriteLine($"DONE -> {outPath} ({n} pages, errors={errCount}, {sw.Elapsed:hh\\:mm\\:ss})");
return 0;