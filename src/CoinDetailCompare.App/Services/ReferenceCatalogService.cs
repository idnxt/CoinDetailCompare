using System.IO;
using System.Text.Json;
using CoinDetailCompare.App.Models;

namespace CoinDetailCompare.App.Services;

/// <summary>
/// Загружает справочники монет: по одному JSON-файлу на страну/эмитента.
/// Сканируются обе папки (в порядке аргументов, поздние перекрывают ранние):
///   1. Resources/references — поставляемые с приложением;
///   2. references рядом с exe — пользовательские, добавляются без пересборки.
/// Битые файлы пропускаются (ошибка попадает в <see cref="LoadErrors"/>).
/// </summary>
public class ReferenceCatalogService
{
    public IReadOnlyList<CountryReference> Countries { get; }
    public List<string> LoadErrors { get; } = new();

    public ReferenceCatalogService(params string[] dirs)
    {
        var byIssuer = new Dictionary<string, CountryReference>(StringComparer.OrdinalIgnoreCase);
        foreach (var dir in dirs)
        {
            if (!Directory.Exists(dir)) continue;
            foreach (var file in Directory.GetFiles(dir, "*.json").OrderBy(f => f, StringComparer.OrdinalIgnoreCase))
            {
                try
                {
                    var country = Parse(File.ReadAllText(file), file);
                    if (country is null) continue;
                    byIssuer[country.Issuer] = country; // позднее значение перекрывает раннее
                }
                catch (Exception ex)
                {
                    LoadErrors.Add($"{Path.GetFileName(file)}: {ex.Message}");
                }
            }
        }
        Countries = byIssuer.Values
            .OrderBy(c => c.Issuer, StringComparer.OrdinalIgnoreCase)
            .ToList();
    }

    public CountryReference? Get(string issuer) =>
        Countries.FirstOrDefault(c => string.Equals(c.Issuer, issuer, StringComparison.OrdinalIgnoreCase));

    private static CountryReference? Parse(string json, string filePath)
    {
        using var doc = JsonDocument.Parse(json);
        var root = doc.RootElement;
        if (root.ValueKind != JsonValueKind.Object) return null;

        var code = Str(root, "issuer");
        if (string.IsNullOrWhiteSpace(code))
            code = Path.GetFileNameWithoutExtension(filePath);

        var country = new CountryReference
        {
            Issuer = code,
            IssuerRu = Str(root, "issuer_ru"),
            IssuerEn = Str(root, "issuer_en"),
            CatalogNumberStructure = Str(root, "catalog_number_structure"),
            UnstructuredNotes = Str(root, "unstructured_notes"),
            FilePath = filePath,
            Sources = StrList(root, "sources"),
        };
        foreach (var (key, group) in new[]
                 {
                     ("circulating", ReferenceEntry.GroupCirculating),
                     ("commemorative", ReferenceEntry.GroupCommemorative),
                 })
        {
            if (root.TryGetProperty(key, out var arr) && arr.ValueKind == JsonValueKind.Array)
            {
                foreach (var el in arr.EnumerateArray())
                {
                    if (el.ValueKind != JsonValueKind.Object) continue;
                    var entry = new ReferenceEntry
                    {
                        Nominal = Str(el, "nominal"),
                        Group = group,
                        Series = Str(el, "series"),
                        Years = YearsToStr(el.TryGetProperty("years", out var y) ? y : default),
                        Mints = StrList(el, "mints"),
                        Metal = Str(el, "metal"),
                        CatalogNumbers = Str(el, "catalog_numbers"),
                        Notes = Str(el, "notes"),
                        NominalEn = Str(el, "nominal_en"),
                        SeriesEn = Str(el, "series_en"),
                        MintsEn = StrList(el, "mints_en"),
                        MetalEn = Str(el, "metal_en"),
                        NotesEn = Str(el, "notes_en"),
                        NumistaUrl = Str(el, "numista_url"),
                        ObverseUrl = Str(el, "obverse_url"),
                        ReverseUrl = Str(el, "reverse_url"),
                        Country = country,
                    };
                    country.Entries.Add(entry);
                }
            }
        }
        return country;
    }

    /// <summary>Годы в JSON могут быть строкой ("1957—1991") или массивом
    /// чисел/строк ([1957, 1958, ...]); нормализуем в строку.</summary>
    private static string YearsToStr(JsonElement el)
    {
        switch (el.ValueKind)
        {
            case JsonValueKind.String:
                return el.GetString() ?? "";
            case JsonValueKind.Array:
                var parts = new List<string>();
                foreach (var item in el.EnumerateArray())
                {
                    parts.Add(item.ValueKind switch
                    {
                        JsonValueKind.String => item.GetString() ?? "",
                        JsonValueKind.Number => item.GetInt32().ToString(),
                        _ => "",
                    });
                }
                return string.Join(", ", parts.Where(p => p.Length > 0));
            default:
                return "";
        }
    }

    private static string Str(JsonElement el, string name) =>
        el.TryGetProperty(name, out var v) && v.ValueKind == JsonValueKind.String
            ? v.GetString() ?? ""
            : "";

    private static List<string> StrList(JsonElement el, string name)
    {
        var list = new List<string>();
        if (el.TryGetProperty(name, out var v) && v.ValueKind == JsonValueKind.Array)
            foreach (var item in v.EnumerateArray())
                if (item.ValueKind == JsonValueKind.String)
                    list.Add(item.GetString()!);
        return list;
    }
}
