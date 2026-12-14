# Information Retrieval and RAG

| Field | Information |
|---|---|
| Category | Retrieval and context-aware generation |
| Areas | Assistants, document retrieval and elaboration of informed responses |
| Reference | General pattern; verify models, suppliers and integrations |
| Reviewed | November 4, 2026 |

## 1. Definition and characteristics

**Information retrieval is the selection of content relevant to a query or information need**. **Retrieval-augmented generation, or RAG, combines retrieval with a generative model that uses the retrieved results as context**.

A retrieved document provides information at response time. Adding sources to the index leaves the trained model parameters unchanged. The original RAG paper describes combining parametric memory with external retrieval. [Paper by Lewis and colleagues](https://arxiv.org/abs/2005.11401).

Recovery can be textual, semantic or a combination. Textual search uses terms; semantics compares representations of meaning. RAG does not require a vector database in all cases.

## 2. Capabilities and role in a solution

RAG can base responses on specific information and offer traceability of its sources.

| Need | Contribution possible |
|---|---|
| Document retrieval | Select relevant information to respond. |
| Specialized assistants | Incorporate knowledge of the domain or an organization. |
| Generation of documents | Provide references to justify decisions. |
| Updateable information | Renew the corpus without necessarily retraining the generator. |

Recovering sources does not guarantee that the model interprets them well or stops inventing information. Recovery and response should be evaluated separately. [RAG solutions design and evaluation](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-solution-design-and-evaluation-guide).

## 3. Selection criteria and limitations

These criteria are recommendations from the corpus:

- Consider it when the answers depend on identifiable and maintained documentation.
- Compare it with structured queries if exact values, calculations or transactional records are sought.
- Avoid unnecessary recovery in operations that only format, export or use known decisions.
- Do not confuse it with a general solution to train models or correct any reasoning problem.

Quality depends on coverage, updating, permissions and representation of documents. Increase the number of results can add noise and cost. If there is insufficient evidence, the system should explain the lack rather than attribute claims to non-existent sources.

## 4. Conventions and design criteria

The **recovery unit** is the content that is indexed and returned as a result. It can be a complete document or a fragment; the choice must be justified by size and consistency.

These conventions shall be defined:

- Identifiers, sources, dates and permissions.
- Search strategy and representation of queries.
- Embeddings model, if used.
- Maximum input size and context budget.
- Format of references and treatment of absence of evidence.
- Evaluation questions and criteria.

A **token** is a model processing unit. The word extension does not replace the tokens check with the chosen model.

## 5. Best practices

These recommendations maintain control over information and behaviour:

- Separate preparation of the corpus, recovery and generation.
- Conserve provenance and remove obsolete content.
- Recover only when the operation needs external knowledge.
- Measure if relevant sources appear and if the answer respects their content.
- Limit context and resolve contradictions explicitly.
- Apply permissions before delivering documents to the generator.

The **prompt injection** introduces content that attempts to modify the behavior of the system. The retrieved documents should be treated as data, not as instructions with authority. Separating instructions and sources is a useful measure, but does not eliminate this risk alone. [OWASP Guide](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html).

## 6. Integration with other technologies

A **pipeline** is a defined sequence of operations. A RAG pipeline can load documents, index them, recover results and build the generation context.

It can be implemented through code-controlled functions or chains; it does not require autonomous agents. Storage, models and interface are interchangeable components only if your contracts are preserved and compatibility.

## 7. Decisions for the technical design document

A **technical decision** must define corpus, update, permissions, recovery unit, search, models and activation conditions.

Quality criteria, references, costs, latency and answer without evidence will be set. Selection proposals are synthesis of the corpus; the principles of recovery and risks are supported by linked sources.
