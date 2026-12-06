using System.Windows.Input;

namespace CoinDetailCompare.App.Services;

/// <summary>
/// Capture hotkeys: stored in appsettings.json as WPF <see cref="Key"/> names
/// (e.g. "D1", "OemTilde"), configured from the settings window (status bar
/// gear button). This helper parses/stores them and renders human-readable
/// labels ("1", "~", "F5", "Num3").
/// </summary>
public static class HotkeyFormat
{
    public static readonly Key DefaultObverse = Key.D1;
    public static readonly Key DefaultReverse = Key.D2;
    public static readonly Key DefaultNext = Key.OemTilde;

    /// <summary>Parses a stored key name; returns <see cref="Key.None"/> when
    /// the value is missing/invalid (callers fall back to the defaults).</summary>
    public static Key Parse(string? value)
        => Enum.TryParse(value, ignoreCase: true, out Key key) && key != Key.None
            ? key
            : Key.None;

    /// <summary>Parses a stored key name, falling back to <paramref name="fallback"/>
    /// when the value is missing/invalid.</summary>
    public static Key ParseOr(string? value, Key fallback)
    {
        var key = Parse(value);
        return key == Key.None ? fallback : key;
    }

    /// <summary>Human-readable label for a key: "1", "A", "~", "F5", "Num3".</summary>
    public static string Display(Key key) => key switch
    {
        // D0..D9 (0x30..0x39) and A..Z (0x41..0x5A) are the ASCII codes
        // themselves; no other valid Key values fall inside this range.
        >= Key.D0 and <= Key.Z => ((char)key).ToString(),
        >= Key.NumPad0 and <= Key.NumPad9 => "Num" + (key - Key.NumPad0),
        Key.OemTilde => "~",
        Key.OemPlus => "+",
        Key.OemMinus => "-",
        Key.OemComma => ",",
        Key.OemPeriod => ".",
        Key.Space => "Space",
        _ => key.ToString(),
    };
}