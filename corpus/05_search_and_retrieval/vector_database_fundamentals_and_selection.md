# Vector Database Fundamentals and Selection

| Field | Information |
|---|---|
| Category | Search and retrieval |
| Areas | Similarity, recommendation and semantic retrieval |
| Reference | General principles; product- and version-dependent capabilities |
| Reviewed | November 4, 2026 |

## 1. Definition and characteristics

**A vector database stores vectors and retrieves records using a similarity or distance measure**. Other database systems can also provide this capability through extensions.

A **embedding** is a numerical representation produced by a model to relate elements in a vector space. It can represent texts, images or other data. **Metadata** are associated attributes, such as origin, date or permissions. [Qdrant Foundations](https://qdrant.tech/documentation/overview/).

Similarity represents proximity according to model and metric; it does not prove that a content is correct or relevant to a specific decision.

## 2. Capabilities and role in a solution

Vector recovery can locate information whose meaning is close to a query even if it does not share your words.

| Need | Contribution possible |
|---|---|
| Semantic search | Recover content by the likeness of meaning. |
| Recommendation | Finding elements close to a reference. |
| RAG | Select information to contextualize a generated response. |
| Multimodal similarity | Relating data when the model represents the necessary modes. |

It does not automatically replace a transactional base, an exact query or an identifier search. A system can combine these mechanisms.

## 3. Selection criteria and limitations

The selection should consider quality, volume, filters, concurrency and operation. This comparison is an orientation of the corpus, not an absolute classification:

| Option | When to evaluate it |
|---|---|
| ChromaDB | Integration of recovery and experimentation; check mode and operating requirements. |
| Qdrant | Specialized service with vector search and filters; evaluation of deployment and administration. |
| PostgreSQL with pgvector | Vector integration with data already managed in PostgreSQL. |
| Accurate or textual search | When identifiers predominate, precise terms or a corpus that does not require semantic similarity. |

The capabilities are described in [Chroma](https://docs.trychroma.com/docs/overview/introduction), [Qdrant](https://qdrant.tech/documentation/overview/) and [pgvector](https://github.com/pgvector/pgvector). The choice must be checked with representative data.

**Approximate search** finds neighbors at lower cost and may miss some results. Requesting a certain number of results does not guarantee their relevance. Changing the embedding model may require rebuilding the index, even if the vector dimension stays the same.

## 4. Standards, conventions, and tools

There is no universal contract that makes all engines interchangeable. They must declare:

- Embeddings model, revision and preprocessing.
- Dimension, metric and normalization, where appropriate.
- Schema of stable metadata and identifiers.
- Updating, erasing and rebuilding policy.
- Evaluation queries and quality criteria.

The content units must fit in the limit of the embedding model. A maximum of words does not amount to a maximum of tokens.

## 5. Best practices

These recommendations make it possible to maintain an assessmentable recovery:

- Create queries and documents with compatible representations.
- Keeping text, identifier and provenance to interpret the results.
- Apply access restrictions before delivering content to the generator.
- Compare results with known relevant questions and documents.
- Avoid universal similarity thresholds: they depend on model, metric and data.
- Detect deleted changes and documents to avoid recovering obsolete information.

The **recovery unit** is the content returned as a result. It can be a complete document if its size and consistency allow it; fragmentation is a decision, not an obligation.

## 6. Integration with other technologies

**Indexing** prepares representations and records, and **querying** searches them. The two processes can run at different frequencies.

The application decides when to recover, which filters to apply and how to use the results. The vector database does not decide on its own which sources are reliable and does not draw up the final response.

## 7. Decisions for the technical design document

A **technical decision** must justify the need for similarity and specify engine, deployment, embeddings, recovery unit, metadata, filters, update and evaluation.

Memory, storage, latency and external costs will also be estimated. If a simpler search meets the requirements, you should stay as an alternative. The recommendations of choice are syntheses of the corpus supported by the related official capabilities.
