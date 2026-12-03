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
  ref: 69324318013f2918bdbf2d014e33871ac30bb1e9

# The producer generates this gitignored include from its FSDK junction
# before invoking bst; junction consumers must stage the same value so the
# shared runtime layer's key (oci/printing-runtime-layer.bst) resolves here.
- kind: local
  path: junction-files/fsdk-containers/include
  directory: include

config:
  options:
    arch: '%{arch}'
