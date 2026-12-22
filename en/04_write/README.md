# Chapter 4 Writing and Storing Context

Applications often need far more information than a context window can hold, and once a session ends, the model no longer knows what was said. The **write** strategy saves information outside the window so the application can bring it back when needed.

Storage is only part of the problem. Which information is worth writing, which version prevails when facts conflict, and when outdated content is retired all affect every later answer. This chapter covers external storage and memory updates first, then memory architecture, knowledge bases, and vector databases.

## Chapter Map

- [4.1 External Storage and Memory Systems](4.1_external_storage.md): storage types, when to read and write, and how to update, evict, and consolidate memories
- [4.2 Memory Architecture Design](4.2_memory_architecture.md): parametric, activation, and plaintext memory, semantic and episodic memory, and a case study in maintaining state
- [4.3 Building and Managing Knowledge Bases](4.3_knowledge_base.md): from data collection to validation, plus maintenance after launch
- [4.4 Vector Databases in Practice](4.4_vector_database.md): product comparison, index algorithms, filtering, and common problems
- [Chapter Summary](summary.md)
