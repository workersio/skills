PROMISES = [
    dict(id="P-AMT-1", holds="per call", surface="external", source="docs", cite="docs/api.md",
         says="An amount of zero or less is refused.", quote="400 unless amount is above zero"),
    dict(id="P-BAL-1", holds="always", surface="external", source="assumed",
         says="No balance is below zero.", rests_on="nobody can owe the wallet money"),
    dict(id="P-WD-1", holds="per call", surface="external", source="docs", cite="docs/api.md",
         says="A withdrawal larger than the balance is refused.", quote="409 when the balance is too low"),
    dict(id="P-KEPT-1", holds="at end", surface="external", source="docs", cite="docs/api.md",
         says="What the wallet answered survives a crash.", quote="What was answered with 200 survives a crash."),
]
