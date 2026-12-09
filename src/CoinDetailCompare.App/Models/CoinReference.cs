using System.Text.RegularExpressions;

namespace CoinDetailCompare.App.Models;

/// <summary>
/// Справочник одной страны/эмитента. Загружается из JSON-файла в период
/// выполнения (Resources/references/&lt;issuer&gt;.json либо папка references
/// рядом с exe). Новая страна = новый файл, изменения кода не нужны.
/// </summary>
public class CountryReference
{
    /// <summary>Код страны из файла ("sssr", "russia", ...).</summary>
    public string Issuer { get; set; } = "";
    public string IssuerRu { get; set; } = "";
    public string IssuerEn { get; set; } = "";
    /// <summary>URL-источники, из которых собраны данные.</summary>
    public List<string> Sources { get; set; } = new();
    /// <summary>Описание структуры каталожного номера (если есть).</summary>
    public string CatalogNumberStructure { get; set; } = "";
    public string UnstructuredNotes { get; set; } = "";
    public List<ReferenceEntry> Entries { get; set; } = new();
    /// <summary>Полный путь к JSON-файлу (для диагностики).</summary>
    public string FilePath { get; set; } = "";

    public string DisplayName(bool en) =>
        en && !string.IsNullOrWhiteSpace(IssuerEn) ? IssuerEn
        : !string.IsNullOrWhiteSpace(IssuerRu) ? IssuerRu
        : Issuer;
}

/// <summary>
/// Одна запись справочника: номинал регулярного чекона или памятная серия.
/// Привязывается к монете как карточка типа (coin_type).
/// </summary>
public class ReferenceEntry
{
    public const string GroupCirculating = "circulating";
    public const string GroupCommemorative = "commemorative";

    /// <summary>Номинал, русский (основной язык).</summary>
    public string Nominal { get; set; } = "";
    public string Group { get; set; } = GroupCirculating;
    /// <summary>Серия/тема, русская.</summary>
    public string Series { get; set; } = "";
    /// <summary>Годы, нормализованные в строку ("1957—1991", "1997, 2014").
    /// Языконезависимы.</summary>
    public string Years { get; set; } = "";
    /// <summary>Монетные дворы, русские.</summary>
    public List<string> Mints { get; set; } = new();
    /// <summary>Металл, русский.</summary>
    public string Metal { get; set; } = "";
    /// <summary>Каталожные номера (KM#/Y# и т.п.) — языконезависимы.</summary>
    public string CatalogNumbers { get; set; } = "";
    /// <summary>Примечания, русские (саммаризация источников).</summary>
    public string Notes { get; set; } = "";

    // ---- английские варианты (заполняются из Krause / перевода); при
    //      отсутствии английского отображается русский (откат) ----
    /// <summary>Номинал, английский.</summary>
    public string NominalEn { get; set; } = "";
    /// <summary>Серия/тема, английская.</summary>
    public string SeriesEn { get; set; } = "";
    /// <summary>Монетные дворы, английские.</summary>
    public List<string> MintsEn { get; set; } = new();
    /// <summary>Металл, английский.</summary>
    public string MetalEn { get; set; } = "";
    /// <summary>Примечания, английские.</summary>
    public string NotesEn { get; set; } = "";

    // ---- языкозависимый доступ с откатом на русский ----
    public string NominalText(bool en) => Pick(en, NominalEn, Nominal);
    public string SeriesText(bool en) => Pick(en, SeriesEn, Series);
    public string MetalText(bool en) => Pick(en, MetalEn, Metal);
    public string NotesText(bool en) => Pick(en, NotesEn, Notes);
    public List<string> MintsText(bool en) =>
        en && MintsEn.Count > 0 ? MintsEn : Mints;

    private static string Pick(bool en, string alt, string primary) =>
        en && !string.IsNullOrWhiteSpace(alt) ? alt : primary;

    /// <summary>Numista не используется как источник; каталожный номер N#
    /// (если был) хранится в CatalogNumbers, URL — нет.</summary>
    public string NumistaUrl { get; set; } = "";
    /// <summary>Ссылка на изображение аверса (Wikimedia Commons), если есть.</summary>
    public string ObverseUrl { get; set; } = "";
    /// <summary>Ссылка на изображение реверса (Wikimedia Commons), если есть.</summary>
    public string ReverseUrl { get; set; } = "";
    public CountryReference? Country { get; set; }

    /// <summary>
    /// True, если год чеканки монеты (если известен) встречается в годах
    /// записи — с учётом интервалов вида "1957-1991".
    /// </summary>
    public bool YearMatches(string? coinYear)
    {
        if (string.IsNullOrWhiteSpace(coinYear) || !int.TryParse(coinYear.Trim(), out var y))
            return false;
        if (string.IsNullOrWhiteSpace(Years))
            return false;
        foreach (Match m in Regex.Matches(Years, @"(\d{4})\s*[-–—]\s*(\d{4})"))
        {
            if (y >= int.Parse(m.Groups[1].Value) && y <= int.Parse(m.Groups[2].Value))
                return true;
        }
        foreach (Match m in Regex.Matches(Years, @"\d{4}"))
        {
            if (int.Parse(m.Value) == y)
                return true;
        }
        return false;
    }
}
