using System.IO;
using System.Windows;
using CoinDetailCompare.App.Services;
using CoinDetailCompare.App.ViewModels;

namespace CoinDetailCompare.App;

public partial class App : Application
{
    // Kept for explicit disposal on exit (memory discipline: device handles
    // and the HTTP client are released deterministically, not via GC).
    private BackendClient? _backend;
    private ICameraDevice? _camera;

    protected override void OnStartup(StartupEventArgs e)
    {
        base.OnStartup(e);

        var baseDir = AppDomain.CurrentDomain.BaseDirectory;
        var settingsSvc = new SettingsService(baseDir);
        var settings = settingsSvc.Current;
        settings.Persist = () => settingsSvc.Save();

        var backend = new BackendClient(settings.BackendBaseUrl);
        _backend = backend;
        var db = new DbService(settings.DbPath, settings.SchemaPath);
        int camIndex = OpenCvCameraDevice.DetectFirstCamera();
        var camera = camIndex >= 0 ? new OpenCvCameraDevice(camIndex) : new OpenCvCameraDevice(0);
        _camera = camera;
        var loc = new LocalizationService(Path.Combine(baseDir, "Resources", "i18n"));
        loc.SetLanguage(settings.UiLanguage);

        // XAML binds labels via {Binding ['key'], Source={StaticResource Strings}}.
        var strings = new Strings(loc);
        Resources["Strings"] = strings;

        var vm = new MainViewModel(settings, backend, db, camera, loc, strings);
        var window = new MainWindow { DataContext = vm };
        window.Title = strings["app.title"];
        vm.PropertyChanged += (_, e) =>
        {
            if (e.PropertyName == nameof(MainViewModel.Language) && MainWindow != null)
                MainWindow.Title = strings["app.title"];
        };
        MainWindow = window;
        window.Show();
    }

    protected override void OnExit(ExitEventArgs e)
    {
        // Release the camera device and the HTTP client explicitly so their
        // resources (video capture, sockets/buffers) are not left to the GC.
        try { _camera?.Dispose(); } catch { /* best effort on exit */ }
        try { _backend?.Dispose(); } catch { /* best effort on exit */ }
        _camera = null;
        _backend = null;
        base.OnExit(e);
    }
}
