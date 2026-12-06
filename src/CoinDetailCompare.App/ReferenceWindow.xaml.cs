using System.Windows;
using System.Windows.Controls;
using CoinDetailCompare.App.Models;
using CoinDetailCompare.App.Services;

namespace CoinDetailCompare.App;

/// <summary>
/// Справочник монет: выбор страны, поиск по записям (номинал/серия/годы),
/// привязка выбранной записи к текущей монете (создаёт карточку типа).
/// Данные берутся из ReferenceCatalogService (файлы Resources/references).
/// </summary>
public partial class ReferenceWindow : Window
{
    /// <summary>Запись, которую пользователь выбрал привязать (после DialogResult=true).</summary>
    public ReferenceEntry? SelectedEntry { get; private set; }

    private readonly ReferenceCatalogService _catalog;
    private readonly Strings _strings;
    private readonly bool _en;
    private readonly bool _hasCoin;
    private readonly string? _hintYear;
    private readonly List<RefItem> _allItems = new();

    public ReferenceWindow(ReferenceCatalogService catalog, Strings strings,
        bool english, bool hasCoin, string? hintYear)
    {
        _catalog = catalog;
        _strings = strings;
        _en = english;
        _hasCoin = hasCoin;
        _hintYear = hintYear;
        InitializeComponent();

        Title = _strings["reference.title"];
        LblIssuer.Text = _strings["reference.issuer"] + ":";
        LblGroup.Text = _strings["reference.group"] + ":";
        LblSearch.Text = _strings["reference.search"] + ":";
        if (!string.IsNullOrWhiteSpace(hintYear))
            YearHint.Text = string.Format(_strings["reference.year_hint"], hintYear);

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
            var title = string.IsNullOrWhiteSpace(e.Nominal) ? e.Series
                : string.IsNullOrWhiteSpace(e.Series) ? e.Nominal
                : $"{e.Nominal} — {e.Series}";
            var subParts = new List<string>();
            if (!string.IsNullOrWhiteSpace(e.Years)) subParts.Add(e.Years);
            if (e.Mints.Count > 0) subParts.Add(string.Join(" / ", e.Mints));
            if (!string.IsNullOrWhiteSpace(e.Metal)) subParts.Add(e.Metal);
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
        return Contains(e.Nominal, query) || Contains(e.Series, query)
            || Contains(e.Years, query) || Contains(e.Metal, query)
            || Contains(e.CatalogNumbers, query) || Contains(e.Notes, query)
            || e.Mints.Any(m => Contains(m, query));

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
            BindButton.IsEnabled = _hasCoin;
        }
        else
        {
            ShowEmptyDetails();
            BindButton.IsEnabled = _hasCoin && EntryList.SelectedItem is not null;
        }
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

        var header = string.IsNullOrWhiteSpace(e.Nominal) ? e.Series
            : string.IsNullOrWhiteSpace(e.Series) ? e.Nominal
            : $"{e.Nominal} — {e.Series}";
        DetailsPanel.Children.Add(MakeText(header, "#FFF0F0F0", 15, true));

        AddRow(_strings["reference.years"], e.Years);
        if (e.Mints.Count > 0)
            AddRow(_strings["reference.mints"], string.Join(", ", e.Mints));
        AddRow(_strings["reference.metal"], e.Metal);
        AddRow(_strings["reference.catalog_numbers"], e.CatalogNumbers);
        AddRow(_strings["reference.notes"], e.Notes);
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
        DialogResult = true;
    }

    private void OnClose(object sender, RoutedEventArgs e) => Close();
}
