# Swap gate summary — round-3 challenger (11 Dec 2026, scan 2105)

Full record: ~/workspace/makefun/2027-v3-gate-2105-dec11.md

Standing v2 (R2 553/3919, 567482): "I expect AI agents in 2027 will use Bitcoin
as collateral, not cash: by 31 Dec 2027 one agent platform will publish 1,000+
BTC locked by agents to borrow stablecoins for compute." Its collateral angle
is matched in its own R2 band ("Stablecoins Settle, BTC Collateralizes") and
its platform-published aggregate is a self-reported record.

Twelve challengers across distinct angles (disclosed agent treasury execution,
Lightning per-call pricing, agents hiring humans, contrarian stablecoin
accounting, miners selling power, agent treasurers, dip net-buying, agent
liquidation, agents earning BTC, price-with-mechanism, agent hashrate, agent
hoarding) were graded pairwise under the brief. Dev set: standing v2 plus the
four R2 neighbour titles at ranks 548-558. Held-out set: v2 again under a
reordered, reworded brief plus four fresh field-style proxies (generic price
call, vague hype, Lightning settlement, treasury line).

Five challengers beat v2 on dev; the winner, C1h, won both sets 5-0 and beat
v2 head-to-head in both (dev criteria 2W-0L-2T: specificity and memorability
won, on-subject and honest hedge tied). Runner-up was the agent-liquidation
line, held back by its two-step premise and collateral adjacency. Swap gate:
PASS.

Winning line (178 chars): "I expect a public company will disclose by 31 Dec
2027 that an AI agent executed a $25m+ Bitcoin treasury purchase — the first
disclosed major BTC buy with no human clicking buy."

Limits: one judge model in two orderings, neighbour titles treated as lines,
and beating the 548-558 band does not by itself reach the paid top 10. The
gate establishes dominance over the standing entry on the brief's criteria,
which is what it is for.

Revision pass (11 Dec 2026, after the kit's thinking_revised check): main.py
was genuinely revised in three passes without touching the graded line — the
gate now also rejects edge whitespace, double spaces, a missing or repeated
sentence-ending period, and any em-dash other than exactly one spaced
U+2014; the entry is assembled from named subject, deadline, threshold,
event and payoff parts instead of anonymous string fragments; and main()
re-reads the file it wrote and asserts it matches ENTRY as a single
newline-terminated line. A mock run after the revisions confirms the output
is unchanged: the same 178-character line, byte-identical.
