## Chapter Summary

**Structure helps the model tell content apart, while isolation determines what the model can see. Any restriction that must hold is enforced by the application, outside the model.**

- **Structured design (7.1)**: Divide content by type and source. Put stable content and long documents first and the current question last, which suits both the model's attention and the cache.
- **Tags and instruction hierarchies (7.2)**: Tags mark boundaries, and external content must be escaped first. An instruction's authority comes from the message role. Tags are not a security boundary.
- **System prompts (7.3)**: State the role, scope, and rules that can be checked. Keep the prompt unchanged to benefit from caching, leave out secrets, and retest after every change.
- **Task isolation (7.4)**: Physical isolation and context partitioning hide tasks from one another, while logical isolation only reduces confusion. Pass conclusions and evidence between tasks in fixed fields.
- **Case studies (7.5)**: Keep information that must not leak out of the context, check permissions in the tool, and pass only results between stages.

This completes the four strategies of writing, selection, compression, and isolation.

---

**Next chapter**: [Chapter 8 Tool Calling and Extending Model Capabilities](../08_tools/README.md)
