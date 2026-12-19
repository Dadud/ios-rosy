"""Hardware facts for the Motorola Moto G6 (ali, Qualcomm MSM8953 / Snapdragon 450).

Sources (see facts/ALI-FACTS.md for the full table with evidence tags):
  * MSM8953 SoC values verified by the vince/daisy/rosy XNU ports (GICv2, arch timer,
    SDHCI eMMC, 4 KiB pages, Adreno 506).
  * ali board values measured live: lk2nd `oem dtb` (RAM banks, panel), lk2nd boot log
    (splash FB base/stride/bpp), mainline sdm450-motorola-ali.dts (touch, PMIC, keys).
  * The panel geometry (1080x2160, stride 3240, packed 24 bpp at 0x90001000) equals the
    vince kernel's compiled-in VINCE geometry — build the kernel with VINCE=1, no ROSY=1.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OVERRIDE = os.path.normpath(os.path.join(HERE, '..', 'notes', 'ali-live.json'))

# --- shared MSM8953 (verified on vince + daisy + rosy) ---
_SOC = dict(
    GICD=0x0B000000, GICD_SIZE=0x1000,      # QGIC2 distributor
    GICC=0x0B002000, GICC_SIZE=0x1000,      # QGIC2 CPU interface
    TIMEBASE=19200000,                      # 19.2 MHz XO
    VTIMER_INTID=20,                        # virtual timer PPI on this SoC
    SDHCI=0x07824900, SDHCI_SIZE=0x1000,    # eMMC 5.1 host controller
    SOC_BASE=0x01000000,                    # /arm-io child offset base
)

# --- ali board ---
_BOARD = dict(
    ECID=0x414C490000000001,                # 'ALI' + 1, synthetic
    # lk2nd boot log: "MDP continuous splash: pipe RGB_0, base 0x90001000,
    # stride 3240, src: 1080x2160, format 0x2243f (bpp: 3)"
    FB=0x90001000,
    FB_W=1080, FB_H=2160, FB_STRIDE=3240,
    # IOMobileFramebuffer canvas: the logical iPhone X size, as on vince/rosy.
    FB_CANVAS_W=1125, FB_CANVAS_H=2436,
    PANEL='mipi_mot_vid_boe_565_1080p_vid_v0 (BOE variant of this unit)',
    # mainline sdm450-motorola-ali.dts: edt-ft5406-compatible @ 0x38 on i2c_3
    TOUCH_IC='FocalTech-family FT5x06 (edt-ft5406 protocol)',
    TOUCH_ADDR=0x38, TOUCH_BUS='i2c-3 (BLSP1 QUP3)',
    TOUCH_RESET_GPIO=64, TOUCH_IRQ_GPIO=65,
    FINGERPRINT='[?] not probed',
    CPU_CLOCK=1800000000,                   # SDM450 max 1.8 GHz
    # lk2nd passes the DTB at 0x83400000 and stages our payload at 0x83600000
    # (bank1); the loader image runs at 0x80080000. XNU lives in bank0 above
    # lk2nd (0x40008000): 0x45000000 - 0x80000000, same geometry as vince/rosy.
    PHYS_BASE=0x45000000,
    MEM_SIZE=0x3B000000,
)

_FACTS = {}
_FACTS.update(_SOC)
_FACTS.update(_BOARD)

# Live measurements win over everything above.
if os.path.exists(OVERRIDE):
    with open(OVERRIDE) as f:
        _FACTS.update(json.load(f))

UNVERIFIED = [k for k in ('FINGERPRINT',) if k in _FACTS]


def get(key, default=None):
    return _FACTS.get(key, default)


def fb_size():
    return _FACTS['FB_W'] * _FACTS['FB_H'] * 3


if __name__ == '__main__':
    for k in sorted(_FACTS):
        v = _FACTS[k]
        print(f'{k:16} {v:#x}' if isinstance(v, int) else f'{k:16} {v}')
    print('unverified:', ', '.join(UNVERIFIED) or 'none')
