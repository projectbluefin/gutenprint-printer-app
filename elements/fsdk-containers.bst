kind: junction
# fsdk-containers owns the one shared printing base (printing/base.bst): the
# patched FSDK CUPS, cups-filters, libcupsfilters, libppd, ghostscript,
# mutool, avahi-printing, PAPPL and pappl-retrofit. Reach FSDK only through
# fsdk-containers.bst:freedesktop-sdk.bst:... and add no patches, overrides
# or options here; see fsdk-containers docs/skills/printing-base.md.
sources:
- kind: git_repo
  url: github:projectbluefin/fsdk-containers.git
  track: main
  ref: 163c11e82dfa8b90ca6fd1ee9f386db6165f30ea

# The producer generates this gitignored include from its FSDK junction
# before invoking bst; `just bst` and `just sbom` regenerate the same
# gitignored file here via scripts/stage-fsdk-version.sh so the shared
# runtime layer's key (oci/printing-runtime-layer.bst) stays in sync.
- kind: local
  path: junction-files/fsdk-containers/include
  directory: include

config:
  options:
    arch: '%{arch}'
