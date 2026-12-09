using System.Text.RegularExpressions;
using System.Windows;
using System.Windows.Controls;
using CoinDetailCompare.App.Models;
using CoinDetailCompare.App.Services;

namespace CoinDetailCompare.App;

/// <summary>
/// Справочник монет: выбор страны, поиск по записям (номинал/серия/годы),
/// привязка выбранной записи к текущей монете (создаёт карточку типа).
/// Данные берутся из ReferenceCatalogService (файлы Resources/references).
/// В режиме выбора из карточки монеты (pickMode) дополнительно выбираются
/// год и монетный двор записи (SelectedYear / SelectedMint).
/// </summary>
public partial class ReferenceWindow : Window
{
    /// <summary>Запись, которую пользователь выбрал привязать (после DialogResult=true).</summary>
    public ReferenceEntry? SelectedEntry { get; private set; }

    /// <summary>Год, выбранный в режиме выбора из карточки (null если не выбран).</summary>
    public string? SelectedYear { get; private set; }

    /// <summary>Монетный двор, выбранный в режиме выбора из карточки
    /// (null если не выбран).</summary>
    public string? SelectedMint { get; private set; }

    private readonly ReferenceCatalogService _catalog;
    private readonly Strings _strings;
    private readonly bool _en;
    private readonly bool _hasCoin;
    private readonly bool _pickMode;
    private readonly string? _hintYear;
    private readonly string? _hintMint;
    private readonly List<RefItem> _allItems = new();

    public ReferenceWindow(ReferenceCatalogService catalog, Strings strings,
        bool english, bool hasCoin, string? hintYear,
        bool pickMode = false, string? hintMint = null)
    {
        _catalog = catalog;
        _strings = strings;
        _en = english;
        _hasCoin = hasCoin;
        _hintYear = hintYear;
        _pickMode = pickMode;
        _hintMint = hintMint;
        InitializeComponent();

        Title = _strings["reference.title"];
        LblIssuer.Text = _strings["reference.issuer"] + ":";
        LblGroup.Text = _strings["reference.group"] + ":";
        LblSearch.Text = _strings["reference.search"] + ":";
        if (!string.IsNullOrWhiteSpace(hintYear))
            YearHint.Text = string.Format(_strings["reference.year_hint"], hintYear);

        if (_pickMode)
        {
            PickPanel.Visibility = Visibility.Visible;
            LblPickYear.Text = _strings["reference.year"] + ":";
            LblPickMint.Text = _strings["reference.mint"] + ":";
            BindButton.Content = _strings["reference.pick"];
        }

        // Group filter: all / circulating / commemorative.
        GroupCombo.Items.Add(new ComboBoxItem { Content = _strings["reference.group_all"], Tag = (string?)null });
        GroupCombo.Items.Add(new ComboBoxItem { Content = _strings["reference.group_circulating"], Tag = ReferenceEntry.GroupCirculating });
        GroupCombo.Items.Add(new ComboBoxItem { Content = _strings["reference.group_commemorative"], Tag = ReferenceEntry.GroupCommemorative });
        GroupCombo.SelectedIndex = 0;

        // One combo item per loaded country file.
        foreach (var c in _catalog.Countries)
            IssuerCombo.Items.Add(new ComboBoxItem { Content = c.DisplayName(_en), Tag = c });
        if (IssuerCombo.Items.Count > 0)
            IssuerCombo.SelectedIndex = 0;

        BindButton.IsEnabled = hasCoin;
        BuildItems();
        ApplyFilter(); // сам покажет детали первой записи или пустой экран
    }

    /// <summary>Элемент списка: запись + локализованные строки отображения.</summary>
    private sealed class RefItem
    {
        public required ReferenceEntry Entry { get; init; }
        public required string Title { get; init; }
        public required string Subtitle { get; init; }
        public bool YearMatch { get; init; }
    }

    private void BuildItems()
    {
        _allItems.Clear();
        foreach (var c in _catalog.Countries)
        foreach (var e in c.Entries)
        {
            var nominal = e.NominalText(_en);
            var series = e.SeriesText(_en);
            var title = string.IsNullOrWhiteSpace(nominal) ? series
                : string.IsNullOrWhiteSpace(series) ? nominal
                : $"{nominal} — {series}";
            var subParts = new List<string>();
            if (!string.IsNullOrWhiteSpace(e.Years)) subParts.Add(e.Years);
            var mints = e.MintsText(_en);
            if (mints.Count > 0) subParts.Add(string.Join(" / ", mints));
            var metal = e.MetalText(_en);
            if (!string.IsNullOrWhiteSpace(metal)) subParts.Add(metal);
            _allItems.Add(new RefItem
            {
                Entry = e,
                Title = title,
                Subtitle = string.Join(" · ", subParts),
                YearMatch = e.YearMatches(_hintYear),
            });
        }
    }

    private void ApplyFilter()
    {
        var country = (IssuerCombo.SelectedItem as ComboBoxItem)?.Tag as CountryReference;
        var group = (GroupCombo.SelectedItem as ComboBoxItem)?.Tag as string;
        var query = SearchBox.Text.Trim();

        IEnumerable<RefItem> items = _allItems;
        if (country is not null)
            items = items.Where(i => ReferenceEquals(i.Entry.Country, country));
        if (!string.IsNullOrEmpty(group))
            items = items.Where(i => i.Entry.Group == group);
        if (query.Length > 0)
            items = items.Where(i => Matches(i, query));

        // Записи, совпадающие с годом монеты, — в начало списка.
        var filtered = items
            .OrderByDescending(i => i.YearMatch)
            .ThenBy(i => i.Title, StringComparer.OrdinalIgnoreCase)
            .ToList();

        EntryList.ItemsSource = null;
        EntryList.ItemsSource = filtered;
        CountLabel.Text = string.Format(_strings["reference.count"], filtered.Count);
        if (filtered.Count > 0)
            EntryList.SelectedIndex = 0;
        else
            ShowEmptyDetails();
    }

    private static bool Matches(RefItem item, string query)
    {
        var e = item.Entry;
        // поиск по обоим языкам (ru и en), чтобы запись находилась в любой
        // раскладке/языке запроса
        return Contains(e.Nominal, query) || Contains(e.NominalEn, query)
            || Contains(e.Series, query) || Contains(e.SeriesEn, query)
            || Contains(e.Years, query)
            || Contains(e.Metal, query) || Contains(e.MetalEn, query)
            || Contains(e.CatalogNumbers, query)
            || Contains(e.Notes, query) || Contains(e.NotesEn, query)
            || e.Mints.Any(m => Contains(m, query))
            || e.MintsEn.Any(m => Contains(m, query));

        static bool Contains(string s, string q) =>
            s.Contains(q, StringComparison.OrdinalIgnoreCase);
    }

    private void OnIssuerChanged(object sender, SelectionChangedEventArgs e) => ApplyFilter();
    private void OnGroupChanged(object sender, SelectionChangedEventArgs e) => ApplyFilter();
    private void OnSearchChanged(object sender, TextChangedEventArgs e) => ApplyFilter();

    private void OnEntrySelected(object sender, SelectionChangedEventArgs e)
    {
        if (EntryList.SelectedItem is RefItem item)
        {
            ShowDetails(item);
            if (_pickMode) FillPickCombos(item.Entry);
            BindButton.IsEnabled = _hasCoin;
        }
        else
        {
            ShowEmptyDetails();
            if (_pickMode) ClearPickCombos();
            BindButton.IsEnabled = _hasCoin && EntryList.SelectedItem is not null;
        }
    }

    // ==================== pick mode: year + mint ====================

    /// <summary>Наполняет списки года и монетного двора выбранной записью:
    /// годы раскрываются из интервалов («1957—1991» → 1957, 1958, …),
    /// предварительно выбирается год/двор текущей монеты, если он есть
    /// в списке записи.</summary>
    private void FillPickCombos(ReferenceEntry entry)
    {
        var years = ExpandYears(entry.Years);
        YearCombo.Items.Clear();
        foreach (var y in years) YearCombo.Items.Add(y.ToString());
        YearCombo.Text = _hintYear is { } hy && years.Contains(int.TryParse(hy.Trim(), out var hyv) ? hyv : -1)
            ? hy.Trim()
            : years.Count > 0 ? years[0].ToString() : "";

        MintCombo.Items.Clear();
        var mints = entry.MintsText(_en);
        foreach (var m in mints) MintCombo.Items.Add(m);
        var hint = _hintMint?.Trim() ?? "";
        MintCombo.Text = !string.IsNullOrWhiteSpace(hint) && mints.Contains(hint)
            ? hint
            : mints.Count > 0 ? mints[0] : "";
    }

    private void ClearPickCombos()
    {
        YearCombo.Items.Clear();
        YearCombo.Text = "";
        MintCombo.Items.Clear();
        MintCombo.Text = "";
    }

    /// <summary>Раскрывает строку годов записи в конкретные годы: интервалы
    /// вида «1957—1991» (в т.ч. несколько через «;» / «,») и одиночные годы.
    /// Дубликаты отбрасываются, порядок — по возрастанию.</summary>
    internal static List<int> ExpandYears(string years)
    {
        var result = new SortedSet<int>();
        if (string.IsNullOrWhiteSpace(years)) return result.ToList();
        // интервалы: 1957—1991 (тире любые)
        foreach (Match m in Regex.Matches(years, @"(\d{4})\s*[-–—]\s*(\d{4})"))
        {
            int from = int.Parse(m.Groups[1].Value), to = int.Parse(m.Groups[2].Value);
            if (to < from) (from, to) = (to, from);
            for (int y = from; y <= to && y - from <= 500; y++) result.Add(y);
        }
        // одиночные годы, не входящие в интервалы
        foreach (Match m in Regex.Matches(years, @"\d{4}"))
        {
            if (!Regex.Matches(years, @"(\d{4})\s*[-–—]\s*(\d{4})")
                    .Any(r => int.Parse(r.Groups[1].Value) <= int.Parse(m.Value)
                           && int.Parse(m.Value) <= int.Parse(r.Groups[2].Value)))
                result.Add(int.Parse(m.Value));
        }
        return result.ToList();
    }

    // ==================== details pane ====================

    private void ShowEmptyDetails()
    {
        DetailsPanel.Children.Clear();
        var text = _catalog.Countries.Count == 0
            ? _strings["reference.no_files"]
            : _strings["reference.select_entry"];
        DetailsPanel.Children.Add(MakeText(text, "#FF9A9A9A", 12));
        foreach (var err in _catalog.LoadErrors)
            DetailsPanel.Children.Add(MakeText(err, "#FFE57373", 11));
    }

    private void ShowDetails(RefItem item)
    {
        var e = item.Entry;
        DetailsPanel.Children.Clear();

        var nominal = e.NominalText(_en);
        var series = e.SeriesText(_en);
        var header = string.IsNullOrWhiteSpace(nominal) ? series
            : string.IsNullOrWhiteSpace(series) ? nominal
            : $"{nominal} — {series}";
        DetailsPanel.Children.Add(MakeText(header, "#FFF0F0F0", 15, true));

        AddRow(_strings["reference.years"], e.Years);
        var mints = e.MintsText(_en);
        if (mints.Count > 0)
            AddRow(_strings["reference.mints"], string.Join(", ", mints));
        AddRow(_strings["reference.metal"], e.MetalText(_en));
        AddRow(_strings["reference.catalog_numbers"], e.CatalogNumbers);
        AddRow(_strings["reference.notes"], e.NotesText(_en));
    }

    private void AddRow(string label, string value)
    {
        if (string.IsNullOrWhiteSpace(value)) return;
        DetailsPanel.Children.Add(MakeText(label, "#FFB8B8B8", 12, true));
        DetailsPanel.Children.Add(MakeText(value, "#FFF0F0F0", 12));
    }

    private static TextBlock MakeText(string text, string colorHex, double size, bool bold = false)
    {
        var brush = new System.Windows.Media.BrushConverter().ConvertFromString(colorHex)
            as System.Windows.Media.Brush;
        return new TextBlock
        {
            Text = text,
            Foreground = brush,
            FontSize = size,
            FontWeight = bold ? FontWeights.SemiBold : FontWeights.Normal,
            TextWrapping = TextWrapping.Wrap,
            Margin = new Thickness(0, 0, 0, 8),
        };
    }

    // ==================== actions ====================

    private void OnBind(object sender, RoutedEventArgs e)
    {
        if (!_hasCoin || EntryList.SelectedItem is not RefItem item) return;
        SelectedEntry = item.Entry;
        if (_pickMode)
        {
            SelectedYear = string.IsNullOrWhiteSpace(YearCombo.Text) ? null : YearCombo.Text.Trim();
            SelectedMint = string.IsNullOrWhiteSpace(MintCombo.Text) ? null : MintCombo.Text.Trim();
        }
        DialogResult = true;
    }

    private void OnClose(object sender, RoutedEventArgs e) => Close();
}
