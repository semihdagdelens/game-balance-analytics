#if UNITY_EDITOR
using System.Collections.Generic;
// using <private game project>;
// using <private game project>;
using UnityEngine;

/// <summary>
/// Measurement-only bot. It differs from <see cref="FootballBot"/> in one decision: it picks a card from its hand first,
/// whatever it costs, and saves elixir until it can pay for it. FootballBot plays whatever is affordable now, which favours cheap cards.
/// Think times, tactics and placement are the same as FootballBot; TryPickCell is a copy, keep the two in step.
/// </summary>
public sealed class SavingFootballBot : IBattleBot
{
    readonly BattleSim _sim;
    readonly Team _team;
    readonly System.Random _random;
    readonly List<UnitData> _rejected = new List<UnitData>();
    UnitData _target;
    float _timer = 1f;

    public SavingFootballBot(BattleSim sim, Team team, int seed) { _sim = sim; _team = team; _random = new System.Random(seed); }

    float Range(float a, float b) => Mathf.Lerp(a, b, (float)_random.NextDouble());

    public void Tick(float dt)
    {
        if (_sim.Finished || _sim.CelebrationLeft > 0f || (_timer -= dt) > 0f) return;
        _timer = Range(_sim.Settings.botThinkMinSeconds, _sim.Settings.botThinkMaxSeconds);
        if (_sim.Elapsed < _sim.Settings.initialCardPlayDelaySeconds) return;
        int lead = _sim.Players[(int)_team].Crowns - _sim.Players[1 - (int)_team].Crowns;
        var tactic = lead < 0 ? FootballTactic.Hucum : lead > 0 && _sim.TimeLeft < 30f ? FootballTactic.Savunma : FootballTactic.Dengeli;
        if (_sim.Tactics[(int)_team] != tactic) _sim.SetTactic(_team, tactic);

        var me = _sim.Players[(int)_team];
        int hand = Mathf.Min(BattleSim.HandSize, me.Cycle.Count);
        _rejected.Clear();
        while (true)
        {
            int slot = _target != null ? me.Cycle.IndexOf(_target) : -1;
            if (slot < 0 || slot >= hand) { _target = null; slot = PickTarget(me, hand); if (slot < 0) return; _target = me.Cycle[slot]; }
            if (_sim.CostOf(_target) > me.Elixir) return; // save up
            if (TryPickCell(_target, out var cell) && _sim.TryPlayCard(_team, slot, cell)) { _target = null; return; }
            // affordable but no use for it right now (a spell without an attack to stop, a full squad): want another card
            _rejected.Add(_target); _target = null;
        }
    }

    int PickTarget(SimPlayer me, int hand)
    {
        var open = new List<int>();
        for (int i = 0; i < hand; i++) if (!_rejected.Contains(me.Cycle[i])) open.Add(i);
        return open.Count == 0 ? -1 : open[_random.Next(open.Count)];
    }

    bool TryPickCell(UnitData card, out Vector2Int cell)
    {
        float side = _team == Team.TeamA ? 1f : -1f;
        var ball = _sim.Ball.Pos;
        var own = _sim.GoalCentre(_team);
        bool danger = Mathf.Abs(ball.x - own.x) < _sim.Grid.Columns * 0.4f;
        var carrier = _sim.Ball.Owner;
        cell = default;
        if (card.archetype == UnitArchetype.Spell)
        {
            if (danger && (carrier == null || carrier.Team != _team)) { cell = BattleGrid.Cell(ball + new Vector2(side * 1.2f, 0f)); return _sim.Grid.Inside(cell.x, cell.y); }
            if (carrier != null && carrier.Team != _team) { cell = BattleGrid.Cell(carrier.Pos); return _random.Next(3) == 0; }
            return false;
        }
        Vector2 wanted = card.archetype == UnitArchetype.Building
            ? new Vector2(own.x - side * Range(7f, 12f), _sim.MidY + Range(-4f, 4f))
            : new Vector2(ball.x + side * Range(2f, 6f), ball.y + Range(-3f, 3f));
        if (card.archetype == UnitArchetype.Building && !danger) return false;
        float edge = _sim.MidX + side * 1.5f;
        wanted.x = side > 0 ? Mathf.Clamp(wanted.x, edge, _sim.Grid.Columns - 2) : Mathf.Clamp(wanted.x, 1, edge);
        wanted.y = Mathf.Clamp(wanted.y, 1, _sim.Grid.Rows - 2);
        for (int attempt = 0; attempt < 24; attempt++)
        {
            float spread = attempt * 0.35f;
            cell = BattleGrid.Cell(wanted + new Vector2(Range(-spread, spread), Range(-spread, spread)));
            if (_sim.CanPlace(_team, card, cell)) return true;
        }
        return false;
    }
}
#endif
