# Chapter 7 Isolating and Structuring Context

The previous three chapters covered writing, selecting, and compressing information. Even when the right information reaches the context, a model can still go wrong. It may treat a sentence in a document as an instruction, apply one task's requirements to another, or reveal something the current user should not see.

**Isolation** addresses these problems in two ways. Within one context, structure marks the type and source of each piece of content. Different tasks, users, and permission levels get separate contexts. Tags only help the model tell content apart, and anything the model can see may be disclosed. Confidential content should therefore stay out of the call altogether.

## Chapter Map

- [7.1 Designing Structured Context](7.1_structured_context.md): How to divide content and decide its order
- [7.2 XML Tags and Instruction Hierarchies](7.2_xml_tags.md): How to use and escape tags, and what determines an instruction's authority
- [7.3 System Prompt Design](7.3_system_prompts.md): What a system prompt contains, how it interacts with caching, and how to test it
- [7.4 Isolating Context Across Tasks](7.4_task_isolation.md): How three types of isolation differ, and how to pass information between tasks
- [7.5 Case Studies in Isolation Strategies](7.5_isolation_cases.md): Isolation design in three illustrative cases
- [Chapter Summary](summary.md)
