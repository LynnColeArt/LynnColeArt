# Public project catalog

[Projects A–Z](https://github.com/LynnColeArt/LynnColeArt/blob/main/PROJECTS.md) · [Topics A–Z](https://github.com/LynnColeArt/LynnColeArt/blob/main/TOPICS.md) · [Full catalog](https://github.com/LynnColeArt/LynnColeArt/blob/main/CATALOG.md)

127 public repositories excluding this index. Language is GitHub’s primary language.

- [Computer graphics and image processing](#computer-graphics-and-image-processing) (20)
- [Audio and video processing](#audio-and-video-processing) (7)
- [Programming languages and compilers](#programming-languages-and-compilers) (7)
- [Numerical computing and machine learning](#numerical-computing-and-machine-learning) (10)
- [Experimental studies and benchmarks](#experimental-studies-and-benchmarks) (7)
- [Version control and infrastructure](#version-control-and-infrastructure) (7)
- [Data management and software engineering](#data-management-and-software-engineering) (10)
- [Agent architectures and memory](#agent-architectures-and-memory) (6)
- [Discontinued projects](#discontinued-projects) (9)
- [Application software and publishing](#application-software-and-publishing) (8)
- [Exploratory implementations](#exploratory-implementations) (4)
- [Forks](#forks) (25)
- [Archived](#archived) (7)

## Computer graphics and image processing

Project | Language | Description | Topics
--- | --- | --- | ---
[AsciiArtConverter](https://github.com/LynnColeArt/AsciiArtConverter) | Python | Converts raster images to colored ASCII characters and writes the result as HTML. | ascii-art, image-processing, python
[ExquisiteCorpse](https://github.com/LynnColeArt/ExquisiteCorpse) | Go | Crops successive contributions to a collaborative drawing so that each participant sees only the adjoining edge. | collaborative-art, go, image-processing, python, surrealism
[forest-generation-lab](https://github.com/LynnColeArt/forest-generation-lab) | Python | Generates trees and grass from a seed and previews the grove in Stick Man over MCP. Each plant remains independently editable. | —
[ImageGrabber](https://github.com/LynnColeArt/ImageGrabber) | PHP | Samples a specified fraction of an image collection at random and copies the selected files to a separate directory. | cli, image-dataset, php, random-sampling
[imposter](https://github.com/LynnColeArt/imposter) | TypeScript | Simulates color negative exposure, chemical development and photographic printing with interactive previews. | film-emulation, image-processing, typescript
[krita-brushes](https://github.com/LynnColeArt/krita-brushes) | Python | Provides ten mask-based brushes and a pigment blender for digital portrait painting in Krita. | brushes, digital-painting, krita
[libforward](https://github.com/LynnColeArt/libforward) | C++ | Extracts Godot’s Forward+ renderer into a standalone library and compares output from a Zig host with reference renders. | 3d-graphics, cpp, godot, rendering, zig
[MaterialSwitcherCC4Unity](https://github.com/LynnColeArt/MaterialSwitcherCC4Unity) | C# | Transfers material assignments between Character Creator 4 and VRM models in Unity’s High Definition Render Pipeline. | csharp, hdrp, unity, vrm
[NoiseBender](https://github.com/LynnColeArt/NoiseBender) | Python | Proposes methods for generating image perturbations and estimating their effect on image synthesis. | image-processing, python, stable-diffusion
[openheic](https://github.com/LynnColeArt/openheic) | Zig | Encodes and decodes HEIC still images in Zig and inspects HEIF container structure without decoding pixel data. | heic, heif, image-processing, zig
[orbit](https://github.com/LynnColeArt/orbit) | Python | Computes an Apollonian circle packing in Python and draws each generation on a separate layer in Underpaint Studio over MCP. | creative-coding, fractals, mcp, model-context-protocol, python
[Paneful](https://github.com/LynnColeArt/Paneful) | Python | Partitions a source image into layers that can be rearranged to construct a collage. | collage, image-processing, python
[pentimento](https://github.com/LynnColeArt/pentimento) | Zig | Uses a center and radius supplied by the user to segment a subject in a flattened PNG. It saves the subject and estimated background as editable OpenRaster layers. | —
[relief](https://github.com/LynnColeArt/relief) | Python | Colorizes depth maps and reconstructs surface relief from measured normals or calibrated diffuse intensities. Experiments test which details survive a single exposure and how well surface appearance persists across generated frames. | computer-vision, depth-estimation, surface-reconstruction, zig
[scoundrill-tablet](https://github.com/LynnColeArt/scoundrill-tablet) | Zig | Maps tablet pressure samples through a configurable response curve in Zig. | graphics-tablet, pen-pressure, zig
[scoundrill-texture-painting](https://github.com/LynnColeArt/scoundrill-texture-painting) | Zig | Implements texture painting and rendering on 3D surfaces in Zig, using a Rust implementation as a behavioral reference. | 3d-graphics, rendering, texture-painting, zig
[stickman](https://github.com/LynnColeArt/stickman) | Zig | Exports keyframe animations of articulated figures and B-spline surfaces as GLB files. Its MCP server previews proposed edits before applying them to a shared scene. | 3d-graphics, 3d-modeling, animation, gltf, linux, macos, mcp, zig
[trace-it](https://github.com/LynnColeArt/trace-it) | Zig | Traces RGB bitmaps into editable SVG layers. Under a convex shape model, it tests possible stacking orders and can reconstruct hidden portions of objects. | bitmap-tracing, computer-vision, image-processing, vectorization, zig
[underpaint-brushes](https://github.com/LynnColeArt/underpaint-brushes) | JavaScript | Pairs editable brush artwork with pressure and spacing settings, stroke previews and installable brush packs for Underpaint. | —
[underpaint-sunset-lab](https://github.com/LynnColeArt/underpaint-sunset-lab) | Zig | Generates animated sunsets with camera motion, reflections and moving silhouettes. Exports scene elements to separate animation tracks in Underpaint. | animation, digital-art, mcp, procedural-art, zig

## Audio and video processing

Project | Language | Description | Topics
--- | --- | --- | ---
[Crunchy](https://github.com/LynnColeArt/Crunchy) | — | Early design for translating between music notation formats while preserving musical structure. | music-notation, transpiler
[motion-maker](https://github.com/LynnColeArt/motion-maker) | TypeScript | Assembles layered 2D puppet heads and previews mouth movements and speech using synthesized or uploaded audio. | 2d-animation, animation, speech-synthesis, talking-avatar, typescript
[pontificate](https://github.com/LynnColeArt/pontificate) | Zig | Experimental Linux video editor with a Zig editing engine and a Qt interface for timeline operations. | linux, qt, video-editing, zig
[saccharin-voice-changer](https://github.com/LynnColeArt/saccharin-voice-changer) | C | Processes live microphone input through a prototype signal processing pipeline and exposes the output as a PipeWire virtual microphone. | c, gtk3, linux, pipewire, voice-changer
[Screenship](https://github.com/LynnColeArt/Screenship) | JavaScript | Captures selected regions, visible browser content or scrolling pages in Chrome and supports layered image editing. | chrome-extension, image-editing, javascript, screen-capture
[screenwriter](https://github.com/LynnColeArt/screenwriter) | Zig | Stores structured screenplay data in ShovelerDB and exposes it through a Zig service and a web interface for film production. | film-production, nextjs, screenwriting, shovelerdb, zig
[transcriber](https://github.com/LynnColeArt/transcriber) | Go | Combines speech recognition and speaker diarization to produce speaker-labeled transcripts and subtitles from audio or video. | go, speaker-diarization, speech-to-text, transcription, whisper

## Programming languages and compilers

Project | Language | Description | Topics
--- | --- | --- | ---
[glamin](https://github.com/LynnColeArt/glamin) | Fortran | Investigates execution by traversal of a vector index. The asynchronous runtime and index are implemented, while the geometric logic layer remains experimental. | fortran, programming-language, vector-space
[gwbc](https://github.com/LynnColeArt/gwbc) | Zig | Compiles a subset of line-numbered GW-BASIC through Zig to standalone Linux x86-64 executables. | compiler, gw-basic, zig
[Intercal4](https://github.com/LynnColeArt/Intercal4) | — | Satirical language specification that expresses administrative rules as syntactic and runtime constraints. | esolang, intercal, programming-language, satire
[Phlame](https://github.com/LynnColeArt/Phlame) | Go | Studies whether trained representations can execute PHP-derived programs subject to explicit contracts on results and side effects. | associative-memory, go, programming-language
[ruby-tumbler](https://github.com/LynnColeArt/ruby-tumbler) | Ruby | Compiles selected Ruby methods ahead of time into native CRuby extensions with runtime guards. A separate runtime supports a Ruby subset and builds standalone Linux executables for small Rack applications. | compiler, ruby
[shorthand](https://github.com/LynnColeArt/shorthand) | Zig | Reimplements the ShortHand server-side scripting language in Zig to study compatibility with its original runtime. | programming-language, scripting-language, web-development, zig
[ziggify](https://github.com/LynnColeArt/ziggify) | Zig | Records the behavior of an existing program and compares a Zig port against those observations during migration. | code-migration, regression-testing, software-testing, zig

## Numerical computing and machine learning

Project | Language | Description | Topics
--- | --- | --- | ---
[Frumpy](https://github.com/LynnColeArt/Frumpy) | Fortran | Implements multidimensional arrays in Fortran 2018 with NumPy-style broadcasting, slicing, views and reductions. | fortran, multidimensional-arrays, numerical-computing
[gemm-related](https://github.com/LynnColeArt/gemm-related) | — | Proposed experiments in general matrix multiplication. No implementation or benchmark results yet. | gemm
[gofann](https://github.com/LynnColeArt/gofann) | Go | Ports the Fast Artificial Neural Network library to Go for constructing and training neural networks. | fann, go, neural-networks
[guda](https://github.com/LynnColeArt/guda) | Go | Proof of concept for executing CUDA-compatible linear algebra operations on x86-64 CPUs. | blas, cpu, cuda, gemm, go, inference, linear-algebra, numerical-computing
[Mizu](https://github.com/LynnColeArt/Mizu) | Fortran | Defines session management, caching and reporting for local multimodal inference. Numerical execution with model weights remains unimplemented. | fortran, llm, llm-inference, multimodal
[Monocle](https://github.com/LynnColeArt/Monocle) | Python | Provides an HTTP interface for computing text and image embeddings for semantic retrieval. | embeddings, multimodal, openclip, python, sentence-transformers
[Qwenywhere](https://github.com/LynnColeArt/Qwenywhere) | Python | Selects a Qwen3 model according to available hardware and serves it through a containerized, OpenAI-compatible API. | docker, llm, llm-inference, openai-compatible-api, qwen, qwen3, tool-use
[sdzig](https://github.com/LynnColeArt/sdzig) | Zig | Implements Stable Diffusion 1.5 inference in Zig with CPU execution and optional OpenCL acceleration for selected operations. | image-generation, inference, opencl, stable-diffusion, zig
[socialgnn](https://github.com/LynnColeArt/socialgnn) | Go | Combines graph embeddings with explicit ranking rules and spam indicators to order social media content. | go, graph-neural-networks, recommendation-system
[sporkle](https://github.com/LynnColeArt/sporkle) (Incomplete) | Fortran | Investigates parallel execution across heterogeneous processors. GPU support remains provisional during migration to Kronos-compute. | fortran, heterogeneous-computing, parallel-computing

## Experimental studies and benchmarks

Project | Language | Description | Topics
--- | --- | --- | ---
[ai-hotbox](https://github.com/LynnColeArt/ai-hotbox) | Python | Replicates an activation steering experiment and uses physiological control conditions to test whether first-person reports establish subjective experience. | activation-steering, llm, python, reproducibility
[astra-geometric-reasoning](https://github.com/LynnColeArt/astra-geometric-reasoning) | Python | Tests whether GPT-2 follows the relevant chain of implications when two chains yield opposite answers. Matched training runs and interventions on attention heads distinguish proof generation from verdict selection. | —
[darwin-go-del](https://github.com/LynnColeArt/darwin-go-del) | Go | Reimplements the Darwin Gödel Machine control loop in Go to manage an archive of agents and evaluate successive modifications. | ai-agents, go, self-improvement
[glamin-experiment-1](https://github.com/LynnColeArt/glamin-experiment-1) | C++ | Integrates the Glamin runtime with a llama.cpp inference graph to study executable associative memory during transformer inference. | associative-memory, cpp, fortran, llama-cpp, llm, llm-inference, qwen, qwen3, vector-search
[invoice-manager-go](https://github.com/LynnColeArt/invoice-manager-go) | Go | Code generation case study in which a Go service governs invoice state and tax calculations, React provides the interface and LuaLaTeX renders documents. | code-generation, gemma, go, invoicing, latex, react
[PEE](https://github.com/LynnColeArt/PEE) | — | Tests whether coding agents preserve business rules and persistent state across ordering, preparation and delivery in a simulated restaurant operation. | ai-agents, benchmark, code-generation, full-stack
[qwen-in-a-spreadsheet](https://github.com/LynnColeArt/qwen-in-a-spreadsheet) | Python | Stores a quantized Qwen 3.5 checkpoint in a LibreOffice workbook. Formulas demonstrate normalization, while llama.cpp performs inference. | libreoffice, llama-cpp, llm, python, qwen

## Version control and infrastructure

Project | Language | Description | Topics
--- | --- | --- | ---
[flocigo](https://github.com/LynnColeArt/flocigo) | Go | Ports eight AWS-compatible service emulators from Floci to Go for local use as a server or embedded library. | aws, aws-emulator, go, local-development
[gat](https://github.com/LynnColeArt/gat) | Go | Manages Git identities and switches account settings and optional SSH identities across repositories. | cli, git, go
[gittorrent](https://github.com/LynnColeArt/gittorrent) (HAV Protocol is the intended successor and remains under development) | Zig | Publishes Git references in signed profiles through the BitTorrent distributed hash table and transfers packfiles as torrents. It supports IPv6 peers and optional NAT-PMP port mapping. | bittorrent, distributed-systems, git, peer-to-peer, zig
[homebrew-tools](https://github.com/LynnColeArt/homebrew-tools) | Ruby | Homebrew formulae compile Stick Man and Region 127 locally from source on macOS. Region 127 also builds from source on Linux. | build-from-source, homebrew, homebrew-tap, macos, ruby, zig
[hubnot](https://github.com/LynnColeArt/hubnot) (HAV Protocol is the intended successor and remains under development) | Go | Stores signed collaboration records in Git references so that repository remotes transport discussions, policies and review evidence alongside code. | collaboration, distributed-systems, git, go
[region127](https://github.com/LynnColeArt/region127) | Zig | Ports eight Flocigo services to Zig and adds CloudWatch Logs and Metrics emulation for local HTTP or embedded use. | aws, aws-emulator, integration-testing, local-development, zig
[workbox](https://github.com/LynnColeArt/workbox) (Early prototype) | TypeScript | Experimental web interface for inspecting Git repositories, signed Hubnot events, proposals and review history. | git, hubnot, mcp, typescript

## Data management and software engineering

Project | Language | Description | Topics
--- | --- | --- | ---
[AI-Maintainability-Analyzer](https://github.com/LynnColeArt/AI-Maintainability-Analyzer) | Python | Measures Python control-flow complexity and comment density and assesses configuration files to estimate maintenance demands. | code-quality, python, static-analysis
[captainhook](https://github.com/LynnColeArt/captainhook) | Python | Parses structured model output, dispatches namespaced operations to registered Python handlers and returns bounded results to an agent loop. | ai-agents, hooks, python, tool-use
[gpm](https://github.com/LynnColeArt/gpm) | Go | Extends the Go toolchain with workspace scripts, package management and executable installation while retaining go.mod. | cli, go, package-manager
[Inkbite](https://github.com/LynnColeArt/Inkbite) | Go | Converts documents to deterministic Markdown and records source bytes, conversion provenance and warnings for verification. | document-conversion, document-ingestion, go, markdown
[purple-php](https://github.com/LynnColeArt/purple-php) | PHP | Adds model calls to existing PHP applications through provider interfaces, schema validation, policy checks and audit records. | ai-agents, llm, php, sdk, tool-use
[purple-php-provider-bedrock](https://github.com/LynnColeArt/purple-php-provider-bedrock) | PHP | Implements the Purple PHP provider interface for Amazon Bedrock, isolating AWS dependencies from the core SDK. | amazon-bedrock, aws, llm, php, sdk
[schema-baron](https://github.com/LynnColeArt/schema-baron) | TypeScript | Generates TypeScript and Next.js applications from database schemas, interface definitions, actions and access rules. | code-generation, crud, database-design, form-builder, mcp, nextjs, query-builder, rapid-application-development, reporting, sqlite, typescript
[ShovelerDB](https://github.com/LynnColeArt/ShovelerDB) | Zig | Implements an embedded SQL database in Zig with transactions, durable checkpoints, concurrent snapshot readers and exact vector ranking. | agent-memory, embedded-database, sql, vector-database, vector-search, zig
[spindle](https://github.com/LynnColeArt/spindle) | Go | Uses Go generics to define typed hooks and filters for plugin systems with concurrent callers. | go, hooks, plugins
[spindle-python](https://github.com/LynnColeArt/spindle-python) | Python | Ports Spindle’s hook and filter interfaces to Python with generic type annotations and support for concurrent use. | hooks, plugins, python

## Agent architectures and memory

Project | Language | Description | Topics
--- | --- | --- | ---
[agent-notebook](https://github.com/LynnColeArt/agent-notebook) | PHP | Stores Markdown pages and attachments in a hierarchical notebook with a PHP API and SQLite storage. | ai-agents, markdown, php, sqlite
[insensitive-claude](https://github.com/LynnColeArt/insensitive-claude) | — | Satirizes terminal coding assistants through a deliberately uncooperative agent interface. | ai-agents, cli, satire
[Kilo-SDK](https://github.com/LynnColeArt/Kilo-SDK) | Go | Provides append-only storage in Go for reconstructing and auditing the state of multiple agents. | agent-memory, ai-agents, go, sdk
[mini-blusky](https://github.com/LynnColeArt/mini-blusky) | Go | Untested Bluesky agent prototype that combines post embeddings with interaction history to track relationships. | ai-agents, bluesky, duckdb, embeddings, go
[squidkeys](https://github.com/LynnColeArt/squidkeys) | Go | Stores encrypted credentials in DuckDB and mediates access for local agents through HTTP and the Model Context Protocol. | credential-management, duckdb, go, mcp
[Thimble](https://github.com/LynnColeArt/Thimble) | Go | Exposes agent operations through a Go REST service with OpenAPI definitions, MongoDB storage and Qdrant vector search. | agent-memory, ai-agents, go, mongodb, qdrant, rest-api, vector-search

## Discontinued projects

Project | Language | Description | Topics
--- | --- | --- | ---
[busy-bridge](https://github.com/LynnColeArt/busy-bridge) (Discontinued) | Python | Provided a command-line interface to Busy38 services for external agent systems. | ai-agents, busy38, cli, python
[busy-installer](https://github.com/LynnColeArt/busy-installer) (Discontinued) | Python | Coordinated installation of Pillowfort and Busy38 from a shared manifest on Windows, macOS and Linux. | busy38, installer, python
[busy38-discord](https://github.com/LynnColeArt/busy38-discord) (Discontinued) | Python | Historical source for a Busy38 messaging adapter with transcript search and forum task management. | ai-agents, busy38, discord, python
[busy38-doc-ingest](https://github.com/LynnColeArt/busy38-doc-ingest) (Discontinued) | Shell | Isolated document extraction from the agent runtime and used optical character recognition for image-based attachments. | busy38, document-ingestion, ocr, shell
[busy38-management-ui](https://github.com/LynnColeArt/busy38-management-ui) (Discontinued) | Python | Provided a web interface for configuring model providers, monitoring agents and inspecting orchestration state. | busy38, python, web-ui
[Busy38-Teams](https://github.com/LynnColeArt/Busy38-Teams) (Discontinued) | Python | Connected Busy38 agents to Microsoft Teams and maintained conversation state by channel. | busy38, microsoft-teams, python
[busy38-telegram](https://github.com/LynnColeArt/busy38-telegram) (Discontinued) | Python | Used the Telegram Bot API for messaging, chat operations and transcript retrieval. | busy38, python, telegram
[openclaw-browser-for-busy38](https://github.com/LynnColeArt/openclaw-browser-for-busy38) (Discontinued) | Python | Adapted OpenClaw browser automation for Busy38 with navigation, interaction and content screening. | browser-automation, busy38, openclaw, python
[openclaw-canvas-for-busy38](https://github.com/LynnColeArt/openclaw-canvas-for-busy38) (Discontinued) | Python | Adapted OpenClaw Canvas to present interactive web interfaces during Busy38 agent sessions. | busy38, openclaw, python, web-ui

## Application software and publishing

Project | Language | Description | Topics
--- | --- | --- | ---
[AdequateGalleryGenerator](https://github.com/LynnColeArt/AdequateGalleryGenerator) | Go | Builds paginated static galleries, resized images and thumbnails from a directory of source images. | go, image-gallery, static-site-generator
[better-cal](https://github.com/LynnColeArt/better-cal) | Go | Documents Cal.diy interface contracts and supplies test fixtures for an independent scheduling implementation. | api-contracts, go, scheduling
[invoice-manager](https://github.com/LynnColeArt/invoice-manager) | Zig | Defines a billing application for technical consulting with a Next.js interface, a Zig service and persistent storage in ShovelerDB. | invoicing, nextjs, shovelerdb, zig
[lynncoleart-website](https://github.com/LynnColeArt/lynncoleart-website) | Nunjucks | Contains the Eleventy templates and supporting assets for the articles, galleries and feeds on Lynn Cole’s website. | eleventy, nunjucks, personal-website
[picked-sized](https://github.com/LynnColeArt/picked-sized) | TypeScript | PocketSized is a browser-based slide editor for arranging layers and animating elements on a canvas. An export frame defines the visible area of each slide. | —
[school-calc](https://github.com/LynnColeArt/school-calc) | TypeScript | Presents intermediate steps in secondary-school mathematics problems so that readers can inspect the calculation. | calculator, mathematics, typescript
[The-Claudinator](https://github.com/LynnColeArt/The-Claudinator) | JavaScript | Exports individual Claude conversations from a Chromium browser as JSON files. | chrome-extension, claude, data-export, javascript, json
[wordling](https://github.com/LynnColeArt/wordling) | Python | Reimplements WordPerfect 5.1 for DOS on Linux in Go, retaining native document formats and companion files. | bubbletea, go, word-processor, wordperfect

## Exploratory implementations

Project | Language | Description | Topics
--- | --- | --- | ---
[emoji-encoder](https://github.com/LynnColeArt/emoji-encoder) | HTML | Encodes text as a sequence of Unicode variation selectors attached to a base character. | emoji, html, steganography, unicode
[hamster-dance-auditions-test](https://github.com/LynnColeArt/hamster-dance-auditions-test) | JavaScript | Generated test application for managing audition records with React, Express and SQLite. | crud, javascript, nodejs, react, sqlite, typescript
[InsideRS](https://github.com/LynnColeArt/InsideRS) | TypeScript | Documents and implements a community application with interfaces for posts, social connections, local business listings, marketplace entries and chat. | social-network, typescript, websocket
[noai](https://github.com/LynnColeArt/noai) | Python | Satirical experiment in replacing readable HTML text with deterministic pseudotext while preserving document structure and links. | html, python, satire

## Forks

Project | Language | Description | Topics
--- | --- | --- | ---
[BlankPresetsForUnivrm](https://github.com/LynnColeArt/BlankPresetsForUnivrm) (Fork) | — | Adds blank viseme and ARKit expression presets to UniVRM for models with existing blendshapes. | —
[cal.diy-security-check](https://github.com/LynnColeArt/cal.diy-security-check) (Fork) | — | Contains the self-hosted community edition of the Cal.com appointment scheduling system. | —
[cc3-blendshape-renamer](https://github.com/LynnColeArt/cc3-blendshape-renamer) (Fork) | Python | Renames Character Creator 3 facial blendshapes in Blender to match the legacy ARKit naming convention. | —
[ComfyUI-DiffusionGemma](https://github.com/LynnColeArt/ComfyUI-DiffusionGemma) (Fork) | — | Exposes DiffusionGemma text generation as a ComfyUI graph with per-step inspection of discrete denoising. | —
[craftyworks](https://github.com/LynnColeArt/craftyworks) (Fork) | — | Implements PhotoCraft, a Rust image editor with layers, masks, vector tools and PSD file support. | —
[deepseek-harness](https://github.com/LynnColeArt/deepseek-harness) (Fork) | — | Organizes DeepSeek agent functionality as plugins within the Cordis framework. | —
[droidclaw-fork](https://github.com/LynnColeArt/droidclaw-fork) (Fork) | — | Uses Android accessibility information to translate natural-language goals into taps, text entry and gestures. | —
[FramePicker](https://github.com/LynnColeArt/FramePicker) (Fork) | PHP | Samples frames at fixed intervals and generates HTML comparisons for reviewing redrawn image sequences. | —
[gonum](https://github.com/LynnColeArt/gonum) (Fork) | Go | Provides numerical computing packages for Go, including matrix operations, optimization and statistics. | —
[gorest-2d-animation-spritesheet-generator](https://github.com/LynnColeArt/gorest-2d-animation-spritesheet-generator) (Fork) | — | Combines sprite sheet preparation, animation preview and scene composition in a local browser application. | —
[halupedia](https://github.com/LynnColeArt/halupedia) (Fork) | — | Generates fictional encyclopedia entries on demand as readers follow links between articles. | —
[hyprstream-polite-fork](https://github.com/LynnColeArt/hyprstream-polite-fork) (Fork) | — | Combines model inference and low-rank adaptation with Git-based model versioning in Rust. | —
[jqwik](https://github.com/LynnColeArt/jqwik) (Fork) | Java | Adapts the jqwik property-based testing engine for JUnit 5 to omit upstream messages about AI use during test execution. | ai-agents, ai-friendly, coding-agents, developer-tools, java, jqwiq, junit5, karma, open-source, property-based-testing, social-justice, software-security, supply-chain-security, test-automation
[LatentMAS](https://github.com/LynnColeArt/LatentMAS) (Fork) | — | Studies multi-agent reasoning through exchanges of latent representations in place of intermediate text. | —
[llxprt-code](https://github.com/LynnColeArt/llxprt-code) (Fork) | TypeScript | Provides a command-line interface for querying and editing source code through multiple language model providers. | —
[MiniMax-H3-DGX-Spark](https://github.com/LynnColeArt/MiniMax-H3-DGX-Spark) (Fork) | — | Documents a tested configuration for serving MiniMax H3 on one NVIDIA DGX Spark using vLLM-Omni and FP8 quantization. | —
[nanoclaw](https://github.com/LynnColeArt/nanoclaw) (Fork) | TypeScript | Runs assistant agents in separate containers to isolate their execution environments. | —
[odysseus](https://github.com/LynnColeArt/odysseus) (Fork) | — | Integrates local models, agent workflows, document research, email and scheduling in a self-hosted workspace. | —
[openshot-qt-with-hacks](https://github.com/LynnColeArt/openshot-qt-with-hacks) (Fork) | Python | Provides the Qt interface for OpenShot video editing, including multitrack composition and keyframe animation. | —
[spec-kitty](https://github.com/LynnColeArt/spec-kitty) (Fork) | — | Decomposes specifications into work packages and coordinates implementation, review and integration across Git worktrees. | —
[spec-kitty-mcp](https://github.com/LynnColeArt/spec-kitty-mcp) (Fork) | — | Exposes Spec Kitty orchestration operations through the Model Context Protocol while retaining workflow rules in Spec Kitty. | —
[underfit](https://github.com/LynnColeArt/underfit) (Fork) | — | Provides a dashboard for training low-rank adapters for Stable Audio 3 on local NVIDIA hardware. | —
[vllm-omni](https://github.com/LynnColeArt/vllm-omni) (Fork) | Python | Extends vLLM to serve multimodal models, including joint audio and video generation. | —
[void-redux](https://github.com/LynnColeArt/void-redux) (Fork) | — | Integrates coding agents with an editor that records checkpoints and displays changes across model providers. | —
[watermarks-remover](https://github.com/LynnColeArt/watermarks-remover) (Fork) | — | Provides a Python service and agent interface for removing AI provenance markers from text and files. | —

## Archived

Project | Language | Description | Topics
--- | --- | --- | ---
[10x](https://github.com/LynnColeArt/10x) (Archived) | Python | Outlines experiments to evaluate language model training efficiency on commodity hardware. A tenfold improvement is a research target. | —
[Drawpile](https://github.com/LynnColeArt/Drawpile) (Archived) | — | Supports collaborative drawing, painting and animation on a shared canvas. | —
[perturbation-recall](https://github.com/LynnColeArt/perturbation-recall) (Archived) | Python | Studies whether a language model can identify a past activation intervention independently of textual cues. Testing remained exploratory. | —
[Quackcess](https://github.com/LynnColeArt/Quackcess) (Archived) | Go | Combines DuckDB schema design, SQL queries and vector retrieval in a GTK desktop application with an agent interface. | —
[quickie-video](https://github.com/LynnColeArt/quickie-video) (Archived) | Python | Provides a Gradio interface for Sana image and video generation, storyboarding and clip extension. | —
[shmoosh](https://github.com/LynnColeArt/shmoosh) (Archived) | Python | Investigates vector quantization of attention operations in diffusion models on consumer GPUs. | —
[SquidKeys-python](https://github.com/LynnColeArt/SquidKeys-python) (Archived) | Python | Stores encrypted credentials in DuckDB and exposes a common storage engine through FastAPI and the Model Context Protocol. | —
