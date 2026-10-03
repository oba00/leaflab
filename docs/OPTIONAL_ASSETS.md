# Optional assets and attribution

The initial handoff contains source and small retained scientific records only. Original images, model weights, adaptations, model archives and private application state are excluded. The Inspector can display its 940-row comparison and save/export metadata without them. This guide records the 3 October 2026 asset audit; it is not legal clearance, acquisition approval or a download script.

For practical instructions, see [Getting datasets and model files](TEAM_ASSET_SETUP.md).
Request project-trained checkpoints, adapters and large experiment outputs from
the project owner only when needed. Download upstream bases and source datasets
directly using the documented pins, retaining their notices. Neither route puts
large files in Git or substitutes for exact prepared-data/runtime verification.

## What is unavailable without more assets

| Function | Additional requirement | Current handoff status |
|---|---|---|
| Inspector image previews | Exact 940 target members, original SHA-256 bindings and Pillow. | Images excluded; metadata-only cards remain usable. |
| Earlier source collection | The admitted source manifest and selected original source images. | Not the Inspector target set; excluded optional workflow. |
| Compact/DINO prediction | Exact accepted checkpoint, receipt, admission, producer closure and native dependencies. | Weights excluded; source alone is not a runnable model bundle. |
| OpenCLIP search | Pinned checkpoint plus OpenCLIP config/tokenizer and dependencies. | Excluded optional model. |
| Qwen description | Exact local Qwen4B snapshot/metadata and verified Apple MPS FP16 runtime. | Excluded optional model; no CUDA/Windows substitution is supplied. |

The default Test Bench admits user-selected images with Pillow, but admission/preview is not inference. Its five-view specialist checks need the exact Compact/DINO assets above. Live Qwen classification additionally requires its **own** two-case, producer-bound MPS/FP16/eager acceptance receipt; caption receipts and retained CUDA predictions cannot substitute. This folder contains neither weights nor native acceptance receipts. Do not run `scripts/testbench_acceptance.py` as a setup check or copy another machine's receipt to enable the button. Existing app deployment success does not establish relocated native readiness.

The new classifier pins 384-square preparation, 144 image tokens, context 2048, greedy one-beam generation with at most 32 new tokens, and exact three-label parsing. No quantization/device/model fallback is part of this handoff. The 300-second worker bound is a limit, not a latency promise. Missing assets keep classification unavailable; retained Inspector metadata still works.

## Dataset sources and notices

The included target manifests identify 842 PlantCity, 39 PlantSeg and 59 Imtiaz comparison records. Image paths and digests identify historical prepared members; they are not permission to download replacements or redistribute pixels. Prepared/re-encoded images and embedded preview exports are derivatives/copies that still need appropriate rights and notices.

* **PlantCity:** [Mendeley version 2](https://data.mendeley.com/datasets/w8kh2xkspx/2), DOI `10.17632/w8kh2xkspx.2`, Codewithsk Muhammad Sheraz Khan. Member A's dated publisher check records **CC BY 4.0**. Any later permitted image transfer must retain author/source/version, license link, exact source joins and modification notice, without implying endorsement.
* **PlantSeg:** [official release v7](https://zenodo.org/records/17719108), DOI `10.5281/zenodo.17719108`; Tianqi Wei, Zhi Chen, Xin Yu, Scott Chapman, Paul Melloy and Zi Huang. The retained publisher JSON records **CC BY-NC 4.0**; the audit's rendered-page check did not independently expose the license identifier. Specific noncommercial use/hosting and underlying web-image rights remain unresolved for transfer. Excluded from the initial image payload, which is empty.
* **Imtiaz:** [Mendeley version 2](https://data.mendeley.com/datasets/bpfd9cns5g/2) and [author Roboflow version 1](https://universe.roboflow.com/ahmed-imtiaz-htzgn/tomato-leaf-multi-disease/dataset/1); Ahmed Imtiaz, Fahad Bin Islam Swapnil, Syed Rayhan Masud and Debajoyti Karmaker. Both publisher/author declarations checked by Member A record **CC BY 4.0**. Preserve the accepted recovery/image/annotation joins; a generic current download is not a substitute for the 59 admitted records.
* **PlantVillage:** relevant to an optional source library, not these 940 target images. The historical pinned source declaration records **CC-BY-SA-3.0**; a fresh pinned-source check was unsuccessful in the audit. Rights and exact admission remain unresolved for sharing; exclude from this initial handoff.

The optional training-source library contains 580 training images, with 138 separate exposed validation images. Do not treat all 718 source-manifest entries as training, and do not interchange them with the 940 comparison cases. Original dataset/recovery/license receipts remain in the audited study archive and are not all included in this small handoff.

## Model sources and retained identities

| Model or adaptation | Attribution / identity | Admission boundary |
|---|---|---|
| Qwen3-VL-4B-Instruct | [Exact Qwen model card](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/blob/ebb281ec70b05090aa6165b016eac8ec08e71b17/README.md), revision `ebb281ec70b05090aa6165b016eac8ec08e71b17`, Apache-2.0 declaration. | Obtain independently only when separately authorized; retain full applicable license/notices and HF file metadata. The audit found a README but no standalone LICENSE/NOTICE in the local enumerated snapshot. The current app description requires Apple MPS FP16; that machine's acceptance is not transferable proof. |
| DINOv2 ViT-S/14 | Meta AI; [exact upstream license](https://github.com/facebookresearch/dinov2/blob/7764ea0f912e53c92e82eb78a2a1631e92725fc8/LICENSE), source revision `7764ea0f912e53c92e82eb78a2a1631e92725fc8`, Apache-2.0. | Base encoder, 14 admitted author-source/license entries, local admission and accepted adaptation are separate dependencies. Retain notices and modification attribution. |
| OpenCLIP ViT-B-32 / LAION-2B | [LAION model card](https://huggingface.co/laion/CLIP-ViT-B-32-laion2B-s34B-b79K), MIT declaration; credits Romain Beaumont/OpenCLIP. | Record the model-card revision and full MIT notice before a later asset transfer. The code pins checkpoint SHA/size; OpenCLIP 3.3.0 package config and BPE tokenizer are also required. This does not clear underlying LAION image rights. |
| Project compact checkpoint and DINO adaptation | Project-generated accepted states with original receipt/provenance bindings. | Project checkpoint redistribution terms remain unresolved; exclude until a specific distribution/notice decision. An upstream model license alone is not that decision. |

No Qwen or LoRA weights are needed to view the Inspector's retained pretrained/LoRA comparison. Large original snapshot and scientific archive sizes do not need to be reproduced in the collaboration folder.

## Later admission, if a feature is selected

Before a later optional feature is enabled, its owner should identify the exact required members, rights/access terms, model/source revision, accepted SHA-256s, receipt and producer dependencies. Obtain any allowed assets independently through the publisher or approved project custody route. Preserve license text/notices, authorship, modification and source joins alongside the payload. Then validate paths/bytes and the specific runtime using the established contract; no fallback model, arbitrary snapshot directory or rewritten historical evidence is acceptable.

Some DINO admission locators are historical absolute paths. Its accepted loader supports changing only `source_root` and `weights_path` in a separate local admission while retaining the original fit admission and non-path identity. Do not edit the preserved original, or use broad text replacement to make metadata look portable. For other workflows, follow their exact source contract rather than assuming the same relocation rule applies.

These are future admission requirements, not permission to acquire or execute anything now. The handoff provides no new project-wide open-source license and no assurance that every underlying dataset image is rights-cleared. Private access does not remove attribution, noncommercial, institutional or other applicable obligations.
