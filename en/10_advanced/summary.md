## Chapter Summary

**Use advanced techniques to solve problems that evaluation has already revealed, and define a budget, stop conditions, and verification along with them.**

- **Agentic retrieval (10.1)**: The model chooses the next query from the evidence so far, and the program limits the number of rounds. When evidence is insufficient, state what is missing instead of guessing.
- **Graph RAG (10.2)**: It suits relationship questions across entities and some global questions. For single-hop facts, ordinary RAG is simpler and performs just as well.
- **Adaptive management (10.3)**: Start with a fixed-strategy baseline and adjust according to the cause of failure. Keep constraints that always apply in the context, and load the rest on demand.
- **Long context (10.4)**: Read everything when the task needs the whole text, and retrieve when it needs a few facts. You can also retrieve first and read the full text only if needed. Evaluate by length and evidence position before launch.
- **Multimodal context (10.5)**: Oversized images are scaled down, so a crop is often clearer and cheaper than the whole image. Check critical numbers against OCR or business data.
- **Graph RAG failures (10.6)**: Missing, wrongly merged, and outdated relationships turn directly into wrong answers. Run a pilot on a small set of real questions and confirm that the graph has the relationships they need before expanding.
- **Multimodal security (10.7)**: Treat images as untrusted input. Scaling an image down does not remove hidden instructions. A program should block write and outbound actions until the user approves them.
- **Long-running tasks (10.8)**: Use a control contract to define the goal and stop conditions. Complete one verifiable unit per session and leave the state for the next.
- **External loop (10.9)**: The context provides information, the harness executes and verifies, and the external loop decides whether to continue, finish, stop as blocked, or wait for human approval.

**Next chapter**: [Chapter 11 Antipatterns and Common Mistakes](../11_antipatterns/README.md)
