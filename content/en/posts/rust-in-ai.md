+++
title = "Rust in AI: Why It Needs LLM Tools to Move Faster"
date = 2026-12-29T00:05:00-08:00
draft = false
description = "Rust is already running underneath the Python AI stack. The shortage is people and libraries, and LLM coding tools with a strict compiler are the quickest way to close that gap."
tags = ["rust", "ai", "llm", "python", "inference"]
+++

Most AI code is written in Python. A good part of the work underneath it is now done in Rust.

I wrote earlier about [why Rust]({{< ref "why_rust" >}}) makes sense as a language. This post is about AI, where Rust has a clear opening and not enough people or libraries to fill it. LLM coding tools can change that, and Rust's compiler happens to be a very good partner for them.

<!--more-->

## Where Rust already is

If you have loaded a model from Hugging Face, you have probably used Rust without noticing.

| Project | What it does | Where Rust fits |
|---|---|---|
| [tokenizers](https://github.com/huggingface/tokenizers) | Turns text into tokens | Rust core with Python and Node.js bindings |
| [safetensors](https://github.com/huggingface/safetensors) | Stores model weights without `pickle` | Rust library with Python bindings |
| [Candle](https://github.com/huggingface/candle) | Minimal ML framework | Rust, built for small binaries and serverless inference |
| [Burn](https://github.com/tracel-ai/burn) | Tensor library and deep learning framework | Rust for both training and inference |
| [Infire](https://blog.cloudflare.com/cloudflares-most-efficient-ai-inference-engine/) | Cloudflare's LLM inference engine | Rust, built to replace vLLM on their edge network |

The first two follow a pattern that works really well. Python stays as the interface and Rust does the heavy lifting. Nobody has to give up their notebook.

{{< mermaid >}}
flowchart TD
  A[Python: notebooks, training scripts, APIs] --> B[Bindings: PyO3]
  B --> C[Rust: tokenizing, loading weights, scheduling, serving]
  C --> D[GPU kernels: CUDA, Metal]
{{< /mermaid >}}

## Why AI needs it

A GPU is the expensive part of the system. Everything around it has one job, which is to keep it busy. Requests have to be batched, text has to be tokenized, memory has to be managed and tokens have to be streamed back. All of that runs on the CPU.

Cloudflare published [numbers](https://blog.cloudflare.com/cloudflares-most-efficient-ai-inference-engine/) for exactly this. They compared Infire with vLLM 0.10.0 on a single H100 NVL, using 4,000 prompts at a concurrency of 200:

| Engine | Requests/s | Tokens/s | CPU load |
|---|---|---|---|
| Infire (Rust) | 40.91 | 17,224 | 25% |
| vLLM 0.10.0 (bare metal) | 38.38 | 16,164 | 140% |

The throughput gain is only about 7%. The GPU does most of the work, so that is expected. The CPU column is the interesting one. The same job takes less than a fifth of the CPU.

This is a vendor's own benchmark of its own engine, against one version of vLLM from 2025. Treat it as a sign of where the savings are, not as a final score.

There are other reasons too:

- **Deployment.** One self-contained binary, with no Python environment to ship.
- **Concurrency.** Serving is a highly concurrent problem. Safe Rust rules out data races at compile time.
- **Safety.** Loading a `pickle` file can run arbitrary code. Safetensors was created mainly to remove that need.

## What is holding it back

If Rust is such a good fit, why isn't there more of it? The language is not the bottleneck. The supply of people and libraries is.

- **The learning curve.** In the [2024 State of Rust survey](https://blog.rust-lang.org/2025/02/13/2024-State-Of-Rust-Survey-results/), around 31% of people who don't use Rust gave perceived difficulty as the main reason.
- **The ecosystem gap.** New models and research code show up in Python first. Someone has to port them, and there are far fewer people who can.
- **Moving targets.** Burn still warns about breaking changes. Cloudflare calls Infire a first iteration. Meanwhile new model architectures keep coming.
- **Slow builds.** Slow compile times are still among the top complaints in the [2025 survey](https://blog.rust-lang.org/2026/03/02/2025-State-Of-Rust-Survey-results/).

This is where the urgency comes from. AI moves in weeks. Learning Rust well takes months. At a normal hiring and training pace, Rust will always be porting last season's model.

## Why LLM tools fit Rust so well

An LLM writes code that looks right. The real question is how quickly you find out that it isn't.

In Python, a wrong type or a shared state bug can wait until runtime, or until production. In Rust, a large class of those mistakes never builds. Take this attempt to share a request queue between threads:

```rust
use std::cell::RefCell;
use std::rc::Rc;
use std::thread;

fn main() {
    let queue = Rc::new(RefCell::new(vec!["prompt-1", "prompt-2"]));
    let worker_queue = Rc::clone(&queue);

    thread::spawn(move || {
        worker_queue.borrow_mut().pop();
    })
    .join()
    .unwrap();
}
```

It reads fine, and the compiler rejects it:

```text
error[E0277]: `Rc<RefCell<Vec<&str>>>` cannot be sent between threads safely
```

The message names the exact type and the exact problem. A person can act on it, and so can an agent. Replace `Rc<RefCell<...>>` with `Arc<Mutex<...>>`, take the lock, and it builds.

{{< mermaid >}}
flowchart TD
  A[Describe intent] --> B[LLM writes Rust]
  B --> C{cargo check}
  C -->|errors| B
  C -->|passes| D[Tests and clippy]
  D -->|failures| B
  D -->|passes| E[Human review]
{{< /mermaid >}}

The strictness that makes Rust hard for a beginner is what makes it useful to an LLM. The model does not get tired of the borrow checker.

### What the numbers say

A July 2026 paper, [Generative Compilation](https://arxiv.org/abs/2607.13921), measured this on repository-level Rust tasks. This is the average share of outputs that did not compile:

| Setup | Did not compile |
|---|---|
| LLM alone | 65.9% |
| LLM with compiler feedback afterwards | 20.7% |
| LLM with compiler feedback while it writes | 13.1% |

Just giving the model the compiler's output removes about two thirds of the failures. That is the setup most coding agents can already run today with `cargo check`.

## Compiling is not the same as correct

The same paper has a good reality check. On its translation task, the model with the highest functional correctness got its compile errors down to 2.6%. That top correctness score was still only 62.3%. So a lot of code built cleanly and still did the wrong thing.

A few places need more care in AI work:

- **Numerics.** A wrong axis or a lost bit of precision compiles perfectly. Compare the output against the Python reference.
- **`unsafe` and FFI.** GPU bindings are full of it, and the compiler's guarantees are weaker there.
- **Lazy fixes.** An agent can silence the borrow checker with `.clone()` everywhere. It builds, and you have lost the performance you came for.
- **Hot paths.** Only a benchmark can tell you if the rewrite was worth it.

## Where to start

Let's not rewrite everything. A small and boring plan works better:

1. Profile the Python service and find one CPU hot spot, such as tokenizing, parsing or batching.
2. Save the inputs and outputs of the Python version as test data.
3. Ask the LLM to port only that piece, with [PyO3](https://pyo3.rs/) and [maturin](https://www.maturin.rs/) for the bindings.
4. Let the agent loop on `cargo check`, `cargo clippy` and `cargo test` until all three pass.
5. Review every `unsafe` and every `.clone()` yourself.
6. Benchmark against the original. Keep it only if it wins.

If you are new to Rust, ask the tool to explain each compiler error as well as fix it. It is quite a good way to learn the language.

## Conclusion

Python is not going away, and it doesn't need to. The layer below it is where Rust belongs, and there is more of that layer to build than there are Rust developers to build it.

LLM tools bring the speed. The compiler brings the discipline. Rust in AI needs both, and it needs them now.

If you want to go deeper on the language, see [Rust Language: Features]({{< ref "rust_lang" >}}) and [Async Rust with Tokio]({{< ref "rust-async-tokio" >}}).
