# New signaling trial

This independent trial uses the public toolkit to illustrate receptor and kinase signaling. When adapting this figure for a slide, see the [IMAGE_REPLACEMENT_CHECKLIST.md](../../../IMAGE_REPLACEMENT_CHECKLIST.md).

The [SVG recipe](https://github.com/vosslab/svg-creative-tools/blob/main/illustrations/biotech/receptor_signaling/PROVENANCE.md) generates [new_signaling_trial.drawn.svg](new_signaling_trial.drawn.svg). The [native slide source](new_signaling_trial.djot) references that figure. See the [illustration preview](new_signaling_trial.webp) and the [PDF page preview](new_signaling_trial_native.webp).

## References and APIs

The trial used `signaling.membrane`, `receptor`, `ligand`, `protein`, and `phosphate` along with `parts.transform`, `annotations.connector`, `text.label`, and `drawing.write_svg`. The figure specifies activity and phosphate independently. The author consulted the [toolkit guide](https://github.com/vosslab/svg-creative-tools/blob/main/docs/SVG_TOOLKIT.md), [cookbook](https://github.com/vosslab/svg-creative-tools/blob/main/docs/SVG_TOOLKIT_COOKBOOK.md), signaling examples, and [slide voice guide](../../../VOICE_GUIDE.md).

## Commands and results

From the slide builder repository root, run this command outside the sandbox to regenerate the native proof.

```sh
source source_me.sh && python3 deck_tools.py build \
    docs/slide-specs/illustration_examples/svg_toolkit_trials/new_signaling/new_signaling_trial.djot \
    --format all
```

The trial's original builds produced `output/pdf/new_signaling_trial.pdf` and `output/odp/new_signaling_trial.odp`. The reviewed slide preview is a rasterization of the PDF.

## Observations

No command failed. The first rendered slide showed overlap between authored labels and the activity labels automatically drawn by `protein(activity=...)`. Moving the authored labels down and increasing the figure height resolved the overlap in the final preview. The activity-label spacing documentation gap identified in this trial has since been fixed. The final figure retains both the automatic activity labels and explicit labels for clarity. The native ODP was built and rendered via PDF; individual ODP objects were not interactively edited.
