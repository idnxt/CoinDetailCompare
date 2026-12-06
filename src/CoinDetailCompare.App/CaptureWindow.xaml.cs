using System.Windows;
using System.Windows.Input;
using System.Windows.Media.Imaging;
using System.Windows.Threading;
using CoinDetailCompare.App.Services;
using CoinDetailCompare.App.ViewModels;

namespace CoinDetailCompare.App;

/// <summary>
/// 16:9 capture window: live viewfinder with a green coin template on the left,
/// obverse/reverse previews and shoot/close buttons on the right.
/// Hotkeys are configurable in the settings window (status bar gear);
/// defaults: 1 — shoot obverse, 2 — shoot reverse, ~ — save and next coin,
/// Esc — close.
/// </summary>
public partial class CaptureWindow : Window
{
    private readonly MainViewModel _vm;
    private readonly DispatcherTimer _timer;

    public CaptureWindow(MainViewModel vm)
    {
        InitializeComponent();
        _vm = vm;
        DataContext = vm;
        UpdateHotkeyLabels();

        // Live preview pump (~25 fps).
        _timer = new DispatcherTimer(DispatcherPriority.Render)
        {
            Interval = TimeSpan.FromMilliseconds(40)
        };
        _timer.Tick += (_, _) => PumpFrame();
        Loaded += (_, _) =>
        {
            if (_vm.IsCameraOpen) _timer.Start();
            UpdateLabels();
        };
        Closed += (_, _) => _timer.Stop();
        // Hotkeys may have changed in the settings window while this window
        // was in the background: refresh labels/behaviour on re-activation.
        Activated += (_, _) => UpdateLabels();
        // Refresh the expand/restore caption and hotkey labels when the UI
        // language changes.
        _vm.PropertyChanged += (_, e) =>
        {
            if (e.PropertyName == "T") UpdateLabels();
        };
    }

    private void UpdateLabels()
    {
        UpdateExpandButton();
        UpdateHotkeyLabels();
    }

    /// <summary>Keeps the obverse/reverse preview cards SQUARE (the coin is
    /// round): side = min(half the row width, row height), centred in the
    /// row. Without this the cards stretched into tall rectangles whenever
    /// the column had spare height.</summary>
    private void OnPreviewGridSizeChanged(object sender, SizeChangedEventArgs e)
    {
        double side = Math.Min(e.NewSize.Width / 2 - 6, e.NewSize.Height);
        if (side < 0) side = 0;
        ObsCard.Width = ObsCard.Height = side;
        RevCard.Width = RevCard.Height = side;
    }

    /// <summary>Button labels and the header hint show the hotkeys actually
    /// configured (settings window), not hard-coded ones.</summary>
    private void UpdateHotkeyLabels()
    {
        BtnShootObverse.Content =
            $"{_vm.T("capture.shoot_obverse")} ({HotkeyFormat.Display(_vm.HotkeyObverse)})";
        BtnShootReverse.Content =
            $"{_vm.T("capture.shoot_reverse")} ({HotkeyFormat.Display(_vm.HotkeyReverse)})";
        BtnSaveNext.Content =
            $"{_vm.T("capture.next_coin")} ({HotkeyFormat.Display(_vm.HotkeyNext)})";
        HotkeysHint.Text = string.Format(_vm.T("capture.hotkeys_hint"),
            HotkeyFormat.Display(_vm.HotkeyObverse),
            HotkeyFormat.Display(_vm.HotkeyReverse),
            HotkeyFormat.Display(_vm.HotkeyNext));
    }

    private void PumpFrame()
    {
        if (!_vm.TryGetCameraFrame(out var frame) || frame is null)
            return;

        // The capture pipeline finds the coin at the *frame center*, so the
        // viewfinder must show exactly that center. The live stage in the
        // XAML is a square (1000x1000, rendered 1:1 via Stretch="Fill"), so
        // center-crop the frame to a square: displayed center == frame
        // center == template circle, no matter the frame or cell size.
        var fw = frame.PixelWidth;
        var fh = frame.PixelHeight;
        if (fw > 0 && fh > 0)
        {
            int side = Math.Min(fw, fh);
            LiveImage.Source = new CroppedBitmap(
                frame,
                new Int32Rect((fw - side) / 2, (fh - side) / 2, side, side));
            return;
        }

        LiveImage.Source = frame;
    }

    private void OnShootObverse(object sender, RoutedEventArgs e) => Shoot(_vm.ShootObverseCommand);

    private void OnShootReverse(object sender, RoutedEventArgs e) => Shoot(_vm.ShootReverseCommand);

    private void OnSaveNext(object sender, RoutedEventArgs e) => Shoot(_vm.SaveNextCommand);

    private void OnClose(object sender, RoutedEventArgs e) => Close();

    private void OnToggleMaximize(object sender, RoutedEventArgs e)
    {
        WindowState = WindowState == WindowState.Maximized
            ? WindowState.Normal
            : WindowState.Maximized;
        UpdateExpandButton();
    }

    private void UpdateExpandButton()
    {
        ExpandButton.Content = WindowState == WindowState.Maximized
            ? _vm.T("capture.collapse")
            : _vm.T("capture.expand");
    }

    private static void Shoot(System.Windows.Input.ICommand command)
    {
        if (command.CanExecute(null))
            command.Execute(null);
    }

    protected override void OnKeyDown(KeyEventArgs e)
    {
        base.OnKeyDown(e);
        // Hotkeys come from the settings (AppSettings.Hotkeys); the capture
        // window re-reads them on every key press, so changes apply at once.
        // Esc always closes and is reserved from being assigned a hotkey.
        if (e.Key == Key.Escape)
        {
            Close();
            return;
        }
        if (e.Key == _vm.HotkeyObverse)
            Shoot(_vm.ShootObverseCommand);
        else if (e.Key == _vm.HotkeyReverse)
            Shoot(_vm.ShootReverseCommand);
        else if (e.Key == _vm.HotkeyNext)
            Shoot(_vm.SaveNextCommand);
    }
}
