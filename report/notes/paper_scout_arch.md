# Paper Scout: Chip Architecture / AI Accelerators / HW-SW Co-Design (2018-2026)

Scope: find 3-5 strong papers for a review plus an AI-assisted "simple reproduction" using the available infrastructure (Xcelium/VCS/Genus + GPDK045 on the XLAB node, local Python 3.14 + numpy/matplotlib, existing lab2_1 5-stage Alpha-subset CPU and lab2_2 output-stationary CNN accelerator; no FPGA/silicon). Research only; no lab files or repos were modified.

## Bottom line

- **Single best candidate: MAESTRO (MICRO 2019)** - an analytical, data-centric cost model for DNN accelerator dataflows. It is peer-reviewed, has an open arXiv PDF and MIT-licensed reference code, makes concrete accuracy/speed/design-space claims, and can be reproduced in Python while using the existing lab2_2 RTL cycle counts and Genus area numbers as an independent validation anchor.
- **Runner-up: Eyeriss v2 (IEEE JETCAS 2019)** - the most iconic architecture paper here and a natural extension of lab2_2, but a faithful reproduction requires a scaled RTL cluster + mesh NoC + sparse dataflow and cannot reproduce the chip-level 12.6x/2.5x claims without Eyeriss v1 RTL and 65nm power analysis.
- **Third: XpulpNN (IEEE TETC 2021)** - an excellent HW/SW co-design alternative that can be prototyped as a small 4-bit SIMD dot-product extension to the existing Alpha-subset CPU; medium RTL/software effort and a different, complementary skill set from the accelerator-model papers.
- **Safest/least-effort option: SCALE-Sim (arXiv 2018)** - a small cycle-accurate systolic-array simulator that directly matches lab2_2; lower scientific weight (preprint/tool paper) so it is ranked fourth.
- **Stretch / second-paper option: Sparseloop (MICRO 2022)** - strong and open, but its full analytical stack is too heavy for a "simple" from-scratch reproduction; best as an extension of MAESTRO or a run-the-artifact case study.

## Candidate summary

| Rank | Paper (venue, year) | Free PDF | Public artifact | Minimal reproduction | Effort | Main risk |
|---|---|---|---|---|---|---|
| 1 | MAESTRO (MICRO 2019) | arXiv:1805.02566 | github.com/maestro-project/maestro (MIT) | Python dataflow cost model + reproduction of a table/figure + validation vs lab2_2 RTL | Medium, 2-3 weeks | Model fidelity/energy constants; full 480M-design sweep is out of scope |
| 2 | Eyeriss v2 (IEEE JETCAS 2019) | arXiv:1807.07928 | No official RTL release found | Scaled RTL PE-cluster/hierarchical-mesh accelerator or Python mapping + small RTL cluster | High, 4-6 weeks | Chip-level 12.6x/2.5x not reproducible; sparse/NoC complexity; area/timing limits |
| 3 | XpulpNN (IEEE TETC 2021) | arXiv:2011.14325 | PULP-NN software kernels (Apache-2.0) | Add 4-bit SIMD dot-product/MAC to lab2_1 CPU; run microbenchmarks; synthesize | Medium, 2-4 weeks | Alpha subset not RISC-V; assembler/encoding work; area ratio differs from PULP |
| 4 | SCALE-Sim (arXiv 2018) | arXiv:1811.02883 | github.com/ARM-software/SCALE-Sim | Python cycle-level WS/OS/IS systolic simulator validated against lab2_2/small RTL | Low, 1-2 weeks | Preprint/tool paper; no exact RTL error stated; stall-free assumption |
| 5 | Sparseloop (MICRO 2022) | arXiv:2205.05826 | github.com/Accelergy-Project/micro22-sparseloop-artifact | Reproduce one small sparse case with own model or artifact; sparse-format extension | High, 4-6 weeks | Heavy Docker/Timeloop/Accelergy stack; sparse distribution modeling |

## Rank 1 (recommended): MAESTRO

**Citation.** Hyoukjun Kwon, Prasanth Chatarasi, Michael Pellauer, Angshuman Parashar, Vivek Sarkar, Tushar Krishna. "Understanding Reuse, Performance, and Hardware Cost of DNN Dataflows: A Data-Centric Approach Using MAESTRO." MICRO 2019, pp. 754-768. DOI: 10.1145/3352460.3358252. Free PDF: https://arxiv.org/abs/1805.02566 (arXiv:1805.02566). Code: https://github.com/maestro-project/maestro (MIT; project page https://maestro.ece.gatech.edu/).

**Why it fits the assignment.**
- It is a top-tier architecture paper about the central question of AI accelerators: how dataflow and tiling determine reuse, runtime, energy, and area.
- The paper's core artifact is an analytical model, so a Python reimplementation is a legitimate reproduction rather than a toy demo.
- Existing lab2_2 assets make the reproduction stronger than a pure paper reimplementation: 9 synthesized configs, 10 test cases, an exact cycle formula, and GPDK045 area numbers can be used to test the model against real RTL.
- No FPGA or silicon is needed; EDA work is optional and already done.

**Key quantitative claims (as reported).**
- The model is "within 90-95% accuracy" of actual open-source RTL and "1029-4116x faster" than simulation-based evaluation.
- Design-space search: 480M designs explored, 2.5M valid designs, at an average 0.17M designs/s.
- NVDLA-like case study: energy-optimized versus throughput-optimized design points differ by 2.16x in power; the energy-optimized point uses 10.6x more SRAM and 80% of the PEs, yielding 65% EDP improvement at 62% throughput.
- Runtime validation against MAERI/Eyeriss-style cases: 3.9% absolute error; adaptive dataflow study reports 37% runtime and 10% energy reduction opportunities.

**Concrete simple reproduction.**
1. Build `maestro_lite` in Python: inputs are a CONV layer shape, a small hardware config (PE count, scratchpad/global-buffer sizes, bandwidth), and data-centric mapping directives (which loop dimensions are spatially unrolled, temporally tiled, or multicast at each level).
2. Compute per-PE MAC tiles, array occupancy, per-level read/write access counts (DRAM/L2/L1/PE), compute cycles, memory-bound cycles, and an energy estimate from per-access constants. Output clear tables/plots per layer and dataflow.
3. Reproduce two results: (a) a dataflow comparison (WS/OS/IS/RS-style mappings) on 2-3 small CONV layers showing reuse, cycles, and energy ordering; (b) a simplified NVDLA-like buffer/PE sweep showing the energy-versus-throughput Pareto trend and the SRAM/PE tradeoff direction (not the full 480M sweep).
4. RTL validation: view lab2_2 as an output-stationary array of `P_OC x P_K` flattened-tap MACs, map it into the model, and compare predicted cycles with the existing cycle formula / `summary.json` results across the 9 configs and 10 cases. Add a small "FSM/control + rounding" correction term and report the error reduction; optionally add measured Genus area to compute an area-aware EDP.
5. Optional cross-check: run the public MAESTRO code on a few of the same configs and compare your simplified model against the reference implementation.

**Feasibility and effort.** ~2-3 weeks part-time-equivalent (roughly 60-90 hours), or ~1.5-2 weeks with heavy AI assistance. No RTL edits required. The hardest work is getting the data-centric mapping semantics and access-count/energy accounting right. It is easy to bound scope: one layer family, four dataflows, one case study.

**Risks and missing details.**
- Reaching the paper's 90-95% accuracy claim requires careful calibration and comparable hardware; do not promise exact agreement. Treat the paper's accuracy as a target to discuss, not a pass/fail criterion.
- Energy constants and some microarchitectural assumptions live in the reference code/hardware configs; choose and document them.
- Lab2_2 is an FSM-based, register-buffer accelerator, not a canonical spatial array with scratchpad hierarchy; the mapping is an approximation and the paper's full design-space exploration is not feasible at student scale.
- Some MAESTRO details (NoC modeling, multicast, detailed area model) may be simplified; state simplifications explicitly in the README.

**PPT angle / new findings.** "From model to RTL": show the paper's claims, the simplified model's predictions, and measured lab2_2 cycles/area on the same axes. Report where MAESTRO-style occupancy matches compute cycles and where FSM/drain/rounding overhead causes divergence. Add an area-aware EDP view using measured GPDK045 area, which the original paper does not provide for this kind of small accelerator.

## Rank 2: Eyeriss v2

**Citation.** Yu-Hsin Chen, Tien-Ju Yang, Joel Emer, Vivienne Sze. "Eyeriss v2: A Flexible Accelerator for Emerging Deep Neural Networks on Mobile Devices." IEEE Journal on Emerging and Selected Topics in Circuits and Systems (JETCAS), vol. 9, no. 2, pp. 292-308, June 2019. DOI: 10.1109/JETCAS.2019.2910232. Free PDF: https://arxiv.org/abs/1807.07928 (v2, May 2019); the MIT Eyeriss project page also lists the JETCAS PDF. No official RTL/code release was found.

**Why it fits the assignment.**
- It is a landmark accelerator architecture paper covering row-stationary dataflow, hierarchical mesh NoC, multicast, and sparse compressed processing - exactly the course's AI-accelerator topic.
- Lab2_2 is an output-stationary CNN accelerator, so Eyeriss v2 provides a clear architectural contrast and a possible extension path.
- The course lab already ships Eyeriss v1 as a background reference (`lab2/lab2_2/ref/Eyeriss.pdf`), reducing the reading burden for the review.

**Key quantitative claims (as reported).**
- 65nm CMOS, 200 MHz; 16 PE clusters and 16 GLB clusters arranged as an 8x2 array; each PE cluster has 12 PEs in a 3x4 array (192 PEs total).
- Sparse MobileNet, batch size 1: 1470.6 inferences/s and 2560.3 inferences/J; 12.6x faster and 2.5x more energy-efficient than Eyeriss v1 running dense MobileNet (with v1 scaled to the same PE count and storage capacity).
- Sparse AlexNet: 42.5x faster and 11.3x more energy-efficient than Eyeriss v1 running AlexNet.
- Contributions behind these numbers: hierarchical-mesh NoC for varying bandwidth/reuse (multicast/broadcast or unicast), compressed sparse column (CSC) data for on-chip and off-chip movement, and PE-level sparsity exploitation/weight mapping to reduce imbalance.

**Concrete simple reproduction.**
- Recommended scope A (RTL-centric): build a scaled-down accelerator, e.g., 2x2 clusters with 2x2 PEs each (16 PEs), a hierarchical mesh with separate iact/weight/psum routers, multicast configuration, row-stationary PE with small spads, and optional zero skipping/CSC for sparse inputs. Run tiny CONV layers (5x6x2, 3x3 filters, etc.), compare cycles, PE utilization, and buffer/NoC access counts against the lab2_2 output-stationary accelerator on identical workloads; synthesize with Genus at 10 ns and report area/cycles.
- Scope B (lighter): implement the row-stationary mapping and hierarchical-NoC traffic model in Python, plus a single small RTL PE cluster to validate PE timing/control; reproduce dense-versus-sparse and multicast-versus-unicast trends for small MobileNet-like depthwise/pointwise layers.
- Metrics that are realistic: cycles, throughput ratio, PE utilization, access-count energy proxy, and synthesized area. Do not claim measured energy or a 65nm chip result.

**Feasibility and effort.** RTL-centric: ~4-6 weeks (roughly 100-150 hours), the highest effort among the top three. Python mapping + small RTL cluster: ~3-4 weeks. Reusing lab2_2's testbench/load interface and DSE scripts reduces setup work, but the NoC and RS dataflow are a substantial rewrite.

**Risks and missing details.**
- The headline 12.6x/2.5x numbers compare against Eyeriss v1 RTL/chip at 65nm; without v1 RTL and a power library, they cannot be reproduced directly. Reframe the claim as a scaled architectural trend.
- No official RTL or config files were found; sparse encoding, PE spad organization, router arbitration, and load-balancing heuristics must be inferred from the paper.
- A full-size 192-PE + GLB design is likely too large/slow for the 8 GB XLAB node and GPDK045 flow; use a reduced configuration and state the scaling.
- Sparse skipping can be slower than dense for low sparsity or imbalanced layers; the reproduction should test both regimes rather than assume sparse always wins.

**PPT angle / new findings.** Separate the gains from NoC/multicast versus sparsity on the scaled RTL; present an area-versus-cycles Pareto for the new RS design and lab2_2 OS baseline; discuss why the paper's chip-level ratios are larger than a small-array reproduction (capacity, bandwidth, process, and v1 baseline effects).

## Rank 3: XpulpNN

**Citation.** Angelo Garofalo, Giuseppe Tagliavini, Francesco Conti, Luca Benini, Davide Rossi. "XpulpNN: Enabling Energy Efficient and Flexible Inference of Quantized Neural Networks on RISC-V Based IoT End Nodes." IEEE Transactions on Emerging Topics in Computing (TETC), vol. 9, no. 3, pp. 1489-1505, 2021. DOI: 10.1109/TETC.2021.3072337. Free PDF: https://arxiv.org/abs/2011.14325 (Nov 2020). Public software reference: PULP-NN kernels, https://github.com/pulp-platform/pulp-nn (Apache-2.0); the RTL extension is part of the PULP/RI5CY ecosystem rather than a standalone XpulpNN release.

**Why it fits the assignment.**
- It is a true HW/SW co-design paper: low-bit SIMD ISA extensions, a custom dot-product/load execution paradigm, and quantized CNN kernels.
- Lab2_1 already provides a synthesizable 5-stage CPU, an assembler/test infrastructure (unused opcode slots exist, e.g., 0x19/0x1B/0x1D-0x1F), and a synthesis flow, so a toy extension is realistic.
- It gives the portfolio a CPU/ISA co-design option instead of a third accelerator-modeling paper.

**Key quantitative claims (as reported).**
- Adds nibble (4-bit) and crumb (2-bit) SIMD instructions and dot-product instructions; a 32-bit register can hold eight 4-bit or sixteen 2-bit elements, with an adder-tree reduction into a 32-bit accumulator.
- QNN convolution kernels on an 8-core cluster run 6x (4-bit) and 8x (2-bit) faster than a baseline cluster supporting only 8-bit SIMD; fused load-plus-dot-product (`mac&load`) gives up to 1.64x peak MAC/cycle improvement; cluster scaling is near-linear.
- Area overhead: 17.5% for the core and 4.1% for the full cluster (5.9% with banking factor 4) versus the baseline RI5CY; peak efficiency 2.22 TOPS/W in GF22FDX; reports orders-of-magnitude gains versus Cortex-M (e.g., 298x-812x speed vs STM32L4, up to 356x energy efficiency).

**Concrete simple reproduction.**
- Scope A (single core, 4-bit only): add one custom instruction (packed 4-bit dot-product/MAC with 8 multipliers and an adder tree) to lab2_1. Decode it in `id_stage`, execute it in `ex_stage` with proper forwarding/writeback, and add an unused-opcode encoding; optionally add a fused load-dot variant later.
- Write hand-assembled microbenchmarks for a small 1x1 convolution or vector dot product (e.g., INT4 activations/weights, 32-bit packed words); compare baseline versus extended cycle counts and effective MACs/cycle. If keeping the 56-test suite passing, verify no regression.
- Synthesize baseline and extended CPU with Genus at 30 ns GPDK045; compare area and timing. In Python, sweep bit width (8/4/2), vector utilization, and memory stalls to extrapolate speedup and area overhead, and compare with the paper's 6x/8x and 17.5% core-overhead claims.
- Scope B (more faithful but harder): implement both 4-bit and 2-bit SIMD plus an NN register file / `mac&load`; this is closer to the paper but increases RTL and verification effort substantially.

**Feasibility and effort.** ~2-4 weeks (roughly 50-90 hours) for Scope A, including learning the lab2_1 decode/execute/forwarding details and building test programs. The existing CPU regression is a safety net. Multiplying packed 4-bit signed values with correct sign extension and saturation is the main correctness risk.

**Risks and missing details.**
- The lab CPU is an Alpha teaching subset, not RISC-V/PULP; the extension is conceptually faithful but not binary- or microarchitecture-identical. There is no MIPS/C compiler path for new intrinsics, so microbenchmarks must be hand-written or assembled.
- Lab2_1 area is dominated by the register file and instruction cache (~150k um^2); a small SIMD unit may be a tiny percentage overhead, unlike the paper's 17.5% on a compact RI5CY core. That is an interesting finding, not a failure, but it means the paper's area ratio will not match.
- The paper uses an 8-core cluster, GF22FDX, post-layout power, and PULP-NN; a single-core GPDK045 reproduction can only test single-core cycle/area trends.
- Adding a multi-cycle instruction interacts with pipeline hazards and forwarding; keep the first version single-cycle or clearly stalled.

**PPT angle / new findings.** Compare "area overhead vs baseline core" across a tiny PULP-like core and the larger lab2_1 core; show that relative extension cost depends strongly on the baseline's storage-area dominance. Measure effective MACs/cycle and the Amdahl limit imposed by load/store and front-end stalls on tiny QNN kernels.

## Rank 4: SCALE-Sim

**Citation.** Ananda Samajdar, Yuhao Zhu, Paul Whatmough, Matthew Mattina, Tushar Krishna. "SCALE-Sim: Systolic CNN Accelerator Simulator." arXiv:1811.02883 (Oct 2018; v2 Feb 2019). No peer-reviewed venue was found in OpenAlex/Crossref, so treat it as an arXiv tool paper. Code: https://github.com/ARM-software/SCALE-Sim (public archive; WS/OS/IS support). Later extension: SCALE-Sim v3, arXiv:2504.15377 (2025).

**Why it fits.** Lowest-effort path: a compact Python cycle model can be written quickly and checked directly against lab2_2's output-stationary accelerator and its existing cycle formula. It is also a good way to learn how systolic arrays map convolutions.

**Key claims and evaluation details (as reported).**
- Configurable cycle-accurate systolic-array simulator for convolution/GEMM with weight-stationary, output-stationary, and input-stationary dataflows; validated against an in-house RTL model for OS dataflow, with runtimes that "tally" (the paper text does not state a numeric error).
- Explores dataflow, array aspect ratio, buffer/off-chip bandwidth, and scale-up versus scale-out; includes energy estimates through external power tools.
- Findings: OS generally outperforms WS/IS on performance; square arrays usually perform well; off-chip bandwidth requirements flatten after roughly 1MB buffer for common cases (256KB knee for one workload); scale-up usually beats scale-out except AlphaGoZero.
- Stated limitations: no sparsity, stall-free output transfer assumption (may underestimate real runtime), serializes parallel layers, no cache coherence or hardware faults.

**Concrete simple reproduction.**
- Implement `scale_sim_lite.py`: a small systolic array (e.g., 2x2, 4x4, 4x2), WS/OS/IS dataflows, tiling of a small CONV/GEMM, per-cycle PE activity and buffer/DRAM traffic; output cycles, PE utilization, and access counts.
- Reproduce design-space trends: vary array shape (square vs rectangular), buffer size/bandwidth, and dataflow; compare relative cycle counts and utilization against the paper's qualitative/quantitative figures.
- Validate against a small RTL systolic array or a lab2_2 OS mapping; quantify where stall-free predictions differ from RTL FSM cycles. Optional: use access counts as an energy proxy instead of installing CACTI/DRAMPower.

**Feasibility and effort.** ~1-2 weeks (roughly 25-40 hours). This is the "safe" choice if time is tight or if the student prefers a clean, small simulator over a large architecture rewrite.

**Risks.** Lower paper weight (preprint/tool), limited headline quantitative claims, and risk of looking too simple if the reproduction is only a reimplementation of obvious loop bounds. It is best used when paired with an RTL validation experiment or an extension (e.g., FSM overhead, sparse support) to produce a non-trivial finding.

## Rank 5 (stretch): Sparseloop

**Citation.** Yannan Nellie Wu, Po-An Tsai, Angshuman Parashar, Vivienne Sze, Joel S. Emer. "Sparseloop: An Analytical Approach To Sparse Tensor Accelerator Modeling." MICRO 2022, pp. 1377-1395. DOI: 10.1109/MICRO56248.2022.00096. Free PDF: https://arxiv.org/abs/2205.05826. Artifact: https://github.com/Accelergy-Project/micro22-sparseloop-artifact (Docker + reference outputs); project page https://sparseloop.mit.edu/.

**Why it is interesting.** It is the sparse successor to the MAESTRO/Timeloop line, with a unified taxonomy and a strong open artifact. It would be a good second paper or graduate-level extension if the student wants to work on sparsity.

**Key quantitative claims (as reported).**
- More than 2000x faster than cycle-level simulation (Table 5), with 0.1%-8% average error across baselines (Table 6); <1% error for SCNN runtime activity (Fig. 11), 92.4% accuracy for DSTC latency (Fig. 13), ~1% error for Eyeriss compression (Table 7), and 100% accuracy for STC structured sparsity (Fig. 14).
- Design-space findings: naive STC extensions can fail because of bandwidth limits; dual-compression designs can match DSTC efficiency; combining all features does not always improve EDP.

**Concrete reproduction if chosen.** Do not attempt a full reimplementation. Either (a) run the Docker artifact and reproduce one small figure/table from its reference outputs, then add a small independent Python model for one sparse dataflow/layer to explain the result, or (b) extend `maestro_lite` with a simple sparse format (e.g., 2:4 or bitmap) for a single layer and compare trends with the paper. Either way, define the scope narrowly.

**Effort and risks.** Artifact-only run: a few days (Docker download and setup may already be painful; the node has throttled internet and 8 GB RAM). Meaningful own-code reproduction: ~4-6 weeks and high risk because of the Timeloop/Accelergy/fibertree stack, sparse distribution modeling, and configuration complexity. It is not a good first choice for a "simple" reproduction.

## Recommended top 3 and single best

**Top 3:** (1) MAESTRO, (2) Eyeriss v2, (3) XpulpNN.

**Single best: MAESTRO.** It has the best expected value on all four axes that matter here:
1. **Paper quality:** top-tier venue, highly relevant, open PDF and open-source reference implementation.
2. **Verifiability:** clear claims (90-95% accuracy, speed, DSE scale, EDP tradeoff) and several figures/tables that a simplified model can target.
3. **Infrastructure fit:** Python-only core, no FPGA/silicon; existing lab2_2 RTL results provide an actual hardware validation set and Genus area numbers, making the reproduction more than a paper reimplementation.
4. **Execution risk:** much lower than Eyeriss v2 or XpulpNN; the scope can be cut to four dataflows and one layer family without losing the core story.
5. **PPT story:** strong narrative arc from the paper's model to a simplified implementation to RTL validation to an error analysis and an area-aware EDP extension.

If the student wants an RTL-first, higher-ceiling project, choose Eyeriss v2. If the student wants HW/SW co-design and CPU work, choose XpulpNN. If the priority is finishing with minimal risk, choose SCALE-Sim. A reasonable two-paper pairing is MAESTRO (main) + Eyeriss v2 or SCALE-Sim (architecture/cycle-level comparison), but one paper is sufficient and cleaner.

## Screened out (brief)

- **SparTen (MICRO 2019)** - strong sparse-CNN accelerator fit, but no open-access PDF found via OpenAlex/arXiv/Crossref and no public RTL/artifact; reproducing the sparse accumulator and greedy balancing from text is risky. DOI: 10.1145/3352460.3358291.
- **Timeloop/Accelergy** - open-source and peer-reviewed, but its full modeling stack is heavier than MAESTRO and overlaps heavily with it; MAESTRO is the better "simple" entry point.
- **Gemmini** - full-stack Chisel/RISC-V generator; too much toolchain and integration overhead for this assignment.
- **MCUNet (NeurIPS 2020)** - open code and appealing claims (TinyEngine: 4.8x memory reduction, 1.7-3.3x speedup; >70% ImageNet on MCUs), but it is primarily a TinyML system/software paper; its hardware claims require MCU measurements and fit the available EDA infrastructure poorly.

## Link verification log (2026-12-16)

- arXiv abstract/PDF pages for 1805.02566, 1807.07928, 2011.14325, 2205.05826, and 1811.02883 returned HTTP 200, as did all five arXiv PDF URLs.
- DOI redirects resolve to IEEE/ACM: 10.1109/JETCAS.2019.2910232 -> IEEE 8686088; 10.1109/TETC.2021.3072337 -> IEEE 9406333; 10.1109/MICRO56248.2022.00096 -> IEEE 9923807; 10.1145/3352460.3358252 -> ACM (curl received 403 from ACM's bot protection, but the DOI resolves to the correct record).
- GitHub URLs for maestro-project/maestro, ARM-software/SCALE-Sim, pulp-platform/pulp-nn, and Accelergy-Project/micro22-sparseloop-artifact returned HTTP 200.
- The MIT-hosted Eyeriss v2 PDF URL returned HTTP 000 from this environment; use the arXiv PDF instead. Bibliographic details were cross-checked via arXiv API, Crossref, and OpenAlex. Publisher PDFs were not downloaded/parsed; claim numbers are from the papers' abstracts/HTML and search-result snippets, as noted.
