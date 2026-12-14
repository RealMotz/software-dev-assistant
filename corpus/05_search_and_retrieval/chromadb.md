# ChromaDB

| Field | Information |
|---|---|
| Category | Vector storage and retrieval |
| Areas | Semantic search, experimentation and RAG systems |
| Reference | Chroma documentation. Specify the client, server, and mode. |
| Reviewed | November 4, 2026 |

## 1. Definition and characteristics

**ChromaDB, also known as Chroma, stores and retrieves information using embeddings, documents, and metadata**. An embedding is a numerical representation produced by a model. Metadata describes attributes such as a source, topic, or date.

A **collection** groups records that can be queried together. Each record can associate an identifier, a vector, content, and attributes. Chroma can combine retrieval and filtering. Evaluating the truthfulness of the sources requires a separate check. [Official introduction](https://docs.trychroma.com/docs/overview/introduction).

## 2. Capabilities and role in a solution

Chroma can provide the recovery component of a system without being responsible for generating its final response.

| Need | Possible role |
|---|---|
| Semantic search | Locate content close to a query. |
| RAG | Recover context for a generation model. |
| Filtered | Restrict records by available attributes. |
| Experimentation | Compare representations and recovery settings. |

Operation `query` seeks for similarity; `get` retrieves records without that ordination. If texts are provided, there must be a configured embedding function; computed vectors can also be sent previously. The reference dimension should coincide with the collection, although that coincidence does not guarantee semantic compatibility. [Querying and retrieval](https://docs.trychroma.com/docs/querying-collections/query-and-get).

## 3. Selection criteria and limitations

The mode should correspond to the expected environment:

- Ephemeral Customer: Tests whose data can be lost when finished.
- Local persistent client: development and testing with disk storage.
- Service: Customer access to a managed server or mode instance.

The documentation recommends a server-backed instance for production. Persisting files locally does not solve by itself concurrent access, security or recovery. [Chroma clients](https://docs.trychroma.com/reference/python/client)

As a criterion of the corpus, Chroma should be evaluated when facilitating the integration of the required recovery. It should be compared with alternatives if specific operational guarantees, filters or escalation are needed. It should not be selected if an exact query is sufficient or if there is no need for search.

## 4. Standards, conventions, and tools

Collection **conventions** are necessary agreements for indexing and consultation to be compatible. They shall declare:

- Stable identifiers and metadata schema.
- Embeddings model, revision and configuration.
- Dimension, metric and relevant index parameters.
- Supported customer and server versions.
- Update and reconstruction procedure.

Settings and indexes depend on the mode. The [reference collections](https://docs.trychroma.com/docs/collections/configure) should be consulted, without assuming that all changes can be made on an existing collection.

## 5. Best practices

These recommendations from the corpus seek to maintain correspondence between sources and records:

- Separate indexing of ordinary queries.
- Keep origin and date together with the content.
- Avoid duplicates through identifiers and change detection.
- Update or delete records when you change your source.
- Verify persistence through reboot and recovery.
- Evaluate representative questions before adjusting results or thresholds.
- Applying permissions from a trust component; a filter sent freely by the client does not constitute authorization.

A **recovery unit** is the content associated with the result. It can be a complete Markdown if it fits in the packaging model and maintains thematic coherence. It should also fit, together with other results, in the context of the generator.

## 6. Integration with other technologies

The **function of embeddings** transforms inputs into vectors. You can use local resources or an external provider; the cost, availability and processing of data should be explicit.

The application or integration library coordinates embeddings, queries and generation model. Chroma does not force to use agents, a concrete framework or recovery in each shift. Authentication, copies and access limits must be verified for the chosen version and mode.

## 7. Decisions for the technical design document

A **technical decision** must specify mode, versions, collection, embeddings, metadata, recovery unit, filters and evaluation.

Update, erased, access, copies and behavior will also be defined when insufficient evidence appears. Official references base the capabilities; the convenience of each configuration is a project decision supported by evidence.
