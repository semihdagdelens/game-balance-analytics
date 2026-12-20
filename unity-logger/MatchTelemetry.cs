#if UNITY_EDITOR
using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Security.Cryptography;
using System.Text;
// using <private game project>;
// using <private game project>;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

/// <summary>
/// Plays headless bot-vs-bot matches with random decks and writes one JSON line per match.
/// -batchmode -quit -executeMethod MatchTelemetry.Run -telemetryOut dir -telemetrySeed n -telemetryMatches n -telemetryBot random|saving -telemetryCommit sha
/// -telemetryBot saving:random gives side A one bot and side B the other. -telemetrySet Kesici.speed=1.5,Bek.tackle=1 tries card values in memory, without saving them.
/// The same seed and bot always give the same line, whatever was played before it.
/// </summary>
public static class MatchTelemetry
{
    const int Schema = 1, DeckSize = 8, MaxTicks = 8000;
    /// <summary>Kept for the final check of a tuned card set; refused unless -telemetryHoldout is passed.</summary>
    const int HoldoutFrom = 200000, HoldoutTo = 209999;

    public static void Run()
    {
        string folder = Arg("-telemetryOut") ?? throw new ArgumentException("-telemetryOut is missing");
        string bot = Arg("-telemetryBot") ?? "random", commit = Arg("-telemetryCommit") ?? "unknown";
        int first = int.Parse(Arg("-telemetrySeed")), count = int.Parse(Arg("-telemetryMatches"));
        if (bot.Split(':').Length > 2 || bot.Split(':').Any(b => b != "random" && b != "saving")) throw new ArgumentException("unknown bot " + bot);
        if (first <= HoldoutTo && first + count - 1 >= HoldoutFrom && !Environment.GetCommandLineArgs().Contains("-telemetryHoldout"))
            throw new InvalidOperationException($"seeds {HoldoutFrom}-{HoldoutTo} are reserved for the final check");

        EditorSceneManager.OpenScene("Assets/Scenes/Futbol.unity");
        var grid = UnityEngine.Object.FindObjectsByType<PlacementGrid>(FindObjectsInactive.Include).First();
        var config = GameConfig.Load();
        // a fixed order, so that the pool's order in the asset cannot change the decks
        var pool = config.football.cardPool.Where(c => c != null).OrderBy(c => c.name, StringComparer.Ordinal).ToArray();
        string changes = Arg("-telemetrySet") ?? "", rules = RulesHash(config) + (changes == "" ? "" : "+" + changes);
        foreach (var change in changes.Split(new[] { ',' }, StringSplitOptions.RemoveEmptyEntries)) Apply(config.football, change);

        Directory.CreateDirectory(folder);
        File.WriteAllText(Path.Combine(folder, "cards.json"), CardsJson(pool));
        var clock = System.Diagnostics.Stopwatch.StartNew();
        using (var file = new StreamWriter(Path.Combine(folder, $"{bot.Replace(':', '-')}_{first}_{first + count - 1}.jsonl"), false, new UTF8Encoding(false)) { NewLine = "\n" })
            for (int seed = first; seed < first + count; seed++) file.WriteLine(Play(grid, config, pool, seed, bot, commit, rules));
        Debug.Log(F($"TELEMETRY bot={bot} matches={count} seconds={clock.Elapsed.TotalSeconds:0.0}"));
    }

    static string Play(PlacementGrid grid, GameConfig config, UnitData[] pool, int seed, string bot, string commit, string rules)
    {
        // separate streams: neighbouring System.Random seeds are correlated, and both bots must get the same decks
        var deckRandom = new System.Random(Mix(seed, 1));
        var decks = new[] { Draw(pool, deckRandom), Draw(pool, deckRandom) };
        var plays = new List<string>();
        string status = "unfinished", error = null;
        BattleSim sim = null;
        try
        {
            sim = new BattleSim(grid, config.gameplay, config.mode, Mix(seed, 2), config.football);
            sim.SetDeck(Team.TeamA, decks[0]); sim.SetDeck(Team.TeamB, decks[1]);
            var a = NewBot(bot.Split(':').First(), sim, Team.TeamA, Mix(seed, 3)); var b = NewBot(bot.Split(':').Last(), sim, Team.TeamB, Mix(seed, 4));
            sim.CardPlayed += (p, c) => plays.Add(F($"{{\"t\":{sim.Elapsed:0.00},\"team\":\"{Side(p.Team)}\",\"card\":\"{c.name}\"}}"));
            for (int tick = 0; tick < MaxTicks && !sim.Finished; tick++)
            {
                a.Tick(BattleSim.TickSeconds); b.Tick(BattleSim.TickSeconds); sim.Tick();
            }
            if (sim.Finished) status = "finished";
        }
        catch (Exception e) { status = "error"; error = e.GetType().Name + ": " + e.Message; }

        var goals = sim == null ? Enumerable.Empty<string>() : sim.Goals.Select(g =>
            F($"{{\"t\":{g.Time:0.00},\"team\":\"{Side(g.Team)}\",\"scorer\":{Quote(g.Scorer)},\"own\":{Bool(g.OwnGoal)},\"super\":{Bool(g.Super)}}}"));
        string winner = status != "finished" ? "null" : sim.Winner.HasValue ? Quote(Side(sim.Winner.Value)) : "\"draw\"";
        return F($"{{\"schema\":{Schema},\"seed\":{seed},\"bot\":\"{bot}\",\"commit\":{Quote(commit)},\"rules\":\"{rules}\",\"status\":\"{status}\",\"error\":{(error == null ? "null" : Quote(error))},")
            + $"\"deck_a\":[{string.Join(",", decks[0].Select(c => Quote(c.name)))}],\"deck_b\":[{string.Join(",", decks[1].Select(c => Quote(c.name)))}],"
            + F($"\"score_a\":{sim?.Players[0].Crowns ?? 0},\"score_b\":{sim?.Players[1].Crowns ?? 0},\"winner\":{winner},\"seconds\":{sim?.Elapsed ?? 0f:0.00},\"overtime\":{Bool(sim != null && sim.Overtime)},")
            + $"\"plays\":[{string.Join(",", plays)}],\"goals\":[{string.Join(",", goals)}]}}";
    }

    /// <summary>card.field=value or Rules.field=value, on the loaded assets only. A two-player card is changed through its members, except its cost.</summary>
    static void Apply(FootballRules rules, string change)
    {
        var parts = change.Split('.', 2); var pair = parts[1].Split('=');
        float value = float.Parse(pair[1], CultureInfo.InvariantCulture);
        if (parts[0] == "Rules")
        {
            var field = typeof(FootballRules).GetField(pair[0]);
            if (field == null || field.FieldType != typeof(float)) throw new ArgumentException("no number rule " + pair[0]);
            field.SetValue(rules, value); return;
        }
        int i = Array.FindIndex(rules.footballers, f => f.card != null && f.card.name == parts[0]);
        if (i >= 0 && pair[0] == "cost") { rules.footballers[i].card.baseStats.elixirCost = Mathf.RoundToInt(value); return; }
        if (i < 0 || rules.footballers[i].squad != null && rules.footballers[i].squad.Length > 0) throw new ArgumentException("no single player " + parts[0]);
        var profile = rules.footballers[i];
        switch (pair[0])
        {
            case "speed": profile.card.baseStats.moveSpeed = value; break;
            case "shot": profile.shot = value; break;
            case "tackle": profile.tackle = value; break;
            case "control": profile.control = value; break;
            case "range": profile.shootRange = value; break;
            case "cost": profile.card.baseStats.elixirCost = Mathf.RoundToInt(value); break;
            default: throw new ArgumentException("unknown field " + pair[0]);
        }
        rules.footballers[i] = profile;
    }

    static IBattleBot NewBot(string bot, BattleSim sim, Team team, int seed) => bot == "saving" ? new SavingFootballBot(sim, team, seed) : (IBattleBot)new FootballBot(sim, team, seed);

    static UnitData[] Draw(UnitData[] pool, System.Random random)
    {
        var cards = (UnitData[])pool.Clone();
        for (int i = 0; i < DeckSize; i++) { int j = random.Next(i, cards.Length); (cards[i], cards[j]) = (cards[j], cards[i]); }
        return cards.Take(DeckSize).ToArray();
    }

    /// <summary>SplitMix64 of the match seed and a stream number.</summary>
    static int Mix(int seed, int stream)
    {
        unchecked
        {
            ulong z = ((ulong)(uint)seed << 8 | (uint)stream) * 0x9E3779B97F4A7C15UL;
            z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9UL; z = (z ^ (z >> 27)) * 0x94D049BB133111EBUL;
            return (int)((z ^ (z >> 31)) & 0x7FFFFFFF);
        }
    }

    /// <summary>Fingerprint of every asset that holds balance numbers: two runs compare only when it matches.</summary>
    static string RulesHash(GameConfig config)
    {
        var paths = AssetDatabase.FindAssets("", new[] { "Assets/Football/Cards" }).Select(AssetDatabase.GUIDToAssetPath)
            .Concat(new UnityEngine.Object[] { config.football, config.gameplay, config.mode }.Select(AssetDatabase.GetAssetPath))
            .Where(File.Exists).Distinct().OrderBy(p => p, StringComparer.Ordinal);
        using (var sha = SHA256.Create())
        {
            var all = string.Join("\n", paths.Select(p => p + " " + BitConverter.ToString(sha.ComputeHash(File.ReadAllBytes(p)))));
            return BitConverter.ToString(sha.ComputeHash(Encoding.UTF8.GetBytes(all))).Replace("-", "").Substring(0, 12).ToLowerInvariant();
        }
    }

    static string CardsJson(UnitData[] pool) => "[\n" + string.Join(",\n", pool.Select(c =>
        $"  {{\"card\":{Quote(c.name)},\"title\":{Quote(c.displayName)},\"cost\":{c.baseStats.elixirCost},\"type\":\"{c.archetype}\"}}")) + "\n]\n";

    static string Side(Team team) => team == Team.TeamA ? "A" : "B";
    static string Bool(bool value) => value ? "true" : "false";
    static string F(FormattableString text) => text.ToString(CultureInfo.InvariantCulture);
    static string Quote(string text)
    {
        var s = new StringBuilder("\"");
        foreach (char c in text ?? "") s.Append(c == '"' || c == '\\' ? "\\" + c : c < ' ' ? "\\u" + ((int)c).ToString("x4") : c.ToString());
        return s.Append('"').ToString();
    }

    static string Arg(string name)
    {
        var args = Environment.GetCommandLineArgs(); int i = Array.IndexOf(args, name);
        return i >= 0 && i + 1 < args.Length ? args[i + 1] : null;
    }
}
#endif
