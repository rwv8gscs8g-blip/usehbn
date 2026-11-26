# State of the Stable Tree

**EM CONSTRUÇÃO (UNDER CONSTRUCTION).** A Rust workspace exists with `usehbn-nucleo` and `usehbn`. The name `estavel/` is the destination defined by J2; it does not certify stability. Sources: [J2, R17, and decisions](docs/FONTES.en.md).

The J1.1 reading that the Stable Tree is the Rust tree was confirmed by the holder in series 10 (decision 0012, item 8). Series 2, answer 8, had envisaged the factory in the Development Tree.

Promotion requires all of the following:

1. Passing tests, including negative cases for rules and security.
2. Review by two families different from the builder and from each other.
3. **The holder's approval** of the reviewed content.

Local evidence is in [VERIFICATION](docs/VERIFICACAO.md). Collaboration in this construction is from the OpenAI family; it does not constitute review by two families. The holder has not approved this implementation, and it has not been published. J2 J1.5 keeps core commands under construction while these requirements remain unmet.

**Decided distribution for the v4.0.0 launch:** Mac Apple Silicon and Linux ARM binaries plus `usehbn-v4.0.0.zip`. The holder builds both binaries locally on their target systems, checks their hashes, and covers them with one signed `SHA256SUMS`; the `.zip` also receives its own signature. Windows and Linux x86_64 binaries are due on the first Wednesday, with the `.zip` as their manual launch route. The procedure is in the [README](README.en.md). No Linux ARM build evidence exists in this workshop; the build and signatures depend on transport by the holder.

**PRONTO (READY) as rules:** the four texts approved in decision 0009, within their stated scope. **DECIDIDO (DECIDED):** the workspace and commands in J2. **EM CONSTRUÇÃO (UNDER CONSTRUCTION):** this code. **VISÃO (VISION):** the hbn tool with A–G guarantees. **HISTÓRICO (HISTORICAL):** the preserved earlier base. Sources: [SOURCES](docs/FONTES.en.md).

The core only organizes and displays traceability. Peer reviewers perform technical validation. No local check authorizes an irreversible action or satisfies r17 §12.5. [Português](ESTADO.md).
