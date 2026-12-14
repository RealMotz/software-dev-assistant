# Event-Driven Communication, Webhooks, and WebSocket

| Field | Value |
|---|---|
| Category | APIs and communication |
| Areas | Integrations, notifications, asynchronous work and interaction |
| Reference | Application events, HTTP deliveries and WebSocket protocol |
| Reviewed | November 5, 2026 |

## 1. Definition and characteristics

An event records something that happened in a system, such as the completion of a process. Event-driven communication lets other components react to what happened. A command requests an action that the recipient can reject.

A webhook is a notification that a sender delivers by HTTP request to an agreed address. WebSocket supports bidirectional communication over a persistent connection. An event can be delivered through a webhook, a WebSocket connection, or a messaging system. [WebSocket protocol, RFC 6455](https://www.rfc-editor.org/rfc/rfc6455.html).

## 2. Capabilities and role in a solution

These mechanisms allow for disconnecting interactions and communicating changes without requiring constant queries at the original service. Your choice depends on the flow and the necessary guarantees.

| Need | Alternative to consider |
|---|---|
| Receiving changes of an external service | Webhook |
| Interactive exchange in both directions | WebSocket |
| Deferred processing with message recovery | Coll or registration of persistent events |
| Occasionally check the status of a job | Regular HTTP consultation |

A conversation, the updating of a panel or the completion of a training can employ different mechanisms. The need to notify does not require a microservice architecture on its own.

## 3. Selection criteria and limitations

Webhooks require an accessible receiver and an agreement on authenticity, restartments and responses. WebSocket maintains connections and requires managing disconnections, resources and load balance. When a sporadic update is sufficient, a regular consultation can simplify the operation.

The delivery, order and preservation of messages depend on the specific solution. WebSocket does not itself provide a persistent history or recovery after reconnecting. An active connection also does not show that a business action has been completed correctly.

## 4. Standards, conventions, and tools

The communication contract must select and document:

- HTTP for webhooks and RFC 6455 for WebSocket.
- Schema, identifier, type and version of each message.
- Identification of transmitter, addressee and related operation.
- Rules of confirmation, reinstatement, order and expiration.
- Authentication and validation of integrity appropriate to the supplier.

GitHub's [good webhooks practices by GitHub](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks) offer a reference implementation. Its specific headers, deadlines and rules do not constitute a universal standard.

## 5. Best practices

idempotence is the property that allows repeating an operation without multiplying its intended effect. When duplicates can arrive, the receiver must recognize them and avoid repeated effects. It should also provide for delayed, out-of-order messages or incompatible with the current state.

The receiver must validate the origin and content before processing. Providers who sign deliveries need to verify the signature according to their contract; see the [validation of GitHub deliveries](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries). If the reception is confirmed before the end of the work, there must be a coherent strategy of persistence and recovery.

## 6. Integration with other technologies

Python or Node.js services can receive webhooks and maintain WebSocket channels. Long tasks tend to benefit from independent workers. The interface should distinguish reception, execution and completion, and rebuild the state after a disconnection through a reliable source.

## 7. Decisions for the technical design document

The proposal must identify producers, consumers, messages and transport. It must specify admissible latency, persistence, duplicates, order, reintents, access control and recovery. The choice will be justified by the needs of exchange and operational capacity, avoiding promise of deliveries or processing exactly once without a design that supports them.
