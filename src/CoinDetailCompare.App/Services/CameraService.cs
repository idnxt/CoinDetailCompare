using System.IO;
using System.Windows;
using System.Windows.Media;
using System.Windows.Media.Imaging;
using OpenCvSharp;

namespace CoinDetailCompare.App.Services;

/// <summary>Camera device abstraction (webcam capture + frame streaming).</summary>
public interface ICameraDevice : IDisposable
{
    string? Description { get; }
    bool IsOpen { get; }
    bool Open();
    bool TryGetFrame(out BitmapSource? frame);
    void Close();
}

/// <summary>
/// Real webcam capture via OpenCV (VideoCapture).
/// On Windows OpenCvSharp uses DShow/MSMF; device 0 is the default camera.
/// </summary>
public class OpenCvCameraDevice : ICameraDevice
{
    private readonly int _deviceIndex;
    private VideoCapture? _capture;

    // Reused frame buffers: a 1080p BGRA frame is ~8 MB, and allocating one
    // per preview tick (~25 fps) would push ~200 MB/s into the LOH (gen2
    // collections). All consumers run on the UI thread (DispatcherTimer
    // pump + synchronous shoot), so an in-place update into a single
    // WriteableBitmap is safe and needs no Freeze.
    private WriteableBitmap? _frameBmp;
    private byte[]? _frameBuf;

    public string? Description { get; private set; }
    public bool IsOpen { get; private set; }

    public OpenCvCameraDevice(int deviceIndex = 0)
    {
        _deviceIndex = deviceIndex;
    }

    /// <summary>
    /// Finds the first usable camera index in 0..(maxIndex-1), or -1 if none.
    /// </summary>
    public static int DetectFirstCamera(int maxIndex = 4)
    {
        using var probe = new Mat(); // one Mat for all probes instead of one per index
        for (int i = 0; i < maxIndex; i++)
        {
            using var cap = new VideoCapture(i);
            if (cap.IsOpened())
            {
                if (cap.Read(probe) && !probe.Empty())
                    return i;
            }
        }
        return -1;
    }

    public bool Open()
    {
        if (IsOpen)
            return true;
        _capture = new VideoCapture(_deviceIndex);
        if (!_capture.IsOpened())
        {
            _capture.Dispose();
            _capture = null;
            return false;
        }
        // Reasonable defaults for a desktop webcam.
        _capture.Set(VideoCaptureProperties.FrameWidth, 1920);
        _capture.Set(VideoCaptureProperties.FrameHeight, 1080);
        _capture.Set(VideoCaptureProperties.Fps, 30);
        Description = $"Camera #{_deviceIndex}";
        IsOpen = true;
        return true;
    }

    /// <summary>
    /// Returns the full camera frame (no cropping — the viewfinder shows
    /// its center via stretch, and capture always saves the whole frame).
    /// </summary>
    public bool TryGetFrame(out BitmapSource? frame)
    {
        frame = null;
        if (_capture is null || !_capture.IsOpened())
            return false;

        using var mat = new Mat();
        if (!_capture.Read(mat) || mat.Empty())
            return false;

        try
        {
            // Direct pixel hand-off (no PNG round-trip, which throttled the
            // ~25 fps preview): BGR -> BGRA into the reusable buffer, then
            // one WritePixels into the reusable WriteableBitmap.
            int w = mat.Cols, h = mat.Rows;
            using var bgra = new Mat();
            var t = mat.Type();
            if (t == MatType.CV_8UC3)
                Cv2.CvtColor(mat, bgra, ColorConversionCodes.BGR2BGRA);
            else if (t == MatType.CV_8UC4)
                mat.CopyTo(bgra);
            else
                throw new InvalidOperationException($"Unexpected mat type: {t}");

            int stride = bgra.Cols * 4;
            if (_frameBuf is null || _frameBuf.Length != stride * h)
                _frameBuf = new byte[stride * h];
            System.Runtime.InteropServices.Marshal.Copy(bgra.Data, _frameBuf, 0, _frameBuf.Length);
            if (_frameBmp is null || _frameBmp.PixelWidth != w || _frameBmp.PixelHeight != h)
                _frameBmp = new WriteableBitmap(w, h, 96, 96, PixelFormats.Bgra32, null);
            _frameBmp.WritePixels(new Int32Rect(0, 0, w, h), _frameBuf, stride, 0);
            frame = _frameBmp;
            return true;
        }
        catch
        {
            // Fallback: PNG bytes -> BitmapImage (always works). Allocates a
            // fresh frozen image; only taken when the direct path fails.
            Cv2.ImEncode(".png", mat, out var buf);
            var bmp = new BitmapImage();
            bmp.BeginInit();
            bmp.CacheOption = BitmapCacheOption.OnLoad;
            bmp.StreamSource = new MemoryStream(buf);
            bmp.EndInit();
            bmp.Freeze();
            frame = bmp;
            return true;
        }
    }

    public void Close()
    {
        _capture?.Dispose();
        _capture = null;
        IsOpen = false;
        // Drop the reused frame buffers so the preview memory is released
        // with the device, not kept alive until GC.
        _frameBmp = null;
        _frameBuf = null;
    }

    public void Dispose() => Close();
}
