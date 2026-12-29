---
title: "Projects"
date: 2021-09-07T18:19:10-08:00
draft: false
---

## Projects

### [Wealth Forecast](https://github.com/nacharya/wfc)

**A personal finance app that tracks a portfolio and predicts stock prices.**

It pulls live market data from [Yahoo Finance](https://finance.yahoo.com/) and uses it to build and manage an investment portfolio. You can run different prediction models side by side and compare what each one says.

- **Models:** [SVM](https://scikit-learn.org/stable/modules/svm.html), [Random Forest](https://scikit-learn.org/stable/modules/ensemble.html#random-forests-and-other-randomized-tree-ensembles) and [Linear Regression](https://scikit-learn.org/stable/modules/linear_model.html)
- **Portfolio:** quick snapshots, or a deeper look at holdings and buy/sell history
- **Ways to use it:** the command line, a [Jupyter](https://jupyter.org/) notebook or a [Streamlit](https://streamlit.io/) web page

### [Playground](https://github.com/nacharya/playground)

**One repo to explore and compare modern languages and frameworks.**

Six services run side by side, each written the way its own language does things best. They share one [gRPC](https://grpc.io/) contract defined in [Protobuf](https://protobuf.dev/), and [Docker Compose](https://docs.docker.com/compose/) starts them all together.

- **[Go](https://go.dev/):** worker pools and channel pipelines
- **[Rust](https://www.rust-lang.org/):** async/await with [Actix Web](https://actix.rs/) and [Tonic](https://github.com/hyperium/tonic)
- **[Python](https://www.python.org/):** [PyTorch](https://pytorch.org/) CNN training with live Streamlit charts
- **[TypeScript](https://www.typescriptlang.org/):** end-to-end type safety with [tRPC](https://trpc.io/), plus WebSockets
- **[F#](https://fsharp.org/):** discriminated unions and [Railway-oriented programming](https://fsharpforfunandprofit.com/rop/)
- **[React](https://react.dev/):** a drag-and-drop Kanban board with [Zustand](https://zustand.docs.pmnd.rs/) and [React Query](https://tanstack.com/query/latest)

It also includes [Terraform](https://developer.hashicorp.com/terraform) modules for AWS, Azure and GCP. I use it both to learn and to try out new architecture ideas.

### [Looma](https://www.looma.education/)

**A solar-powered classroom in a box for rural schools in Nepal.**

Many of these schools have little or no electricity or internet. [Looma](https://www.looma.education/) puts a projector, a computer, speakers and a full offline copy of the Nepali government curriculum into one rugged, portable unit. Teachers can then give interactive lessons in the most remote classrooms.

It was developed by [VillageTech Solutions](https://villagetechsolutions.org/), founded in 1996, which became Looma Education in 2019.

I have been involved since 2012, in nearly every part of the system:

- **Hardware:** early design and field deployment
- **Software:** core development
- **Cloud:** delivering and managing content at a larger scale
- **Containers:** simpler setup and updates across many devices
- **AI and LLMs:** my most recent work, to improve how students learn

Looma Boxes are now in [more than 80 village schools](https://www.looma.education/), reaching over 8,000 students. Stanford Magazine told the story in [The World in a Box](https://stanfordmag.org/contents/the-world-in-a-box). It is still one of the most meaningful places where I have seen technology and human impact meet.
