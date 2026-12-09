using System.Collections.ObjectModel;
using System.IO;
using System.Windows;
using System.Windows.Media;
using System.Windows.Media.Imaging;
using CoinDetailCompare.App.Models;
using CoinDetailCompare.App.Services;
using CommunityToolkit.Mvvm.ComponentModel;
using CommunityToolkit.Mvvm.Input;

namespace CoinDetailCompare.App.ViewModels;

/// <summary>
/// Card of a saved coin: the same layers as during photo — base photo,
/// anomaly heatmap, the etalon/current diff layer (direct |a-b| draft,
/// tinted with a per-layer color + opacity), a manually rotatable/zoomable
/// etalon photo and the annotation layer.
/// Attributes (name, album/page/number, year, mint, grade, anomaly
/// description) are editable and saved back to the catalog database.
/// Layer visibility/color/opacity are persisted and applied to every card.
/// </summary>
public class CoinCardViewModel : ObservableObject
{
    private readonly AppSettings _settings;
    private readonly BackendClient _backend;
    private readonly DbService _db;
    private readonly LocalizationService _loc;

    public int CoinId { get; }
    private int? _etalonId;
    public int? EtalonId => _etalonId;

    /// <summary>Base coin (no etalon above it): nothing to compare against —
    /// no heatmap/anomaly/diff, but it has its own search vector.</summary>
    private bool _isBase;
    public bool IsBase
    {
        get => _isBase;
        private set
        {
            if (!SetProperty(ref _isBase, value)) return;
            OnPropertyChanged(nameof(Blocked));
        }
    }

    // ---- active side ----
    private CoinSide _side = CoinSide.Obverse;
    public CoinSide Side
    {
        get => _side;
        private set
        {
            if (!SetProperty(ref _side, value)) return;
            OnPropertyChanged(nameof(SideName));
            OnPropertyChanged(nameof(SwapSideLabel));
            RefreshImages();
        }
    }

    public string SideName =>
        Side == CoinSide.Obverse ? T("capture.obverse") : T("capture.reverse");

    /// <summary>Header side-switch button label: the side that will be
    /// shown after the click ("Аверс"/"Реверс").</summary>
    public string SwapSideLabel =>
        Side == CoinSide.Obverse ? T("capture.reverse") : T("capture.obverse");

    // ---- layers ----
    private ImageSource? _baseImage;
    public ImageSource? BaseImage
    {
        get => _baseImage;
        private set => SetProperty(ref _baseImage, value);
    }

    private ImageSource? _heatmapImage;
    public ImageSource? HeatmapImage
    {
        get => _heatmapImage;
        private set => SetProperty(ref _heatmapImage, value);
    }

    /// <summary>Tinted diff layer: where this coin differs from the etalon
    /// (direct |a-b| of the raw crops, in the base photo frame).</summary>
    private ImageSource? _diffImage;
    public ImageSource? DiffImage
    {
        get => _diffImage;
        private set => SetProperty(ref _diffImage, value);
    }

    /// <summary>Etalon photo for the manual overlay (rotate/zoom around center).</summary>
    private ImageSource? _etalonPhotoImage;
    public ImageSource? EtalonPhotoImage
    {
        get => _etalonPhotoImage;
        private set => SetProperty(ref _etalonPhotoImage, value);
    }

    private bool _showHeatmap = true;
    public bool ShowHeatmap
    {
        get => _showHeatmap;
        set
        {
            if (SetProperty(ref _showHeatmap, value))
                PersistLayerSettings();
        }
    }

    /// <summary>Opacity percent (0-100) of the anomaly heatmap layer.</summary>
    private double _heatmapOpacity = 55;
    public double HeatmapOpacity
    {
        get => _heatmapOpacity;
        set
        {
            if (SetProperty(ref _heatmapOpacity, Math.Clamp(value, 0, 100)))
                PersistLayerSettings();
        }
    }

    /// <summary>Visibility of the etalon/current diff layer.</summary>
    private bool _showDiffLayer;
    public bool ShowDiffLayer
    {
        get => _showDiffLayer;
        set
        {
            if (SetProperty(ref _showDiffLayer, value))
                PersistLayerSettings();
        }
    }

    private bool _showEtalonPhoto;
    public bool ShowEtalonPhoto
    {
        get => _showEtalonPhoto;
        set
        {
            if (SetProperty(ref _showEtalonPhoto, value))
                PersistLayerSettings();
        }
    }

    /// <summary>Overlay color of the diff layer (the draft is tinted with it).</summary>
    private Color _diffColor;
    public Color DiffColor
    {
        get => _diffColor;
        set
        {
            if (SetProperty(ref _diffColor, value))
            {
                ApplyDiffLayer();
                PersistLayerSettings();
            }
        }
    }

    /// <summary>Opacity percent (0-100) of the diff layer.</summary>
    private double _diffOpacity;
    public double DiffOpacity
    {
        get => _diffOpacity;
        set
        {
            if (SetProperty(ref _diffOpacity, Math.Clamp(value, 0, 100)))
                PersistLayerSettings();
        }
    }

    /// <summary>Opacity percent (0-100) of the etalon photo overlay.</summary>
    private double _etalonPhotoOpacity;
    public double EtalonPhotoOpacity
    {
        get => _etalonPhotoOpacity;
        set
        {
            if (SetProperty(ref _etalonPhotoOpacity, Math.Clamp(value, 0, 100)))
                PersistLayerSettings();
        }
    }

    // Manual etalon-photo transform: rotation degrees and scale factor.
    // Session-only (not persisted) — each card starts from the identity.
    private double _etalonPhotoAngle;
    public double EtalonPhotoAngle
    {
        get => _etalonPhotoAngle;
        set => SetProperty(ref _etalonPhotoAngle, value);
    }

    private double _etalonPhotoScale = 1.0;
    public double EtalonPhotoScale
    {
        get => _etalonPhotoScale;
        set => SetProperty(ref _etalonPhotoScale, value);
    }

    /// <summary>Zoom as a percent (base 100 = original size, range 80–120), 0.01 precision.</summary>
    public double EtalonPhotoScalePct
    {
        get => _etalonPhotoScale * 100;
        set
        {
            double pct = double.IsFinite(value) ? Math.Clamp(value, 80, 120) : 100;
            // Explicit name: SetProperty called from this setter would otherwise
            // announce "EtalonPhotoScalePct", which the ScaleX binding does not watch.
            if (SetProperty(ref _etalonPhotoScale, pct / 100.0, nameof(EtalonPhotoScale)))
                OnPropertyChanged(nameof(EtalonPhotoScalePct));
        }
    }

    /// <summary>Etalon-photo shift along X, px (base 0, range -100..100).</summary>
    private double _etalonPhotoOffsetX;
    public double EtalonPhotoOffsetX
    {
        get => _etalonPhotoOffsetX;
        set => SetProperty(ref _etalonPhotoOffsetX, Math.Clamp(value, -100, 100));
    }

    /// <summary>Etalon-photo shift along Y, px (base 0, range -100..100).</summary>
    private double _etalonPhotoOffsetY;
    public double EtalonPhotoOffsetY
    {
        get => _etalonPhotoOffsetY;
        set => SetProperty(ref _etalonPhotoOffsetY, Math.Clamp(value, -100, 100));
    }

    /// <summary>Shift the etalon photo by dx/dy px (arrow keys once the
    /// photo is "active" after a click); both axes are clamped to -100..100.</summary>
    public void NudgeEtalonPhoto(int dx, int dy)
    {
        EtalonPhotoOffsetX += dx;
        EtalonPhotoOffsetY += dy;
    }

    /// <summary>True when the coin has an etalon above it in the DB.</summary>
    private bool _hasEtalon;
    public bool HasEtalon
    {
        get => _hasEtalon;
        private set => SetProperty(ref _hasEtalon, value);
    }

    /// <summary>The etalon currently shown in the layers: the previewed
    /// similar candidate if one is selected in the list, otherwise the
    /// saved etalon.</summary>
    public int? EffectiveEtalonId => _previewEtalonId ?? _etalonId;

    /// <summary>True when an etalon photo / diff layer is shown (saved
    /// etalon or a previewed candidate).</summary>
    public bool HasEffectiveEtalon => EffectiveEtalonId is not null;

    private bool _showAnnotations = true;
    public bool ShowAnnotations
    {
        get => _showAnnotations;
        set => SetProperty(ref _showAnnotations, value);
    }

    // Raw diff-layer PNG (re-tinted on color change).
    private byte[]? _diffGray;

    // ---- anomaly result ----
    private double _anomalyScore;
    public double AnomalyScore
    {
        get => _anomalyScore;
        private set => SetProperty(ref _anomalyScore, value);
    }

    private bool _isAnomaly;
    public bool IsAnomaly
    {
        get => _isAnomaly;
        set => SetProperty(ref _isAnomaly, value);
    }

    // ---- coin kind: etalon (Э) or duplicate (Д). Anomaly is a separate
    // flag — an etalon coin can also be marked as an anomaly. ----
    private bool _isDuplicate;
    public bool IsDuplicate
    {
        get => _isDuplicate;
        set => SetProperty(ref _isDuplicate, value);
    }

    private string _anomalyStatus = "";
    public string AnomalyStatus
    {
        get => _anomalyStatus;
        private set => SetProperty(ref _anomalyStatus, value);
    }

    // ---- editable attributes ----
    private string _name = "";
    public string Name
    {
        get => _name;
        set => SetProperty(ref _name, value);
    }

    private string _album = "";
    public string Album
    {
        get => _album;
        set => SetProperty(ref _album, value);
    }

    private int _pageNo;
    public int PageNo
    {
        get => _pageNo;
        set => SetProperty(ref _pageNo, value);
    }

    private int _orderNo;
    public int OrderNo
    {
        get => _orderNo;
        set => SetProperty(ref _orderNo, value);
    }

    private string _mintYear = "";
    public string MintYear
    {
        get => _mintYear;
        set => SetProperty(ref _mintYear, value);
    }

    private string _mint = "";
    public string Mint
    {
        get => _mint;
        set => SetProperty(ref _mint, value);
    }

    private string _quality = "";
    public string Quality
    {
        get => _quality;
        set => SetProperty(ref _quality, value);
    }

    private string _anomalyDesc = "";
    public string AnomalyDesc
    {
        get => _anomalyDesc;
        set => SetProperty(ref _anomalyDesc, value);
    }

    private string _etalonLabel = "";
    public string EtalonLabel
    {
        get => _etalonLabel;
        private set => SetProperty(ref _etalonLabel, value);
    }

    private string _status = "";
    public string Status
    {
        get => _status;
        set => SetProperty(ref _status, value);
    }

    private bool _isBusy;
    public bool IsBusy
    {
        get => _isBusy;
        set
        {
            if (!SetProperty(ref _isBusy, value)) return;
            OnPropertyChanged(nameof(Blocked));
        }
    }

    /// <summary>Busy or no effective etalon (saved or previewed):
    /// comparison/anomaly buttons stay disabled.</summary>
    public bool Blocked => IsBusy || EffectiveEtalonId is null;

    // ---- annotation layer ----
    public ObservableCollection<AnnotationItem> AnnotationItems { get; } = new();

    private AnnotationTool _annotationTool = AnnotationTool.Path;
    public AnnotationTool AnnotationTool
    {
        get => _annotationTool;
        set => SetProperty(ref _annotationTool, value);
    }

    private string _annotationToolName = "";
    public string AnnotationToolName
    {
        get => _annotationToolName;
        set
        {
            if (!SetProperty(ref _annotationToolName, value)) return;
            // order in AnnotationToolItems: line, ellipse, arrow
            AnnotationTool = AnnotationToolItems.IndexOf(value) switch
            {
                1 => AnnotationTool.Ellipse,
                2 => AnnotationTool.Arrow,
                _ => AnnotationTool.Path,
            };
        }
    }

    public List<string> AnnotationToolItems { get; } = new();

    // ---- find similar: search-index candidates + etalon selection ----

    /// <summary>One search candidate, shown in the "similar coins" list.</summary>
    public class SimilarCandidate
    {
        public int CoinId { get; init; }
        public string Label { get; init; } = "";
        public override string ToString() => Label;
    }

    private ObservableCollection<SimilarCandidate> _similarCandidates = new();
    public ObservableCollection<SimilarCandidate> SimilarCandidates
    {
        get => _similarCandidates;
        private set => SetProperty(ref _similarCandidates, value);
    }

    private SimilarCandidate? _selectedSimilar;
    public SimilarCandidate? SelectedSimilar
    {
        get => _selectedSimilar;
        set
        {
            if (!SetProperty(ref _selectedSimilar, value)) return;
            OnPropertyChanged(nameof(CanPickEtalon));
            // Selecting a candidate previews it in the etalon layers
            // (photo + diff) without touching the DB; clearing the
            // selection cancels the preview.
            if (value is SimilarCandidate sc && sc.CoinId != EffectiveEtalonId)
                PreviewCandidate(sc.CoinId);
            else if (value is null && _previewEtalonId is not null)
                CancelPreview();
        }
    }

    public bool CanPickEtalon => SelectedSimilar is not null;

    // The similar candidate currently previewed in the etalon layers.
    // Session-only: committed to the DB only by PickEtalon.
    private int? _previewEtalonId;
    public int? PreviewEtalonId => _previewEtalonId;

    public CoinCardViewModel(int coinId, AppSettings settings, BackendClient backend,
        DbService db, LocalizationService loc)
    {
        CoinId = coinId;
        _settings = settings;
        _backend = backend;
        _db = db;
        _loc = loc;

        // Restore the persisted card-layer settings (same for every card).
        _showDiffLayer = settings.LayerDiff.Enabled;
        _diffColor = ParseColor(settings.LayerDiff.Color, Color.FromRgb(0xFF, 0x30, 0x30));
        _diffOpacity = ClampPct(settings.LayerDiff.Opacity);
        _showEtalonPhoto = settings.LayerEtalonPhoto.Enabled;
        _etalonPhotoOpacity = ClampPct(settings.LayerEtalonPhoto.Opacity);
        _showHeatmap = settings.LayerHeatmap.Enabled;
        _heatmapOpacity = ClampPct(settings.LayerHeatmap.Opacity);

        AnnotationToolItems.Add(_loc.T("annotation.tool_line"));
        AnnotationToolItems.Add(_loc.T("annotation.tool_ellipse"));
        AnnotationToolItems.Add(_loc.T("annotation.tool_arrow"));
        _annotationToolName = _loc.T("annotation.tool_line");

        SwapSideCommand = new RelayCommand(SwapSide);
        RunProcessCommand = new RelayCommand(async () => await RunProcessAsync());
        RunAnomalyCommand = new RelayCommand(async () => await RunAnomalyAsync());
        RunCompareCommand = new RelayCommand(async () => await RunCompareAsync());
        RegenerateVectorCommand = new RelayCommand(async () => await RegenerateVectorAsync());
        ResetEtalonPhotoCommand = new RelayCommand(() =>
        {
            EtalonPhotoAngle = 0;
            EtalonPhotoScale = 1.0;
            EtalonPhotoOffsetX = 0;
            EtalonPhotoOffsetY = 0;
        });
        SaveCommand = new RelayCommand(Save);
        PickFromReferenceCommand = new RelayCommand(PickFromReference);
        UndoAnnotationCommand = new RelayCommand(UndoAnnotation);
        ClearAnnotationsCommand = new RelayCommand(ClearAnnotations);
        SaveAnnotationsCommand = new RelayCommand(SaveAnnotations);
        FindSimilarCommand = new RelayCommand(async () => await FindSimilarAsync());
        PickEtalonCommand = new RelayCommand(PickEtalon);
        ResetEtalonCommand = new RelayCommand(ResetEtalon);

        _ = InitAsync();
    }

    public RelayCommand SwapSideCommand { get; }
    public RelayCommand RunProcessCommand { get; }
    public RelayCommand RunAnomalyCommand { get; }
    public RelayCommand RunCompareCommand { get; }
    public RelayCommand RegenerateVectorCommand { get; }
    public RelayCommand ResetEtalonPhotoCommand { get; }
    public RelayCommand SaveCommand { get; }
    public RelayCommand PickFromReferenceCommand { get; }
    public RelayCommand UndoAnnotationCommand { get; }
    public RelayCommand ClearAnnotationsCommand { get; }
    public RelayCommand SaveAnnotationsCommand { get; }
    public RelayCommand FindSimilarCommand { get; }
    public RelayCommand PickEtalonCommand { get; }
    public RelayCommand ResetEtalonCommand { get; }

    public string T(string key) => _loc.T(key);

    /// <summary>Card header line: "Карточка монеты №{id}".</summary>
    public string Header => string.Format(_loc.T("card.title"), CoinId);

    /// <summary>Memory discipline: drop every decoded layer image and the
    /// cached diff bytes when the card window closes, so the card's memory
    /// (4 full-size images + the diff PNG) is released immediately instead
    /// of waiting for GC. In-flight background tasks may still finish
    /// harmlessly afterwards; they no longer pin the images.</summary>
    public void ReleaseImages()
    {
        BaseImage = null;
        HeatmapImage = null;
        DiffImage = null;
        EtalonPhotoImage = null;
        _diffGray = null;
        // Clear the selection/preview state without the side effects of the
        // property setters (ClearPreview would re-run compare/anomaly).
        _selectedSimilar = null;
        _previewEtalonId = null;
        OnPropertyChanged(nameof(CanPickEtalon));
    }

    /// <summary>Load the coin from the DB and show the saved layer images.
    /// No backend processing is started here — «Обработать» does that.</summary>
    public async Task InitAsync()
    {
        var c = _db.GetCoin(CoinId);
        if (c is null)
        {
            Status = T("status.error");
            return;
        }
        _etalonId = c.EtalonId;
        EtalonLabel = _etalonId is int eid
            ? string.Format(T("card.etalon"), eid)
            : T("card.no_etalon");

        Name = c.TypeId is int tid ? _db.GetCoinType(tid)?.Name ?? "" : "";
        Album = c.AlbumName ?? "";
        PageNo = c.PageNo ?? 0;
        OrderNo = c.OrderNo ?? 0;
        MintYear = c.MintYear ?? "";
        Mint = c.Mint ?? "";
        Quality = c.Quality ?? "";
        AnomalyDesc = c.AnomalyDesc ?? "";
        IsAnomaly = c.IsAnomaly;
        IsDuplicate = c.SourceKind is SourceKind.Duplicate or SourceKind.Variant or SourceKind.Anomaly;
        IsBase = _etalonId is null;
        HasEtalon = _etalonId is not null;

        RefreshImages();

        // The diff layer shows where this coin differs from the etalon
        // (when an etalon is set). The heavy processing (compare + anomaly
        // detector) is NOT started automatically anymore: the user presses
        // the «Обработать» button (RunProcessCommand) instead.
        _ = LoadDiffImageAsync();
    }

    /// <summary>Manual «Обработать»: run the compare and the anomaly
    /// detector on the active side (the pair that used to start
    /// automatically when the card was opened). The anomaly stage still
    /// requires a CUDA backend, like before.</summary>
    private async Task RunProcessAsync()
    {
        await RunCompareAsync();
        try
        {
            var h = await _backend.HealthAsync();
            if (h is { device: "cuda" })
                await RunAnomalyAsync();
        }
        catch
        {
            // backend offline: compare's status line already reported it
        }
    }

    private void SwapSide() => Side = Side == CoinSide.Obverse ? CoinSide.Reverse : CoinSide.Obverse;

    private string SideNameRaw() => Side == CoinSide.Obverse ? "obverse" : "reverse";

    private string? PhotoPath(Coin? c)
    {
        var p = Side == CoinSide.Obverse ? c?.ObversePhoto : c?.ReversePhoto;
        return string.IsNullOrEmpty(p) || !File.Exists(p!) ? null : p;
    }

    /// <summary>Reload the layer images for the active side from the saved files.</summary>
    private void RefreshImages()
    {
        var c = _db.GetCoin(CoinId);
        var photo = PhotoPath(c);
        BaseImage = photo is not null ? LoadImage(photo) : null;
        string side = SideNameRaw();
        // No effective etalon (saved or previewed) -> no heatmap to show.
        HeatmapImage = EffectiveEtalonId is null ? null : LoadIfExists(Path.Combine(_settings.CoimgDir, $"{CoinId}_{side}_heatmap.png"));
        // The etalon photo overlay uses the etalon's photo of the same side.
        EtalonPhotoImage = EffectiveEtalonId is int eid
            ? (PhotoPath(_db.GetCoin(eid)) is string ep ? LoadImage(ep) : null)
            : null;
        AnomalyStatus = "";
        LoadAnnotationLayer();
        _ = LoadDiffImageAsync();
    }

    /// <summary>Fetch the diff layer against the effective etalon (saved or
    /// previewed) for the active side and tint it with the layer color.
    /// No effective etalon — no diff.</summary>
    private async Task LoadDiffImageAsync()
    {
        if (EffectiveEtalonId is not int eid)
        {
            _diffGray = null;
            ApplyDiffLayer();
            return;
        }
        try
        {
            _diffGray = await _backend.DiffImageAsync(CoinId, eid, SideNameRaw());
        }
        catch (System.Exception)
        {
            _diffGray = null; // backend offline
        }
        ApplyDiffLayer();
        if (_diffGray is null)
            Status = T("card.diff_unavailable");
    }

    /// <summary>Re-tint the cached diff-layer PNG and publish it.</summary>
    private void ApplyDiffLayer()
    {
        DiffImage = _diffGray is not null
            ? TintedGray(_diffGray, DiffColor)
            : null;
    }

    /// <summary>Compare the active side with the effective etalon
    /// (saved or previewed, rotation-aligned): refreshes the status line
    /// with mean diff and rotation.</summary>
    private async Task RunCompareAsync()
    {
        var c = _db.GetCoin(CoinId);
        var photo = PhotoPath(c);
        if (photo is null || EffectiveEtalonId is not int eid) return;
        IsBusy = true;
        try
        {
            var resp = await _backend.CompareAsync(new CompareRequest(
                crop_path: photo,
                side: SideNameRaw(),
                etalon_coin_id: eid,
                coin_id: CoinId,
                candidate_ids: new List<int> { eid }));
            if (resp is not { ok: true })
            {
                Status = $"{T("status.error")}: {resp?.error ?? "no response"}";
                return;
            }
            // During a preview the status line keeps the previewed coin id.
            Status = _previewEtalonId is int pe
                ? string.Format(T("card.preview_compare"), pe, resp.mean_diff, resp.rotation_deg)
                : string.Format(T("card.compare_done"), resp.mean_diff, resp.rotation_deg);
            // the compare succeeded: refresh the diff layer (also retries
            // after the backend came back)
            _ = LoadDiffImageAsync();
        }
        catch (System.Exception ex)
        {
            Status = $"{T("status.error")}: {ex.Message}";
        }
        finally
        {
            IsBusy = false;
        }
    }

    /// <summary>Re-embed the stored photo of the active side: new .npy vector
    /// plus a refreshed index entry, then update the projection.</summary>
    private async Task RegenerateVectorAsync()
    {
        IsBusy = true;
        try
        {
            var resp = await _backend.RegenerateVectorAsync(new VectorRegenRequest(CoinId, SideNameRaw()));
            if (resp is not { ok: true })
            {
                Status = $"{T("status.error")}: {resp?.error ?? "no response"}";
                return;
            }
            Status = string.Format(T("card.vector_recreated"), resp.dim);
        }
        catch (System.Exception ex)
        {
            Status = $"{T("status.error")}: {ex.Message}";
        }
        finally
        {
            IsBusy = false;
        }
    }

    /// <summary>Run the anomaly detector on the active side (etalon as reference).</summary>
    private async Task RunAnomalyAsync()
    {
        var c = _db.GetCoin(CoinId);
        var photo = PhotoPath(c);
        if (photo is null || EffectiveEtalonId is null) return;
        IsBusy = true;
        try
        {
            var refs = new List<int>();
            if (EffectiveEtalonId is int eid) refs.Add(eid);
            var resp = await _backend.AnomalyAsync(new AnomalyRequest(
                crop_path: photo,
                side: SideNameRaw(),
                reference_ids: refs,
                heatmap_size: 128,
                threshold: null,
                coin_id: CoinId,
                device: "gpu",
                patch_grid: 16));
            if (resp is null)
            {
                AnomalyStatus = T("status.error");
                return;
            }
            AnomalyScore = resp.score;
            IsAnomaly = resp.is_anomaly;
            AnomalyStatus = resp.is_anomaly
                ? $"{T("anomaly.detected")} ({resp.score:F2})"
                : $"{T("anomaly.ok")} ({resp.score:F2})";
            if (resp.heatmap_path is not null && File.Exists(resp.heatmap_path))
                HeatmapImage = LoadImage(resp.heatmap_path);
            // The anomaly detector also returns a rotation-normalized image,
            // but the card must keep the raw crop as its base layer: no
            // auto-rotation/resizing of the photo (the etalon photo overlay
            // is aligned manually by the user).
        }
        catch (System.Exception ex)
        {
            AnomalyStatus = $"{T("status.error")}: {ex.Message}";
        }
        finally
        {
            IsBusy = false;
        }
    }

    /// <summary>Persist attributes; the name goes to the coin_type record
    /// (created on first save), which is what the etalon-candidate list shows.</summary>
    private void Save()
    {
        try
        {
            var c = _db.GetCoin(CoinId) ?? new Coin { Id = CoinId };
            c.AlbumName = string.IsNullOrWhiteSpace(Album) ? null : Album;
            c.PageNo = PageNo;
            c.OrderNo = OrderNo;
            c.MintYear = string.IsNullOrWhiteSpace(MintYear) ? null : MintYear;
            c.Mint = string.IsNullOrWhiteSpace(Mint) ? null : Mint;
            c.Quality = string.IsNullOrWhiteSpace(Quality) ? null : Quality;
            c.AnomalyDesc = string.IsNullOrWhiteSpace(AnomalyDesc) ? null : AnomalyDesc;
            c.IsAnomaly = IsAnomaly;
            if (IsDuplicate)
            {
                c.SourceKind = SourceKind.Duplicate;
            }
            else if (c.SourceKind is not (SourceKind.Match or SourceKind.Manual or SourceKind.Api))
            {
                // was a duplicate/variant/anomaly marker, now switched to etalon
                c.SourceKind = SourceKind.Match;
            }
            if (!string.IsNullOrWhiteSpace(Name))
            {
                var t = c.TypeId is int tid ? _db.GetCoinType(tid) ?? new CoinType() : new CoinType();
                t.Name = Name;
                c.TypeId = _db.SaveCoinType(t);
            }
            _db.SaveCoin(c);
            Status = T("status.saved");
        }
        catch (System.Exception ex)
        {
            Status = $"{T("status.error")}: {ex.Message}";
        }
    }

    // ---- привязка к справочнику монет (кнопка «Из справочника…») ----

    private ReferenceCatalogService? _refCatalog;

    /// <summary>Те же папки справочников, что и в главном окне: поставляемые
    /// Resources/references + пользовательская references рядом с exe.</summary>
    private ReferenceCatalogService RefCatalog => _refCatalog ??= new ReferenceCatalogService(
        Path.Combine(AppDomain.CurrentDomain.BaseDirectory, "Resources", "references"),
        Path.Combine(AppDomain.CurrentDomain.BaseDirectory, "references"));

    /// <summary>«Из справочника…»: выбор страны, монеты, года и монетного
    /// двора из справочников; выбранные значения подставляются в поля
    /// наименования, года и двора карточки (сохраняются кнопкой «Сохранить»).
    /// Для эталона значения выбираются здесь; дубликаты получают их из
    /// эталона автоматически (CopyFromEtalon при установке эталона).</summary>
    private void PickFromReference()
    {
        try
        {
            var win = new ReferenceWindow(RefCatalog, new Strings(_loc),
                _loc.CurrentLanguage == "en", true, MintYear,
                pickMode: true, hintMint: Mint)
            {
                Owner = Application.Current?.MainWindow
            };
            if (win.ShowDialog() != true || win.SelectedEntry is not ReferenceEntry e) return;
            var en = _loc.CurrentLanguage == "en";
            var nominal = e.NominalText(en);
            var series = e.SeriesText(en);
            Name = string.IsNullOrWhiteSpace(nominal) ? series
                : string.IsNullOrWhiteSpace(series) ? nominal
                : $"{nominal} — {series}";
            if (!string.IsNullOrWhiteSpace(win.SelectedYear)) MintYear = win.SelectedYear!;
            if (!string.IsNullOrWhiteSpace(win.SelectedMint)) Mint = win.SelectedMint!;
            Status = string.Format(T("card.ref_picked"), Name);
        }
        catch (System.Exception ex)
        {
            Status = $"{T("status.error")}: {ex.Message}";
        }
    }

    // ---- find similar / pick the etalon ----

    /// <summary>Search the catalog index for coins similar to this one
    /// (using all its available sides) and list them for etalon picking.</summary>
    private async Task FindSimilarAsync()
    {
        var c = _db.GetCoin(CoinId);
        var photo = PhotoPath(c);
        if (photo is null)
        {
            Status = T("status.error");
            return;
        }
        IsBusy = true;
        try
        {
            string? ob = c is { ObversePhoto: not "" } && File.Exists(c.ObversePhoto) ? c.ObversePhoto : null;
            string? rv = c is { ReversePhoto: not "" } && File.Exists(c.ReversePhoto) ? c.ReversePhoto : null;
            var resp = await _backend.SearchAsync(new SearchRequest(
                crop_path: photo,
                side: SideNameRaw(),
                obverse_path: ob,
                reverse_path: rv,
                candidate_type_id: null,
                etalon_quality: null,
                topk: 10));
            var list = new List<SimilarCandidate>();
            if (resp is not null)
            {
                list = resp.candidates
                    .Where(x => x.coin_id != CoinId)
                    .OrderByDescending(x => x.overall_pct)
                    .Take(10)
                    .Select((x, i) => new SimilarCandidate
                    {
                        CoinId = x.coin_id,
                        Label = BuildSimilarLabel(i + 1, x),
                    })
                    .ToList();
            }
            SimilarCandidates = new ObservableCollection<SimilarCandidate>(list);
            SelectedSimilar = null;
            Status = list.Count > 0
                ? string.Format(T("card.similar_found"), list.Count)
                : T("card.similar_none");
        }
        catch (System.Exception ex)
        {
            Status = $"{T("status.error")}: {ex.Message}";
        }
        finally
        {
            IsBusy = false;
        }
    }

    /// <summary>Human-readable candidate line: rank, coin id, name, match %.</summary>
    private string BuildSimilarLabel(int rank, CandidateDto x)
    {
        string name = x.type_id is int tid ? _db.GetCoinType(tid)?.Name ?? "" : "";
        string pct = x.overall_pct.ToString("F1", System.Globalization.CultureInfo.InvariantCulture);
        string core = name is "" ? $"№{x.coin_id} ({pct}%)" : $"№{x.coin_id} — {name} ({pct}%)";
        return $"{rank}. {core}";
    }

    /// <summary>Preview a candidate in the etalon layers without committing
    /// it: its photo goes to the etalon-photo layer, the diff layer is
    /// rebuilt against it, compare/anomaly are re-run. The DB is untouched
    /// until "Make etalon" (PickEtalon) is pressed.</summary>
    private void PreviewCandidate(int coinId)
    {
        _previewEtalonId = coinId;
        // a new etalon preview starts from the identity transform
        EtalonPhotoAngle = 0;
        EtalonPhotoScale = 1.0;
        EtalonPhotoOffsetX = 0;
        EtalonPhotoOffsetY = 0;
        RefreshImages();
        Status = string.Format(T("card.preview"), coinId);
        _ = RunCompareAsync();
        _ = RunAnomalyAsync();
    }

    /// <summary>Drop the preview and restore the card to the saved etalon
    /// (or to no etalon when there is none).</summary>
    private void CancelPreview()
    {
        _previewEtalonId = null;
        EtalonPhotoAngle = 0;
        EtalonPhotoScale = 1.0;
        EtalonPhotoOffsetX = 0;
        EtalonPhotoOffsetY = 0;
        RefreshImages();
        if (_etalonId is int eid)
        {
            Status = string.Format(T("card.preview_canceled"), eid);
            _ = RunCompareAsync();
            _ = RunAnomalyAsync();
        }
        else
        {
            Status = T("card.etalon_reset");
        }
    }

    /// <summary>Commit the previewed (selected) candidate as this coin's
    /// etalon in the DB.</summary>
    private void PickEtalon()
    {
        if (SelectedSimilar is not SimilarCandidate sc) return;
        ApplyEtalon(sc.CoinId);
    }

    /// <summary>Cancel the preview if one is active; otherwise clear the
    /// saved etalon (the coin becomes a base coin again).</summary>
    private void ResetEtalon()
    {
        if (_previewEtalonId is not null)
        {
            CancelPreview();
            return;
        }
        ApplyEtalon(null);
    }

    /// <summary>Set (or clear) the etalon in the DB and refresh every card
    /// state that depends on it: base/has-etalon flags, label, photos,
    /// diff layer, compare and anomaly.
    /// When an etalon is set, the coin becomes a duplicate and inherits
    /// all etalon data except the individual fields (album/page/number,
    /// grade, anomaly) — those stay as the duplicate's own.</summary>
    private void ApplyEtalon(int? etalonId)
    {
        try
        {
            var c = _db.GetCoin(CoinId);
            if (c is null) return;
            c.EtalonId = etalonId;
            if (etalonId is int pickEid)
                CopyFromEtalon(c, pickEid);
            _db.SaveCoin(c);
            _etalonId = etalonId;
            _previewEtalonId = null; // the saved etalon becomes the effective one
            EtalonLabel = etalonId is int eid ? string.Format(T("card.etalon"), eid) : T("card.no_etalon");
            IsBase = etalonId is null;
            HasEtalon = etalonId is not null;
            // a new etalon starts from the identity transform
            EtalonPhotoAngle = 0;
            EtalonPhotoScale = 1.0;
            EtalonPhotoOffsetX = 0;
            EtalonPhotoOffsetY = 0;
            if (etalonId is not null)
            {
                // reflect the inherited fields and the duplicate status in the UI
                Name = c.TypeId is int tid ? _db.GetCoinType(tid)?.Name ?? "" : "";
                MintYear = c.MintYear ?? "";
                Mint = c.Mint ?? "";
                IsDuplicate = true;
            }
            RefreshImages();
            if (HasEtalon && etalonId is int newEid)
            {
                Status = string.Format(T("card.etalon_set"), newEid);
                _ = RunCompareAsync();
                _ = RunAnomalyAsync();
            }
            else
            {
                Status = T("card.etalon_reset");
            }
        }
        catch (System.Exception ex)
        {
            Status = $"{T("status.error")}: {ex.Message}";
        }
    }

    /// <summary>Copy the etalon's data into the duplicate's record:
    /// type (name), mint year, mint, price, Numista link.
    /// Individual fields are NOT touched: album/page/number, grade,
    /// anomaly flag/description — and the duplicate keeps its own
    /// photos, vectors, heatmaps and annotation layers.</summary>
    private void CopyFromEtalon(Coin duplicate, int etalonId)
    {
        var e = _db.GetCoin(etalonId);
        if (e is null) return;
        duplicate.SourceKind = SourceKind.Duplicate;
        // inherit the etalon's type (name); keep the duplicate's own type
        // when the etalon has none
        if (e.TypeId is int etid) duplicate.TypeId = etid;
        duplicate.MintYear = e.MintYear;
        duplicate.Mint = e.Mint;
        duplicate.Price = e.Price;
        duplicate.NumistaUrl = e.NumistaUrl;
    }

    // ---- annotation layer ----
    private void UndoAnnotation()
    {
        if (AnnotationItems.Count > 0)
            AnnotationItems.RemoveAt(AnnotationItems.Count - 1);
    }

    private void ClearAnnotations() => AnnotationItems.Clear();

    private void SaveAnnotations()
    {
        string side = SideNameRaw();
        var path = AnnotationLayer.Save(CoinId, side, AnnotationItems.ToList(), _settings.CoimgDir);
        var c = _db.GetCoin(CoinId);
        if (c is not null)
        {
            if (side == "obverse") c.ObverseLayer = path;
            else c.ReverseLayer = path;
            _db.SaveCoin(c);
        }
    }

    /// <summary>Load the saved annotation layer for the active side.</summary>
    private void LoadAnnotationLayer()
    {
        AnnotationItems.Clear();
        var c = _db.GetCoin(CoinId);
        if (c is null) return;
        string side = SideNameRaw();
        var path = side == "obverse" ? c.ObverseLayer : c.ReverseLayer;
        if (string.IsNullOrEmpty(path) || !File.Exists(path)) return;
        foreach (var item in AnnotationLayer.Load(path).Items)
            AnnotationItems.Add(item);
    }

    // ---- persisted layer settings ----
    /// <summary>Write the current layer options back to the settings file so
    /// every opened card starts with the same layer appearance.</summary>
    private void PersistLayerSettings()
    {
        _settings.LayerDiff.Enabled = ShowDiffLayer;
        _settings.LayerDiff.Color = ColorHex(DiffColor);
        _settings.LayerDiff.Opacity = DiffOpacity;
        _settings.LayerEtalonPhoto.Enabled = ShowEtalonPhoto;
        _settings.LayerEtalonPhoto.Opacity = EtalonPhotoOpacity;
        _settings.LayerHeatmap.Enabled = ShowHeatmap;
        _settings.LayerHeatmap.Opacity = HeatmapOpacity;
        _settings.Persist?.Invoke();
    }

    // ---- helpers ----
    private static string ColorHex(Color c)
        => $"#{c.R:X2}{c.G:X2}{c.B:X2}";

    private static double ClampPct(double v) => Math.Clamp(v, 0, 100);

    /// <summary>Parses #RRGGBB or #AARRGGBB (the persisted settings format).</summary>
    private static Color ParseColor(string hex, Color fallback)
    {
        if (string.IsNullOrEmpty(hex) || hex[0] != '#')
            return fallback;
        hex = hex[1..];
        try
        {
            int off = hex.Length >= 7 ? 2 : 0;
            byte a = off == 2 ? byte.Parse(hex.Substring(0, 2), System.Globalization.NumberStyles.HexNumber) : (byte)255;
            byte r = byte.Parse(hex.Substring(off, 2), System.Globalization.NumberStyles.HexNumber);
            byte g = byte.Parse(hex.Substring(off + 2, 2), System.Globalization.NumberStyles.HexNumber);
            byte b = byte.Parse(hex.Substring(off + 4, 2), System.Globalization.NumberStyles.HexNumber);
            return Color.FromArgb(a, r, g, b);
        }
        catch
        {
            return fallback;
        }
    }

    /// <summary>
    /// Tints a grayscale preview: each pixel becomes color * (gray/255),
    /// i.e. the chosen color modulated by the vector's brightness.
    /// </summary>
    private static ImageSource TintedGray(byte[] png, Color color)
    {
        var bmp = new BitmapImage();
        bmp.BeginInit();
        bmp.CacheOption = BitmapCacheOption.OnLoad;
        bmp.StreamSource = new MemoryStream(png);
        bmp.EndInit();
        int w = bmp.PixelWidth, h = bmp.PixelHeight;

        // Render into a guaranteed 32-bit format so the pixel layout is predictable.
        var visual = new DrawingVisual();
        using (var dc = visual.RenderOpen())
            dc.DrawImage(bmp, new Rect(0, 0, w, h));
        var rt = new RenderTargetBitmap(w, h, 96, 96, PixelFormats.Pbgra32);
        rt.Render(visual);

        byte[] buf = new byte[w * h * 4];
        rt.CopyPixels(buf, w * 4, 0);
        for (int i = 0; i < w * h; i++)
        {
            byte g = buf[i * 4]; // grayscale render: R == G == B
            buf[i * 4]     = (byte)(color.R * g / 255);
            buf[i * 4 + 1] = (byte)(color.G * g / 255);
            buf[i * 4 + 2] = (byte)(color.B * g / 255);
            // buf[i*4 + 3] = alpha, left as-is
        }
        var outBmp = new WriteableBitmap(w, h, 96, 96, PixelFormats.Pbgra32, null);
        outBmp.WritePixels(new Int32Rect(0, 0, w, h), buf, w * 4, 0);
        outBmp.Freeze();
        return outBmp;
    }

    private static ImageSource? LoadImage(string path)
    {
        if (!File.Exists(path)) return null;
        // Load through a byte array: WPF caches BitmapImage by URI, so a
        // fresh UriSource for a rewritten file would show the stale image.
        var bmp = new BitmapImage();
        bmp.BeginInit();
        bmp.CacheOption = BitmapCacheOption.OnLoad;
        bmp.StreamSource = new MemoryStream(File.ReadAllBytes(path));
        bmp.EndInit();
        bmp.Freeze();
        return bmp;
    }

    private static ImageSource? LoadIfExists(string path) => LoadImage(path);
}
