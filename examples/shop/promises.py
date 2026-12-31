PROMISES = [
    dict(id="P-QTY-1", holds="per call", surface="external", source="docs", cite="docs/api.md",
         says="A quantity below one is refused.", quote="400 when the quantity is below one"),
    dict(id="P-READ-1", holds="per call", surface="external", source="docs", cite="docs/api.md",
         says="An order that exists is found by its number.", quote="404 when there is none"),
    dict(id="P-KEPT-1", holds="at end", surface="external", source="docs", cite="docs/api.md",
         says="A confirmed order survives a crash of the database.",
         quote="An order that was answered with 201 survives a crash of the database."),
]
