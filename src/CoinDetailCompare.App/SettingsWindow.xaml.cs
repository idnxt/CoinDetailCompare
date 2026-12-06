using System.Windows;
using System.Windows.Controls;
using System.Windows.Input;
using CoinDetailCompare.App.Services;

namespace CoinDetailCompare.App;

/// <summary>
/// Settings window (status bar gear button). Currently: capture-window
/// hotkeys — three actions (obverse / reverse / next coin). Click the key
/// button of an action, then press the new key; changes are persisted to
/// appsettings.json immediately and take effect in an open capture window
/// as soon as it is re-activated.
/// </summary>
public partial class SettingsWindow : Window
{
    private readonly AppSettings _settings;
    private readonly Strings _strings;
    /// <summary>Button currently awaiting a key press (null = idle).</summary>
    private Button? _capturing;

    public SettingsWindow(AppSettings settings, Strings strings)
    {
        InitializeComponent();
        _settings = settings;
        _strings = strings;
        RefreshLabels();
        // Keep labels in sync when the UI language changes.
        _strings.PropertyChanged += (_, _) => RefreshLabels();
    }

    // ---- labels ----

    private void RefreshLabels()
    {
        BtnObverse.Content = KeyLabel(_settings.Hotkeys.Obverse, HotkeyFormat.DefaultObverse);
        BtnReverse.Content = KeyLabel(_settings.Hotkeys.Reverse, HotkeyFormat.DefaultReverse);
        BtnNext.Content = KeyLabel(_settings.Hotkeys.Next, HotkeyFormat.DefaultNext);
        if (_capturing is not null)
            _capturing.Content = _strings["settings.press_key"];
    }

    private static string KeyLabel(string stored, Key fallback)
    {
        var key = HotkeyFormat.Parse(stored);
        return HotkeyFormat.Display(key == Key.None ? fallback : key);
    }

    // ---- hotkey assignment ----

    private void OnHotkeyClick(object sender, RoutedEventArgs e)
    {
        if (sender is not Button btn)
            return;
        _capturing = btn;
        btn.Content = _strings["settings.press_key"];
        btn.Focus();
    }

    protected override void OnPreviewKeyDown(KeyEventArgs e)
    {
        base.OnPreviewKeyDown(e);

        if (_capturing is null)
        {
            // Idle: Esc closes the window.
            if (e.Key == Key.Escape)
                Close();
            return;
        }

        e.Handled = true;
        // Alt-combos arrive as Key.System; use the real key.
        var key = e.Key == Key.System ? e.SystemKey : e.Key;

        if (key == Key.Escape)
        {
            // Cancel the pending assignment.
            _capturing = null;
            RefreshLabels();
            return;
        }
        if (IsReserved(key))
        {
            StatusLine.Text = _strings["settings.key_reserved"];
            return;
        }
        if (TakenByOtherAction(key))
        {
            StatusLine.Text = _strings["settings.key_taken"];
            return;
        }

        Assign(key);
        _settings.Persist?.Invoke();
        _capturing = null;
        RefreshLabels();
        StatusLine.Text = _strings["settings.saved"];
    }

    /// <summary>Keys that must stay free: window control + modifiers + Tab
    /// (focus navigation).</summary>
    private static bool IsReserved(Key key) => key is
        Key.None or Key.Escape or Key.Tab
        or Key.LeftCtrl or Key.RightCtrl
        or Key.LeftAlt or Key.RightAlt
        or Key.LeftShift or Key.RightShift
        or Key.LWin or Key.RWin
        or Key.Apps;

    private bool TakenByOtherAction(Key key)
        => (!ReferenceEquals(_capturing, BtnObverse)
            && HotkeyFormat.Parse(_settings.Hotkeys.Obverse) == key)
        || (!ReferenceEquals(_capturing, BtnReverse)
            && HotkeyFormat.Parse(_settings.Hotkeys.Reverse) == key)
        || (!ReferenceEquals(_capturing, BtnNext)
            && HotkeyFormat.Parse(_settings.Hotkeys.Next) == key);

    private void Assign(Key key)
    {
        var name = key.ToString();
        if (ReferenceEquals(_capturing, BtnObverse))
            _settings.Hotkeys.Obverse = name;
        else if (ReferenceEquals(_capturing, BtnReverse))
            _settings.Hotkeys.Reverse = name;
        else if (ReferenceEquals(_capturing, BtnNext))
            _settings.Hotkeys.Next = name;
    }

    // ---- bottom buttons ----

    private void OnReset(object sender, RoutedEventArgs e)
    {
        _settings.Hotkeys.Obverse = HotkeyFormat.DefaultObverse.ToString();
        _settings.Hotkeys.Reverse = HotkeyFormat.DefaultReverse.ToString();
        _settings.Hotkeys.Next = HotkeyFormat.DefaultNext.ToString();
        _settings.Persist?.Invoke();
        _capturing = null;
        RefreshLabels();
        StatusLine.Text = _strings["settings.saved"];
    }

    private void OnCloseClick(object sender, RoutedEventArgs e) => Close();
}