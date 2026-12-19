# ali branch — Moto G6 (ali, SDM450/MSM8953)

Branch of the rosy port (Redmi 5) for the Motorola Moto G6. The kernel is built
with `VINCE=1` and without `ROSY=1` so the compiled-in display geometry is the
ali's panel (1080x2160, stride 3240, packed 24 bpp at 0x90001000) — identical to
vince's (Redmi 5 Plus, same panel class). **No kernel patch changes.**

Added on this branch:
- `rosy/tools/ali_facts.py` — ali board facts (live-measured via lk2nd `oem dtb`
  + boot log; mainline `sdm450-motorola-ali.dts` for touch/PMIC/keys).
- `rosy/tools/mkadt_ali.py` — Apple Device Tree generator for the ali
  (derived from this repo's rosy tools).

Everything upstream on this branch belongs to the rosy/vince/topaz/sweet
lineage and its authors; the ali additions were prepared with AI assistance
(Hermes Agent) and human-reviewed. Personal research build for our own device;
nothing here is redistributed as a product.

Boot chain (RAM-only, nothing flashed):
`fastboot boot ali-shim.img` → shim (loader) → xnu + Apple Device Tree →
iOS 16.7.16 iPhone X userland (later milestone).
